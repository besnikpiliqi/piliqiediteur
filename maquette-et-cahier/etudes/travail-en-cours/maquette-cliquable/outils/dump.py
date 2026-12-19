import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils")
import re,sys,json
from bs4 import BeautifulSoup
from meta import *
S=sources(); G=gallery()
def ctx(el):
    for p in el.parents:
        c=p.get('class') or []
        if p.name=='aside' and 'annotation' in c: return 'note'
        if p.name=='nav' and 'side' in c: return 'side'
        if p.name=='header' and 'top' in c: return 'top'
    return 'main'
def label(el):
    t=el.get_text(' ',strip=True)
    return t or el.get('aria-label') or el.get('title') or ''
out={}
for n in G:
    kind,path=S[n]
    soup=BeautifulSoup(open(path,encoding='utf8').read(),'html.parser')
    rows=[]
    for el in soup.find_all(lambda e:e.name in('button','a') or e.has_attr('data-a')):
        c=ctx(el)
        if c=='note': continue
        rows.append((c,el.name,el.get('data-a'),el.get('data-r'),el.get('href'),label(el)[:70],el.get('data-id'), (el.get('class') or [])))
    out[n]=rows
json.dump(out,open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/dump.json','w'),ensure_ascii=False)
if len(sys.argv)>1:
    for n in G:
        if sys.argv[1] in n:
            print('=====',n,S[n][0],G[n]['title'])
            for r in out[n]:
                if r[0]=='main' or sys.argv[2:]==['all']: print('  ',r[0],r[1],r[2],r[3],r[4],'|',r[5])
