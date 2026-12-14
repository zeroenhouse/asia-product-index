"""Offline ODbL candidate importer. No network, no paid services.
Input must be an authorized CompoAtlas/Open Beauty Facts CSV export.
Output is a separate candidate database, never the proprietary master.
"""
import argparse, csv, json, re, unicodedata, hashlib
from pathlib import Path

def gtin(value):
    s = value.strip()
    if not re.fullmatch(r'[0-9]{8}|[0-9]{12}|[0-9]{13}|[0-9]{14}', s):
        return None
    if (sum(int(c)*(3 if i%2==0 else 1) for i,c in enumerate(reversed(s[:-1])))+int(s[-1]))%10:
        return None
    return s.zfill(14)

def normalize(path, code_col, name_col, brand_col, delimiter):
    rows, conflicts, rejected = {}, [], 0
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader=csv.DictReader(f, delimiter=delimiter)
        if not {code_col,name_col,brand_col} <= set(reader.fieldnames or []):
            raise ValueError('Explicit column mapping does not match input')
        for row in reader:
            code=gtin(row.get(code_col) or '')
            name=unicodedata.normalize('NFC',row.get(name_col) or '').strip()
            brand=unicodedata.normalize('NFC',row.get(brand_col) or '').strip()
            if not code or not name:
                rejected+=1
                continue
            item={'gtin14':code,'name':name,'brand':brand,'brand_origin':None,'verification':'unverified'}
            if code in rows and rows[code]!=item:
                conflicts.append(code)
            else:
                rows[code]=item
    for code in set(conflicts):
        rows.pop(code,None)
    return {'records':list(rows.values()),'conflicting_gtins':sorted(set(conflicts)),'rejected_rows':rejected}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--source',required=True,choices=['compoatlas','obf'])
    p.add_argument('--code-col',required=True)
    p.add_argument('--name-col',required=True)
    p.add_argument('--brand-col',required=True)
    p.add_argument('--delimiter',default=',')
    a=p.parse_args()
    if a.output.exists() or a.output.resolve()==a.input.resolve():
        p.error('Output must be a new file')
    result=normalize(a.input,a.code_col,a.name_col,a.brand_col,a.delimiter)
    h=hashlib.sha256()
    with a.input.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''): h.update(chunk)
    result.update({'license':'ODbL-1.0','license_url':'https://opendatacommons.org/licenses/odbl/1-0/','attribution':'Open Beauty Facts and its contributors','source':{'compoatlas':'https://compoatlas.com/donnees/cosmetiques-produits.csv','obf':'https://fr.openbeautyfacts.org/data/fr.openbeautyfacts.org.products.csv'}[a.source],'sha256':h.hexdigest(),'modifications':'GTIN normalization, field selection, duplicate and conflict filtering','publication_status':'quarantine_pending_rights_and_origin_review'})
    with a.output.open('x',encoding='utf-8') as f: json.dump(result,f,ensure_ascii=False,indent=2)
if __name__=='__main__': main()
