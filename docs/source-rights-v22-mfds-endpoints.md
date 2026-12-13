# APIX v22 checkpoint — 2026-12-13
Read v21 rights ledger and INCIDB audit from GitHub: 200 rows, 198 matched, 1 unmatched, 1 invalid; public_eligible=false.

| Dataset | Official catalog | Verified API base | Status |
|---|---|---|---|
| Functional cosmetics reports | https://www.data.go.kr/catalog/15095680/openapi.json | https://apis.data.go.kr/1471000/FtnltCosmRptPrdlstInfoService01 | Free JSON/XML; catalog unrestricted; credentials and downstream rights pending |
| Functional cosmetics examination | https://www.data.go.kr/data/15056939/openapi.do | https://apis.data.go.kr/1471057/FtnltCosmSrngPrdlstInfoService05 | Free JSON/XML; catalog unrestricted; 10000 development traffic, period unverified |
| Cosmetics recall and sales suspension | https://www.data.go.kr/data/15106958/openapi.do | https://apis.data.go.kr/1471000/CsmtcsRtrvlSleStpgeInfo | New candidate; rights and credentials pending |

No unauthenticated bulk CSV verified. No records imported. Recall data must be separate regulatory events, not new products; omit personal contact details; preserve event date, source ID, status and source URL. Never infer safety from absence of a recall. No public API exposure until downstream rights review. No spending or deployment changes. Next: verify operation paths and portal policy, then acquire service key via data.go.kr if needed. Full v4+ audit remains pending.
