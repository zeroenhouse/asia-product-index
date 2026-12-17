"""Offline audit only; never publishes or modifies independent master."""
import argparse, base64, csv, hashlib, io, json, zipfile
from pathlib import Path
from collections import Counter
from import_odbl_candidates import gtin

def audit(path):
    raw = base64.b64decode(b"".join(Path(path).read_bytes().split()), validate=True)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        if sum(i.file_size for i in z.infolist()) > 20_000_000:
            raise ValueError("Archive exceeds audit limit")
        if len(z.namelist()) != len(set(z.namelist())) or z.testzip() is not None:
            raise ValueError("Archive integrity failure")
        tables = {}
        for name in ("products", "brands", "ingredients", "product_ingredients", "ingredient_name_map", "fragrance_allergens", "regulatory_status"):
            reader = csv.DictReader(io.StringIO(z.read(name+".csv").decode("utf-8-sig")), delimiter="|")
            rows = list(reader)
            if any(None in r or None in r.values() for r in rows):
                raise ValueError("Malformed CSV: "+name)
            tables[name] = (reader.fieldnames, rows)
        def ids(table, key):
            rows = tables[table][1]
            values = [r[key] for r in rows]
            if any(not v for v in values) or len(set(values)) != len(values):
                raise ValueError("Invalid primary key: "+table)
            return set(values)
        products = ids("products","product_id")
        brands = ids("brands","brand_id")
        ingredients = ids("ingredients","ingredient_id")
        p = tables["products"][1]
        links = tables["product_ingredients"][1]
        if "barcode_ean" not in tables["products"][0]:
            raise ValueError("Missing required barcode_ean column")
        codes = Counter(gtin(r.get("barcode_ean","")) for r in p)
        return {"archive_sha256":hashlib.sha256(raw).hexdigest(),
                "tables":{k:{"columns":v[0],"rows":len(v[1])} for k,v in tables.items()},
                "orphan_brand_links":sum(bool(r.get("brand_id")) and r["brand_id"] not in brands for r in p),
                "orphan_product_links":sum(r["product_id"] not in products for r in links),
                "orphan_ingredient_links":sum(r["ingredient_id"] not in ingredients for r in links),
                "invalid_or_missing_gtin":codes.pop(None,0),
                "duplicate_gtin_groups":sum(n>1 for n in codes.values()),
                "license":"ODbL-1.0","attribution":"Open Beauty Facts contributors; INCIDB",
                "publish":False}

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("archive")
    parser.add_argument("output")
    args=parser.parse_args()
    result=audit(args.archive)
    with open(args.output,"x",encoding="utf-8") as f:
        json.dump(result,f,ensure_ascii=False,indent=2)
