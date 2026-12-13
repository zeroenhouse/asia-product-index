"""Fetch CC INDEX free release, or audit a local JSON snapshot. No product imports."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen

URL = "https://chemicalcentury.com/data/cc-index-full.json"
LIMIT = 32 * 1024 * 1024

def audit(raw):
    doc = json.loads(raw)
    rows = doc if isinstance(doc, list) else doc.get("data", doc.get("chemicals"))
    if isinstance(rows, dict):
        rows = rows.get("chemicals")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Unrecognized or empty bulk schema")
    seen = {}
    for row in rows:
        key = row.get("id")
        if not isinstance(key, str) or not re.fullmatch(r"cci-\d+", key):
            raise ValueError("Invalid source ID")
        if key in seen and seen[key] != row:
            raise ValueError("Conflicting duplicate: " + key)
        seen[key] = row
    return {"source_url": URL, "sha256": hashlib.sha256(raw).hexdigest(),
            "input_rows": len(rows), "unique_ingredient_records": len(seen),
            "duplicate_rows": len(rows)-len(seen), "product_rows": 0,
            "public_eligible": False, "license": "CC BY 4.0",
            "attribution": "Chemical Century Editorial Team, https://chemicalcentury.com/cc-index/",
            "license_url": "https://creativecommons.org/licenses/by/4.0/"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.input:
        with a.input.open("rb") as f:
            raw = f.read(LIMIT+1)
    else:
        with urlopen(URL, timeout=30) as f:
            raw = f.read(LIMIT+1)
    if len(raw)>LIMIT:
        raise ValueError("Snapshot exceeds size limit")
    report = audit(raw)
    with a.output.open("x", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report))

if __name__ == "__main__":
    main()
