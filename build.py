#!/usr/bin/env python3
"""Construit index.html à partir de template.html + une nouvelle édition JSON.
Usage : python3 build.py edition.json
L'édition actuellement en ligne passe automatiquement dans les archives (30 dernières conservées)."""
import json,re,sys,os
D=os.path.dirname(os.path.abspath(__file__))
REQ=['date','period','lead','figs','essentiel','monde','france','eco','tech','science','culture','sport','agenda']
def enc(o): return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
new=json.load(open(sys.argv[1]))
miss=[k for k in REQ if k not in new]
if miss: sys.exit('Champs manquants : '+', '.join(miss))
for k in ['monde','france','eco','tech','science','culture']:
    for i,x in enumerate(new[k]):
        for f in ['tag','title','text','ctx','impact','why','src']:
            if not x.get(f): sys.exit(f'{k}[{i}] : champ "{f}" manquant')
for i,x in enumerate(new['sport']):
    for f in ['tag','title','text','impact','blocks','next','src']:
        if f not in x: sys.exit(f'sport[{i}] : champ "{f}" manquant')
for e in new['essentiel']:
    if not e.get('t') or not e.get('ref'): sys.exit('essentiel : chaque point doit avoir t et ref')
cur=open(os.path.join(D,'index.html')).read()
arch={}
m=re.search(r'<script id="brief-archive" type="application/json">(.*?)</script>',cur,re.S)
if m:
    try: arch=json.loads(m.group(1))
    except Exception: arch={}
old={}
m=re.search(r'<script id="brief-data" type="application/json">(.*?)</script>',cur,re.S)
if m:
    try:
        old=json.loads(m.group(1))
        if old.get('date') and old['date']!=new['date']: arch={old['date']:old,**{k:v for k,v in arch.items() if k!=old['date']}}
    except Exception: pass
# Historique des chiffres clés : un point par édition, sur environ un mois glissant
MOIS=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']
def lab(date):
    m=re.search(r'(\d{1,2})(?:er)?\s+([a-zéû]+)',date.lower())
    if not m: return date
    full=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
    k=full.index(m.group(2)) if m.group(2) in full else -1
    return (('1er' if m.group(1)=='1' else m.group(1))+' '+MOIS[k]) if k>=0 else date
def num(v):
    try: return float(re.sub(r'[\s\u00a0\u202f$€%]','',str(v)).replace(',','.'))
    except Exception: return None
prev={}
try:
    for f in old.get('figs',[]): prev[f['l']]=f
except Exception: pass
for f in new.get('figs',[]):
    if f.get('h'): continue
    h=list(prev.get(f['l'],{}).get('h') or [])
    v=num(f.get('v'))
    if v is not None and (not h or abs(h[-1][1]-v)>1e-9): h.append([lab(new['date']),v])
    f['h']=h[-25:]
arch.pop(new['date'],None)
arch=dict(list(arch.items())[:30])
t=open(os.path.join(D,'template.html')).read()
out=t.replace('__BRIEF_DATA__',enc(new),1).replace('__BRIEF_ARCHIVE__',enc(arch),1)
open(os.path.join(D,'index.html'),'w').write(out)
print('OK',new['date'],'| archives :',len(arch),'| items :',sum(len(new[k]) for k in REQ[5:]))
