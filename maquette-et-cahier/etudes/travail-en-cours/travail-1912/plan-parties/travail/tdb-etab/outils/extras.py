import re, json
from html.parser import HTMLParser
J=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/parties/etablissement/tableau-de-bord.ecrans.json'))
BASE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.items=[]; s.skip=0
    def handle_starttag(s,t,a):
        d=dict(a)
        if t in ('script','style'): s.skip+=1
        if t in ('button','a','select') or 'data-a' in d:
            s.stack.append([t,d,[]])
    def handle_endtag(s,t):
        if t in ('script','style'): s.skip-=1
        if s.stack and s.stack[-1][0]==t:
            tg,d,txt=s.stack.pop()
            lab=re.sub(r'\s+',' ',''.join(txt)).strip()
            s.items.append((tg,d,lab))
            if s.stack: s.stack[-1][2].extend(txt)
    def handle_data(s,x):
        if not s.skip and s.stack: s.stack[-1][2].append(x)
NAV={'ni','ni on','fi-ten','ib ham','ib bell','who','srch'}
def norm(x): return re.sub(r'\s+','',x)
out={}
for e in J['ecrans']:
    labs=set(norm(b['libelle']) for b in e['boutons'])
    ex={}
    for p in e['pages']:
        s=open(BASE+p['chemin'],encoding='utf-8').read(); s=s[s.find('<body'):]
        pp=P(); pp.feed(s)
        for tg,d,lab in pp.items:
            cl=d.get('class','')
            if cl in NAV: continue
            if 'ni' in cl.split() or 'fi-ten' in cl: continue
            L=lab or d.get('aria-label','') or '(sans libellé)'
            if norm(L) in labs: continue
            if tg=='select' and norm(d.get('aria-label','')) in labs: continue
            if re.match(r'^(TK|FAC|AV|ACH|DEV|RET)-',L): k='n° d’un document de la liste'
            elif 'fi-lk' in cl and L not in ('Toutes les factures','Les caisses','Produits en stock bas','Voir les avoirs'): k='nom d’un produit de la liste'
            elif d.get('data-a')=='dbfilt': k=re.sub(r'\d+$','',L)+' N (filtre)'
            else: k=L
            ex[k]=ex.get(k,0)+1
    out[e['code']]=ex
json.dump(out,open('extras.json','w'),ensure_ascii=False,indent=0)
tot=0
for c,ex in out.items():
    if ex: print(c, '; '.join(f'{k}×{v}' for k,v in sorted(ex.items()))); tot+=sum(ex.values())
print('total',tot)
