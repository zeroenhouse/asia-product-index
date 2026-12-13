"""Find Open Beauty Facts image candidates for each product (run in GitHub Actions).

Writes candidates/candidates.json and candidates/<id>_<n>.jpg (small front images)
so a person can check each picture before it is used. Nothing is published from here.
"""
import csv, json, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "candidates"
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "ASIA-PRODUCT-INDEX/1.1 (github.com/zeroenhouse/asia-product-index)"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


rows = list(csv.DictReader(open(ROOT / "data" / "products.csv", encoding="utf-8-sig")))
result = {}
for r in rows:
    name = r["product_name_en"] if r["product_name_en"] != "unverified" else r["product_name_local"]
    q = f'{r["brand"]} {name}'
    url = ("https://world.openbeautyfacts.org/cgi/search.pl?" + urllib.parse.urlencode(
        {"search_terms": q, "search_simple": 1, "json": 1, "page_size": 3,
         "fields": "code,product_name,brands,image_front_url,image_front_small_url,url"}))
    try:
        data = json.loads(get(url))
    except Exception as e:
        result[r["id"]] = {"query": q, "error": str(e)}
        continue
    cands = []
    for i, p in enumerate(data.get("products", [])):
        if not p.get("image_front_url"):
            continue
        thumb = f'{r["id"]}_{i}.jpg'
        try:
            (OUT / thumb).write_bytes(get(p.get("image_front_small_url") or p["image_front_url"]))
        except Exception:
            thumb = None
        cands.append({"code": p.get("code"), "name": p.get("product_name"), "brands": p.get("brands"),
                      "image_url": p["image_front_url"], "page": p.get("url"), "thumb": thumb})
    result[r["id"]] = {"query": q, "candidates": cands}
    time.sleep(1.2)
(OUT / "candidates.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for v in result.values() if v.get("candidates")), "products with candidates")
