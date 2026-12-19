"""Stage ODbL records separately; barcode prefix is a candidate signal, not origin."""
import csv, gzip, hashlib, json, sys, unicodedata
from pathlib import Path
def norm(s):
    return unicodedata.normalize("NFKC", s or "").strip()
def stage(src, out):
    out.mkdir(parents=True, exist_ok=True)
    seen = {}
    total = 0
    with gzip.open(src, "rt", encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f, delimiter="\t")
        if not {"code","product_name","brands"} <= set(rows.fieldnames or []):
            raise ValueError("Unexpected export schema")
        for r in rows:
            total += 1
            code = norm(r["code"])
            name = norm(r["product_name"])
            if not code.isascii() or not code.isdigit() or not name:
                continue
            market = "JP" if code.startswith(("45","49")) else "KR" if code.startswith("880") else ""
            if not market:
                continue
            item = dict(code=code, product_name=name, brands=norm(r["brands"]), quantity=norm(r.get("quantity")), prefix_candidate=market, origin_verified=False, source_url="https://world.openbeautyfacts.org/product/"+code, license="ODbL-1.0")
            if code not in seen or sum(bool(v) for v in item.values()) > sum(bool(v) for v in seen[code].values()):
                seen[code] = item
    (out/"candidates.json").write_text(json.dumps(list(seen.values()),ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"manifest.json").write_text(json.dumps(dict(total=total, unique_candidates=len(seen), sha256=hashlib.sha256(src.read_bytes()).hexdigest(), source="Open Beauty Facts", license="https://opendatacommons.org/licenses/odbl/1-0/", attribution="Open Beauty Facts contributors", origin_verified=False),indent=2),encoding="utf-8")
if __name__ == "__main__":
    stage(Path(sys.argv[1]),Path(sys.argv[2]))
