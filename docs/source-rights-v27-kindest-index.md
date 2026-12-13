# APIX v27 — 2026-12-14
Baseline: v25 rights ledger, v26 Chemical Century script (previous run). Full historical audit pending.

## New free bulk candidate
The Kindest Index https://thekindestindex.com/en/data-license offers its entire published derived catalogue as free JSON.gz, plus a separate ingredient audit JSON. ODbL 1.0; attribute The Kindest Index and Open Beauty Facts. Commercial reuse and redistribution subject to attribution, share-alike and keep-open; AI delivery must preserve applicable obligations; no exclusive rights on sale. Images excluded from import (separate CC BY-SA and third-party rights). Country tags are not origin or current availability; no inference of price, popularity or reviews. Exact download URL and schema not yet verified. No rows acquired.

## Avoid duplicate work
CompoAtlas https://compoatlas.com/en/data and INCIDB are also OBF derivatives. INCIDB full delivery paid; no purchase. https://github.com/INCIDB/cosmetics-skincare-inci-database/blob/master/DATA_DICTIONARY.md reports 20,435 products for 2026.10, superseding the older 18,583 snapshot, not APIX counts.
Official free OBF listing https://www.data.gouv.fr/datasets/open-beauty-facts (updated 2026-11-25). Official support lists https://fr.openbeautyfacts.org/data/fr.openbeautyfacts.org.products.csv .
EduDevCommons https://huggingface.co/datasets/EduDevCommons/global-cosmetics labels OBF-derived CSV CC BY 4.0; apparent upstream ODbL conflict and inconsistent counts: quarantine pending clarification.

## Next checkpoint
Resolve direct free catalogue link, download once with size cap, hash and inspect schema; isolate ODbL storage, deduplicate validated GTIN, preserve conflicting records, never infer origin from barcode prefix. Compare against existing OBF snapshot before counting additions. No deployment, billing, purchases or pachinko changes. No new product rows; no full history verification.
