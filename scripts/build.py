"""Build the APIX static site from data/products.csv.

Outputs to dist/: index.html, japan/, korea/, p/<id>.html, products.json,
llms.txt, sitemap.xml, robots.txt. Only verified values are emitted as
structured data; 'unverified' values are shown as "Not yet verified".
Usage: python scripts/build.py [--base https://example.com]
"""
import csv
import sys as _sys
_sys.path.insert(0, __import__("os").path.dirname(__file__))
import illos
import re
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
:root{--bg:#f5f6f8;--ink:#191c24;--sub:#646a78;--line:#dfe2e8;--jp:#bc002d;--kr:#0f4c9c;--gold:#9a7a26;--card:#fff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.55 "Instrument Sans",system-ui,sans-serif;color:var(--ink);background:var(--bg)}
a{color:inherit}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--kr);outline-offset:2px}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
header{background:var(--ink);color:#fff}
.top{display:flex;align-items:center;gap:28px;height:58px}
.logo{white-space:nowrap;font-weight:700;font-size:17px;text-decoration:none;letter-spacing:.01em;display:flex;align-items:center;gap:10px}
.logo i{display:inline-flex;width:22px;height:22px;border-radius:50%;background:linear-gradient(90deg,var(--jp) 50%,var(--kr) 50%)}
nav{display:flex;gap:18px;font-size:15px}nav a{text-decoration:none;color:#c9cdd6}nav a:hover{color:#fff}
.hero{padding:44px 0 26px}
.hero h1{font-size:clamp(30px,4.4vw,50px);line-height:1.08;margin:0 0 14px;max-width:16em;font-weight:700;letter-spacing:-.015em}
.hero p{color:var(--sub);max-width:38em;margin:0;font-size:17px}
.seg{display:flex;gap:10px;margin:26px 0 0;flex-wrap:wrap}
.seg a{display:flex;align-items:baseline;gap:10px;text-decoration:none;padding:12px 18px;border-radius:999px;background:var(--card);border:1px solid var(--line);font-weight:600}
.seg a span{font-family:"Noto Serif JP","Noto Serif KR",serif;font-weight:600;font-size:15px;color:var(--sub)}
.seg a.jp{border-color:var(--jp)}.seg a.kr{border-color:var(--kr)}.seg a.on{background:var(--ink);color:#fff;border-color:var(--ink)}.seg a.on span{color:#c9cdd6}
.tools{display:flex;gap:10px;flex-wrap:wrap;margin:28px 0 18px;align-items:center}
.tools input,.tools select{padding:11px 14px;border:1px solid var(--line);border-radius:10px;font:inherit;font-size:15px;background:var(--card)}
.tools input{flex:1;min-width:220px}.count{color:var(--sub);font-size:14px;margin-left:auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:30px 22px;padding-bottom:40px}
.card{display:flex;flex-direction:column;text-decoration:none}
.tile{position:relative;aspect-ratio:1/1;border-radius:14px;overflow:hidden;display:flex;align-items:flex-end;padding:18px}
.tile.jp{background:#f7e9ec}.tile.kr{background:#e7eef8}
.tile .loc{font-family:"Noto Serif JP","Noto Serif KR",serif;font-weight:600;font-size:27px;line-height:1.28;color:var(--ink);word-break:keep-all;overflow-wrap:anywhere}
.tile.jp .loc{color:#5a0016}.tile.kr .loc{color:#082a57}
.tile .flag{position:absolute;z-index:2;top:14px;left:14px;font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;background:#fff}
.tile.jp .flag{color:var(--jp)}.tile.kr .flag{color:var(--kr)}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff;padding:22px}
.tile.has-img .loc{display:none}
.tile .illo{position:absolute;left:3%;top:4%;width:94%;height:88%}
.tile .illo-note{position:absolute;right:12px;bottom:10px;font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:#6b7280}
.body{padding:12px 2px 0}
.brand{font-size:13px;color:var(--sub);font-weight:600}
.name{font-size:17px;font-weight:600;line-height:1.3;margin:2px 0 8px}
.card:hover .name{text-decoration:underline;text-underline-offset:3px}
.award{font-size:14px;color:var(--gold);font-weight:600;display:flex;gap:6px;line-height:1.35}
.award svg{flex:none;margin-top:2px}
.row{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:10px;font-size:14px}
.price{font-weight:600}.price small{color:var(--sub);font-weight:400}
.shops{display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end}
.chip{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:1px 7px;font-size:12px}
.muted{color:var(--sub);font-size:13px}.nv{color:#9aa0ab;font-style:italic}
.empty{padding:40px 0;color:var(--sub)}
/* product page */
.crumb{font-size:14px;color:var(--sub);margin:24px 0 18px}.crumb a{text-decoration:none}
.pd{display:grid;grid-template-columns:minmax(260px,420px) 1fr;gap:44px;align-items:start;padding-bottom:40px}
.pd .tile{aspect-ratio:4/5}.pd .tile .loc{font-size:40px}
.pd h1{font-size:clamp(26px,3.4vw,38px);line-height:1.12;margin:4px 0 6px;letter-spacing:-.01em}
.pd .lname{font-family:"Noto Serif JP","Noto Serif KR",serif;font-size:19px;color:var(--sub);margin:0 0 22px}
.pd .award{font-size:16px;margin-bottom:22px}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0 0 26px}
.fact{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.fact dt{font-size:13px;color:var(--sub)}.fact dd{margin:2px 0 0;font-size:18px;font-weight:600}.fact dd.muted{font-size:13px;font-weight:400}
.buy{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px}
.btn{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;padding:11px 18px;border-radius:10px;font-weight:600;font-size:15px}
.btn.alt{background:var(--card);color:var(--ink);border:1px solid var(--line)}
.src{font-size:14px;color:var(--sub);border-top:1px solid var(--line);padding-top:16px}.src a{word-break:break-all}
.credit{font-size:12px;color:var(--sub);margin-top:8px}
/* text pages */
.doc{max-width:720px;padding:30px 0 40px}.doc h1{font-size:34px;line-height:1.15}.doc h2{font-size:20px;margin-top:30px}
dl.def{display:grid;grid-template-columns:170px 1fr;gap:8px 16px;background:var(--card);border:1px solid var(--line);padding:16px;border-radius:12px}
dl.def dt{color:var(--sub);font-size:14px}dl.def dd{margin:0}
footer{border-top:1px solid var(--line);color:var(--sub);font-size:13px;padding:24px 0 40px;margin-top:20px}
footer a{color:var(--sub)}
@media(max-width:760px){.logo{font-size:15px}nav a.opt{display:none}.pd{grid-template-columns:1fr;gap:24px}.top{gap:16px}nav{gap:12px;font-size:14px}dl.def{grid-template-columns:1fr}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 14px}.tile .loc{font-size:20px}.name{font-size:15px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600;700&family=Noto+Serif+JP:wght@600&family=Noto+Serif+KR:wght@600&display=swap" rel="stylesheet">'
MEDAL = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="8" r="5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4.5 1h5l-1.2 2.6H5.7z" fill="currentColor"/></svg>'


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
<meta name="theme-color" content="#191c24"><meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.png"><meta name="twitter:card" content="summary_large_image">
{FONTS}<style>{CSS}</style>{ld}</head><body>
<header><div class="wrap top"><a class="logo" href="/"><i></i>Asia Product Index</a>
<nav><a href="/japan/">Japan</a><a href="/korea/">Korea</a><a class="opt" href="/methodology/">Methodology</a><a href="/about/">About</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap">Every entry lists its sources and the date it was checked. Values we could not confirm are marked “Not yet verified”. Data last updated {UPDATED}. v1.1.0<br>
<a href="/about/">About</a>, <a href="/methodology/">Methodology</a>, <a href="/terms/">Terms</a>, <a href="/privacy/">Privacy</a>. Data: <a href="/products.json">JSON</a>, <a href="/products.csv">CSV</a>. <a href="https://github.com/zeroenhouse/asia-product-index/issues">Report an error</a></div></footer>
</body></html>"""


def award_text(r):
    t = r["trend_evidence"]
    return UNV if t == UNV else re.sub(r"\s*\([^)]*\.(com|net|kr|jp)[^)]*\)", "", t)


def shops_html(r, cls="chip"):
    u = r["us_retailers"]
    if u == UNV:
        return val(u)
    if u.startswith("Not sold in US"):
        return f'<span class="muted">{esc(u.split(":")[0])})</span>'
    return "".join(f'<span class="{cls}">{esc(x.strip())}</span>' for x in u.split("|"))


def price_html(r):
    if r["price_local"] == UNV:
        return val(UNV)
    n = int(r["price_local"]) if r["price_local"].isdigit() else r["price_local"]
    sym = "¥" if r["currency"] == "JPY" else "₩"
    ref = " <small>ref.</small>" if r["id"] in OPEN else ""
    return f'{sym}{n:,}{ref}' if isinstance(n, int) else esc(r["price_local"])


def tile(r, big=False):
    c = r["country"].lower()
    im = IMAGES.get(r["id"])
    if im:
        return (f'<div class="tile {c} has-img"><span class="flag">{COUNTRY[r["country"]]}</span>'
                f'{illos.svg(r)}<img src="{esc(im["image_url"])}" alt="{esc(r["brand"]+" "+pname(r))}" loading="lazy" onerror="this.remove()"></div>')
    return (f'<div class="tile {c} has-illo"><span class="flag">{COUNTRY[r["country"]]}</span>'
            f'{illos.svg(r)}<span class="illo-note">Illustration</span></div>')


def grid(rows):
    out = []
    for r in rows:
        aw = award_text(r)
        out.append(
            f'<a class="card" href="/p/{r["id"].lower()}" data-q="{esc((r["brand"]+" "+r["product_name_en"]+" "+r["product_name_local"]).lower())}" data-c="{r["country"]}" data-k="{r["category"]}">'
            f'{tile(r)}<div class="body"><div class="brand">{esc(r["brand"])}</div><div class="name">{esc(pname(r))}</div>'
            + (f'<div class="award">{MEDAL}<span>{esc(aw)}</span></div>' if aw != UNV else "")
            + f'<div class="row"><span class="price">{price_html(r)}</span><span class="shops">{shops_html(r)}</span></div></div></a>')
    return f"<div class='grid' id='t'>{''.join(out)}</div><p class='empty' id='none' hidden>No products match. Clear the search or pick another category.</p>"


FILTER_JS = """<script>
const q=document.getElementById('q'),k=document.getElementById('k'),n=document.getElementById('n'),none=document.getElementById('none');
function f(){const s=q.value.toLowerCase();let v=0;document.querySelectorAll('#t .card').forEach(r=>{
const ok=r.dataset.q.includes(s)&&(!k.value||r.dataset.k==k.value);r.hidden=!ok;if(ok)v++});n.textContent=v+' products';none.hidden=v>0}
[q,k].forEach(e=>e.addEventListener('input',f));</script>"""


def bar(cats=(), n=0):
    ks = "<select id='k' aria-label='Category'><option value=''>All categories</option>" + "".join(f"<option>{c}</option>" for c in sorted(cats)) + "</select>"
    return f"<div class='tools'><input id='q' type='search' placeholder='Search a brand or product' aria-label='Search'>{ks}<span class='count' id='n'>{n} products</span></div>"


def seg(active, n_all, n_jp, n_kr):
    def a(href, cls, label, sub):
        return f'<a class="{cls}{" on" if active==cls else ""}" href="{href}">{label}<span>{sub}</span></a>'
    return ("<div class='seg'>" + a("/", "all", f"All {n_all}", "日本・한국")
            + a("/japan/", "jp", f"Japan {n_jp}", "日本") + a("/korea/", "kr", f"Korea {n_kr}", "한국") + "</div>")


def product_ld(r):
    ld = {"@context": "https://schema.org", "@type": "Product", "name": f'{r["brand"]} {pname(r)}',
          "brand": {"@type": "Brand", "name": r["brand"]}, "category": r["category"],
          "countryOfOrigin": COUNTRY[r["country"]], "url": f'{BASE}/p/{r["id"].lower()}'}
    if r["product_name_local"] != UNV:
        ld["alternateName"] = r["product_name_local"]
    im = IMAGES.get(r["id"])
    if im:
        ld["image"] = im["image_url"]
    if r["price_local"].isdigit():
        # Google の商品スニペットは offers / review / aggregateRating のどれかを必須にする
        ld["offers"] = {"@type": "Offer", "price": r["price_local"], "priceCurrency": r["currency"],
                        "url": f'{BASE}/p/{r["id"].lower()}',
                        "description": "Reference list price in the home market (not sold by this site)."}
        return ld
    # 価格が未確認の商品は Product の必須項目を満たせないので、ただの説明ページとして出す
    return {"@context": "https://schema.org", "@type": "WebPage", "name": ld["name"], "url": ld["url"],
            "about": {"@type": "Thing", "name": ld["name"]}}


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
    body = (f"<section class='hero'><h1>What Tokyo and Seoul are buying now, and where to get it in the US</h1>"
            f"<p>{len(rows)} award-winning and best-selling beauty products from Japan and Korea. Each one shows its home price, "
            f"the US stores that sell the same version, and the source we checked it against.</p>{seg('all', len(rows), n_jp, n_kr)}</section>"
            f"{bar(cats, len(rows))}{grid(rows)}{FILTER_JS}")
    site_ld = {"@context": "https://schema.org", "@type": "Dataset", "name": f"{SITE} — Beauty",
               "description": TAGLINE, "url": BASE + "/", "distribution": {"@type": "DataDownload",
               "encodingFormat": "application/json", "contentUrl": BASE + "/products.json"}}
    write("index.html", page(f"{SITE} — Japanese & Korean Beauty Products", body, TAGLINE, "/", site_ld))
    for code, slug in (("JP", "japan"), ("KR", "korea")):
        sub = [r for r in rows if r["country"] == code]
        name = COUNTRY[code]
        src = "@cosme Best Cosmetics Awards" if code == "JP" else "Olive Young Awards, Glowpick and Olive Young rankings"
        b = (f"<section class='hero'><h1>Trending in {name}</h1><p>{len(sub)} products from {src}, "
             f"with the US stores that sell them.</p>{seg(code.lower(), len(rows), n_jp, n_kr)}</section>"
             f"{bar(cats, len(sub))}{grid(sub)}{FILTER_JS}")
        write(f"{slug}/index.html", page(f"Trending {name} Beauty Products — {SITE}", b,
              f"Trending {name} beauty products with US availability and sources.", f"/{slug}/"))
    for r in rows:
        c = r["country"]
        srcs = "".join(f'<a href="{esc(u)}" rel="nofollow noopener">{esc(u)}</a><br>'
                       for u in (r["source_url_1"], r["source_url_2"]) if u != UNV)
        aw = award_text(r)
        buy = ""
        if r["source_url_2"] != UNV and not r["us_retailers"].startswith("Not sold"):
            first = r["us_retailers"].split("|")[0].strip()
            buy = f'<a class="btn" href="{esc(r["source_url_2"])}" rel="nofollow noopener">See it at {esc(first)}</a>'
        others = [x.strip() for x in r["us_retailers"].split("|")[1:]] if r["us_retailers"] not in (UNV,) and not r["us_retailers"].startswith("Not sold") else []
        im = IMAGES.get(r["id"])
        credit = f'<p class="credit">Photo: <a href="{esc(im["source_page"])}" rel="nofollow noopener">{esc(im["credit"])}</a>, {esc(im["license"])}</p>' if im else ""
        price_note = ("Reference price. The maker sets no list price; figure from @cosme / MAQUIA editors." if r["id"] in OPEN
                      else "List price at home, tax included." if r["price_local"] != UNV else "")
        b = (f'<p class="crumb"><a href="/{"japan" if c=="JP" else "korea"}/">{COUNTRY[c]}</a> / {esc(r["category"])}</p>'
             f'<div class="pd"><div>{tile(r, True)}{credit}</div><div>'
             f'<div class="brand">{esc(r["brand"])}</div><h1>{esc(pname(r))}</h1>'
             f'<p class="lname" lang="{"ja" if c=="JP" else "ko"}">{val(r["product_name_local"])}</p>'
             + (f'<div class="award">{MEDAL}<span>{esc(aw)}</span></div>' if aw != UNV else "")
             + f'<dl class="facts"><div class="fact"><dt>Price in {COUNTRY[c]}</dt><dd>{price_html(r)}</dd><dd class="muted">{esc(price_note)}</dd></div>'
             f'<div class="fact"><dt>Buy in the US</dt><dd>{shops_html(r)}</dd></div>'
             f'<div class="fact"><dt>Category</dt><dd>{esc(r["category"])}</dd></div>'
             f'<div class="fact"><dt>Last checked</dt><dd>{esc(r["checked_date"])}</dd></div></dl>'
             + (f'<div class="buy">{buy}' + (f'<span class="muted" style="align-self:center">Also at {esc(", ".join(others))}</span>' if others else "") + '</div>' if buy else "")
             + f'<div class="src"><b>Sources</b><br>{srcs}</div></div></div>')
        desc = f'{r["brand"]} {pname(r)}: {COUNTRY[c]} {r["category"]} product — price, US retailers, trend evidence and sources.'
        write(f'p/{r["id"].lower()}.html', page(f'{r["brand"]} {pname(r)} — {SITE}', b, desc,
              f'/p/{r["id"].lower()}', product_ld(r)))
    extra_pages(rows)
    meth = ("<div class='doc'><h1>Methodology</h1><p>Each product is added only after its existence is confirmed on at least one public source. "
            "Prices, retailers and trend evidence are recorded with the source URL and the date checked. "
            "Anything we could not confirm is marked “Not yet verified” rather than estimated. We do not publish "
            "invented reviews or ratings.</p>"
            "<h2>What each field means</h2><dl class='def'>"
            "<dt>Local price</dt><dd>The regular price in the home country (tax included), not a sale or set price. "
            "When the maker publishes no list price (open price), we show the editors' reference price from @cosme or MAQUIA and label it “ref.”.</dd>"
            "<dt>Buy in the US</dt><dd>US retailers with a product page for the same version sold at home. "
            "US-reformulated versions (for example a different SPF) are not counted. “Not sold in US” means we searched Ulta, Sephora, Target, Amazon and YesStyle on the date shown.</dd>"
            "<dt>Why it's trending</dt><dd>A 2025–2026 award or ranking: @cosme Best Cosmetics Awards, Olive Young Awards, Glowpick Awards and rankings, YesStyle Awards. "
            "Weekly rankings carry the date we checked them.</dd>"
            "<dt>Last checked</dt><dd>The date a person or agent last confirmed the row against its sources.</dd>"
            "<dt>Photos</dt><dd>Only openly licensed photos from <a href='https://world.openbeautyfacts.org/'>Open Beauty Facts</a> (CC BY-SA 3.0), each checked against the package text before use and credited on the product page. Products without a checked photo show their name in the original script instead.</dd></dl>"
            "<h2>How we check</h2><p>Every new or changed row is re-checked by a separate reviewer who did not create it. "
            "Rows are fixed until the reviewer finds no mismatch. Source links are tested automatically every week.</p>"
            "<p>The full dataset is available as <a href='/products.json'>JSON</a> and <a href='/products.csv'>CSV</a>.</p></div>")
    write("methodology/index.html", page(f"Methodology — {SITE}", meth, "How APIX verifies product data.", "/methodology/"))
    write("products.json", json.dumps({"name": SITE, "count": len(rows), "products": rows}, ensure_ascii=False, indent=1))
    llms = [f"# {SITE}", "", f"> {TAGLINE}", "", "## Data", f"- [All products as JSON]({BASE}/products.json)",
            f"- [Methodology]({BASE}/methodology/)", "", "## Products"]
    llms += [f'- [{r["brand"]} {pname(r)}]({BASE}/p/{r["id"].lower()}): {COUNTRY[r["country"]]}, {r["category"]}' for r in rows]
    write("llms.txt", "\n".join(llms) + "\n")
    urls = ["/", "/japan/", "/korea/", "/methodology/", "/about/", "/terms/", "/privacy/"] + [f'/p/{r["id"].lower()}' for r in rows]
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


def load_images():
    p = ROOT / "data" / "images.csv"
    if not p.exists():
        return {}
    with open(p, encoding="utf-8-sig", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f) if r.get("image_url")}


def extra_pages(rows):
    gh = "https://github.com/zeroenhouse/asia-product-index"
    about = ("<div class='doc'><h1>About ASIA PRODUCT INDEX</h1>"
             "<p>APIX lists Japanese and Korean beauty products that are winning awards or topping rankings at home right now, "
             "and tells you whether you can buy the same product in the US. Each entry shows its sources and the date it was checked.</p>"
             "<h2>Who it is for</h2><p>Shoppers outside Japan and Korea, buyers and journalists who need a sourced list, "
             "and AI assistants that need data they can cite (see <a href='/llms.txt'>llms.txt</a> and <a href='/products.json'>products.json</a>).</p>"
             "<h2>What we do not do</h2><p>We do not sell products, take payment from brands for placement, or publish reviews or ratings. "
             "Links to retailers are plain links, not affiliate links.</p>"
             f"<h2>Contact and corrections</h2><p>Found a wrong price, a dead link or a product that is no longer sold? "
             f"Please open an issue on <a href='{gh}/issues'>GitHub</a>. Corrections are checked against sources before they go live.</p>"
             f"<p class='muted'>{len(rows)} products. Data last updated {UPDATED}.</p></div>")
    write("about/index.html", page(f"About — {SITE}", about, "What APIX is, who it is for and how to report an error.", "/about/"))
    terms = ("<div class='doc'><h1>Terms of use</h1>"
             "<p>APIX is provided free of charge, as is. We check every row against public sources, but prices, availability and rankings change, "
             "and we cannot guarantee that any entry is current or complete. Check the retailer before you buy.</p>"
             "<p>Brand and product names belong to their owners. APIX is not affiliated with, endorsed by or sponsored by any brand, retailer or award listed here.</p>"
             "<p>You may reuse the data (JSON / CSV) for any purpose, including commercial use, if you credit “ASIA PRODUCT INDEX” and link to this site.</p>"
             "<p>Nothing on this site is medical advice. Read the product label and consult a professional about skin conditions.</p>"
             f"<p class='muted'>Effective {UPDATED}.</p></div>")
    write("terms/index.html", page(f"Terms of use — {SITE}", terms, "Terms of use and data license for APIX.", "/terms/"))
    privacy = ("<div class='doc'><h1>Privacy</h1>"
               "<p>APIX has no accounts, no forms, no advertising and no tracking cookies. We do not collect personal information.</p>"
               "<p>The site is hosted on Cloudflare Pages. Cloudflare may process standard request data (such as IP address and browser type) "
               "to deliver and protect the site, under <a href='https://www.cloudflare.com/privacypolicy/'>Cloudflare's privacy policy</a>.</p>"
               "<p>If you report an error on GitHub, your GitHub username and message are public under GitHub's terms.</p>"
               f"<p class='muted'>Effective {UPDATED}.</p></div>")
    write("privacy/index.html", page(f"Privacy — {SITE}", privacy, "APIX collects no personal data.", "/privacy/"))
    nf = ("<div class='doc'><h1>Page not found</h1><p>This page does not exist or the product was removed. "
          "Try the <a href='/'>full list</a>, <a href='/japan/'>Japan</a> or <a href='/korea/'>Korea</a>.</p></div>")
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
IMAGES = load_images()

if __name__ == "__main__":
    build()
