#!/usr/bin/env python3
"""Download CC BY 4.0 regulatory data to a separate local directory. Never publish."""
import argparse, hashlib, json, datetime
from pathlib import Path
from urllib.request import urlopen, Request
BASE="https://kbeautyfacts.com/data/"
FILES=("ingredients.json","preservatives.json","sources.json")
def validate(name, raw):
    obj=json.loads(raw)
    if not isinstance(obj,(list,dict)) or not obj:
        raise ValueError("Empty or unexpected JSON: "+name)
    return obj
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.out.exists(): raise ValueError("Use a new snapshot directory")
    data={}
    for name in FILES:
        with urlopen(Request(BASE+name,headers={"User-Agent":"APIX research/1.0"}),timeout=30) as f:
            raw=f.read(5_000_001)
        if len(raw)>5_000_000: raise ValueError("Size limit exceeded")
        obj=validate(name,raw)
        data[name]=(raw, len(obj) if isinstance(obj,list) else None)
    a.out.mkdir(parents=True)
    manifest={"retrieved_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"license":"CC-BY-4.0","license_url":"https://creativecommons.org/licenses/by/4.0/","attribution":"K-Beauty Facts","source":BASE,"publication_allowed":False,"purpose":"regulatory reference, not product records","files":{}}
    for name,(raw,count) in data.items():
        (a.out/name).write_bytes(raw)
        manifest["files"][name]={"url":BASE+name,"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"array_count":count}
    (a.out/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
if __name__=="__main__": main()
