# APIX v51: separate CC BY regulatory reference, no product promotion
import json, hashlib, pathlib, urllib.request, datetime
BASE="https://kbeautyfacts.com/data/"
OUT=pathlib.Path("data/external-ccby/kbeautyfacts")
def run():
    staged={}
    for name,key in [("ingredients","filters"),("preservatives","preservatives")]:
        url=BASE+name+".json"
        with urllib.request.urlopen(url,timeout=25) as r:
            raw=r.read(2_000_001)
        if len(raw)>2_000_000: raise ValueError("size limit")
        d=json.loads(raw)
        if d.get("license")!="https://creativecommons.org/licenses/by/4.0/" or d.get("publisher")!="K-Beauty Facts": raise ValueError("rights changed")
        rows=d[key]
        if not isinstance(rows,list) or len(rows)!=d["count"]: raise ValueError("count mismatch")
        staged[name]=(raw,{"url":url,"count":len(rows),"sha256":hashlib.sha256(raw).hexdigest(),"last_checked":d.get("last_checked")})
    OUT.mkdir(parents=True,exist_ok=True)
    for name,(raw,meta) in staged.items(): (OUT/(name+".json")).write_bytes(raw)
    (OUT/"manifest.json").write_text(json.dumps({"attribution":"K-Beauty Facts","source":BASE,"license":"https://creativecommons.org/licenses/by/4.0/","retrieved":datetime.datetime.now(datetime.timezone.utc).isoformat(),"files":{k:v[1] for k,v in staged.items()},"scope":"regulatory reference only; not product compliance; preserve nulls and conditions; no product count added","changes":"none to source files"},indent=2),encoding="utf-8")
if __name__=="__main__": run()
