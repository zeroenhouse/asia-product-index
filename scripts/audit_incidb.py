"""APIX INCIDB free sample audit. Offline, standard library only.
Usage: python scripts/audit_incidb.py sample.zip data/odbl/openbeautyfacts/products.jsonl output_dir
No publication or network requests. ODbL derivative outputs only.
"""
import csv, io, json, zipfile, sys, hashlib
from pathlib import Path
from collections import Counter

def gtin(value):
    s = str(value or '').strip()
    if len(s) not in (8,12,13,14) or not s.isascii() or not s.isdigit() or not int(s):
        return None
    if (sum(int(c)*(3 if i%2==0 else 1) for i,c in enumerate(reversed(s[:-1])))+int(s[-1]))%10:
        return None
    return s.zfill(14)

def main():
    archive, existing, output = map(Path,sys.argv[1:])
    out = output
    out.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(archive) as z:
        def table(name):
            files=[i for i in z.infolist() if Path(i.filename).name in (name+'.csv',name+'_sample.csv')]
            if len(files)!=1 or files[0].file_size>50_000_000:
                raise ValueError('Missing, ambiguous or oversized table: '+name)
            with z.open(files[0]) as f:
                return list(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'),delimiter='|'))
        products=table('products')
        brands={r['brand_id']:r['name'] for r in table('brands')}
        links=Counter(r['product_id'] for r in table('product_ingredients'))
    old= {}
    with existing.open(encoding='utf-8') as f:
        for line in f:
            r=json.loads(line)
            g=gtin(r.get('gtin'))
            if g: old.setdefault(g,[]).append(r)
    counts=Counter()
    sample_keys=Counter(gtin(r['barcode_ean']) for r in products)
    rows=[]
    for r in products:
        g=gtin(r['barcode_ean'])
        brand=brands.get(r['brand_id'])
        matches=old.get(g,[]) if g else []
        status=('invalid_gtin' if not g else 'duplicate_sample_gtin' if sample_keys[g]>1 else 'ambiguous_existing' if len(matches)>1 else 'matched' if matches else 'unmatched')
        counts[status]+=1
        if status=='matched' and brand and not matches[0].get('brand'): counts['brand_fill_candidates']+=1
        rows.append(dict(source_id=r['product_id'],gtin=g,name=r['name'],brand=brand,ingredient_link_count=links[r['product_id']],status=status,source='INCIDB free sample / Open Beauty Facts',license='ODbL-1.0',public_eligible=False))
    assert sum(counts[k] for k in ('invalid_gtin','duplicate_sample_gtin','ambiguous_existing','matched','unmatched'))==len(products)
    (out/'audit.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
    (out/'audit.json').write_text(json.dumps(dict(sample_rows=len(products),counts=counts,archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),existing_sha256=hashlib.sha256(existing.read_bytes()).hexdigest(),public_eligible=False,source_url='https://github.com/INCIDB/cosmetics-skincare-inci-database',license='ODbL-1.0'),indent=2),encoding='utf-8')
if __name__=='__main__':
    main()
