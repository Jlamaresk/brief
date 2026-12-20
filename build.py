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
# --- Contrôles automatiques supplémentaires ---
errs=[]
LAB=['CAC 40','S&P 500','Nasdaq','Dow Jones','Brent','Or (once)','Bitcoin','Ether']
if [f.get('l') for f in new['figs']]!=LAB: errs.append('figs : il faut exactement ces 8 libellés, dans cet ordre : '+', '.join(LAB))
for f in new['figs']:
    if not re.search(r'\d',str(f.get('v',''))): errs.append(f"figs {f.get('l')} : valeur manquante")
    if not re.match(r'^[+\-−]\s?\d',str(f.get('c','')).strip()): errs.append(f"figs {f.get('l')} : variation sans signe (+ ou -)")
allt=[new['lead'].get('title','')]+[x.get('title','') for k in ['monde','france','eco','tech','science','culture','sport','agenda'] for x in new[k]]
for e in new['essentiel']:
    if e['ref']!='lead' and not any(e['ref'] in t for t in allt): errs.append(f"essentiel : la ref « {e['ref']} » ne correspond à aucun titre")
def srcs(x,where):
    for s_ in x.get('src',[]) or []:
        if not str(s_.get('u','')).startswith('http'): errs.append(f"{where} : source sans lien valide")
for k in ['monde','france','eco','tech','science','culture','sport']:
    for x in new[k]:
        srcs(x,f"{k} « {x.get('title','')[:40]} »")
        if k!='sport' and not x.get('src'): errs.append(f"{k} « {x.get('title','')[:40]} » : aucune source")
titles=[t.strip().lower() for t in allt]
d=[t for t in set(titles) if titles.count(t)>1]
if d: errs.append('titres en double : '+' | '.join(d))
if len(new['monde'])<5: errs.append('monde : moins de 5 infos, vérifie qu\'aucun événement majeur ne manque')
if len(new['tech'])<6: errs.append("tech : il faut au moins 6 fiches (2 IA, 1 crypto, 1 tech, 1 startup, 1 libre + l'Outil IA du jour)")
if not any('outil ia du jour' in str(x.get('tag','')).lower() for x in new['tech']): errs.append("tech : la fiche « 🛠️ Outil IA du jour » manque")
for x in new['monde']:
    gg=x.get('geo')
    if not (isinstance(gg,list) and len(gg)==2 and all(isinstance(v,(int,float)) for v in gg) and -90<=gg[0]<=90 and -180<=gg[1]<=180):
        errs.append(f"monde « {x.get('title','')[:40]} » : champ geo [latitude, longitude] manquant ou invalide")
for sec in REQ[5:]:
    for x in new.get(sec,[]):
        sd=x.get('sondage')
        if sd is None: continue
        if sec!='france' and 'présidentielle' not in (x.get('title','')+x.get('text','')).lower(): errs.append(f"{sec} « {x.get('title','')[:40]} » : un sondage ne va que dans une fiche sur la présidentielle")
        rows=sd.get('rows') if isinstance(sd,dict) else None
        if not (isinstance(rows,list) and len(rows)>=5 and all(isinstance(r,list) and len(r)==3 and isinstance(r[2],(int,float)) for r in rows)): errs.append(f"sondage « {x.get('title','')[:40]} » : il faut tous les candidats au format [nom, parti, score]")
        elif not 90<=sum(r[2] for r in rows)<=101: errs.append(f"sondage « {x.get('title','')[:40]} » : les scores font {sum(r[2] for r in rows)} %, il manque des candidats ?")
        if not (isinstance(sd,dict) and sd.get('inst') and sd.get('date') and str((sd.get('src') or {}).get('u','')).startswith('http')): errs.append(f"sondage « {x.get('title','')[:40]} » : institut, date ou source manquant")
SPORTS=['Foot','Basket','F1','Tennis']
tags={x.get('tag') for x in new['sport']}
abs_=new.get('sportAbsent') or {}
for t in SPORTS:
    if t not in tags and not str(abs_.get(t,'')).strip():
        errs.append(f"sport : pas de fiche {t}. Ajoute-la, ou explique son absence dans sportAbsent (ex. \"{t}\": \"pas de match ce week-end\")")
sem=new.get('semaine')
if sem and str(new.get('date','')).lower().startswith('dimanche'):
    for it in sem.get('items',[]):
        if not it.get('src'): errs.append(f"semaine « {it.get('t','')[:40]} » : chaque item doit avoir ses sources (champ src)")
        srcs(it,f"semaine « {it.get('t','')[:40]} »")
if not any('mème du jour' in str(x.get('tag','')).lower() for x in new['culture']): errs.append("culture : la fiche « 😂 Mème du jour » manque")
for x in new['culture']:
    if 'mème du jour' not in str(x.get('tag','')).lower(): continue
    im=x.get('img') or {}
    u=str(im.get('u','')) if isinstance(im,dict) else ''
    if not re.match(r'^memes/\d{4}-\d{2}-\d{2}\.jpg$',u): errs.append("culture « Mème du jour » : img.u doit être memes/AAAA-MM-JJ.jpg, une image copiée dans le dépôt (voir GUIDE)")
    elif not os.path.isfile(os.path.join(D,u)): errs.append(f"culture « Mème du jour » : le fichier {u} n'existe pas dans le dépôt")
    elif os.path.getsize(os.path.join(D,u))<5000: errs.append(f"culture « Mème du jour » : {u} est trop petit pour être une vraie image")
new.pop('sportAbsent',None)
if errs: sys.exit('Contrôles échoués :\n- '+'\n- '.join(errs))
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
    if k<0: return date
    import datetime
    y=re.search(r'(\d{4})',date); y=int(y.group(1)) if y else 2026
    dt=datetime.date(y,k+1,int(m.group(1)))-datetime.timedelta(days=1)  # cours de la veille
    return ('1er' if dt.day==1 else str(dt.day))+' '+MOIS[dt.month-1]
def num(v):
    try: return float(re.sub(r'[\s\u00a0\u202f$€%]','',str(v)).replace(',','.'))
    except Exception: return None
prev={}
try:
    for f in old.get('figs',[]): prev[f['l']]=f
except Exception: pass
for f in new.get('figs',[]):
    f.pop('hn',None); f.pop('h',None)
    h=list(prev.get(f['l'],{}).get('h') or [])
    v=num(f.get('v'))
    if v is not None and (not h or abs(h[-1][1]-v)>1e-9): h.append([lab(new['date']),v])
    f['h']=h[-25:]
if not str(new.get('date','')).lower().startswith('dimanche'): new.pop('semaine',None)
arch.pop(new['date'],None)
arch=dict(list(arch.items())[:30])
t=open(os.path.join(D,'template.html')).read()
out=t.replace('__BRIEF_DATA__',enc(new),1).replace('__BRIEF_ARCHIVE__',enc(arch),1)
open(os.path.join(D,'index.html'),'w').write(out)
print('OK',new['date'],'| archives :',len(arch),'| items :',sum(len(new[k]) for k in REQ[5:]))
