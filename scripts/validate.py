"""APIX product CSV validator.

Usage: python scripts/validate.py data/products.csv
Exits 1 when any row has a blocking error.
"""
import csv
import re
import sys
from collections import Counter

COLUMNS = [
    "id", "country", "brand", "product_name_en", "product_name_local",
    "category", "price_local", "currency", "us_retailers", "trend_evidence",
    "source_url_1", "source_url_2", "checked_date",
]
CATEGORIES = {"skincare", "makeup", "haircare", "bodycare", "suncare", "device"}
CURRENCY = {"JP": "JPY", "KR": "KRW"}
URL_RE = re.compile(r"^https?://[^\s/]+\.[^\s]+$")
UNV = "unverified"
NOT_US = "Not sold in US"


def missing(r):
    """Unverified columns. A product confirmed as not sold in the US has no US page,
    so source_url_2 is not required for it."""
    skip = {"source_url_2"} if r.get("us_retailers", "").startswith(NOT_US) else set()
    return [c for c in COLUMNS if c not in skip and r.get(c) == UNV]


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        rows = list(reader)
    return header, rows


def validate(path):
    header, rows = load(path)
    errors, warnings = [], []
    if header != COLUMNS:
        errors.append(f"header mismatch: {header}")
    ids = Counter(r.get("id", "") for r in rows)
    names = Counter((r.get("brand", "").lower().strip(), r.get("product_name_en", "").lower().strip(), r.get("product_name_local", "").strip()) for r in rows)
    for i, r in enumerate(rows, start=2):
        rid = r.get("id", "")
        tag = f"line {i} ({rid})"
        if None in r:
            errors.append(f"{tag}: extra columns (unquoted comma?)")
        country = r.get("country", "")
        if country not in CURRENCY:
            errors.append(f"{tag}: country '{country}'")
        elif not re.fullmatch(rf"{country}-\d{{3}}", rid):
            errors.append(f"{tag}: id format")
        if ids[rid] > 1:
            errors.append(f"{tag}: duplicate id")
        if names[(r.get("brand", "").lower().strip(), r.get("product_name_en", "").lower().strip(), r.get("product_name_local", "").strip())] > 1:
            errors.append(f"{tag}: duplicate product")
        if r.get("category") not in CATEGORIES:
            errors.append(f"{tag}: category '{r.get('category')}'")
        if not r.get("brand") or r.get("brand") == UNV:
            errors.append(f"{tag}: brand missing")
        if r.get("product_name_en") == UNV and r.get("product_name_local") == UNV:
            errors.append(f"{tag}: no product name (en and local both unverified)")
        for col in COLUMNS:
            if r.get(col, "").strip() == "":
                errors.append(f"{tag}: {col} empty (use 'unverified')")
        price = r.get("price_local", "")
        if price != UNV and not re.fullmatch(r"\d+(\.\d+)?", price.replace(",", "")):
            errors.append(f"{tag}: price_local '{price}'")
        if country in CURRENCY and r.get("currency") not in (CURRENCY[country], UNV):
            warnings.append(f"{tag}: currency {r.get('currency')} for {country}")
        if not URL_RE.match(r.get("source_url_1", "")):
            errors.append(f"{tag}: source_url_1 invalid")
        u2 = r.get("source_url_2", "")
        if u2 != UNV and not URL_RE.match(u2):
            errors.append(f"{tag}: source_url_2 invalid")
        if missing(r):
            warnings.append(f"{tag}: has unverified fields: " + ",".join(missing(r)))
    by_country = Counter(r.get("country") for r in rows)
    fully = sum(1 for r in rows if not missing(r))
    return rows, errors, warnings, by_country, fully


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/products.csv"
    rows, errors, warnings, by_country, fully = validate(path)
    print(f"rows={len(rows)} by_country={dict(by_country)} fully_verified={fully} with_unverified={len(rows)-fully}")
    print(f"errors={len(errors)} warnings={len(warnings)}")
    for e in errors:
        print("ERROR", e)
    for w in warnings:
        print("WARN ", w)
    sys.exit(1 if errors else 0)
