"""Check every source URL in data/products.csv.

Only a hard "gone" answer (404 / 410) or a dead host counts as broken.
Retail sites often answer bots with 403 / 429 / 503; those are reported as
"blocked" and do not fail the run.
Usage: python scripts/check_links.py   (writes docs/LINKS.md, exit 1 if broken)
"""
import csv
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; APIX-linkcheck/1.0; +https://asia-product-index.pages.dev/about/)"


def check(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return url, r.status, "ok"
    except urllib.error.HTTPError as e:
        # Amazon answers automated requests with 404 even for live pages, so its 404 is not trusted.
        if e.code in (404, 410) and "amazon.com" not in url:
            return url, e.code, "broken"
        return url, e.code, "blocked"
    except Exception as e:  # DNS failure, timeout, TLS
        return url, 0, f"error: {type(e).__name__}"


def main():
    with open(ROOT / "data" / "products.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    urls = {}
    for r in rows:
        for col in ("source_url_1", "source_url_2"):
            u = r[col]
            if u.startswith("http"):
                urls.setdefault(u, []).append(r["id"])
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(check, urls))
    broken = [x for x in results if x[2] == "broken"]
    errors = [x for x in results if x[2].startswith("error")]
    blocked = [x for x in results if x[2] == "blocked"]
    lines = [f"# リンクチェック（{date.today()}）", "",
             f"- 確認したURL：{len(results)}",
             f"- 正常：{len(results) - len(broken) - len(errors) - len(blocked)}",
             f"- リンク切れ（404/410）：{len(broken)}",
             f"- 接続できない：{len(errors)}",
             f"- サイトが自動アクセスを拒否（403など。リンク切れではない）：{len(blocked)}", ""]
    for title, items in (("リンク切れ", broken), ("接続できない", errors)):
        if items:
            lines += [f"## {title}", ""] + [f"- {', '.join(urls[u])}: {u} ({s} {k})" for u, s, k in items] + [""]
    (ROOT / "docs" / "LINKS.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
