"""Texte visible des écrans du dossier de chaque partie, sans le menu de côté ni l'en-tête : ecrans/<partie>.txt"""
import re,csv,os,sys,json,collections
from concurrent.futures import ProcessPoolExecutor
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; D=R+'aide-logiciel/ecrans/'
def txt(h):
    h=re.sub(r'<svg.*?</svg>','',h,flags=re.S); h=re.sub(r'<(style|script)\b.*?</\1>','',h,flags=re.S); h=re.sub(r'<aside\b.*?</aside>','',h,flags=re.S); h=re.sub(r'<nav\b.*?</nav>','',h,flags=re.S)
    h=re.sub(r'<(button|a)\b[^>]*>',' [',h); h=re.sub(r'</(button|a)>','] ',h); h=re.sub(r'<input\b[^>]*?placeholder="([^"]*)"[^>]*>',r' {\1} ',h)
    h=re.sub(r'</(div|p|li|tr|section|h\d|td|dt|dd|label|summary|th|option)>',' | ',h); h=re.sub(r'<[^>]+>',' ',h)
    import html; h=html.unescape(h); h=re.sub(r'\[\s*\]','',h); h=re.sub(r'\s+',' ',h); return re.sub(r'(\s*\|\s*)+',' | ',h).strip(' |')
def un(p):
    t=open(E+p,encoding='utf8',errors='replace').read(); i=t.find('<body'); return p,txt(t[i:])
if __name__=='__main__':
    L=list(csv.reader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t')); print(L[0],len(L))
    part={}
    for r in csv.DictReader(open(R+'plan-parties/outils/dossiers-ecrans/lus.tsv',encoding='utf-8'),delimiter='\t'): part[r['chemin']]=r['partie']
    pages=[(r[-1],part.get(r[-1])) for r in L[1:]]; print(collections.Counter((p or 'None').split('/')[0] for _,p in pages))
    P=json.load(open(R+'aide-logiciel/parties.json')); os.makedirs(D,exist_ok=True)
    G=collections.defaultdict(list)
    with ProcessPoolExecutor() as ex:
        for p,t in ex.map(un,[a for a,b in pages if b in P],chunksize=20): G[part[p]].append((p,t))
    for k in P:
        vus=collections.Counter(); o=[]
        for p,t in G[k]:
            m=t.split(' | '); g=[x for x in m if len(x)>1 and vus[x]<1]
            for x in m: vus[x]+=1
            o.append('### '+p.split('/')[-1][:-5]+'\n'+' | '.join(g))
        open(D+k.replace('/','-')+'.txt','w',encoding='utf-8').write('\n'.join(o))
    T={k:os.path.getsize(D+k.replace('/','-')+'.txt') for k in P}; print(sum(T.values()),sorted(T.items(),key=lambda x:-x[1])[:14],[k for k,v in T.items() if v<600])
