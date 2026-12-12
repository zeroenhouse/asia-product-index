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
