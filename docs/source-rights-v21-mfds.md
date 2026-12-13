# APIX v21 — 2026-12-13

Verified prior INCIDB audit.json: 200 rows, 198 matched, 1 unmatched, 1 invalid GTIN; public_eligible=false. No new products certified. Prior rights checkpoint and audit script read successfully.

## Independent source candidates

| Source | URL | Access and rights | Use |
|---|---|---|---|
| MFDS functional cosmetics reports | https://www.data.go.kr/data/15095680/openapi.do | Free JSON/XML; catalog declares unrestricted use; portal terms and credentials still to verify | Product name, responsible seller, report ID/date |
| MFDS functional cosmetics examination | https://www.data.go.kr/data/15056939/openapi.do | Free; unrestricted use declared; automatic approval development/production; development traffic 10000 (period not verified) | Product name, manufacturer, form, examination ID/date |
| MFDS ingredient information | https://www.data.go.kr/data/15111774/openapi.do | Free; unrestricted use declared; development automatic, production reviewed; traffic 10000 (period not verified) | Ingredient reference |
| MFDS restricted ingredients | https://www.data.go.kr/data/15111772/openapi.do | Free JSON/XML; unrestricted use declared | Regulatory reference |
| KBeauty Verified | https://kbeautyverified.com/developers | Free noncommercial only; paid plans prohibit bulk redistribution, competing DB and AI training | Exclude from import |
| The Kindest Index | https://thekindestindex.com/en/data-license | Free full JSON.gz; ODbL attribution to both providers; derivative of Open Beauty Facts | Lower priority for unique product expansion; download URL not verified |

Evidence: https://www.data.go.kr/catalog/15095680/openapi.json ; https://www.data.go.kr/catalog/15111772/openapi.json ; https://www.data.go.kr/ugs/selectPortalPolicyView.do

MFDS unrestricted-use metadata is promising for commercial reuse and redistribution, but AI-specific use, third-party exceptions and transfer terms remain pending portal policy review. Do not assert exclusive ownership. Keep regulatory records separate from ODbL and proprietary records; use source dataset ID + report/examination ID as identity. Do not infer GTIN, brand origin, price, reviews, popularity, US availability or current formulation from regulatory records. Do not auto-merge by name. Exclude personal contact fields. No data imported in this checkpoint.

Access next: sign in at https://www.data.go.kr/ ; open dataset page; select 활용신청 (apply for use); obtain development service key if required; keep key in secret storage, never commit it. Prefer official downloadable file if available without authentication. No paid plan or billing changes. Prioritize product reports/examination over further OBF derivatives for independent coverage. Full v4+ history review pending.
