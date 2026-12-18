# APIX（ASIA PRODUCT INDEX）リポジトリのルール

- 目的：日韓の美容品を、出典つきで米国の人とAIに届ける商品データベース。2027年6月までに売却できる状態にする。
- 公開：main に push すると Cloudflare Pages（https://asia-product-index.pages.dev/）へ自動反映。
- 既存のパチンコAIサイト（zeroenhouse/pachinko-ai-demo）は絶対に変更しない。
- 追加費用は0円。登録・本人認証・契約・支払いが要るときだけ山田さんに確認する。

## データ（data/products.csv）
- 13列：id,country,brand,product_name_en,product_name_local,category,price_local,currency,us_retailers,trend_evidence,source_url_1,source_url_2,checked_date
- 英語名が確認できない商品は product_name_en を unverified にしてよい（現地名で表示）。英語名・現地名の両方が unverified は不可
- 確認できない値は推測で埋めず `unverified`。評価・口コミは作らない。
- id は JP-001〜、KR-001〜。country は商品ブランドの国。
- us_retailers は実際に商品ページを見た米国の販売店だけ（Ulta, Sephora, Target, Amazon US, YesStyle, Soko Glam, Vitacost, Olive Young Global/US など）を `|` 区切り。
- source_url_2 には米国の商品ページ、source_url_1 には受賞・ランキングの出典か商品の実在を示すページ。
- 価格の出典は data/price_sources.csv に記録する（誰が確認したか、Claudeが照合したか）。
- push 前に必ず `python scripts/validate.py data/products.csv`（errors=0）と `python scripts/build.py` を通す。

## 分担
- Claude：米国販売先・英語名・受賞根拠の確認、データ登録、検証、GitHub反映。
- ChatGPT（Chromeの「パチンコ情報サイト構築」チャット）：日本・韓国の現地価格。1回の指示は10行以内、CSVで本文に出させる。
- ChatGPTの検索では米国の販売ページが見つからなかった（2026-12-11、3サイクル）ので、米国側は任せない。

## 記録
- 作業ごとに docs/WORKLOG.md に、日付・件数・制限・次の作業を追記する。

## 米国未販売の書き方（2026-12-12 山田さん承認）
- Ulta / Sephora / Target / Amazon US / YesStyle の5店で商品ページが見つからない場合、us_retailers に
  `Not sold in US (checked YYYY-MM-DD: Ulta/Sephora/Target/Amazon/YesStyle)` と書き、確認済みとして扱う。
- この場合は米国の販売ページが存在しないため、source_url_2 が unverified でも「全項目確認済み」に数える（validate.py の missing()）。
- サイト上は「Not sold in US (checked YYYY-MM-DD)」と灰色で表示する。
- 似た別商品（旧版・別容量・リニューアル前）しか見つからないときは「未販売」と書かず unverified のままにする。

## 完成の条件と進め方（2026-12-12 山田さん承認）
- 完成＝日本40件以上・韓国40件以上が全13列確認済み、validate/build/Actions 成功、公開サイトに表示、抜き取り検査（日本5・韓国5を別エージェントが出典で照合）に合格、docs/STATUS.md の未確認セル0（保留表を除く）。
- 作業前に `python scripts/status.py` で docs/STATUS.md を作り直し、上から順に進める。会話が途切れても STATUS.md から再開する。
- 保留は data/holds.csv（id,column,reason,tried）に書く。
- 入れ替え：可。確認できない商品は、同じ国・同じ年の受賞品と入れ替え、WORKLOG に「入れ替え（旧ID→新ID・理由）」を残す。
- 列ごとの確認基準：英語名＝米国販売ページかブランド公式の英語表記／現地名＝@cosme・MAQUIA（日本）、Glowpick・unpa.me・Kurly（韓国）／価格＝定価を2サイトで照合（1サイトのみなら price_sources.csv にその旨）／根拠＝2025・2026年の受賞・ランキングのみ。
- 途中で報告・確認のために止まらない。止まるのは登録・本人認証・契約・支払いのときだけ。

## 2026-12-12 追加した作業ルール
- 米国向けに処方を変えた別版（例：SPF表記が違う「UV」「OTC」版、SPF45版）は、受賞品と同じ商品として数えない。韓国版・日本版を売っている店（YesStyle など）を探す。
- source_url_2 は個別の商品ページ（YesStyle なら info.html/pid.…）にする。一覧ページは使わない。
- YesStyle は WebFetch や検索では商品ページが出ないことが多い。Chrome で `https://www.yesstyle.com/en/list.html?q=商品名` を開き、info.html のリンクを読む。
- YesStyle は見ている人の国で表示が変わる（日本からだと「発送不可」と出る）。米国に発送できるかは `https://www.yesstyle.com/en/tcuc.USD/coc.US/info.html/pid.番号` を Chrome で fetch し、「Shipping to United States」と在庫の表示で確かめる。
- products.csv の書き換えは一時ファイルに書いて行数を確かめてから置き換える（直接上書きして途中で失敗すると行が消える）。
- 新しく足した行は、別エージェントの抜き取り監査を通してから完了とする。
- メーカーがオープン価格の商品（コーセーのヴィセ、カネボウのKATEなど）は、@cosme・MAQUIAの「編集部調べ」の価格を参考価格として使い、price_sources.csv に「オープン価格」と書く。
- @cosme の価格を確かめるときは、Chrome で cosme.net を開き、同じサイト内から fetch して TextDecoder('shift_jis') で読み、「容量・税込価格」の欄を取り出す（1回6件まで）。別エージェントや WebFetch では @cosme を開けないことが多い。
- リンク切れは毎週月曜の weekly-linkcheck で見つかる。結果は Actions のログで読む（docs/LINKS.md の成果物はこの環境から取得できない）。404 と出たら Chrome で開いて本当に消えているか確かめてから直す。Amazon は Chrome で開けないので、amazon.com に絞った検索で確かめる。
- 商品ページのURLは拡張子なし（/p/jp-001）。Cloudflare Pages は .html 付きを転送するので、サイトマップ・canonical・リンクに .html を付けない。
- Google Search Console は山田さんの個人アカウント jaccsgate.likely@gmail.com で登録（所有権確認ファイル static/google0cdc23f1453793cb.html は削除しない）。
- APIXで使うGoogle・外部サービスのアカウントは必ず個人の jaccsgate.likely@gmail.com。会社の t-yamada@funaisoken.co.jp は使わない（2026-12-13 山田さん指示）。Chromeで操作する前に、右上のアカウント表示でどちらか確かめる（URLに authuser=jaccsgate.likely@gmail.com を付ける）。

## 商品画像（2026-12-13 山田さん指示「商品画像も追加」）
- 小売店・メーカーの写真は権利があるため使わない。Open Beauty Facts（CC BY-SA 3.0）など自由ライセンスの画像だけを使う。
- 候補は Actions の obf-image-candidates（手動実行）で集め、obf-candidates ブランチに置く。サムネイルを目で見て、パッケージの文字が商品名・版と合うものだけを data/images.csv（id,image_url,source_page,credit,license,checked_by,checked_date）に入れる。ミニサイズ・旧版・別版の写真は使わない。
- obf-image-candidates は Wikimedia Commons も検索する（ファイル名にブランド名を含む画像、candidates.json の commons 欄）。店舗・看板・広告・イベントの写真、別商品の写真は使わない。商品そのもの（同じ商品名・同じ版のパッケージ）が写っているものだけを採る。2026-12-13時点ではCommonsに該当なし。
- 商品ページに撮影者クレジットとライセンス、元ページへのリンクを出す。
- 画像がない商品は、商品の種類から決めた容器のイラスト（scripts/illos.py：ボトル・スポイト・ポンプ・スプレー・チューブ・ジャー・コンパクト・パレット・リップ・マスカラ・ペンシル・シートマスク）にブランド名を入れて表示し、「Illustration」と明記する。実物のパッケージのデザインは真似しない。形が商品と合わないときは illos.py の RULES に語を足す。写真が読み込めないときもイラストを出す。
- Open Beauty Facts の画像でも、白背景の正面画像や色見本つきの画像など、メーカー・小売店の商品写真を転載したものは使わない（2026-12-13、KR-006・008・047・052・061を外した）。人が撮った写真だけを使う。

## 2026-12-14 追加した作業ルール（受賞品の総当たり）
- 受賞の一覧は data/awards/ に保存してから当たる（oliveyoung_awards_2026.tsv、cosme_bestcosme_2026_category_no1.tsv）。@cosme年間のアイテム別ページは https://www.cosme.net/bestcosme/archive/2026/category/<slug>/ で、slugの一覧は /grand/ のリンクから取れる（70部門）。
- @cosmeの部門ページ・商品ページは、Chromeでcosme.netを開いて同じサイト内から fetch し TextDecoder('shift_jis') で読む。結果に「?」「&」「=」が混ざると拡張が出力をブロックするので、置き換えてから返す。
- YesStyleは、YesStyleのタブから fetch('/en/list.html?q=…') でサーバーが返すHTMLに info.html/pid のリンクが入っている（ページ遷移なしで一括検索できる）。広告枠の dr-reju 商品と bundle は除く。
- 登録できなかった候補は data/holds.csv に id を「CAND <賞> <部門> <商品名>」、column を「whole product」として理由と試したことを書く。日本・韓国以外のブランド、化粧品でないもの（飲料・口腔用品・道具など）、APIXのカテゴリ外（フレグランス）もここに書く。
- 別エージェントの監査は WebSearch だけを使うよう指示する（WebFetch は許可待ちで止まる）。WebSearchが本文を返さない日は、価格・順位が「確認不可」になる。その列はClaudeがChromeで元ページから取った値であることを WORKLOG に書く。
- 別エージェントの監査で価格・順位が「確認不可」になった列は、Claude自身がChromeで元ページ（@cosmeの部門ページ・商品ページ、Olive Young公式、Glowpick・unpa・Kurly、YesStyleのtcucページ）を開き直して全件照合し、結果を WORKLOG に書く（2026-12-14 山田さん指示）。
- YesStyleの source_url_2 はslug付きの正規URL（/en/<slug>/info.html/pid.N）にする。/en/info.html/pid.N の形は使わない。YesStyleの容量はURLのslugでなく、商品ページの表示（Size・Notice）で確かめる（so naturalはslugが75mlのまま、現行は100ml）。
- Glowpick Awards は公式 /awards/v2/<回>（2026年＝38）のHTMLに埋め込まれたJSONで読む。`"rankLabel":"1"` の直後の product（idProduct・productTitle）と、その後に出る最初の `"categoryText"` が部門名。総合大賞は1位だけを部門1位として扱う。価格・容量は /products/<id> の price・volume、unpa は /search/result?q=<韓国語名> → /products/<id> の og:description「용량・가격」で照合
- YesStyle への fetch は1.5秒以上あける。Cloudflareのボット確認が出たら、Claudeはチェックを押さず山田さんに頼む（2026-12-15）

## 共同開発・自動実行の指示書（2026-12-16 山田さん、全文は docs/CHARTER.md）
- Claude＝開発責任者（サイト・DB・SEO/AIO・API/MCP・公開・収益化）、ChatGPT＝データ収集・権利調査・価格/口コミ・競合調査。役割を理由に止めない。相手の領域でも、上書きにならない作業は進める。
- 実行前に差分だけ確かめる：GitHubの最新コミット、AI共通タスク管理台帳（Googleスプレッドシート 1hRVFx05iKIP2nxLIxgbeKoJXAV8yiXADzoT4dFV2gkw）のAPIX行、docs/WORKLOG.md、公開サイト。確認できないことを推測で埋めない。
- 重複禁止：登録済み商品・確認済み規約・取得済みDBを再調査しない。同じ方法で2回失敗したら別の方法か別タスクへ。中身のない監査ファイル・報告書を増やさない。
- 優先順位：①商品の大量拡充（初期目標 日本の低価格40・韓国の低価格40・中高価格帯920、合計1,000点以上。上限なし）②項目の充実（容量・JAN/EAN/UPC、日韓の通常価格、米国価格・販売先、口コミ評価・件数・取得日、成分、出典、データ利用許諾）③外部DB（Open Beauty Facts・Find Japan Beauty・YesStyle・Awin・Hwahae・mschan.ai・K-Beauty Facts・CompoAtlas・The Kindest Index の調査結果を引き継ぐ。公開閲覧と再利用許諾を混同しない。ODbL等は独自データと分けて管理）④事業価値（競合比較・SEO/AIO・API/MCP・アフィリエイト・Cloudflare AI収益化・売却資料）。
- 全項目が揃うまで登録を止めない。利用権を満たしたデータは登録し、不足は後で補う。未確認項目は明示し、公開基準を満たさない情報は非公開にする。
- 根拠のないうちは「世界No.1」と書かない。数字は「取得候補／登録済み／公開済み／検証済み」を分けて数え、水増ししない。
- 1回の実行でできるだけ多くのタスクを終える。認証・契約・承認待ちが出ても他を進める。定期実行では未完了タスクから再開する。
- 費用0円が原則。有料契約・ドメイン購入・課金設定は山田さんの明示承認なしにしない。無料の代替がないときだけ、費用・必要性・代替案・URLを報告する。
- 台帳には各タスクの担当AI・作業内容・進捗・完了条件・成果物URL・最終更新日時・未完了事項・次回実行内容を書く。新しい管理ファイルを増やさない。
- 報告は短く、次だけ：前回以降の進捗（ChatGPT分も）、今回完了した作業、商品数・機能数の増加、更新した成果物URL、未完了と次回、山田さんの対応が要ること、追加費用の有無。成果物を更新しなかったときはその事実と理由。末尾に「進めて。」と書かない。
- ChatGPTの作業ブランチ apix-open-data-v10 は古いmainから分かれていて、そのままマージするとUI・確認ファイル・画像の仕組みが消える。mainへのマージはしない。使うデータ（data/external-odbl/・data/odbl/）は必要なファイルだけ取り出してmainに足す（2026-12-16 確認）。
- 1,000点への拡充は、受賞1位だけでは数が出ない。@cosme のカテゴリ別ランキングと Glowpick のカテゴリ別ランキング（2025・2026年）を根拠にして、価格・米国販売先を一括で確かめる。ODbL候補（2026-12-16時点で日韓24件）は補助に使う。

## 定期実行（2026-12-18 山田さん指示「定期で毎日1時間毎に更新、作成進めて」）
- 定期タスク「APIX 商品拡充 1時間ごとの更新・作成」が毎日、毎時17分に動く。1回50分以内で区切り、push 前に git pull --rebase origin main をする。
- Chrome につながらない回は、Chrome を使わない作業（受賞一覧の保存、unverified の補充、項目の充実、SEO/AIO・API）に切り替える。
- 通知は商品が増えた回・公開に失敗した回・山田さんの対応が要る回だけ送る。
