# 公開手順（Cloudflare Pages・無料）

## 山田さんにお願いすること（1回だけ）
1. https://dash.cloudflare.com/sign-up で無料アカウントを作る（メール認証あり）
2. ダッシュボード → Workers & Pages → Create → Pages → Connect to Git
3. GitHub を連携し、`zeroenhouse/asia-product-index` だけを選ぶ

## ビルド設定（この値をそのまま入力）
| 項目 | 値 |
|---|---|
| Production branch | main |
| Framework preset | None |
| Build command | `python scripts/build.py --base https://asia-product-index.pages.dev` |
| Build output directory | `dist` |

APIトークンやシークレットの登録は不要。以降は main に push するたびに自動で公開される。

## 公開後に Claude が行うこと
- 公開URLで全ページの表示確認
- Google Search Console 登録用の sitemap.xml 確認（登録は山田さんのGoogleアカウントで実施）
- 独自ドメインを使う場合は `--base` を差し替える
