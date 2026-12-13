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


def commons(q):
    """Search Wikimedia Commons files (free licenses only) and return candidates with license data."""
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrsearch": q, "gsrnamespace": 6,
        "gsrlimit": 3, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 400})
    pages = json.loads(get(url)).get("query", {}).get("pages", {})
    out = []
    for pg in pages.values():
        ii = (pg.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        out.append({"title": pg.get("title"), "image_url": ii.get("thumburl") or ii.get("url"),
                    "page": ii.get("descriptionurl"),
                    "license": md.get("LicenseShortName", {}).get("value"),
                    "artist": md.get("Artist", {}).get("value")})
    return out


rows = list(csv.DictReader(open(ROOT / "data" / "products.csv", encoding="utf-8-sig")))
have = {x["id"] for x in csv.DictReader(open(ROOT / "data" / "images.csv", encoding="utf-8-sig"))}
rows = [r for r in rows if r["id"] not in have]
result = {}
for r in rows:
    name = r["product_name_en"] if r["product_name_en"] != "unverified" else r["product_name_local"]
    q = f'{r["brand"]} {name}'
    cm = []
    for cq in (q, f'{r["brand"]} {r["product_name_local"]}'):
        try:
            for i, c in enumerate(commons(cq)):
                if c["image_url"] and all(c["page"] != x["page"] for x in cm):
                    thumb = f'{r["id"]}_c{len(cm)}.jpg'
                    try:
                        (OUT / thumb).write_bytes(get(c["image_url"]))
                    except Exception:
                        thumb = None
                    c["thumb"] = thumb
                    cm.append(c)
        except Exception as e:
            cm.append({"error": str(e)})
        time.sleep(0.5)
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
    if r["country"] == "JP" and not cands and r["product_name_local"] != "unverified":
        try:
            url2 = url.replace(urllib.parse.quote_plus(q), urllib.parse.quote_plus(r["product_name_local"]))
            for i, p in enumerate(json.loads(get(url2)).get("products", [])):
                if p.get("image_front_url"):
                    thumb = f'{r["id"]}_j{i}.jpg'
                    try:
                        (OUT / thumb).write_bytes(get(p.get("image_front_small_url") or p["image_front_url"]))
                    except Exception:
                        thumb = None
                    cands.append({"code": p.get("code"), "name": p.get("product_name"), "brands": p.get("brands"),
                                  "image_url": p["image_front_url"], "page": p.get("url"), "thumb": thumb})
        except Exception:
            pass
    result[r["id"]] = {"query": q, "candidates": cands, "commons": cm}
    time.sleep(1.2)
(OUT / "candidates.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for v in result.values() if v.get("candidates")), "products with OBF candidates")
print(sum(1 for v in result.values() if any(c.get("image_url") for c in v.get("commons", []))), "products with Commons candidates")
