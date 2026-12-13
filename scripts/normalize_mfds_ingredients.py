"""Normalize an authorized MFDS ingredient JSON export locally; no network or billing."""
import argparse
import json
import unicodedata
from pathlib import Path

SOURCE = "https://www.data.go.kr/data/15111774/openapi.do"

def clean(value):
    return unicodedata.normalize("NFKC", str(value or "")).strip()

def normalize(rows, name_key, english_key, cas_key):
    seen = set()
    for row in rows:
        name, english, cas = (clean(row.get(k)) for k in (name_key, english_key, cas_key))
        if not (name or english):
            continue
        key = (name.casefold(), english.casefold(), cas)
        if key in seen:
            continue
        seen.add(key)
        yield {"name_ko": name or None, "name_en": english or None, "cas": cas or None,
               "source_url": SOURCE, "source_dataset": "15111774",
               "rights_status": "catalog_unrestricted_downstream_review_pending",
               "public_eligible": False}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    for field in ("name", "english", "cas"):
        p.add_argument("--" + field + "-key", required=True)
    a = p.parse_args()
    rows = json.loads(a.input.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        p.error("Input must be an extracted JSON array of records")
    if rows and not any(a.name_key in r or a.english_key in r for r in rows):
        p.error("Name field mapping does not match input")
    result = list(normalize(rows, a.name_key, a.english_key, a.cas_key))
    with a.output.open("x", encoding="utf-8") as f:
        for row in result:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps({"input_rows": len(rows), "output_rows": len(result), "public_eligible": False}))

if __name__ == "__main__":
    main()
