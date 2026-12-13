# ASIA PRODUCT INDEX (APIX)

Japanese and Korean beauty products that are winning awards or topping rankings at home, with where to buy the same product in the US. Every row lists its sources and the date it was checked.

**Live site:** https://asia-product-index.pages.dev/

## Data

- 88 products (45 Japan, 43 Korea) as of 2026-12-13
- Download: [products.json](https://asia-product-index.pages.dev/products.json) · [products.csv](https://asia-product-index.pages.dev/products.csv)
- For AI assistants: [llms.txt](https://asia-product-index.pages.dev/llms.txt)
- License: free to reuse, including commercially, with credit to "ASIA PRODUCT INDEX" and a link to the site ([terms](https://asia-product-index.pages.dev/terms/))

| Column | Meaning |
|---|---|
| price_local | Regular price at home, tax included. Open-price items show the @cosme / MAQUIA editors' reference price, marked "ref." on the site |
| us_retailers | US stores with a product page for the same version sold at home (US-reformulated versions are not counted) |
| trend_evidence | A 2025–2026 award or ranking. Weekly rankings carry the date checked |
| source_url_1 / 2 | Award or ranking source / US product page |
| checked_date | Last date the row was confirmed against its sources |

Anything not confirmed is `unverified` and shown as "Not yet verified". No ratings or reviews are generated.

## How it is kept correct

- Every new or changed row is re-checked by a separate reviewer before it counts as done.
- `scripts/validate.py` blocks bad rows on every push; `scripts/build.py` builds the static site.
- `scripts/check_links.py` runs every Monday (GitHub Actions) and fails on dead source links.

```
python scripts/validate.py data/products.csv
python scripts/build.py --base https://asia-product-index.pages.dev
python scripts/check_links.py
```

## Report an error

Open an issue with the "Report an error" form. Corrections are checked against sources before they go live.

Hosting and checks run on the free tiers of Cloudflare Pages and GitHub Actions.
