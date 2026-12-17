"""Offline importer for EduDevCommons/global-cosmetics CSV.
No network, no paid services, no publication or independent master mutation.
Source: https://huggingface.co/datasets/EduDevCommons/global-cosmetics
Attribution: Open Beauty Facts contributors; ODbL 1.0.
"""
import csv, json, hashlib, argparse, pathlib, re, unicodedata
from collections import Counter
SOURCE = "https://huggingface.co/datasets/EduDevCommons/global-cosmetics"
def norm(s):
    return unicodedata.normalize("NFKC", s or "").strip()
def gtin(s):
    s = norm(s)
    if not re.fullmatch(r"[0-9]{8}|[0-9]{12,14}", s): return None
    if len(s) not in (8,12,13,14): return None
    if (sum(int(c)*(3 if i%2==0 else 1) for i,c in enumerate(reversed(s[:-1])))+int(s[-1]))%10: return None
    return s.zfill(14)
def run(src, out):
    src, out = pathlib.Path(src), pathlib.Path(out)
    if out.exists(): raise FileExistsError(out)
    counts=Counter(); groups={}
    with src.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        required={"code","product_name","brands","origins_tags","countries_tags"}
        if not required.issubset(reader.fieldnames or []): raise ValueError("Unexpected schema")
        for row in reader:
            counts["input"]+=1
            key=gtin(row["code"])
            if not key or not norm(row["product_name"]):
                counts["invalid_identity"]+=1; continue
            tags=set(norm(row["origins_tags"]).lower().split(","))
            tags={x.strip() for x in tags}
            origins=sorted(tags & {"en:japan","en:south-korea","en:republic-of-korea"})
            if not origins: counts["no_target_origin_tag"]+=1; continue
            record={"gtin":key,"name":norm(row["product_name"]),"brand":norm(row["brands"]),"origin_tags":origins,"market_tags":norm(row["countries_tags"]),"quantity":norm(row.get("quantity")),"source":SOURCE,"license":"ODbL-1.0","origin_verified":False,"publish":False}
            if key in groups: counts["duplicate_rows"]+=1
            if record not in groups.setdefault(key,[]): groups[key].append(record)
    records=[]; conflicts=[]
    for key, variants in sorted(groups.items()):
        if len(variants)>1: conflicts.append({"gtin":key,"variants":variants})
        else: records.append(variants[0])
    counts["candidate_records"]=len(records); counts["conflicting_gtins"]=len(conflicts)
    result={"attribution":"Open Beauty Facts contributors; EduDevCommons snapshot","license_url":"https://opendatacommons.org/licenses/odbl/1-0/","source_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),"counts":dict(counts),"publish":False,"records":records,"conflicts":conflicts}
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("x",encoding="utf-8") as f: json.dump(result,f,ensure_ascii=False,indent=2)
    return result["counts"]
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv"); p.add_argument("output",help="Separate ODbL staging JSON path")
    a=p.parse_args(); print(run(a.csv,a.output))
