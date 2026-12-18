#!/usr/bin/env python3
"""Stage K-Beauty Manufacturers labels locally; never modify the master. Export current main:data/products.csv explicitly."""
import argparse,csv,json,unicodedata,re,hashlib
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urlsplit
URL="https://kbeautymanufacturers.com/data/olive_young_maker_labels.csv"
SOURCE="https://kbeautymanufacturers.com/data/"
def norm(s):
    return re.sub(r'[^\w]+','',unicodedata.normalize('NFKC',s).casefold())
def keyurl(s):
    p=urlsplit(s.strip())
    return (p.netloc.lower(),p.path.rstrip('/'),p.query)
def run(raw,master):
    import io
    reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
    required={'brand','product','olive_young_url','checked','manufacturer_korean_name'}
    if not required.issubset(reader.fieldnames or []): raise ValueError('Unexpected CSV schema')
    keys={(norm(r['brand']),norm(r.get(k,''))) for r in master for k in ('product_name_en','product_name_local') if r.get(k,'') not in ('','unverified')}
    urls={keyurl(r[k]) for r in master for k in ('source_url_1','source_url_2') if r.get(k,'').startswith('https://')}
    seen=set(); rows=[]; counts={'input':0,'duplicate_source':0,'master_match':0,'invalid':0}
    for r in reader:
        counts['input']+=1
        b,p,u=r['brand'],r['product'],r['olive_young_url']
        if None in r or any(v is None for v in r.values()) or not b or not p or urlsplit(u).scheme!='https' or not (urlsplit(u).hostname or '').endswith('.oliveyoung.co.kr') and urlsplit(u).hostname!='oliveyoung.co.kr':
            counts['invalid']+=1;continue
        k=keyurl(u)
        if k in seen: counts['duplicate_source']+=1;continue
        seen.add(k)
        match=k in urls or (norm(b),norm(p)) in keys
        counts['master_match']+=int(match)
        rows.append(dict(brand=b,product_name_local=p,source_url=u,source_checked=r['checked'],manufacturer=r['manufacturer_korean_name'],brand_country='unverified',price='unverified',trend='unverified',master_match=match,publication_allowed=False,license_scope='CC BY 4.0 compilation only; underlying rights pending',attribution=SOURCE))
    return {'sha256':hashlib.sha256(raw).hexdigest(),'counts':counts,'candidates':rows,'publish':False}
def main():
    a=argparse.ArgumentParser();a.add_argument('--input',type=Path);a.add_argument('--master',type=Path,required=True);a.add_argument('--expected-master-blob',required=True,help='Current main:data/products.csv Git blob SHA, obtained independently');a.add_argument('--out',type=Path,required=True);args=a.parse_args()
    if args.input: raw=args.input.read_bytes()
    else:
        with urlopen(Request(URL,headers={'User-Agent':'APIX research importer/1.0'}),timeout=30) as f: raw=f.read(10_000_001)
    if len(raw)>10_000_000: raise ValueError('Input too large')
    master_raw=args.master.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(master_raw)).encode('ascii')+b'\0'+master_raw).hexdigest()
    if blob != args.expected_master_blob.lower(): raise ValueError('Master blob SHA mismatch; export current main:data/products.csv')
    import io
    reader=csv.DictReader(io.StringIO(master_raw.decode('utf-8-sig')))
    required={'id','brand','product_name_en','product_name_local','source_url_1','source_url_2'}
    if not required.issubset(reader.fieldnames or []): raise ValueError('Unexpected master schema')
    master=list(reader)
    if len(master)<778: raise ValueError('Master is older than the 2026-12-18 baseline; export current main:data/products.csv')
    if any(None in r or any(v is None for v in r.values()) or not r['id'] for r in master): raise ValueError('Invalid master row')
    if len({r['id'] for r in master})!=len(master): raise ValueError('Duplicate master IDs')
    result=run(raw,master)
    result['master_sha256']=hashlib.sha256(master_raw).hexdigest()
    result['master_count']=len(master)
    result['master_blob_sha']=blob
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':main()
