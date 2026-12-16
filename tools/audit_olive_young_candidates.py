#!/usr/bin/env python3
"""Offline candidate audit. Never modifies product master or publishes external rows."""
import argparse,csv,json,re,unicodedata,hashlib
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFKC',s or '').casefold() if c.isalnum())
def oy(s):
    u=urlsplit(s or '')
    if u.hostname not in ('oliveyoung.co.kr','www.oliveyoung.co.kr','m.oliveyoung.co.kr'): return ''
    return (parse_qs(u.query).get('goodsNo') or [''])[0]
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def audit(master, rows):
    names={}; urls={}
    for r in master:
        if r.get('country')!='KR': continue
        for k in ('product_name_local','product_name_en'):
            if norm(r.get(k)) not in ('','unverified','unknown') and norm(r.get('brand')): names.setdefault((norm(r.get('brand')),norm(r.get(k))),set()).add(r['id'])
        for k in ('source_url_1','source_url_2'):
            if oy(r.get(k)): urls.setdefault(oy(r.get(k)),set()).add(r['id'])
    seen=set(); out=[]
    for r in rows:
        name=norm(r.get('product')); url=oy(r.get('olive_young_url'))
        key=(norm(r.get('brand')),name,url)
        if not name and not url: continue
        if key in seen: continue
        seen.add(key)
        brand_keys={norm(r.get('brand')),norm(r.get('brand_en'))}-{'' ,'unverified','unknown'}
        ids=set().union(*(names.get((b,name),set()) for b in brand_keys)) | urls.get(url,set())
        bundle=bool(re.search(r'기획|증정|세트|리필|\+|[0-9]+\s*종',r.get('product','')))
        out.append({'source_url':r.get('olive_young_url'),'candidate_key':hashlib.sha256(repr(key).encode()).hexdigest(),'matched_ids':sorted(ids),'status':'review_match' if ids else 'review_bundle' if bundle else 'review_new_candidate','rights':'source_rights_pending','publish':False})
    return out
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--master',required=True);p.add_argument('--labels',required=True);p.add_argument('--out',required=True)
    a=p.parse_args(); rows=read(a.labels); master=read(a.master)
    if not rows or not {'product','brand','olive_young_url'} <= rows[0].keys(): p.error('Invalid labels CSV')
    if not master or not {'id','country','product_name_local'} <= master[0].keys(): p.error('Invalid master CSV')
    out=audit(master,rows)
    report={'source':'https://kbeautymanufacturers.com/data/','download':'https://kbeautymanufacturers.com/data/olive_young_maker_labels.csv','license':'CC BY 4.0 compilation only; original source rights pending','input_sha256':hashlib.sha256(Path(a.labels).read_bytes()).hexdigest(),'input_rows':len(rows),'unique_candidate_rows':len(out),'duplicate_or_empty_rows':len(rows)-len(out),'counts':{s:sum(r['status']==s for r in out) for s in ('review_match','review_bundle','review_new_candidate')},'rows':out}
    Path(a.out).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__': main()
