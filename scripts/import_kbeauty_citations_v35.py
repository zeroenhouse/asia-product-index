"""Fetch citation metadata only; no third-party text, prices, images or reviews.
Source: AI Commerce, K-Beauty AI Citation Dataset (2026), CC BY 4.0.
Run manually with Python 3; no paid API or dependencies.
"""
import csv, io, json, hashlib, urllib.request
from pathlib import Path
from urllib.parse import urlsplit
SOURCE = "https://huggingface.co/datasets/k-master/k-beauty-ai-citation-dataset/resolve/main/entity_references.tsv"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
def normalize(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter="\t")
    if not {"slug", "url"}.issubset(reader.fieldnames or []):
        raise ValueError("Unexpected schema")
    rows = {}
    for row in reader:
        slug, url = row["slug"].strip(), row["url"].strip()
        if not slug or urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
            continue
        rows[(slug,url)] = {"slug":slug,"url":url}
    return [rows[k] for k in sorted(rows)]
def main():
    with urllib.request.urlopen(SOURCE, timeout=30) as response:
        raw = response.read(2_000_001)
    if len(raw)>2_000_000:
        raise ValueError("Size limit exceeded")
    rows=normalize(raw)
    if not rows:
        raise ValueError("Empty import")
    output={"source":SOURCE,"attribution":"AI Commerce (2026), K-Beauty AI Citation Dataset, https://kbeautyanswers.com/dataset/","license":LICENSE,"changes":"Retained slug and URL only; exact pair deduplication; sorted.","sha256":hashlib.sha256(raw).hexdigest(),"count":len(rows),"product_count":0,"publish":False,"references":rows}
    path=Path("data/cc-by/kbeauty/citation-index-v35.json")
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
