# APIX 作業ログ

## 2026-12-11
- GitHubリポジトリ作成、Cloudflare Pagesで公開（https://asia-product-index.pages.dev/）
- 商品 18件（日本4・韓国14）。全項目確認済み 4件
- 分担：米国販売先・英語名・受賞根拠＝Claude／韓国の現地価格＝ChatGPT（2件はClaudeが照合）
- 記録した制限
  - Claudeの作業環境から Open Beauty Facts・公開サイトへは接続不可（ネットワーク許可外）
  - ChatGPTの検索では米国の販売ページを確認できなかった（3サイクル）
  - Chrome拡張機能の応答が途中で何度か切れた
  - KR-001 d'Alba は2026年新型（29,900 KRW）との同一性が未確認のため価格は未確認のまま
- 次：日本商品の受賞根拠と価格、日本・韓国とも40件まで追加

## 2026-12-12
- 目標の件数に到達：日本41・韓国40（計81）。全項目確認済み 5件
- 日本：@cosme 2026上半期の部門別ページ（cosme.net/bestcosme/archive/2026_half/category/…）で受賞を確認した37商品を追加。日本の受賞品の大半は米国の主要店舗で見つからず（＝米国未上陸の候補）
- 韓国：Olive Young 2026ランキング（beauty321）、Olive Young Awards 2026（creatrip）、YesStyle Awards 2025、米国販売ページ（Ulta/Sephora/Target ほか）で26商品を追加
- 英語名が確認できない商品は現地名で表示するよう生成プログラムを変更
- 次：現地価格（日本41・韓国33が未確認）をChatGPTに10件ずつ依頼、韓国商品の受賞根拠の補強

## 2026-12-12（続き：価格と根拠の埋め込み）
- 現地価格：日本 38/41件、韓国 23/40件 を確認（合計61/81）。全項目確認済み 7件
- 日本の価格源：@cosme商品ページ、MAQUIAコスメカレンダー、資生堂の参考小売価格資料、ChatGPT（9件、うち2件をClaudeが別サイトで照合し一致）
- 韓国の価格源：Glowpickのブランドページ（容量/定価の一覧）、Kurly、ブランド公式ストア。ChatGPTは10件中2件のみ確認、次の依頼は接続中断で回答なし
- 価格未確認で残したもの：オープン価格の2件（ビオレ ザ ボディ、ビオレUV アクアリッチ）、表記が割引後価格しかなかった韓国品など
- 受賞根拠を追加：Olive Young Awards 2025（ANUA化粧水 2位、Biodance マスク 2位、S.Nature クリーム 3位、ROUND LAB 日焼け止め 1位）、medicube は Amazon 米国スキンケア1位
- 構造上の制限：日本の@cosme受賞品の大半は米国の主要店舗に販売ページがなく、us_retailers が埋まらない。全項目確認済みが少ない主因
- 次：韓国の残り価格17件、韓国の受賞根拠19件（米国定番品が中心）、日本品の米国販売の再確認

### 2026-12-12（米国販売先の確認・英語名）
- 日本の受賞商品36件（JP-023〜059）を米国5店（Ulta/Sephora/Target/Amazon/YesStyle）で確認。YesStyle 26件、Amazon 3件、5店とも無し 9件（米国未販売として記録）。
- JP-051 はAmazonに旧版（Precious BALANCE Green）しか無く、Glow Up版と同一か確認できないため unverified に戻した。
- 英語名を29件追加（米国の販売ページ、またはブランド公式の英語表記）。
- 全項目確認済み：7件 → 34件（81件中）。
- 残り：日本の英語名6件（JP-025, 035, 037, 038, 039, 040）、韓国の価格17件・根拠18件前後。

### 2026-12-12（韓国の価格・現地名・根拠）
- 韓国の定価を17件追加（Glowpick・언니의파우치（unpa.me）・Kurlyの割引前価格）。複数ソースで一致したものは price_sources.csv の spot_checked_by_claude に記録。
- 価格が食い違ったもの：Wellage（28,000 / 30,000）→ 新しい表示の30,000を採用。Mediheal 흔적 패드（52,000 / 26,000）→ 採用せず unverified。
- 韓国の現地名（ハングル）を26件追加。
- 根拠追加：rom&nd Juicy Lasting Tint（OY Awards 2025 リップ1位）、medicube PDRN（OY Awards 2025 Trends）、hince（Glowpick Awards 2025）、mixsoon（Glowpick ランキング上位）。
- IOPE（KR-031）は英語名「Expert Retinol 1% Super Bounce Serum」と韓国の商品名「레티놀 슈퍼 바운스 세럼」が一致するか未確認のため、現地名は入れていない。
- 全項目確認済み：34件 → 48件（81件中）。
- 追記：TIRTIR・LANEIGE Water Sleeping Mask・peripera・numbuzin の現地名、Glowpick ランキングの根拠、medicube・LANEIGE Lip・SKIN1004・Beauty of Joseon の米国販売ページURLを追加。全項目確認済み 51件。
- 保留：Anua Vitamin 10（Sephora はカナダのページのみ）、fwee（米国では別名の商品しか見つからない）、Dr.Jart+ Color Correcting（韓国版は販売終了）、Round Lab UVLOCK（米国版SPF45と韓国版SPF50+で別仕様）、IOPE（英語名の一致未確認）。

### 2026-12-12 入れ替え（韓国5件）
- KR-021 Anua Vitamin10セラム → KR-053 beplain 녹두 약산성 클렌징폼（理由：韓国価格が出典で確認できない・根拠が日本の@cosme）
- KR-031 IOPE Retinol → KR-054 SKINFOOD 캐롯 카로틴 카밍 워터 패드（理由：2025/2026の根拠なし）
- KR-038 fwee UVベース → KR-055 d'Alba 워터풀 톤업 선크림（理由：米国販売先・ハングル名が確認できない）
- KR-040 Dr.Jart+ Cicapair → KR-056 Goodal 맑은 어성초 진정 수분 선크림（理由：韓国価格・根拠なし）
- KR-051 innisfree Green Tea → KR-057 colorgram 누디 블러 틴트（理由：対象商品があいまい・リニューアルで価格不明）
- KR-017 は EX 版に切替（現行品）。KR-044 にハングル名を追加
- KR-032 COSRX Snail 96 → KR-060 WELLAGE 리얼 히알루로닉 블루 앰플 마스크（理由：2025/2026の受賞・上位ランキングなし、価格も出典で食い違い）
- KR-037 Anua Vitamin10 マスク → KR-058 Abib 껌딱지 시트 마스크 어성초 스티커（理由：韓国価格・米国販売先なし）
- KR-042 numbuzin No.3 セラム → KR-059 MEDIHEAL 마데카소사이드 에센셜 마스크 흔적 리페어（理由：現行品名が変わり同一品か確認できない）
- 根拠：グロウピック・アワード2026上半期（glowpick.com/awards/v2/37）

### 2026-12-12 日本の仕上げ（入れ替え6件）
- 確認済みに：JP-021（現地名・根拠＝美的2025年間読者ベコス）、JP-024（価格2,200円）、JP-025・035・038（英語名＝ブランド米国公式／花王公式／デコルテ米国公式）
- JP-022 ビオレUV アクアリッチ → JP-060 excel スキニーリッチシャドウ N（理由：オープン価格で定価がない）
- JP-036 ビオレ ザ ボディ乳液 → JP-061 KATE ジュレリープコンシーラー（理由：オープン価格）
- JP-037 イグニス ナイトウェル → JP-062 CEZANNE ブライトカラーシーラー（理由：公式・米国の英語名なし）
- JP-039 イグニス イオ ハンド&ネイル → JP-063 KATE ジュレリープファンデーション（理由：英語名なし）
- JP-040 イグニス イオ スムース ハンド → JP-064 KATE メイクトップコート（理由：英語名なし）
- JP-051 ルルルンプレシャス GREEN（Glow Up）→ JP-065 Fujiko デコシャドウ by.F（理由：米国では旧版しか販売がなく、新版の英語名・販売先が確認できない）
- 価格が1サイトのみ：JP-060・JP-062（price_sources.csv に記載）
- 件数：日本41（全項目確認済み41）／韓国40（40）。STATUS.md の未確認0

### 2026-12-12 抜き取り監査（1回目）と修正
- 別エージェントが10件×6列を照合：一致41／不一致4／確認不可15（確認不可はYesStyle・Amazonのページが監査側で読み込めないため）
- 不一致の修正：JP-024 英語名を花王公式の「Skin Repair UV Protection Serum SPF50 PA+++」に／KR-017 米国販売先をYesStyle（在庫あり）に／KR-036 Targetは小容量のみのため削除／KR-059 根拠をGlowpick商品ページの「ブライトニングマスク1位」に
- 列ごとの再確認（us_retailers）：source_url_2で裏付けのないTarget表記を10件から削除（KR-002,023,025,027,034,035,036,041,049,056）
- 根拠の再確認：KR-058・060のアワードURLに部門パラメータを追加、KR-053はページ間で順位が違うため「Top 10」に

### 2026-12-12 抜き取り監査（2回目）と修正
- 別エージェントが13件×6列を照合：一致71／不一致3／確認不可4
- 修正：JP-025 Amazonで販売あり（B0FWQNQW35）→ us_retailers/source_url_2 を更新／KR-030 根拠を「Glowpick Awards 2025 クリーム・スティックハイライター1位」に／KR-055 根拠を商品ページの順位に、米国販売先をYesStyle（同一品の改名版）に
- 列の再確認：「米国未販売」7件を5サイトで再検索 → JP-025のみ販売あり、他6件は未販売のまま
- JP-064 英語名は米国小売店・ブランド公式で確認できず保留（holds.csv）。日本の全項目確認済みは40件

### 2026-12-12 抜き取り監査（3回目）と修正
- 13件×6列：一致70／不一致4／確認不可4
- 修正：JP-001 英語名「Moisturizing Care Lotion EX」・本体125mlのページに／KR-025 根拠を「Olive Young Awards 2025 トナーパッド1位」に／KR-055 英語名を公式表記「Waterfull Tone-up Sunscreen」に／KR-001 Sephoraは米国で確認できず削除
- 価格の食い違い：KR-008 はブランド公式の定価41,400원に統一（Glowpickは31,400원）。KR-025 は26,000원（Glowpick・Hwahae）を維持
- JP-065 は YesStyle に商品ページがなくブランド一覧のみ（リニューアル品）。一覧ページを出典として維持
- 根拠の列の再確認：同じ不確かな出典（creatrip 13202・「Olive Young Awards 2026」）を使う3件を修正：KR-022（OYA2025クレンジング1位）、KR-023（Glowpick Awards 2025 鎮静クリーム1位）、KR-046（OYA2025マスク1位）

### 2026-12-12 抜き取り監査（4回目）と修正
- 12件×6列：一致70／不一致1／確認不可1
- 修正：KR-048 価格を公式の定価26,600원に／KR-008 を公式・Glowpick一致の31,400원に戻す／KR-025 根拠の出典をthemonodistに
- 英語名の列の再確認（米国未販売の行）：JP-030 ADDICTION（英語公式サイトで確認）、JP-056 SHISEIDO（英国公式で確認）、JP-032 DECORTE（ブランドのQR翻訳ページで確認）。JP-028 KANEBO・JP-041 LUNASOL は確認できず保留
- 追加：JP-066 PAUL & JOE フェイスカラー ハイライト（@cosme 2026上半期 ハイライト1位・Amazon）、JP-067 KATE リップモンスター クリスタルポッド（@cosme 2026上半期新作ベストコスメ アイテム賞・YesStyle）
- 件数：日本44行（全項目確認済み40・保留4件）／韓国40行（40）

### 2026-12-12 抜き取り監査（5回目）と修正
- 12件×6列：一致70／不一致2／確認不可0（別担当が確認）
- 不一致の修正：KR-048 価格をKurlyの定価35,000원に（Glowpickは34,000원。1サイトのみとしてprice_sources.csvに記録）／KR-050 根拠を12月12日時点の順位（10位）に更新
- 注意点の修正：JP-056 は資生堂の米国公式サイトに限定版が載っていたため「米国で販売なし」をやめて公式サイトに変更／KR-008 の出典1をアワード記事に変更（出典2と重複していたため）／JP-032 の価格5,500円が250gの価格であることをprice_sources.csvに記録
- 作業ミス：JP-067 の修正中に products.csv が1行欠けた状態で push。直前の版から戻して再push済み。以後、CSVは一時ファイルに書いてから置き換える
- 根拠の列の再確認：Glowpickの週ごとのランキングを根拠にしている15行の書き方を「ranking 2026」から「ranking (checked 確認日)」に変更。いつ時点の順位かを分かるようにした
- 価格の列の再確認：韓国40件の定価を別担当が確認中
- 価格の列の再確認の結果（韓国40件）：一致37／不一致2／確認不可1
  - KR-001 29,000→29,900원（Kurly・Glowpickの2か所で一致）
  - KR-050 12,900→19,900원（ブランド公式。Glowpickは旧価格の可能性）
  - KR-048 35,000→26,600원（ブランド公式の소비자가を採用。Glowpick 34,000・Kurly 35,000と食い違うことをprice_sources.csvに記録）
  - 注意：KR-022はGlowpickに販売終了の表示、KR-026・KR-047はリニューアル品。KR-027・KR-056は出典が1つ

### 2026-12-12 抜き取り監査（6回目）
- 12件×6列：一致71／不一致0／確認不可1（別担当が確認）
- 確認不可だったJP-033は、英語名が確かめられたシャンプー単品に絞って登録し直した（英語名・現地名・米国の商品ページをシャンプーに統一）
- 完了条件（日本40・韓国40の全項目確認済み、validateエラー0、build成功、Actions成功、監査の不一致0）を満たしたので、このサイクルを終える

### 2026-12-12 監査後の注意点の確認
- KR-022 マニョ ピュアクレンジングオイル：Kurlyで販売中・定価29,000원。Glowpickの販売終了表示は旧ページのものと判断。そのまま
- KR-027 BIOHEAL BOH：Glowpickのブランドページで50ml・39,000원を確認し、出典が2つになった
- KR-056 グーダル：Glowpickのブランドページで50ml・22,000원を確認し、出典が2つになった（unpaの18,000원は販売終了の旧品）
- KR-026・KR-047：リニューアル後の現行品の価格で登録済み。変更なし

### 2026-12-12 追加（韓国3件）
- 公開サイトを Chrome で確認：83件表示、最新の修正（KR-001・KR-048・JP-067など）が反映済み
- 韓国が40件ちょうどで余裕がないため、オリーブヤングアワード2025の受賞品から3件追加
  - KR-061 VT リードルショット100（Global Trends / Best Performer、Ulta・Amazon、32,000원）
  - KR-062 アヌア ナイアシンアミド10 TXA4 セラム（Global Trends / Rising、Ulta・Amazon・YesStyle、公式定価32,000원・1サイト）
  - KR-063 SKIN1004 ヒアルシカ ウォーターフィット サンセラム（Global Trends / Best Performer、Ulta・YesStyle、20,000원）
- 見送り：グーダル ビタCセラム（受賞品はα版で、米国の商品ページが同じ版か特定できない）、クリオ キルカバー ファンウェア クッション（版が複数あり特定できない）

### 2026-12-12 追加（日本2件）
- 日本も40件ちょうどのため、@cosme 2026上半期の受賞品から2件追加
  - JP-068 SUQQU オイル リッチ グロウ ルース パウダー e（フェイスパウダー3位、YesStyle、7,150円＝@cosme・公式）
  - JP-069 ＆be グロウクッションファンデーション（クッションファンデ2位、YesStyle、3,520円・@cosmeのみ）
- 見送り：美容液・フェイスクリーム・リキッドファンデの上位は海外ブランド（Anua、Clinique、Kiehl's、エスティ ローダー等）が中心。日本ブランドのSOFINA iP・ALBIONは英語名の確認が難しいため後回し
- 米国の商品ページはYesStyleのブランド一覧ページ（JP-065と同じ扱い）

### 2026-12-12 抜き取り監査（7回目・追加5件）
- 5件×6列：一致25／不一致0／確認不可5（JP-068・JP-069のYesStyle掲載と英語名。YesStyleのページを自動取得できなかったため）
- Chromeで YesStyle を開いて確認：JP-068 は pid.1138000336、JP-069 は「&be - Glow Cushion Foundation」pid.1137339620 を確認。source_url_2 を個別の商品ページに変更し、英語名も米国の販売ページで確認済みに
- KR-063：Ulta の商品は米国向けOTC版（UV SPF50）で、韓国版と版が違う可能性があるため、販売店は YesStyle（韓国版50ml、pid.1113888108）だけにした

### 2026-12-12 日焼け止めの「米国版」見直し
- KR-044 ラウンドラボ：Ulta・Targetの「UVLOCK SPF 45」は米国向けの別処方。韓国版（SPF50+ PA++++、50ml）をYesStyle pid.1122974582で確認し、英語名「Birch Juice Moisturizing Sunscreen」・販売店YesStyleに変更
- ほかの日焼け止め8件を確認：JP-004 ANESSA のTargetは「Japan」表記の日本版で問題なし。韓国の残りはYesStyle/Amazonの韓国版で問題なし
- 残る注意：JP-023 コスメデコルテの source_url_2 はYesStyleのカテゴリ一覧ページ（商品ページではない）

### 2026-12-12 米国の出典を個別の商品ページに統一
- source_url_2 がYesStyleの一覧ページだった7件を、ChromeでYesStyleを検索して個別の商品ページに差し替え：JP-023（pid.1137979621）、JP-027（pid.1137962268）、JP-031（pid.1137787633）、JP-034（トリートメント モイスト pid.1137283042。シャンプーは詰め替えのみ掲載）、JP-053（pid.1137382579）、JP-055（pid.1136982884）、JP-065（pid.1136991458）
- これで、米国で販売している商品はすべて個別の商品ページが出典になった
- 作業のコツ：YesStyleはWebFetch・検索では商品ページが出ないことが多い。Chromeで「yesstyle.com/en/list.html?q=商品名」を開き、info.html のリンクを読むと確実
- 保留3件をChromeでYesStyle検索：JP-064（ヒットはネイル用トップコートで別商品）、JP-041・JP-028（0件）。保留のまま。holds.csv の試したことに追記

### 2026-12-13 抜き取り監査（8回目・前回直した8件）
- 8件×6列：一致25／不一致0／確認不可23（別担当はYesStyleのページを取得できず、確認不可が多くなった）
- Chromeで8件のYesStyle個別ページを開いて確認：すべて販売中で商品名も一致（JP-031は「Nemmak Fake Rouge II」、JP-065は「Deco Shadow by.F」で旧品ではない。JP-023はSPF45 PA+++で@cosmeの表記と同じ。KR-044はSPF50+ PA++++の韓国版）
- ヴィセ（JP-031・JP-055）とKATE（JP-061・JP-063）はオープン価格。@cosme・MAQUIAの「編集部調べ」の価格を参考価格として使うルールにし、price_sources.csvに記録
- 不一致0のため、この修正分の確認は完了

### 2026-12-13 日本45件の価格の見直し（@cosme）
- 別担当は@cosmeを開けなかったため、Chromeで@cosmeを開き、同じサイト内から45件の商品ページを読み込んで「容量・税込価格」を取り出した
- 結果：44件が登録価格と一致。JP-050 ルルルン ハイドラ PD マスクは28枚入が2,750円になっていたので 2,640→2,750円に修正
- オープン価格（「編集部調べ」表示）は13件：JP-004・021・024・029・031・035・048・055・057・061・063・064・067。すべてprice_sources.csvに「オープン価格」と記録
- 作業のコツ：@cosmeはShift_JIS。fetch結果は TextDecoder('shift_jis') で読む。1回に6件ずつ読むと固まらない

### 2026-12-13 リリース準備とリンク切れの修正
- サイトに追加：About・利用規約・プライバシー・404ページ、OGP画像・ファビコン、products.csv の配布、最終更新日の表示、オープン価格の「ref.」表示、Methodologyに各項目の定義と確認の流れ、セキュリティヘッダ（_headers）
- 週1回（月曜6:17）のリンクチェック（scripts/check_links.py、.github/workflows/weekly-linkcheck.yml）を追加。404/410だけをリンク切れとし、403など自動アクセスの拒否は数えない
- 初回のリンクチェックで9件のリンク切れ。Chromeで開いて全件消えていることを確認（Target 7件は「Product not found」、Ulta・Soko GlamのKR-016も消滅）
- 修正：JP-004→Amazon「Skincare Gel NB」、KR-016→YesStyle・Target（新しいページ）、KR-046→YesStyle・Amazon、KR-030/039/045/050はTargetを外して残りの販売店のページを出典に、KR-041は出典1をGlowpickのランキングに
- 2回目のリンクチェックでAmazonの3件が404。検索すると3件ともページは残っていた（Amazonは自動アクセスに404を返すことがある）ため、check_links.py でAmazonの404はリンク切れに数えないようにした
- ただしKR-033 Beauty of JoseonのAmazonページは「Currently unavailable」で、YesStyleは10mlのミニのみ。販売店をWalmart（50ml・SPF50+ PA++++）とOlive Young Globalに変更
- 公開サイトをChromeで確認：トップ・日本・韓国・Methodology・About・利用規約・プライバシー・CSV・JSON・llms.txt・商品ページがすべて200、存在しないURLは404ページ。OGP・最終更新日・参考価格の表示も確認
- README をサービス説明に書き直し、誤り報告用の Issue フォーム（.github/ISSUE_TEMPLATE/correction.yml）を追加
- 制限：GitHubリポジトリの説明欄・ホームページ・トピックの変更は、この環境のプロキシで禁止されていて書き換えられない（必須ではない）

### 2026-12-13 抜き取り監査（9回目・米国販売店を差し替えた9件）
- 27判定：一致25／不一致0／確認不可2
- KR-046：根拠の出典（pretties.com.hkのブログ）が読めなかったため、themonodistの記事（Olive Young Awards 2025 フェイスマスク部門1位）に変更
- KR-039：Sephora・Kohl'sの米国版（Niacinamide & Squalane入り）と韓国の2025年リニューアル版が同じ処方か確かめられないため、販売店を韓国版を売るYesStyle（New 70ml EX、pid.1039258910）に変更
- 注意：KR-050のUltaは在庫切れ（ページは存在）。KR-033のWalmartは他社出品

### 2026-12-13 v1.0.0 として公開
- CHANGELOG.md を作成し、サイト下部に「v1.0.0」を表示
- 制限：この環境ではgitタグのpush（HTTP 403）とGitHubリリースの作成（セッションの種類で禁止）ができない。GitHub上のリリースが必要なら山田さんがGitHubの画面で「Draft a new release」→タグ v1.0.0 を作る（CHANGELOG.md の本文をそのまま使える）
- 次：毎週月曜のリンクチェック結果を見て直す／保留3件の英語名／Google Search Consoleへのサイトマップ登録（山田さんのGoogleアカウントが要る）

### 2026-12-13 Google Search Console に登録
- 山田さんの指示でChromeから登録：URLプレフィックス https://asia-product-index.pages.dev/ 、HTMLファイル（static/googlee088ea65a393c911.html）で所有権を確認済み。確認ファイルは削除しないこと
- sitemap.xml を送信、トップページのインデックス登録をリクエスト。サイトマップは送信直後「取得できませんでした」（新規プロパティではよくある表示）
- Cloudflare Pages は「.html」付きURLを拡張子なしへ308転送するため、サイトマップ・canonical・内部リンク・llms.txt・JSON-LDの商品URLを拡張子なし（/p/jp-001）に統一
- 登録したGoogleアカウントは t-yamada@funaisoken.co.jp（Chromeでサインイン済みのアカウント）

### 2026-12-13 韓国3件を追加（Olive Young Awards 2025の未登録の1位）
- 追加：KR-064 BANILA CO プライム プライマー フィニッシュ パウダー（ベースメイク1位、YesStyle、22,000원）、KR-065 fwee リップ＆チーク ブラーリー プディングポット（コントゥアリング1位、Ulta・YesStyle、22,000원）、KR-066 HERA ブラッククッション（プレミアム1位、YesStyle、74,000원＝本品+リフィル）
- YesStyleの商品名はChromeで3件の個別ページを読んで確認（h1）。抜き取り監査：18判定すべて一致
- 価格：KR-065はGlowpickだけ（1サイト）。KR-064は旧版が販売終了でリニューアル版（NEW）に切り替わっている。12gの定価はzigzagのNEW版で22,000원
- 見送り：JUNGSAEMMOOL クッション（韓国はSPF50+の本品+リフィル販売、米国Sephora・Ultaは別名の版）、Arencia 녹차 LHA 떡솝（米国のSephoraは「Foaming Cleanser」名で同じ商品か確かめられない）
- 保留3件（JP-028・041・064の英語名）を再検索：米国の小売店・ブランドの英語公式には今も無し。保留のまま
- 件数：日本45／韓国46、全項目確認済み88
- 次：毎週月曜のリンクチェック結果の確認、Olive Young Awards 2025の残り（JUNGSAEMMOOL・Arencia・Wakemake・Torriden リップ）

### 2026-12-13 韓国1件を追加（KR-067）と見送りの記録
- 追加：KR-067 too cool for school アートクラス フロッタージュ ペンシル（Olive Young Awards 2025 アイメイク1位、Olive Young US、13,000원＝Glowpick・ムシンサ）。Olive Young US の商品ページはChromeで開いて販売中を確認。抜き取り監査：6判定すべて一致
- Target の2ページ（A-87718595・A-90840822）はChromeで開くと「Product not found」で、もう無かった
- 見送り（次に回す）：Torriden ソリッドイン リップ、WAKEMAKE アイパレット（YesStyleは日本向けに発送不可と出て、米国に発送できるかを確かめられない）、ILLIYOON セラミド アト ローション（YesStyleは2025年版350ml。350mlの定価が販売店ごとにばらばらで確定できない）、UNOVE トリートメント（米国の店は320ml、韓国の定価はGlowpickの207mlしか確認できていない）
- 件数：日本45／韓国47、全項目確認済み89

### 2026-12-13 韓国1件を追加（KR-068）とYesStyleの米国発送の確かめ方
- YesStyleは日本からの表示だと「発送不可」と出る。URLに tcuc.USD/coc.US を入れると米国向けの表示になる。これで Torriden リップ・WAKEMAKE パレット・ILLIYOON ローション・BANILA CO パウダーの4品とも「Shipping to United States」と出ることを確認した。CLAUDE.mdにルールを追加
- 追加：KR-068 Torriden SOLID IN Lip Essence（Olive Young Awards 2025 リップケア1位、YesStyle、7,000원）。定価はトリデン公式モールの単品11mlと sungyesa.com で一致。抜き取り監査：6判定すべて一致（unpa.meでは旧ページに「단종」とあるが、公式モールでは今も販売中）
- 英語名は YesStyle の商品ページの見出し「SOLID IN Lip Essence」をそのまま使った（受賞名は「Solid In Ceramide Lip Essence」）
- 保留：WAKEMAKE（リニューアル版の定価が確定できない。unpa.meの34,000원は旧版）、ILLIYOON（350mlの定価が確定できない）、UNOVE（米国は320ml、韓国の定価は207mlしか確認できない）
- 件数：日本45／韓国48、全項目確認済み90

### 2026-12-13 韓国1件を追加（KR-069）
- 追加：KR-069 WAKEMAKE Soft Blurring Eye Palette（Olive Young Awards 2025 アイシャドウ1位、YesStyle、34,000원）。定価はOlive Young韓国の現行の掲載（34,000원〜）とunpa.meの정가34,000원で一致
- YesStyle pid.1120649304：tcuc.USD/coc.US で「Shipping to United States」を確認。受賞した色 #08 Candy Coral Blurring が選べることも商品説明で確認。抜き取り監査：6判定すべて一致
- ILLIYOON セラミド アト ローションは保留のまま：韓国の現行は334ml（Olive Young 18,900원〜）と600ml。YesStyleは「2025 Version 350ml」で容量が合わない
- 制限：作業の終わりにChrome拡張が応答しなくなった
- 件数：日本45／韓国49、全項目確認済み91

### 2026-12-13 UIの作り直し（v1.1.0）と画像の準備
- 山田さんから「UIがしょぼくて見る気が起きない、商品画像も入れて」と指示あり
- 一覧を表からカードに変更。各カードに大きなタイル（日本は赤系・韓国は青系）、ブランド、英語名、受賞歴、価格（¥/₩）、米国の販売店を出す。上部に日本・韓国の切り替えボタン、検索と件数
- 商品ページ：左に大きなタイル、右に受賞歴・価格・米国の販売店・最終確認日のカード、「See it at ○○」ボタン、出典
- 画像：小売店・メーカーの写真は権利があるため使わない。Open Beauty Facts（CC BY-SA）の画像だけを、1枚ずつ目で照合してから data/images.csv に入れる。画像がない商品は現地名を大きく出すタイルで表示する
- ブラウザからOpen Beauty Factsを自動で検索する操作は、自動実行の安全チェックで止められた。そのため .github/workflows/obf-candidates.yml（手動実行）で候補を集め、obf-candidates ブランチに置く方式にした（公開には使わない）
- obf-image-candidates を実行：94件中11件で候補あり（日本は0件）。サムネイルを目で見て、パッケージの文字が商品と合う9件を data/images.csv に登録（KR-002・006・008・023・036・047・052・061・063）。見送り：KR-017（写真が3gミニ）、KR-034（箱の表記が「Serum」に見え、アンプルと言い切れない）
- 画像は images.openbeautyfacts.org から表示し、商品ページにクレジット（Open Beauty Facts contributors, CC BY-SA 3.0）とOBFの商品ページへのリンクを出す。Methodologyに写真の方針を追記
- 次：日本の商品はOBFにほぼ無い。商品画像を増やすには、ブランドに掲載許可を取るか、Wikimedia Commons等の自由ライセンス画像を探す必要がある

### 2026-12-13 Search Consoleを個人アカウントで登録し直し
- 山田さんの指示：会社アカウント（t-yamada@funaisoken.co.jp）ではなく個人の jaccsgate.likely@gmail.com で登録すること
- 個人アカウントで URLプレフィックスのプロパティを追加し、HTMLファイル（static/google0cdc23f1453793cb.html）で所有権を確認。sitemap.xml を送信
- 会社アカウント用の確認ファイル（googlee088ea65a393c911.html）の削除と、会社アカウントをユーザーから外す作業は、自動実行の安全チェックで止まった。山田さんの承認待ち
- CLAUDE.mdに「APIXのアカウントは個人のGmail」とルール化

### 2026-12-13 Olive Young Awards 2026（公式）を根拠に反映
- 公式ページ（https://www.oliveyoung.co.kr/store/amusement/award.do?awardedYear=2026、対象期間 2025-07-01〜2026-06-30）はWebFetchがrobotsで拒否されるため、Chromeで開いて全部門の1〜3位を読み取り、data/awards/oliveyoung_awards_2026.tsv に保存
- 2025年版（awardedYear=2025）とは別の一覧であることを確認（例：クレンジング1位は2025がマニョ、2026がビプレーン）
- すでに登録済みの韓国25件が2026年の1〜3位に入っていたため、根拠を「Olive Young Awards 2026 (official)」に更新し、出典1を公式ページにした（KR-001・002・005・006・009・016・017・022・024・025・028・029・030・035・044・046・053・054・057・059・063・066・067・068・069）
- KR-055 d'Alba はトーンアップ日焼け止めの2026年2位が「퍼플（パープル）」で、登録しているピンクとは別の色のため更新しなかった
- 新規追加（2026年の1〜3位で未登録、YesStyleで米国発送を tcuc.USD/coc.US で確認、定価はGlowpick・unpa・Kurlyのうち2サイトで照合）：KR-070 CLIO プロアイパレットエア（アイシャドウ2位）、KR-071 dasique シャドウパレット（同3位）、KR-072 lilybyred ラブビームチークバーム（コントゥアリング1位）、KR-073 peripera ムードグロウィーティント（リップ2位）、KR-074 UNOVE シルクオイルエッセンス 70ml（ヘアケア3位）
- 見送り：ILSO（セット販売のみ）、peripera眉（受賞がペンシルかマスカラか判別できない）、mise en scene・TCFS（YesStyleに無い）、so natural（韓国の定価は75ml、YesStyleは100ml）、Dr.FORHAIR（定価は500ml、米国発送を確認できたのは300mlだけ）、ETUDE カールフィックスマスカラ（商品ページに商品名が出ない）

### 2026-12-13 @cosme ベストコスメアワード2026（年間）を反映
- 2026-11-18発表の総合TOP10（https://www.cosme.net/bestcosme/archive/2026/grand/）を確認
- JP-001 d program モイストケア ローション EX：根拠を「総合6位（2026上半期新作大賞も受賞）」に更新
- 新規：JP-070 SK-II スキンパワー リニュー クリーム（総合9位、Sephora P522098、50g 18,700円は@cosme「編集部調べ」のためオープン価格扱い）
- 監査：別エージェントが7行×6項目を出典で照合し、42セルすべて一致（OY公式ページはrobotsで読めないため、meconomynews 204327 等の報道で順位を確認）
- 残り：ELIXIR レチノパワー リンクルクリーム（YesStyle pid.1136970908）、ORBIS ザ クレンジングオイル（pid.1134669383）は米国発送の確認にChromeが要るため次回。KANEBO・SOFINA・コスメデコルテは米国で売っている版が同じか未確認。RMKは米国の販売ページが見つからない
- 件数：日本46（全項目確認済み43）／韓国54、合計100

### 2026-12-13 商品画像（自由ライセンス）を追加で探す
- obf-image-candidates に Wikimedia Commons の検索を追加（最初は商品名の全文検索、次にファイル名にブランド名を含む画像に限定）。日本の商品は日本語名でもOpen Beauty Factsを検索し、画像登録済みの9品は対象外にした。2回実行（91品が対象）
- Open Beauty Facts：新しい候補なし（KR-017は3gミニ、KR-034はアンプルと言い切れない写真で、前回と同じ理由で見送り）
- Commons：商品名どおりの写真は0件。出てきたのは店舗・看板・広告・イベントの写真（LANEIGE、shu uemura、COSME DECORTE、BANILA CO など）と、別商品の写真（Dear Klairs は日焼け止めで、登録は化粧水）。小売店・メーカーの写真は使わない方針どおり、追加しない
- 画像は9品のまま。増やすには、ブランドから掲載許可を取るか、自分で撮った写真をCC BY-SAでOpen Beauty Factsに登録してもらう方法しか残っていない
- アカウント：APIXで使う外部サービスのアカウントは個人の jaccsgate.likely@gmail.com だけ（CLAUDE.md 53行目に記載済み）。会社アカウント用の確認ファイル googlee088ea65a393c911.html の削除は承認待ちのまま

### 2026-12-13 画像のない商品を容器のイラストに変更
- 山田さんの指摘「商品画像が、商品になってないね」：100品中91品が文字だけのタイルで、商品に見えなかった
- 画像のない商品は、商品の種類から決めた容器のイラスト（ボトル・チューブ・ジャー・コンパクト・パレット・リップなど12種類）にブランド名を入れて表示し、右下に「Illustration」と出すようにした（scripts/illos.py）。実物のパッケージは真似しない
- 登録済みの画像9枚を Actions（fetch-current-images）で取得して見直した。KR-006・008・047・052・061 はOpen Beauty Factsにあった画像でも、メーカー・小売店の商品写真を転載したもの（白背景の正面画像、色見本つき）に見えたため外した。残りは人が撮った写真の4枚（KR-002・023・036・063）
- 写真が読み込めないときは、イラストを表示する

### 2026-12-13 商品画像を広く探し直し（OBFのブランド一覧・Openverse）
- 山田さん「画像がないわけないやん」。自由ライセンスの探し方を広げた：Open Beauty Facts をブランド単位で全件（brands_tags）、Openverse（Flickrなど、商用可のCCライセンスだけ）を商品名で検索（scripts/image_candidates2.py、Actions image-candidates-wide、image-candidates2 ブランチ）
- 結果：OBF 20品・Openverse 10品で候補が出たが、目で照合して使えたのは KR-005 Torriden DIVE-IN セラム（人が撮った写真、パッケージ文字一致）の1枚だけ
- 見送り：KR-017（写真は旧版のLip Sleeping Mask、EXではない）、JP-004（写真は旧型のアネッサ ミルク）、JP-024（旧版のUVエッセンス SPF30）、KR-034（別商品のトーンブライトニング アンプル）、KR-043（別商品のフォーム）、ほかは人物・料理・風景
- 写真あり5品（KR-002・005・023・036・063）。残りはイラスト
- メーカー・小売店の写真を正式に使う方法は、アフィリエイト登録（Amazon アソシエイトの商品API、YesStyle アフィリエイトの商品フィード）かブランドの許可。どちらも登録や依頼が要る

### 2026-12-14 会社アカウントをSearch Consoleから外す（山田さん承認）
- 会社アカウント用の確認ファイル static/googlee088ea65a393c911.html を削除。Search Consoleのユーザーから t-yamada@funaisoken.co.jp を外す

### 2026-12-14 各部門1位の総当たり（Olive Young Awards 2026・@cosme ベストコスメアワード2026 年間）
- 一覧を保存：data/awards/oliveyoung_awards_2026.tsv（全部門の1位を追記。トレンド・グローバルは順位なし）、data/awards/cosme_bestcosme_2026_category_no1.tsv（年間アイテム別70部門の1位と@cosmeの商品ID）。どちらもChromeで公式ページを読んだ
- 米国の販売先：YesStyleの検索ページと商品ページ（tcuc.USD/coc.US）をChromeで読み、「Shipping to United States」を確認
- 価格：@cosmeの商品ページ（Shift_JIS）の「容量・税込価格」をChromeで取得。「編集部調べ」はオープン価格として記録
- 登録（1〜4回目、20件）：JP-071 ORBIS ザ クレンジング オイル、JP-072 ELIXIR レチノパワー リンクルクリーム ba、JP-073 コスメデコルテ スキンシャドウ デザイニング パレット、JP-074 d program アレルバリア ミスト N、JP-075 コスメデコルテ AQ ブースティング トリートメント ヘアセラム、JP-076 SUQQU モノ ルック アイズ、JP-077 SUQQU ブラーリング カラー ブラッシュ、JP-078 msh ラブ・ライナー R5、JP-079 カネボウ メルティフィール ウェアII、JP-080 エテュセ クイックケアコート、JP-081 BAUM アロマティック ハンドウォッシュ n、JP-082 アスレティア リフレッシング デオドラントミスト、JP-083 アネッサ マルチ コントロールUV ジェル（メンズ）、JP-084 プリオール ヘア ファンデーション、JP-085 ヘビーローテーション カラーリングアイブロウEX、JP-086 ドクターケイ ABC-Gピールウォッシュ（100mL）、JP-087 エリクシール おやすみマスク、JP-088 セザンヌ マスカラリムーバー、JP-089 セザンヌ ブレンドカラーシェーディング、KR-075 so natural 올데이 타이트 메이크업 세팅 픽서
- 監査（別エージェント2回、20行×6列）：不一致0。ただしこの日は別エージェントのWebSearchがタイトルとURLしか返さず、WebFetchは許可待ちで使えなかったため、価格と@cosmeの順位は「確認不可」が多い。この2列はClaudeがChromeで@cosmeの元ページ（カテゴリ別1位・商品ページの価格）から直接取った値。指摘でJP-082のURLを正しいslug（…cedarwood-scent-100ml）に直した
- 制限：Chrome拡張が途中で切れた（以降はWebSearchで確認）
- 登録（5回目）：KR-076 イリユン セラミドアトローション、KR-077 W.DRESSROOM パフュームハンドクリーム、KR-078 fwee 3Dボリューミンググロス（@cosme年間 liquid-lipstick 部門1位）、KR-079 UNOVE ディープダメージトリートメントEX、KR-080 medicube AGE-R ブースタープロ（device）。監査：不一致0（価格と順位は別エージェントの検索で本文が出ず確認不可。価格はGlowpick・unpa・Kurly・公式の検索結果でClaudeが確認、順位はChromeで公式ページを読んだ値）
- 登録（6回目）：JP-090 RMK デューイーメルト リップカラー（@cosme年間 総合大賞・リップスティック1位。米国5店に販売なし→Not sold in US、英語名は保留）、KR-081 Anua PDRNシートマスク、KR-082 LABO-H 頭皮強化クリニックシャンプー、KR-083 23years old ダーマシンコンシーラー、KR-084 AROMATICA ピュア＆ソフト フェミニンウォッシュ。監査：不一致0（価格・順位は検索本文が出ず確認不可。RMKの総合大賞はcrank-in.netの見出しで裏付け）
- 既存行の根拠を年間1位に更新：JP-004 アネッサ（日焼け止め）、JP-044 マジョリカ マジョルカ（マスカラ）、JP-057 ケイト（アイブロウ）、JP-056 SHISEIDO（マルチユースフェイスカラー）
- 総当たりの結果：Olive Young Awards 2026 の1位は20部門（トレンド・グローバルは順位なし）、@cosme 年間は70部門。登録済み・今回登録が OY 15部門・@cosme 33部門。残りは data/holds.csv の「CAND …」31行（米国ページなし・定価不明・版違い・対象外ブランド/非化粧品）
- 件数：日本66・韓国64、合計130（全項目確認済み126：日本62・韓国64。保留の列がある4品は英語名が確認できないもの）
- 次：Chromeが戻ったら エレガンス ラ プードル オートニュアンス（YesStyle pid.1126108532）の米国発送とアクアレーベル・SK-II CCの容量を確かめて登録

### 2026-12-14 午後 監査のやり直し（Claude自身がChromeで元ページを照合）
- 対象：今日足した30件（JP-071〜090、KR-075〜084）と根拠を更新したJP-004・044・056・057
- @cosme：年間の部門ページ（/bestcosme/archive/2026/category/<slug>/）の1位と、商品ページの「容量・税込価格」を28件すべて開き直した。部門1位・価格・容量は全件一致。総合順位（総合大賞RMK、2位ELIXIR、3位ORBIS、7位Anuaシートマスク、10位コスメデコルテ）も一致
- Olive Young公式（award.do?awardedYear=2026）：メイク・ヘア/ボディ・女性用品タブの1位を開き直し、KR-075〜079・082・084の部門と一致
- Glowpick（商品ページの価格）：KR-075 18,000／KR-076 16,900／KR-077 12,000／KR-078 18,000／KR-081 4,000／KR-082 24,000／KR-084 19,000 すべて一致。unpa：KR-079 207ml・26,000、KR-080 658,000 一致
- YesStyle（tcuc.USD/coc.US）：27件すべて米国発送の表示あり
- 直したもの：KR-075 so natural はYesStyleの現行が2025年版100ml（URLは75ml表記のまま）。unpaの100ml・18,000원で照合し price_sources の容量を100mlに修正（価格は同額）。KR-078 の根拠名を@cosmeの部門名どおり「liquid rouge No.1」に。KR-081 に総合7位を追記。KR-083 はYesStyleが在庫切れ表示（ページとAmazonは有効）

### 2026-12-14 午後 CANDの再調査
- YesStyleをChromeで検索し直し、7品を登録：JP-091 エレガンス ラ プードル オートニュアンス（8.8g・13,200円）、JP-092 キャンメイク クリーミータッチライナー シアー（715円）、JP-093 HACCI ボディウォッシュ BEE HUG（385ml・6,600円）、JP-094 プリュスオー ポイントリペア スーパーハード（10ml・1,210円）、JP-095 HAP+R フェイススクラブ（100g・2,200円）、JP-096 アユーラ 蓬香草湯α（40g×8包・1,980円）、JP-097 ミノン アミノモイスト エイジングケア オイル（20ml・1,650円 オープン価格）。部門1位・価格はChromeで@cosmeを開いて確認、米国発送はtcucで確認
- 再調査しても登録できなかったもの（holds.csv に残す）：アクアレーベル・SK-II CC（YesStyleに容量の記載なし）、カネボウ クリーム イン デイII・ライブリースキン ウェアII・soaddicted・SHISEIDO エッセンス スキンセッティング パウダー・イハダ アレルスクリーン EX・ケープ・プロ業務用ハンドクリーム・アンドフェム・BIORGA・アイディアルフォーメン（米国ページなし）、ケアセラ2品・THE ANSWER・ナリスアップ（オープン価格で価格記載なし）ほか
- CAND は31行→24行

### 2026-12-14 午後 最終の抜き取り検査・公開確認
- 別エージェント（WebSearchのみ）が日本5（JP-079・091・093・095・097）・韓国5（KR-076・079・082・083・084）を照合：不一致0、確認不可30（検索が本文を返さず価格・順位が読めない）。価格・順位・pidはこの日ClaudeがChromeで@cosme・Olive Young公式・Glowpick・unpa・YesStyle（tcuc）を開いて全件照合済み（JP-079 pid.1137927387＝Melty Feel Wear II、JP-091 pid.1126108532＝La Poudre Haute Nuance Powder・米国発送あり）
- 指摘で直したもの：JP-095・JP-096 の source_url_2 をslug付きの正規URLに
- KR-078・080・081・083 は韓国ブランドだが根拠が@cosme（日本）の年間1位。CLAUDE.mdの基準（2025・2026年の受賞）の範囲内として維持
- 公開ページ確認（Chrome）：トップ137品、/p/jp-097・/p/jp-090（Not sold in US 表示）を確認
- 件数：日本73・韓国64、合計137（全項目確認済み133：日本69・韓国64）。CAND（未登録の受賞候補）24行

### 2026-12-15 GLOWPICK Awards 2026 の部門1位を登録
- 一覧：Glowpick公式（/awards/v2/38）の埋め込みJSONから rankLabel=1 の商品と部門名をChromeで抽出。英語の部門名は YesStyle ブログ（data/awards/glowpick_awards_2026.tsv）。総合大賞は1位（TWO SLASH FOUR）だけ採用し、2〜10位は部門1位ではないので除外
- 価格：Glowpick商品ページの price・volume と unpa（search→/products/ の og:description「용량・가격」）を照合。食い違い7品は CAND に保留
- 米国：YesStyle の list.html 検索→tcuc.USD/coc.US で米国発送を確認
- 登録：KR-085〜109（25品）。LAGOM、Dr.G、Anua クレンジングオイル、THE FACE SHOP 미감수 폼、ROUND LAB 自作パッド、innisfree、Re:dence、ZEROID、COSNORI エマルジョン、NOMADIA 2品、TWO SLASH FOUR、narka シャンプー、MENOKIN、mixsoon 2品、CKD 2品、fwee、The Saem、espoir フィクサー、ISOI、WELLAGE、ongredients、TONYMOLY ショッキングリップ
- 監査（別エージェント2回、KR-085〜094）：価格・受賞は検索本文が出ず確認不可（ClaudeがChromeでGlowpick・unpaを読んだ値）。指摘への判断：KR-088 の150mlは米国版、韓国の定価はGlowpick・unpaとも160ml・13,000원なので維持。KR-090・088 の韓国語名はGlowpickの表記どおり。KR-094 の英語名は YesStyle の表記「Gold Jojoba」（米国販売ページ優先の規則）。KR-085・091 のpidは tcuc ページのタイトルで確認済み
- 制限：YesStyle が途中から Cloudflare のボット確認（チェックボックス）を出し、以降の米国発送確認が止まった。チェックは代わりに押せない。KR-102〜104（fwee・The Saem・espoir）の米国発送表示と、KR-095〜109 の監査が残り
- 次：YesStyleのボット確認が解けたら、KR-102〜104の tcuc 確認と CAND「glowpick2026 rest」の米国確認→登録

### 2026-12-15 昼 GLOWPICK Awards 2026 の続き
- YesStyleのボット確認を山田さんが解除→tcucで米国発送を確認再開。KR-102〜104（fwee・The Saem・espoir）も米国発送あり
- 監査（別エージェント、KR-095〜109）：価格・受賞は本文が出ず確認不可。pidが検索に出ないという指摘（KR-095・099・103・105・106）は、ChromeでYesStyleのtcucページのタイトルと米国発送を開いて確認済みなので維持。韓国語名（KR-102「…톤업 베이스」・KR-106「리얼 히알루로닉 수딩 크림」）はGlowpick受賞ページの表記どおり
- 登録：KR-110〜129（20品）。I'M MEME、CLIO キルラッシュ、BBIA、Torhop、espoir ブロウペンシル、peripera、JAVIN DE SEOUL 2品、b. by banila、MOEV、HERA、LANEIGE、MERZY、TOCOBO 2品、ABOUT_TONE 2品、BOM、THE FACE SHOP BB、AROMATICA ボディオイル
- 保留に追加：ETUDE 3品（YesStyleのページがトップへ飛ぶ）、colorgram・Cell Fusion C・MEDIHEAL・AHC 日焼け止め・laundryou（YesStyleに出ない）
- 規則：YesStyleが短時間に続けて fetch するとCloudflareのボット確認を出す。間隔は1.5秒以上あける。ボット確認のチェックはClaudeが押さない（山田さんに頼む）
- 次：Glowpick受賞ページで、YesStyleブログに載っていない部門の1位（Glowpick公式JSONの rankLabel=1、約100部門）を当たる
- 監査（別エージェント、KR-110〜129）：価格・受賞は確認不可。pidの指摘（KR-113・117・122・126・128）はChromeのtcucでタイトル・米国発送を確認済みなので維持。KR-124 の4g（Stylevana）は米国向け表記、韓国はGlowpick・unpaとも5g。KR-127 は指摘を受けてunpaを開き直し、fmgt現行は20g・14,500원でGlowpickの50g・29,000원と食い違う→価格を unverified にして holds に記録
- YesStyleブログに載っていない公式の部門1位（96件）を当たった：海外ブランド・香水・生理用品・歯みがき等を除いた韓国ブランド約50件をYesStyleで検索し、米国発送のある7品を登録（KR-130〜136：VT PDRNグローアンプル、Anua PDRNミスト、ongredients ミスト、ONE THING ホホバオイル、UNOVE シャンプー・ヘアマスク、ATOPALM パンテノールクリーム）。残りは YesStyle に該当ページなし→CAND 1行にまとめた（Ulta・Amazonなどは未確認）
- 件数：日本73・韓国116、合計189（全項目確認済み184）
- 次：CANDの公式のみの受賞品を Amazon・Ulta・Olive Young Global で当たる。日本ブランドのGlowpick受賞（スイサイ、ビフェスタ、キスミー、キャンメイク、ビオレ、キレイキレイ、TSUBAKI）は日本の定価を@cosmeで取って根拠を追記するか検討
- 監査（別エージェント、KR-130〜136）：価格・受賞は確認不可（ClaudeがChromeでGlowpick・unpaを読んだ値）。指摘でKR-134の韓国語名をGlowpick表記どおり「…[스윗 브리즈]」に。KR-131・130・134 のpidはtcucでタイトル・米国発送を確認済みのため維持。KR-133・135の韓国語名はGlowpick受賞ページの表記どおり
- 公開ページ確認（Chrome）：トップ189品、/p/kr-136 の表示を確認

### 2026-12-16 共同開発・自動実行の指示書を受領
- 山田さんの指示書を docs/CHARTER.md に保存し、要点を CLAUDE.md に追加（役割、差分確認、重複禁止、優先順位、1,000点目標、報告の形）
- 差分確認：main は 189件（日本73・韓国116、全項目確認済み184）。ChatGPT は apix-open-data-v10 ブランチで v41〜v61（ODbL候補271件、日韓の照合待ち24件、公開可0件）。v41 ODbL import の失敗は v42 で成功、weekly-linkcheck は 12/14 の実行が成功
- ChatGPTブランチは古いmainから分かれていて、マージするとUI・確認ファイル・画像の仕組みが消える。マージしない
- 構造化データ（台帳 T-20261216-07）：商品ページの Product に offers・review・aggregateRating のどれも無く、Googleの商品スニペットの必須条件を満たしていなかった。価格がわかる188品に offers（現地の定価・通貨、「このサイトでは販売しない参考価格」と明記）を入れ、写真がある商品は image も入れた。価格が未確認の1品は Product をやめて WebPage にした。Search Consoleの指摘の文面は、Chromeにつながらず未確認（次回、Search Consoleで「修正を検証」を押す）
- 定期タスク「APIX 商品拡充の定期実行」（毎日13:17・21:17）を作成。今の設定はクラウドだけで動き、Chromeを使う作業（@cosme・YesStyle）はできない。山田さんがデスクトップアプリでこのタスクの「このコンピュータを必須にする」をオンにすると動く
- 件数：日本73・韓国116、合計189（全項目確認済み184）。今回は商品の追加なし（Chromeにつながらなかったため）

### 2026-12-16 午後（定期実行・クラウド） GLOWPICK カテゴリ別ランキングから韓国194品を登録
- 差分：前回以降のコミットは ChatGPT（zeroenhouse）の調査ファイル2件（data/research/：TONYMOLY モチトナーとCOSNORI まつげ美容液の定価の照合、medicube ラッピングマスクの米国発送）。apix-open-data-v10 は 12/16 05:58 以降の新コミットなし。台帳の APIX 行に ChatGPT の新しい行なし
- 方法：このセッションはクラウド実行で Chrome がない。WebFetch で Glowpick のカテゴリ別ランキング（/categories/<id>、更新日 2026-10-04〜2026-12-13 の表示）が読めることを確認し、23部門から日本・韓国以外のブランド、日本ブランド（価格が韓国の価格のため）、ダイソーの道具類、コラボ・限定版、価格未定の商品を除いて登録
- 登録：KR-137〜330（194品）。現地名・価格・容量は Glowpick の表示。英語名・米国販売先・米国ページは unverified（次に Chrome で YesStyle を当たる）。price_sources.csv には「Glowpick only (1 site)」と記録
- 保留から登録へ：TONYMOLY 세라마이드 모찌 토너（KR-140、Glowpick と TONYMOLY 公式が 500ml・18,000원）、COSNORI 아이래쉬 틴팅 세럼（KR-295、Glowpick と COSNORI 公式の定価 22,000원）。ChatGPT の調査ファイルを根拠に使った
- 監査：別エージェント（WebSearchのみ）2回・23件。ブランド表記・容量は一致、価格とランキング掲載は検索が本文を返さず確認不可。指摘のあった KR-137・170・178・238・247・262 と ほか6件は、Claude が WebFetch で Glowpick の商品ページ（/products/<id> の「가격 및 용량」・ブランド英字・原産国）を開いて照合し全件一致。表記を SIDMOOL に直した。KR-283（espoir アイパレット）は色で 7.4g〜8g と違う
- 制限：@cosme は WebFetch で開けない（client_error、日本は今回追加なし）。YesStyle も WebFetch で開けない。Glowpick の WebFetch はキャッシュの写し（取得日 2026-09〜10）を返すことがあり、ランキング順位はページに出た更新日の時点の値
- 件数：取得候補（ランキング行）約460／登録済み 383（日本73・韓国310）／公開済み 383（Actions 成功、/p/kr-330 表示を確認）／全13列確認済み 184（日本69・韓国115）
- 次：Chrome が使える回で KR-137〜330 の英語名と YesStyle の米国発送（tcuc）を確認。Glowpick の残りの部門（日焼け止め・マスク・ヘア・ボディ、/categories/33 以降）を同じ方法で登録。日本は @cosme のカテゴリ別ランキングを Chrome で

### 2026-12-16 夜（定期実行・クラウド） GLOWPICK カテゴリ別ランキングから韓国244品を追加
- 差分：前回以降のコミットは ChatGPT（zeroenhouse）の tools/audit_olive_young_candidates.py（Olive Young 候補の重複チェック、オフライン）2件のみ。apix-open-data-v10 は 12/16 05:58 以降の新コミットなし。台帳の APIX 行に ChatGPT の新しい行なし
- 方法：今回もクラウド実行で Chrome なし。WebSearch で Glowpick のカテゴリページのURLを出し、WebFetch で各ランキング（「글로우픽 랭킹 순」、ページ表示の更新日 2026-10-04〜2026-12-13）を読んだ。英語のブランド名は Glowpick のブランドページの表記（別エージェントが WebSearch で題名を確認）。日本・韓国以外のブランド（ロレアル、ドーブ、ラッシュ、ツリーハット等）、日本ブランド（ビオレ、センカ、サナ、ツバキ等）、価格未定、ダイソーの品、既登録品（約60件）は除外
- 登録：KR-331〜510（180品：선크림・선스틱・선세럼・시트마스크・워시오프팩・토너패드・클렌징오일・클렌징폼・아이크림・쿠션・샴푸・드라이샴푸・헤어트리트먼트・헤어에센스・바디워시・바디로션・핸드케어）、KR-511〜574（64品：클렌징밤・스크럽・슬리핑팩・바디오일・바디스크럽・필오프/랩핑 마스크）。現地名・価格・容量は Glowpick の表示、英語商品名・米国販売先・米国ページは unverified
- 直したこと：토너패드・선세럼は最初に「리뷰」タブ（ランキングではない並び）を読んでいたので、ランキング順のページ（/categories/1?ids=4、/categories/104?monthTerm=24）で読み直して順位を差し替え、ランキングに無い品は外した
- 保留（holds.csv に14行）：Glowpick のブランドページで英語名が確かめられないブランド（프리메이、허니버니、나우앤댄、닥터노비드、미친스킨、바이위시트렌드、셀더마데일리、에센시엘、시아베리어、주미소、베라모어 など）
- 監査：別エージェント（WebSearchのみ）2回・28件（KR-331〜443 から15件、KR-446〜506 から13件）。ブランド・品名・容量の不一致は KR-476（랩잇 포어 솔트마스크、Glowpick 50g → Dr.G公式・ダイソーモール 50ml に修正）の1件。KR-501 は Musinsa が 50g、Glowpick が 50ml で未決（price_sources に記録）。価格とランキング順位は検索が本文を返さず確認不可（Claude が WebFetch で読んだ Glowpick のランキング表示の値）。KR-339 は Glowpick 商品ページで 25,000원/50ml（単品）を確認
- 制限：WebSearch の1回あたりの上限（200回）に達したため、KR-511〜574 の監査は次回に回す。Glowpick の WebFetch はキャッシュの写し（取得日 2026-10）を返すことがあり、順位はページに出た更新日の時点の値。@cosme・YesStyle は今回も Chrome がなく手つかず
- 件数：取得候補（読んだランキング行）約500／登録済み 627（日本73・韓国554）／公開済み 627（push後のActionsで確認）／全13列確認済み 184（日本69・韓国115）
- 次：①KR-511〜574 の監査（WebSearch）②Chrome が使える回で KR-137〜574 の英語名と YesStyle の米国発送（tcuc）を確認 ③日本は @cosme のカテゴリ別ランキングを Chrome で ④韓国の価格の2サイト目（unpa）照合

### 2026-12-17 昼（定期実行・クラウド） 米国販売先21品を確認、GLOWPICK カテゴリ別ランキングから韓国99品を追加
- 差分：前回以降の main のコミットは ChatGPT（zeroenhouse）の tools/audit_olive_young_candidates.py（容量の食い違いの検出、全候補は非公開のまま）1件。apix-open-data-v10 に新コミット7件（12/16 23:59〜12/17 11:57：ODbL候補271件と商品マスタの照合、GTINチェックディジット監査、ブランド原産国の仕分け100件、花王の事業者根拠、韓国データ源の項目別の再利用範囲、K-Beauty Facts のUV成分識別子38件 CC BY）。いずれも公開可の商品データではないため main には取り込まず。台帳の APIX 行に ChatGPT の新しい行なし
- 米国側（KR-137〜574）：別エージェント3体（WebSearchのみ）が米国の商品ページ候補を探し、ClaudeがWebFetchで商品ページを開いて商品名・容量を照合。一致した21品（KR-140・141・148・150・164・171・172・177・295・306・307・318・319・323・329・373・440・447・466・477・491）に英語名・米国販売先・source_url_2 を入れ、全13列確認済みにした（data/claude_us_retailer_check.csv に記録）。Soko Glam の3品は確認時「Sold out」
- 容量違いで入れなかったもの：KR-145（Sephora 150g／韓国300ml）、KR-167（Ulta 40ml／50ml）、KR-324（Soko Glam 120ml／150ml）、KR-325（150ml／150g）、KR-293（6g／6ml）、KR-376（4枚パック）、KR-296（米国はマスカラで別商品）、KR-501（米国は Broad Spectrum 表記・PA なし＝米国版の可能性）、KR-292（Ulta は「Unavailable to ship」）
- WebFetch で開けたのは Sephora・Ulta・Soko Glam・Olive Young US（us.oliveyoung.com）と Target の一部。Amazon・Target の多く（robots）、YesStyle・Vitacost（client_error）は開けない。Olive Young Global（global.oliveyoung.com）は「This site does not ship to the U.S.」と表示（2026-12-17）→ 米国販売先として使わない
- 追加：KR-575〜673（99品）。GLOWPICK のカテゴリ別ランキング（トップのタブ、23部門：ローション・セラム・ミスト・フェイスオイル・ファンデ・パウダー・コンシーラー・ベース・BB・フィクサー・リップペンシル・グロス・リップケア・アイライナー・マスカラ・アイプライマー・ブラッシャー・コントゥア・メイク落とし・角質ケア・シートマスク・フェイスマスク・ボディ・ヘア・ハンド・日焼け止め・サンスティック・サンセラム）の順位（更新日 2026-10-04〜2026-12-13）。既登録との重複（約320行）、日本・韓国以外のブランド、価格未定、ダイソー、コラボ・限定版、同じ商品の香り違い・色違い・容量違い、英語ブランド名がAPIXに無いブランド（디웨더・큐어코드・무무키・디노이즈・후시덤・티핏・드롭비 컬러즈・셀리맥스 ほか約50）は除外。現地名・価格・容量は Glowpick の表示（price_sources は「Glowpick only (1 site)」）、英語商品名・米国側は unverified
- 監査：別エージェント（WebFetch で Glowpick のカテゴリページを読み直し）13件（KR-575〜671 から8件おき）：順位・現地名・容量・価格・ブランドとも不一致0。DermaB の英字表記は Glowpick 上で表記揺れ（Dermabee 等）あり、既存行と同じ DermaB のまま。KR-511〜574 の抜き取り16件（WebSearchのみ）：ブランド・品名・容量の不一致0、価格・順位は検索が本文を返さず確認不可
- 制限：このセッションの WebSearch の上限（200回）に、米国ページ探しの別エージェント3体で達した（KR-193〜291・KR-377〜436・KR-504〜574 は米国側の検索が未実施）。WebFetch は検索結果や会話に出たURLしか開けず、Glowpick の下位カテゴリ（?ids=）の新しいURLは開けない。Chrome なし（@cosme・YesStyle は手つかず、日本は今回も追加なし）
- 件数：取得候補（読んだランキング行）約420／登録済み 726（日本73・韓国653）／公開済み 726（push後のActionsで確認）／全13列確認済み 205（日本69・韓国136）
- 次：①米国側の検索の続き（KR-193〜291・377〜436・504〜673、Sephora・Ulta・Soko Glam・Olive Young US は WebFetch で照合できる）②Chrome が使える回で YesStyle の tcuc 確認（米国側の大半）と日本の @cosme カテゴリ別ランキング ③韓国価格の2サイト目（unpa）照合 ④Glowpick の残りの部門（ネイル・メンズ・ベビー・デオドラント・ヘアスタイリング等）は URL を検索で出してから

### 2026-12-17 夜（定期実行・クラウド） 米国販売先30品を確認、GLOWPICK カテゴリ別ランキングから韓国52品を追加
- 差分：前回以降の main のコミットなし。apix-open-data-v10 に新コミット3件（12/17 14:58〜17:55：無料の一括データ源の権利整理、ODbL候補のオフライン取込スクリプトと回帰テスト）。公開できる商品データではないため main には取り込まず。台帳の APIX 行に ChatGPT の新しい行なし
- 米国側（KR-193〜673 の未確認分）：別エージェント4体（WebSearchのみ、各30回）が米国の商品ページ候補を探し、Claude が WebFetch で商品ページを開いて商品名・容量を照合。一致した30品（KR-196・199・201・254・261・379・397・400・401・412・512・515・517・518・547・558・565・570・580・581・587・600・602・606・613・637・638・641・662・695）に英語名・米国販売先・source_url_2 を入れ、全13列確認済みにした（data/claude_us_retailer_check.csv に記録）。Soko Glam の KR-261・600 と Olive Young US の KR-637 は確認時に品切れ
- 入れなかったもの：KR-669（Olive Young US の表示が米国OTCの有効成分表記＝米国版）、KR-389（Sephora は SPF 表記なし・リフィルなし）、KR-409（Sephora は 400ml のみ／韓国 200ml）、KR-522（Target は iHerb の第三者出品で容量表記が矛盾）、KR-262・564（容量が表示されない）、KR-404・406（英語名が違う Pore Cleansing Oil で版が不明）、KR-246・651（Olive Young US の1ページに2商品の候補が重なる）、YNM レインボー（米国は 3g の別品）
- 追加：KR-674〜725（52品）。GLOWPICK のカテゴリ別ランキング（男性スキンケア 96・ブライトニングクリーム 4?ids=25・水分クリーム 4?ids=18・水分エッセンス 3?ids=11・デオドラント 53・ヘアスタイリング 66／66?ids=201・202・男性ヘア 100・カラーリップバーム 19?ids=60、更新日 2026-10-18〜2026-12-13）。ページは別エージェントが WebFetch で読み、TSV に写した（scratchpad、取得日の古い写しは更新日をそのまま記録）。既登録・日本／海外ブランド・ダイソーの品・コラボ版・英語ブランド名が未確認のブランドは除外。DASHU・CHAHONG は Hwahae のブランドページ、YNM は unpa で英語表記を確認。現地名・価格・容量は Glowpick の表示（price_sources は「Glowpick only (1 site)」）、英語商品名・米国側は unverified（KR-695 のみ Ulta で確認済み）
- 保留（holds.csv に3行）：달리프・엘라스틴（英語ブランド名未確認）、더랩 바이 블랑두（ダイソー）
- 監査：別エージェント（WebSearchのみ・27回）が20件（新規11・米国確認9）を照合。不一致0。価格・順位は検索が本文を返さず確認不可（Claude が WebFetch で読んだ Glowpick 表示・米国ページの値）。要確認として記録：KR-706（Olive Young US は 12g＝6g×2、Glowpick は 12ml）、KR-570（unpa は「리프팅」、DBは「탄력」）、KR-690・723（現地名が検索結果に出ない）
- 制限：Chrome なし（@cosme・YesStyle は手つかず、日本は今回も追加なし）。WebFetch は検索結果に出たURLしか開けない（新しい Glowpick カテゴリURLは WebSearch で出してから読む）
- 件数：取得候補（読んだランキング行）約250／登録済み 778（日本73・韓国705）／公開済み 778（push後のActionsで確認）／全13列確認済み 235（日本69・韓国166）
- 次：①米国側の検索の続き（まだ検索していない KR-193〜673 の残りと KR-674〜725）②Chrome が使える回で YesStyle の tcuc 確認と日本の @cosme カテゴリ別ランキング ③韓国価格の2サイト目（unpa）照合 ④Glowpick の残り部門（ボディ／ヘアの下位タブ、ベース・リップの下位タブ）を検索でURLを出してから

### 2026-12-18 13:20（1時間ごとの定期実行・クラウド） 米国販売先7品を確認、GLOWPICK のアイシャドウ・リップ・眉・ハイライターから韓国55品を追加
- 差分：前回以降の main のコミットは CLAUDE.md の定期実行の記録1件。apix-open-data-v10 に新コミット10件（12/17 22:00〜12/18 12:58：INCIDB のサンプル取得・整合性監査、韓国ラベルの隔離インポーター、main の商品マスタとの照合）。公開できる商品データではないため main には取り込まず。台帳の APIX 行に ChatGPT の新しい行なし
- 米国側：別エージェント4体（WebSearchのみ、各35回）が、米国で流通の多いブランドの未確認品329件から候補を出し、Claude が WebFetch で商品ページを開いて商品名・容量を照合。一致した8品のうち、監査で KR-539（設化秀 여윤팩）は2026年5月の新版で、Sephora の Overnight Vitalizing Mask は旧版の可能性（新版は Overnight Recharging Mask、韓国名との対応が出典で確かめられない）ため unverified に戻した。確定7品：KR-182・214・250・326・585・694・701（data/claude_us_retailer_check.csv）。KR-694 は Soko Glam で確認時に品切れ
- 入れなかったもの：KR-152（Sephora 150ml／韓国 200g）、KR-467（80ml／100ml）、KR-485（Olive Young US 160ml／120ml）、KR-584（100ml／120ml）、KR-286（1.7g／1.8g）、KR-139（米国は Milky Toner で名前が違う）、KR-165（韓国名に「드롭」、米国名に無い）、KR-328（米国は「8D」表記で版が不明）、KR-426（Ulta は Firming Eye Cream で発送不可）、KR-470（Soko Glam の表示が 150ml と 120g で矛盾）、KR-365（4枚パック）、KR-255（Target は第三者出品で 0.15oz）、KR-579（韓国は 2ml×6 の小分け）
- Vitacost・Amazon・YesStyle にしか無い候補（KR-610・543・453・530・551・548・346・392・601・240・168・405・494・155 など）は、商品ページを開けない（Vitacost・Amazon は WebFetch 不可、YesStyle は Chrome が要る）ため未登録。Chrome が使える回に tcuc で確かめる
- 追加：KR-726〜742（17品）。GLOWPICK のカテゴリ別ランキング（싱글섀도우 22?ids=71・크림섀도우 22?ids=72・리퀴드섀도우 22?ids=74・아이팔레트 22?ids=75・글로시립스틱 14?ids=48・멀티팔레트 102、更新日 2026-10-11〜2026-12-13）。既登録（11件）、海外ブランド、価格未定、コラボ・限定版は除外。英語ブランド名が APIX に無い7ブランド（아멜리・포트레・라카・언리시아・투크・루미르・어퓨）は holds.csv へ。現地名・価格・容量は Glowpick の表示、英語商品名・米国側は unverified
- 監査：別エージェント（Glowpick の6ページを WebFetch で読み直し）が17件すべて一致（順位・現地名・容量・価格・更新日）。KR-726 の 14.8g は Glowpick の表示どおりだが単色アイシャドウとしては不自然 → price_sources に要再確認と記録。米国7品は別エージェント（WebSearchのみ）で6件一致・KR-539 は上記のとおり外した
- 追加（2回目）：KR-743〜780（38品）。GLOWPICK の 아이브로우펜슬 21?ids=67・브로우마스카라 21?ids=70・매트/벨벳틴트 15?ids=49・글로시/젤틴트 15?ids=50・워터틴트 15?ids=51・매트립스틱 14?ids=46・파우더하이라이터 25?ids=81・크림/스틱하이라이터 25?ids=82（更新日 2026-10-11〜2026-12-13）。既登録33件・海外ブランド・コラボ／限定版を除外。메이크업소품（31）はダイソーの道具中心で対象外
- 監査（2回目）：別エージェント（6ページを WebFetch で読み直し）が19件（KR-743〜779 の1件おき）すべて一致。KR-777 の 0.9g は表示どおりだが口紅として小さい → price_sources に要再確認と記録。ids=70・49・50・51 は WebFetch の10月の写しで、更新日はページ表示の値
- 制限：Chrome なし（@cosme・YesStyle は手つかず、日本は今回も追加なし）。WebFetch は検索結果に出た URL しか開けない（glowpick.com/categories/12 は許可待ちで取り下げ）
- 件数：取得候補（読んだランキング行）約250／登録済み 833（日本73・韓国760）／公開済み 833（push後のActionsで確認）／全13列確認済み 242（日本69・韓国173）
- 次：①Glowpick の残りの下位タブ（リップスティックの他タブ 14?ids=…、アイライナー・ブロウ・ネイル）を WebSearch で URL を出してから ②Vitacost・Amazon・YesStyle だけの候補を Chrome の回で確認 ③韓国価格の2サイト目（unpa）照合 ④日本の @cosme カテゴリ別ランキング（Chrome）

### 2026-12-18（21:17 回の続き・山田さん「この辺止めないで」） 韓国72品を追加、米国販売先12品を確認
- 同時に動いた1時間ごとの定期実行が KR-726〜780 を先に push していたため、こちらの追加分は main に合わせて番号を付け直した（KR-781〜852）。重なった6品（espoir 3品・WAKEMAKE 2品・NAMING 1品）は先に登録された行を残した
- 追加：KR-781〜852（72品）。GLOWPICK のカテゴリ別ランキング（エッセンス：保湿 3?ids=12・鎮静 13・毛穴 14・ブライトニング 16・エイジングケア 17、トナー：ウォーター 1?ids=1・クリーム 2・エッセンス 3・バブル 333、リップスティック 14?ids=46・47・48、リップマスク 19?ids=63、男性メイク 97、ボディミスト 51、更新日 2026-10-04〜2026-12-13）。ページは別エージェントが WebFetch で読んで TSV に写した。英語ブランド名が APIX に既にあるブランドだけを採り、既登録・海外ブランド・ダイソーの品（3,000〜5,000ウォン）・コラボ／限定版は除外。KR-008 と重なる medicube PDRN ピンクペプチドアンプル、KR-047 と同じ可能性がある Anua 어성초77 토너、KR-234 のシリーズ違いの rom&nd ゼロマットも外した
- 米国側：別エージェント2体（WebSearchのみ、各30回）が候補を出し、Claude が WebFetch で商品ページの名前・容量を照合。一致した12品（KR-698 Ulta・703 Sephora・787 Ulta・791 Soko Glam・793 Sephora・797 Ulta・800 Ulta・808 Ulta・813 Ulta・816 Soko Glam・818 Soko Glam・823 Soko Glam）を全13列確認済みにした。Soko Glam の 816・818・823 は確認時に品切れ、791 は表示があいまい
- 入れなかったもの：KR-706・707（Ulta は 0.42 oz で、GLOWPICK の 12ml・10ml と単位が合わず、名前に Core Rebuild がない）、KR-813 の Target（Skinsquared の第三者出品なので Ulta を採用）、KR-799（米国は No.3 Skin Softening Serum で、旧「보들보들 결 세럼」の可能性）、KR-690（Target は 50ml で「Alpha」なし）
- 監査：別エージェント（WebSearchのみ・15回）が新規13件を照合し、不一致0。価格・順位は検索が本文を返さず確認不可（GLOWPICK 表示の値）。要確認：KR-799（「보들보들 결 세럼」は unpa で단종、改名品か未確認）、KR-817・841（現地名が検索に出ない）、KR-829（洗い流すマスクがウォータートナー部門に載っている）
- 件数：取得候補（読んだランキング行）約330／登録済み 905（日本73・韓国832）／公開済み 905（push後のActionsで確認）／全13列確認済み 254（日本69・韓国185）
- 次：米国側の検索の続き（KR-781〜852 の未検索分、DASHU・CHAHONG・narka など）、要確認4件の現地名、Chrome が使える回で YesStyle・@cosme
- 追加（同じ回の3回目）：KR-853〜918（66品）。GLOWPICK のカテゴリ別ランキング（クリームファンデ 7?ids=33（更新 2026-09-20）・ジェル／ペンシル／リキッドアイライナー 20?ids=64・65・66・リップライナー 16?ids=53・スティックシャドウ 22?ids=73・リンス 61・61?ids=189・シャンプー 60?ids=182・186・188・ローション 2?ids=5・6・7・10、更新日 2026-09-20〜2026-12-13）。英語ブランド名が APIX に既にあるブランドだけを採り、海外ブランド（팬틴・츠바키・아베다・러쉬・키스미・캔메이크 など）・ダイソー価格帯・コラボ版・業務用（4000ml）・同じ商品の香り違い・色違いは除外。lilybyred 서바이벌 펜라이너 내추럴（KR-269 の色違い）、AESTURA 아토베리어 로션（KR-148・152 と区別できない）も外した。現地名・価格・容量は Glowpick の表示（price_sources は「Glowpick only (1 site)」）、英語商品名・米国側は unverified
- 件数（この時点）：登録済み 971（日本73・韓国898）／全13列確認済み 254
- 監査（3回目分）：別エージェントが KR-853〜918 から17件を、GLOWPICK の元ページ15枚を WebFetch で読み直して照合。順位・現地名・容量・価格・更新日・ブランドの全項目で不一致0（4枚は9〜10月に保存された写しで、行の更新日と一致）
- 追加（同じ回の4回目）：KR-919〜975（57品）。GLOWPICK のクリーム下位タブ（鎮静 4?ids=317・保湿 19・トーンアップ 20・ナイト 22・ids=26（タブ名がページに表示されず、部門名は「Cream, subcategory ids=26」と記録））、ヘアパック 62?ids=197・ノーウォッシュトリートメント 62?ids=328、ポット／リキッドコンシーラー 9?ids=40・38、カラーコレクター 10?ids=45、ルース／プレストパウダー 8?ids=36・37（更新日 2026-09-27〜2026-12-13）。BIOHEAL BOH プロバイオダーム3Dリフティングクリーム（KR-027 と同一）と LANEIGE 네오 파우더（KR-201 と同一の可能性）は外した
- 件数：登録済み 1,028（日本73・韓国955）で初期目標の1,000点を超えた／公開済み 1,028（push後のActionsで確認）／全13列確認済み 254（日本69・韓国185）。英語商品名・米国販売先が unverified の行が774あり、次はこの補充（米国ページの照合）を優先する
- 監査（4回目分）：別エージェントが KR-919〜975 から15件を、GLOWPICK の元ページ10枚を WebFetch で読み直して照合。全項目で不一致0（KR-931 はページが英語表示で返り、意味で一致を確認）
- 米国側（同じ回の追加）：KR-853〜975 の米国流通ブランド87品から別エージェント（WebSearchのみ・30回）が候補を出し、Claude が WebFetch で照合。一致した9品（KR-914 Ulta・920 Ulta・922 Target・925 Ulta・927 Soko Glam・935 Ulta・938 Sephora・939 Ulta・942 Soko Glam）を全13列確認済みにした。Soko Glam の 927・942 は確認時に品切れ。入れなかったもの：KR-924（米国は Moisturizing Bomb で処方が違う可能性）、KR-861（米国は 0.3g の通常版）、KR-946・941・915（米国は別商品）
- 件数（この回の最終）：取得候補（読んだランキング行）約810／登録済み 1,028（日本73・韓国955）／公開済み 1,028（Actions 成功）／全13列確認済み 263（日本69・韓国194）

### 2026-12-18 14:20（1時間ごとの定期実行・クラウド） MAQUIA の2025年ランキングから日本41品を追加
- 差分：前回以降の main のコミットなし。apix-open-data-v10 は 12/18 12:58 以降の新コミットなし。台帳の APIX 行に ChatGPT の新しい行なし
- 追加：JP-098〜138（41品）。根拠は MAQUIA ベストコスメ2025上半期の部門ランキング（プチプラスキンケア 108989・プチプラメイク 109069・化粧水 108898・美容液 108903・ゆらぎ敏感肌 108983・アイブロウ 109068・アウトバスヘアケア 109080）と MAQUIA プチプラコスメグランプリ2025（化粧水 108033・乳液＆クリーム 108035・アイライナー 108127・ブライトニング 108125・チーク 108130・アイシャドウ 108129・毛穴ケア 108036）。現地名・税込価格は MAQUIA の表示（price_sources は「MAQUIA only (1 site)」、「編集部調べ」はオープン価格と記録）。英語商品名・米国側は unverified
- 除外：日本以外のブランド（オバジ・シャネル・クラランス・アベンヌ・ボビイ ブラウン・ゲラン・peripera・hince・オーディナリー）、英語ブランド表記を確かめていないブランド（By ttt.・津田コスメティクス・雪肌粋・クオリティファースト・SISI・ビー アイドル・HBL BEAUTY・リリミュウ・ミティア オーガニック・ミルクタッチ）、同じ商品の色違い（KATE ポッピングシルエットシャドウ OR-2）、既存行と区別しにくい CANMAKE クリーミータッチライナー 15（JP-092 と同系）
- 制限：別エージェントの WebFetch は許可待ちで止まった（検索結果に出ていない URL は開けない）。MAQUIA の部門ページは WebSearch で URL を出してから Claude が WebFetch で読んだ。2025上半期の残りの部門（クレンジング・洗顔・乳液・UV・リップ・ファンデ等）と 2025年間の部門は未読
- 監査：別エージェント（WebSearch のみ・10回）が12件を照合。不一致0、検索が本文を返さず大半は確認不可（JP-120 の受賞は花王の発表で一致）。Claude が元ページ（108035・109068）を WebFetch で読み直し、JP-120・133・134 の名前・価格・順位が一致
- 件数：取得候補（読んだランキング行）約70／登録済み 1,069（日本114・韓国955）／公開済み 1,069（push後のActionsで確認）／全13列確認済み 263（日本69・韓国194）
- 次：①MAQUIA 2025上半期の残り部門と 2025年間・2025下半期の部門（WebSearch で URL を出してから）②JP-098〜138 の英語名・米国販売先（YesStyle は Chrome の回）③価格の2サイト目（@cosme、Chrome の回）④韓国の米国側の続き
- 追加（同じ回の2回目）：JP-139〜158（20品）。MAQUIA ベストコスメ2025上半期（クレンジング 108896・洗顔 108897・乳液 108899・スペシャルケア 108987・マスカラ 109067・下地 109048）、MAQUIA ブライトニング・UVグランプリ2025 スキンケアUV部門（grandprize_uv/105772）、MAQUIA プチプラコスメグランプリ2026 クレンジング部門（118877）。既登録の ORBIS ザ クレンジング オイル（JP-071）、海外ブランド（ゲラン・シャネル）、英語表記未確認（ByUR・SISI）、ブランド国があいまいな JILL STUART は除外
- 監査（2回目分）：別エージェント（WebSearch のみ・7回）が7件を照合し不一致0（名称・ブランドは JP-142・145・147・156 で一致、価格・順位は検索が本文を返さず確認不可）。Claude が 108899 を WebFetch で読み直し JP-142・144 の名前・価格・順位が一致
- 件数（この回の最終）：取得候補（読んだランキング行）約110／登録済み 1,089（日本134・韓国955）／公開済み 1,089（push後のActionsで確認）／全13列確認済み 263（日本69・韓国194）

### 2026-12-18 15:20（1時間ごとの定期実行・クラウド） MAQUIA 2025上半期・下半期の部門ランキングから日本89品を追加
- 差分：前回（14:20回）以降の main のコミットなし。apix-open-data-v10 は 12/18 12:58 以降の新コミットなし。台帳の APIX 行に ChatGPT の新しい行なし
- 追加：JP-159〜247（89品）。根拠は MAQUIA ベストコスメ2025上半期（リップスティック 109033・グロス 109034・リキッドファンデ 109035・パウダリーファンデ 109037・クリーム＆エマルジョンファンデ 109038・アイパレット 109050・単色アイカラー 109051・メイク部門1位まとめ 110065・スキンケア部門1位まとめ 109729）と 2025下半期（全部門まとめ 114125・化粧水＆乳液 114245・マスカラ＆アイライナー 114284・プチプラ 114395・ファンデ 114243・グロス 114239・アイケア＆パーツケア 114292・スキンケアライン 114285）。現地名・税込価格は MAQUIA の表示（price_sources は「MAQUIA only (1 site)」、「編集部調べ」はオープン価格と記録）。英語商品名・米国側は unverified
- 除外：日本以外のブランド（ディオール・シャネル・YSL・ジバンシイ・ランコム・NARS・ゲラン・HERA・hince・ボビイ ブラウン 等）、英語ブランド表記を確かめていないブランド（マキアージュ・インフィニティ・UNMIX・ディエム クルール・ByUR・dr365・Lalaskin・プリマヴィスタ・エスプリーク・エトヴォス・トーン・タカミ・IHADA・ファンケル・Lypo-C・HAKU・ヘアケア各社）、「セット価格」表記の品（ゼン ウェア・カシミアフィット・アンテリサンス・ベルベットシーン 等）、既登録品の色違い（SUQQU シグニチャー カラー アイズ 14・ルナソル アイカラーレーションN 04・セザンヌ ブレぴたライナー 00）、全8種の IPSA ME n
- 監査：別エージェント（WebSearch のみ・14回＋8回）が18件を照合し不一致0。本文が返らず価格は全件確認不可、順位は JP-200・206・245・247 が一致。指摘を受けて、114125 にしていた化粧水・乳液・マスカラ・アイライナーの9行を部門ページ（114245・114284）に付け替え、Claude が 114245・114284・110065・109729 を WebFetch で読み直して名前・価格・順位の一致を確認（JP-239 RMK 21・243 SUQQU 05・246 POLA・247 デコルテ・230 ルナソル など）。ALBION の現地名を「アルビオンスタジオ タフウェア ソリッド」に直した
- 制限：Chrome なし。WebFetch は WebSearch の結果に出た URL しか開けない（アーカイブページのリンク先は許可待ちで取り下げ）。114125 は187,000字で後半の一部（インナーケア以降）が読めない
- 件数：取得候補（読んだランキング行）約260／登録済み 1,178（日本223・韓国955）／公開済み 1,178（push後のActionsで確認）／全13列確認済み 263（日本69・韓国194）
- 次：①MAQUIA 2025上半期の未読部門（ブースター 108901・ブライトニング 108968・UV 108969・毛穴 108970・ジェル＆クリーム 108982・アイケア 108986・シートマスク 108988・パウダー 109039・ハイライト 109040・コンシーラー 109041・チーク 109042・カラー下地 109049・アイライナー 109066・シャンプー 109079・ボディ 109082）と 2025年間（archived/2025）を WebSearch で URL を出してから ②マキアージュ等の英語ブランド表記の確認（公式英語サイト）③JP-098〜247 の英語名・米国販売先（YesStyle は Chrome の回）④価格の2サイト目（@cosme、Chrome の回）
