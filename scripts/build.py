"""Build the APIX static site from data/products.csv.

Outputs to dist/: index.html, japan/, korea/, p/<id>.html, products.json,
llms.txt, sitemap.xml, robots.txt. Only verified values are emitted as
structured data; 'unverified' values are shown as "Not yet verified".
Usage: python scripts/build.py [--base https://example.com]
"""
import csv
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "products.csv"
DIST = ROOT / "dist"
UNV = "unverified"
SITE = "ASIA PRODUCT INDEX"
TAGLINE = "Verified Japanese & Korean beauty products, with sources, for people and AI."
COUNTRY = {"JP": "Japan", "KR": "Korea"}

CSS = """
:root{--ink:#16181d;--sub:#5b616e;--line:#e4e6eb;--bg:#fafaf8;--acc:#c2410c;--chip:#f1efe9}
*{box-sizing:border-box}body{margin:0;font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
a{color:inherit}header{border-bottom:1px solid var(--line);background:#fff}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
.top{display:flex;align-items:center;gap:20px;height:52px}.logo{font-weight:800;letter-spacing:.04em;text-decoration:none}
.logo b{color:var(--acc)}nav a{color:var(--sub);text-decoration:none;margin-right:14px;font-size:14px}
h1{font-size:24px;margin:20px 0 4px}.lead{color:var(--sub);margin:0 0 14px}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.bar input,.bar select{padding:7px 10px;border:1px solid var(--line);border-radius:6px;font:inherit;background:#fff}
.bar input{flex:1;min-width:200px}
table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);font-size:14px}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:12px;color:var(--sub);background:#fbfbfa}
td a{text-decoration:none}td a:hover{text-decoration:underline}
.chip{display:inline-block;background:var(--chip);border-radius:4px;padding:0 6px;font-size:12px;margin:1px 2px 1px 0}
.muted{color:#888;font-size:12px}
.nv{color:#9aa0ab;font-style:italic}.meta{color:var(--sub);font-size:13px}
dl{display:grid;grid-template-columns:170px 1fr;gap:6px 14px;background:#fff;border:1px solid var(--line);padding:14px;border-radius:6px}
dt{color:var(--sub);font-size:13px}dd{margin:0}footer{color:var(--sub);font-size:12px;padding:24px 0}
@media(max-width:640px){dl{grid-template-columns:1fr}.hide-sm{display:none}}
"""


def esc(s):
    return html.escape(s or "", quote=True)


def val(s):
    return f'<span class="nv">Not yet verified</span>' if s == UNV else esc(s)


def pname(r):
    return r["product_name_en"] if r["product_name_en"] != UNV else r["product_name_local"]


def load():
    with open(DATA, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def page(title, body, desc, path, jsonld=None):
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{path}"><style>{CSS}</style>{ld}</head><body>
<header><div class="wrap top"><a class="logo" href="/">ASIA <b>PRODUCT</b> INDEX</a>
<nav><a href="/japan/">Japan</a><a href="/korea/">Korea</a><a href="/methodology/">Methodology</a><a href="/products.json">Data (JSON)</a></nav></div></header>
<main class="wrap">{body}</main>
<footer class="wrap">{SITE} · Every entry lists its sources and check date. Values we could not confirm are marked "Not yet verified".</footer>
</body></html>"""


def table(rows, show_country=True):
    head = "<tr><th>Product</th>" + ("<th>Country</th>" if show_country else "") + \
        "<th>Category</th><th class='hide-sm'>Local price</th><th>Buy in the US</th><th class='hide-sm'>Why it's trending</th></tr>"
    out = []
    for r in rows:
        shops = val(r["us_retailers"]) if r["us_retailers"] == UNV else (
            f'<span class="muted">{esc(r["us_retailers"].split(":")[0])})</span>' if r["us_retailers"].startswith("Not sold in US") else "".join(
            f'<span class="chip">{esc(s.strip())}</span>' for s in r["us_retailers"].split("|")))
        price = val(r["price_local"]) if r["price_local"] == UNV else f'{esc(r["price_local"])} {esc(r["currency"])}'
        out.append(
            f'<tr data-q="{esc((r["brand"]+" "+r["product_name_en"]+" "+r["product_name_local"]).lower())}" data-c="{r["country"]}" data-k="{r["category"]}">'
            f'<td><a href="/p/{r["id"].lower()}.html"><b>{esc(r["brand"])}</b> {esc(pname(r))}</a></td>'
            + (f'<td>{COUNTRY[r["country"]]}</td>' if show_country else "")
            + f'<td>{esc(r["category"])}</td><td class="hide-sm">{price}</td><td>{shops}</td><td class="hide-sm">{val(r["trend_evidence"])}</td></tr>')
    return f"<table id='t'>{head}{''.join(out)}</table>"


FILTER_JS = """<script>
const q=document.getElementById('q'),c=document.getElementById('c'),k=document.getElementById('k');
function f(){const s=q.value.toLowerCase();document.querySelectorAll('#t tr[data-q]').forEach(r=>{
r.style.display=(r.dataset.q.includes(s)&&(!c||!c.value||r.dataset.c==c.value)&&(!k.value||r.dataset.k==k.value))?'':'none'})}
[q,c,k].forEach(e=>e&&e.addEventListener('input',f));</script>"""


def bar(with_country=True, cats=()):
    cs = "<select id='c'><option value=''>All countries</option><option value='JP'>Japan</option><option value='KR'>Korea</option></select>" if with_country else ""
    ks = "<select id='k'><option value=''>All categories</option>" + "".join(f"<option>{c}</option>" for c in sorted(cats)) + "</select>"
    return f"<div class='bar'><input id='q' placeholder='Search brand or product'>{cs}{ks}</div>"


def product_ld(r):
    ld = {"@context": "https://schema.org", "@type": "Product", "name": f'{r["brand"]} {pname(r)}',
          "brand": {"@type": "Brand", "name": r["brand"]}, "category": r["category"],
          "countryOfOrigin": COUNTRY[r["country"]], "url": f'{BASE}/p/{r["id"].lower()}.html'}
    if r["product_name_local"] != UNV:
        ld["alternateName"] = r["product_name_local"]
    return ld


def write(path, text):
    p = DIST / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def build():
    rows = load()
    if DIST.exists():
        shutil.rmtree(DIST)
    cats = {r["category"] for r in rows}
    n_jp = sum(r["country"] == "JP" for r in rows)
    n_kr = len(rows) - n_jp
    body = (f"<h1>Japanese & Korean beauty, checked against sources</h1><p class='lead'>{TAGLINE} "
            f"{len(rows)} products ({n_jp} Japan, {n_kr} Korea).</p>{bar(True, cats)}{table(rows)}{FILTER_JS}")
    site_ld = {"@context": "https://schema.org", "@type": "Dataset", "name": f"{SITE} — Beauty",
               "description": TAGLINE, "url": BASE + "/", "distribution": {"@type": "DataDownload",
               "encodingFormat": "application/json", "contentUrl": BASE + "/products.json"}}
    write("index.html", page(f"{SITE} — Japanese & Korean Beauty Products", body, TAGLINE, "/", site_ld))
    for code, slug in (("JP", "japan"), ("KR", "korea")):
        sub = [r for r in rows if r["country"] == code]
        name = COUNTRY[code]
        b = (f"<h1>Trending {name} beauty products</h1><p class='lead'>{len(sub)} products trending in {name}, "
             f"with where to buy them in the US.</p>{bar(False, cats)}{table(sub, False)}{FILTER_JS}")
        write(f"{slug}/index.html", page(f"Trending {name} Beauty Products — {SITE}", b,
              f"Trending {name} beauty products with US availability and sources.", f"/{slug}/"))
    for r in rows:
        srcs = "".join(f'<a href="{esc(u)}" rel="nofollow noopener">{esc(u)}</a><br>'
                       for u in (r["source_url_1"], r["source_url_2"]) if u != UNV)
        b = (f'<p class="meta"><a href="/{"japan" if r["country"]=="JP" else "korea"}/">{COUNTRY[r["country"]]}</a> · {esc(r["category"])}</p>'
             f'<h1>{esc(r["brand"])} {esc(pname(r))}</h1><p class="lead">{val(r["product_name_local"])}</p><dl>'
             f'<dt>Brand</dt><dd>{esc(r["brand"])}</dd><dt>Country of origin</dt><dd>{COUNTRY[r["country"]]}</dd>'
             f'<dt>Category</dt><dd>{esc(r["category"])}</dd>'
             f'<dt>Local price</dt><dd>{val(r["price_local"])}{"" if r["price_local"]==UNV else " "+esc(r["currency"])}</dd>'
             f'<dt>Where to buy in the US</dt><dd>{val(r["us_retailers"]).replace("|", ", ")}</dd>'
             f'<dt>Why it is trending</dt><dd>{val(r["trend_evidence"])}</dd>'
             f'<dt>Sources</dt><dd>{srcs}</dd><dt>Last checked</dt><dd>{esc(r["checked_date"])}</dd></dl>')
        desc = f'{r["brand"]} {pname(r)}: {COUNTRY[r["country"]]} {r["category"]} product — price, US retailers, trend evidence and sources.'
        write(f'p/{r["id"].lower()}.html', page(f'{r["brand"]} {pname(r)} — {SITE}', b, desc,
              f'/p/{r["id"].lower()}.html', product_ld(r)))
    meth = ("<h1>Methodology</h1><p>Each product is added only after its existence is confirmed on at least one public source. "
            "Prices, retailers and trend evidence are recorded with the source URL and the date checked. "
            "Anything we could not confirm is marked “Not yet verified” rather than estimated. We do not publish "
            "invented reviews or ratings.</p><p>The full dataset is available as <a href='/products.json'>JSON</a>.</p>")
    write("methodology/index.html", page(f"Methodology — {SITE}", meth, "How APIX verifies product data.", "/methodology/"))
    write("products.json", json.dumps({"name": SITE, "count": len(rows), "products": rows}, ensure_ascii=False, indent=1))
    llms = [f"# {SITE}", "", f"> {TAGLINE}", "", "## Data", f"- [All products as JSON]({BASE}/products.json)",
            f"- [Methodology]({BASE}/methodology/)", "", "## Products"]
    llms += [f'- [{r["brand"]} {pname(r)}]({BASE}/p/{r["id"].lower()}.html): {COUNTRY[r["country"]]}, {r["category"]}' for r in rows]
    write("llms.txt", "\n".join(llms) + "\n")
    urls = ["/", "/japan/", "/korea/", "/methodology/"] + [f'/p/{r["id"].lower()}.html' for r in rows]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(rows)} products, {len(urls)} pages -> {DIST}")


BASE = sys.argv[sys.argv.index("--base") + 1].rstrip("/") if "--base" in sys.argv else "https://asia-product-index.pages.dev"

if __name__ == "__main__":
    build()
