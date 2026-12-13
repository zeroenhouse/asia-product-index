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
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#c2410c"><meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.png"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>{ld}</head><body>
<header><div class="wrap top"><a class="logo" href="/">ASIA <b>PRODUCT</b> INDEX</a>
<nav><a href="/japan/">Japan</a><a href="/korea/">Korea</a><a href="/methodology/">Methodology</a><a href="/about/">About</a></nav></div></header>
<main class="wrap">{body}</main>
<footer class="wrap">{SITE} · Every entry lists its sources and check date. Values we could not confirm are marked "Not yet verified". Data last updated {UPDATED}. v1.0.0<br>
<a href="/about/">About</a> · <a href="/methodology/">Methodology</a> · <a href="/terms/">Terms</a> · <a href="/privacy/">Privacy</a> · Data: <a href="/products.json">JSON</a> / <a href="/products.csv">CSV</a> · <a href="https://github.com/zeroenhouse/asia-product-index/issues">Report an error</a></footer>
</body></html>"""


def table(rows, show_country=True):
    head = "<tr><th>Product</th>" + ("<th>Country</th>" if show_country else "") + \
        "<th>Category</th><th class='hide-sm'>Local price</th><th>Buy in the US</th><th class='hide-sm'>Why it's trending</th></tr>"
    out = []
    for r in rows:
        shops = val(r["us_retailers"]) if r["us_retailers"] == UNV else (
            f'<span class="muted">{esc(r["us_retailers"].split(":")[0])})</span>' if r["us_retailers"].startswith("Not sold in US") else "".join(
            f'<span class="chip">{esc(s.strip())}</span>' for s in r["us_retailers"].split("|")))
        price = val(r["price_local"]) if r["price_local"] == UNV else f'{esc(r["price_local"])} {esc(r["currency"])}' + ("<span class='muted'> ref.</span>" if r["id"] in OPEN else "")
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
             f'<dt>Local price</dt><dd>{val(r["price_local"])}{"" if r["price_local"]==UNV else " "+esc(r["currency"])}{" <span class=muted>(reference price — the maker sets no list price; figure from @cosme / MAQUIA editors)</span>" if r["id"] in OPEN else " <span class=muted>(list price, tax included)</span>" if r["price_local"]!=UNV else ""}</dd>'
             f'<dt>Where to buy in the US</dt><dd>{val(r["us_retailers"]).replace("|", ", ")}</dd>'
             f'<dt>Why it is trending</dt><dd>{val(r["trend_evidence"])}</dd>'
             f'<dt>Sources</dt><dd>{srcs}</dd><dt>Last checked</dt><dd>{esc(r["checked_date"])}</dd></dl>')
        desc = f'{r["brand"]} {pname(r)}: {COUNTRY[r["country"]]} {r["category"]} product — price, US retailers, trend evidence and sources.'
        write(f'p/{r["id"].lower()}.html', page(f'{r["brand"]} {pname(r)} — {SITE}', b, desc,
              f'/p/{r["id"].lower()}.html', product_ld(r)))
    extra_pages(rows)
    meth = ("<h1>Methodology</h1><p>Each product is added only after its existence is confirmed on at least one public source. "
            "Prices, retailers and trend evidence are recorded with the source URL and the date checked. "
            "Anything we could not confirm is marked “Not yet verified” rather than estimated. We do not publish "
            "invented reviews or ratings.</p>"
            "<h2>What each field means</h2><dl>"
            "<dt>Local price</dt><dd>The regular price in the home country (tax included), not a sale or set price. "
            "When the maker publishes no list price (open price), we show the editors' reference price from @cosme or MAQUIA and label it “ref.”.</dd>"
            "<dt>Buy in the US</dt><dd>US retailers with a product page for the same version sold at home. "
            "US-reformulated versions (for example a different SPF) are not counted. “Not sold in US” means we searched Ulta, Sephora, Target, Amazon and YesStyle on the date shown.</dd>"
            "<dt>Why it's trending</dt><dd>A 2025–2026 award or ranking: @cosme Best Cosmetics Awards, Olive Young Awards, Glowpick Awards and rankings, YesStyle Awards. "
            "Weekly rankings carry the date we checked them.</dd>"
            "<dt>Last checked</dt><dd>The date a person or agent last confirmed the row against its sources.</dd></dl>"
            "<h2>How we check</h2><p>Every new or changed row is re-checked by a separate reviewer who did not create it. "
            "Rows are fixed until the reviewer finds no mismatch. Source links are tested automatically every week.</p>"
            "<p>The full dataset is available as <a href='/products.json'>JSON</a> and <a href='/products.csv'>CSV</a>.</p>")
    write("methodology/index.html", page(f"Methodology — {SITE}", meth, "How APIX verifies product data.", "/methodology/"))
    write("products.json", json.dumps({"name": SITE, "count": len(rows), "products": rows}, ensure_ascii=False, indent=1))
    llms = [f"# {SITE}", "", f"> {TAGLINE}", "", "## Data", f"- [All products as JSON]({BASE}/products.json)",
            f"- [Methodology]({BASE}/methodology/)", "", "## Products"]
    llms += [f'- [{r["brand"]} {pname(r)}]({BASE}/p/{r["id"].lower()}.html): {COUNTRY[r["country"]]}, {r["category"]}' for r in rows]
    write("llms.txt", "\n".join(llms) + "\n")
    urls = ["/", "/japan/", "/korea/", "/methodology/", "/about/", "/terms/", "/privacy/"] + [f'/p/{r["id"].lower()}.html' for r in rows]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(rows)} products, {len(urls)} pages -> {DIST}")


def load_open():
    p = ROOT / "data" / "price_sources.csv"
    if not p.exists():
        return set()
    with open(p, encoding="utf-8-sig", newline="") as f:
        return {r[0] for r in csv.reader(f) if r and any("オープン価格" in c for c in r)}


def extra_pages(rows):
    gh = "https://github.com/zeroenhouse/asia-product-index"
    about = ("<h1>About ASIA PRODUCT INDEX</h1>"
             "<p>APIX lists Japanese and Korean beauty products that are winning awards or topping rankings at home right now, "
             "and tells you whether you can buy the same product in the US. Each entry shows its sources and the date it was checked.</p>"
             "<h2>Who it is for</h2><p>Shoppers outside Japan and Korea, buyers and journalists who need a sourced list, "
             "and AI assistants that need data they can cite (see <a href='/llms.txt'>llms.txt</a> and <a href='/products.json'>products.json</a>).</p>"
             "<h2>What we do not do</h2><p>We do not sell products, take payment from brands for placement, or publish reviews or ratings. "
             "Links to retailers are plain links, not affiliate links.</p>"
             f"<h2>Contact and corrections</h2><p>Found a wrong price, a dead link or a product that is no longer sold? "
             f"Please open an issue on <a href='{gh}/issues'>GitHub</a>. Corrections are checked against sources before they go live.</p>"
             f"<p class='meta'>{len(rows)} products · data last updated {UPDATED}</p>")
    write("about/index.html", page(f"About — {SITE}", about, "What APIX is, who it is for and how to report an error.", "/about/"))
    terms = ("<h1>Terms of use</h1>"
             "<p>APIX is provided free of charge, as is. We check every row against public sources, but prices, availability and rankings change, "
             "and we cannot guarantee that any entry is current or complete. Check the retailer before you buy.</p>"
             "<p>Brand and product names belong to their owners. APIX is not affiliated with, endorsed by or sponsored by any brand, retailer or award listed here.</p>"
             "<p>You may reuse the data (JSON / CSV) for any purpose, including commercial use, if you credit “ASIA PRODUCT INDEX” and link to this site.</p>"
             "<p>Nothing on this site is medical advice. Read the product label and consult a professional about skin conditions.</p>"
             f"<p class='meta'>Effective {UPDATED}.</p>")
    write("terms/index.html", page(f"Terms of use — {SITE}", terms, "Terms of use and data license for APIX.", "/terms/"))
    privacy = ("<h1>Privacy</h1>"
               "<p>APIX has no accounts, no forms, no advertising and no tracking cookies. We do not collect personal information.</p>"
               "<p>The site is hosted on Cloudflare Pages. Cloudflare may process standard request data (such as IP address and browser type) "
               "to deliver and protect the site, under <a href='https://www.cloudflare.com/privacypolicy/'>Cloudflare's privacy policy</a>.</p>"
               "<p>If you report an error on GitHub, your GitHub username and message are public under GitHub's terms.</p>"
               f"<p class='meta'>Effective {UPDATED}.</p>")
    write("privacy/index.html", page(f"Privacy — {SITE}", privacy, "APIX collects no personal data.", "/privacy/"))
    nf = ("<h1>Page not found</h1><p>This page does not exist or the product was removed. "
          "Try the <a href='/'>full list</a>, <a href='/japan/'>Japan</a> or <a href='/korea/'>Korea</a>.</p>")
    write("404.html", page(f"Not found — {SITE}", nf, "Page not found.", "/404.html"))
    static = ROOT / "static"
    if static.exists():
        for f in static.iterdir():
            shutil.copy(f, DIST / f.name)
    shutil.copy(DATA, DIST / "products.csv")


BASE = sys.argv[sys.argv.index("--base") + 1].rstrip("/") if "--base" in sys.argv else "https://asia-product-index.pages.dev"

_rows = load()
UPDATED = max(r["checked_date"] for r in _rows)
OPEN = load_open()

if __name__ == "__main__":
    build()
