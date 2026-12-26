"""Relève, dans les écrans des dossiers, les menus de côté : libellé -> icône, groupe et ordre. Écrit menus.json"""
import re,csv,json,html,collections
from concurrent.futures import ProcessPoolExecutor
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lit(p):
    s=open(E+p,encoding='utf-8',errors='replace').read(); sp=re.search(r'data-sp="(\w+)"',s); m=re.search(r'<nav[^>]*class="side[^"]*"[^>]*>(.*?)</nav>',s,re.S) or re.search(r'<nav[^>]*id="side"[^>]*>(.*?)</nav>',s,re.S)
    if not m: return None
    g='';o=[]
    for x in re.finditer(r'<div class="ng"[^>]*>(.*?)</div>|<(?:button|a)[^>]*class="ni[^"]*"[^>]*>\s*(<svg.*?</svg>)?\s*<span class="nl">(.*?)</span>',m.group(1),re.S):
        if x.group(1) is not None: g=html.unescape(re.sub('<[^>]+>','',x.group(1))).strip()
        else: o.append((g,html.unescape(re.sub('<[^>]+>','',x.group(3))).strip(),x.group(2) or ''))
    return sp.group(1) if sp else '?',tuple(o),p
if __name__=='__main__':
    L=[(r['dossier'],r['chemin']) for r in csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t') if r['dossier'] in('etablissement','societe')]
    R={'etablissement':collections.OrderedDict(),'societe':collections.OrderedDict()}; plus={}
    with ProcessPoolExecutor() as ex:
        for (d,_),x in zip(L,ex.map(lit,[p for _,p in L],chunksize=30)):
            if not x: continue
            for g,l,s in x[1]: R[d].setdefault(l,[collections.Counter(),s,0]); R[d][l][0][g]+=1; R[d][l][2]+=1
            if len(x[1])>len(plus.get(d,((),''))[0]): plus[d]=(x[1],x[2])
    json.dump({d:{l:{'g':v[0].most_common(1)[0][0],'svg':v[1],'n':v[2]} for l,v in m.items()} for d,m in R.items()},open('/tmp/claude-0/s/776445562285/scratchpad/aide-logiciel/menus.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    for d in R: print('##',d,plus[d][1],len(plus[d][0])); print(' ; '.join(f'{g}/{l}' for g,l,_ in plus[d][0])); print('  autres :',' ; '.join(f'{v[0].most_common(1)[0][0]}/{l}({v[2]})' for l,v in R[d].items() if l not in [y for _,y,_ in plus[d][0]]))
