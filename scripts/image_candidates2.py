"""Wider search for free-license product photos (run in GitHub Actions).

1. Open Beauty Facts: list every product of each brand (brands_tags) that has a front image.
2. Openverse (Flickr and other CC sources): brand + product name, licenses that allow commercial use.
Writes candidates2/candidates.json and thumbnails. Nothing is published from here; a person
checks each picture against the product name and version before it goes into data/images.csv.
"""
import csv, json, re, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "candidates2"
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "ASIA-PRODUCT-INDEX/1.2 (github.com/zeroenhouse/asia-product-index)"}


def get(url, tries=2):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3)


def slug(b):
    b = b.lower().replace("&", "").replace("'", "").replace(".", "-").replace(",", "")
    return re.sub(r"[^a-z0-9]+", "-", b).strip("-")


rows = list(csv.DictReader(open(ROOT / "data" / "products.csv", encoding="utf-8-sig")))
have = {x["id"] for x in csv.DictReader(open(ROOT / "data" / "images.csv", encoding="utf-8-sig"))}
rows = [r for r in rows if r["id"] not in have]

# 1. Open Beauty Facts by brand
brand_list = {}
for b in sorted({r["brand"] for r in rows}):
    tags = {slug(b), slug(b).replace("-", "")}
    items = []
    for t in tags:
        url = ("https://world.openbeautyfacts.org/api/v2/search?" + urllib.parse.urlencode(
            {"brands_tags": t, "page_size": 100,
             "fields": "code,product_name,brands,image_front_url,image_front_small_url,url"}))
        try:
            for p in json.loads(get(url)).get("products", []):
                if p.get("image_front_url") and all(p["code"] != x["code"] for x in items):
                    items.append(p)
        except Exception as e:
            print("obf fail", b, e)
        time.sleep(1)
    brand_list[b] = items

result = {}
for r in rows:
    ent = {"brand": r["brand"], "name": r["product_name_en"], "local": r["product_name_local"], "obf": [], "openverse": []}
    words = [w for w in re.findall(r"[a-z0-9]{3,}", r["product_name_en"].lower()) if w not in {"the", "and", "cream", "serum"}]
    for i, p in enumerate(brand_list.get(r["brand"], [])):
        n = (p.get("product_name") or "").lower()
        score = sum(w in n for w in words)
        if score == 0 and len(brand_list[r["brand"]]) > 8:
            continue
        thumb = f'{r["id"]}_o{len(ent["obf"])}.jpg'
        try:
            (OUT / thumb).write_bytes(get(p.get("image_front_small_url") or p["image_front_url"]))
        except Exception:
            thumb = None
        ent["obf"].append({"code": p["code"], "name": p.get("product_name"), "score": score,
                           "image_url": p["image_front_url"], "page": p.get("url"), "thumb": thumb})
        if len(ent["obf"]) >= 6:
            break
    # 2. Openverse
    q = f'{r["brand"]} {r["product_name_en"] if r["product_name_en"] != "unverified" else ""}'.strip()
    for qq in (q, r["brand"] + " " + " ".join(words[:2])):
        try:
            url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
                {"q": qq, "license_type": "commercial", "page_size": 6, "mature": "false"})
            for it in json.loads(get(url)).get("results", []):
                if any(it["id"] == x["id"] for x in ent["openverse"]):
                    continue
                thumb = f'{r["id"]}_v{len(ent["openverse"])}.jpg'
                try:
                    (OUT / thumb).write_bytes(get(it.get("thumbnail") or it["url"]))
                except Exception:
                    thumb = None
                ent["openverse"].append({"id": it["id"], "title": it.get("title"), "image_url": it["url"],
                                         "page": it.get("foreign_landing_url"), "creator": it.get("creator"),
                                         "license": f'CC {it.get("license", "").upper()} {it.get("license_version", "")}'.strip(),
                                         "source": it.get("source"), "thumb": thumb})
        except Exception as e:
            ent["openverse_error"] = str(e)
        time.sleep(1.5)
        if ent["openverse"]:
            break
    result[r["id"]] = ent

(OUT / "candidates.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for v in result.values() if v["obf"]), "products with OBF brand candidates")
print(sum(1 for v in result.values() if v["openverse"]), "products with Openverse candidates")
