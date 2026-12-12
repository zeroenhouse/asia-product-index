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
