# Source rights decision — 2026-12-19

| Source | Free access | Commercial use | Redistribution / AI API | Transfer |
|---|---|---|---|---|
| Awin / YesStyle candidate | Publisher ID and feed key required; registration costs not verified | Affiliate promotion within applicable terms; YesStyle feed availability unverified | Not established; deny by default | Not established; deny by default |
| Hwahae consumer | Consumer access does not grant reuse | Prior consent required | Prior consent required; no bulk ingestion | Prior consent required |
| Hwahae B2B | Not verified | Explicit permission for platform content copying | Not established; deny by default | Not established |

## Evidence
- Awin feed list documentation updated 2026-11-04: https://help.awin.com/developers/docs/downloading-a-list-of-your-product-feeds
- Awin feed guide updated 2026-08-31: https://help.awin.com/developers/docs/product-feed-publisher-guide-intro
- Hwahae consumer terms: https://static.hwahae.co.kr/docs/terms/app/terms-of-use.html
- Hwahae B2B terms: https://static.hwahae.co.kr/docs/terms/B2B/terms-of-use.html

## Implementation gate
Keep affiliate offers separate from owned product master. Do not export feed data via public API/MCP or transfer as owned data without express permission. Use feed-list last-update timestamp to avoid redundant downloads; do not store credentials in repository. No registration or paid service authorized. Hwahae bulk ingestion blocked. No data acquired in this run.
