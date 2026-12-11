# ASIA PRODUCT INDEX (APIX)

Japanese & Korean beauty products, verified against public sources, for people and AI agents.

- `data/products.csv` — the product master (13 columns, `unverified` for anything not confirmed)
- `scripts/validate.py` — blocks bad rows (missing fields, broken URLs, duplicates, unquoted commas)
- `scripts/build.py` — generates the static site into `dist/` (product pages, Japan/Korea lists, JSON-LD, `products.json`, `llms.txt`, sitemap)

```
python scripts/validate.py data/products.csv
python scripts/build.py --base https://<your-domain>
```

No ratings or reviews are generated. Values that could not be confirmed are shown as "Not yet verified".
Cost: GitHub Actions + Cloudflare Pages free tiers.

Live: https://asia-product-index.pages.dev/ (auto-deployed from main)
