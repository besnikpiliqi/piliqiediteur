"""python3 -I registre.py "mot" ["mot"…] : écrans des dossiers (hors vieilles copies) dont le texte visible porte ces mots, en parallèle."""
import csv,re,sys,html
from concurrent.futures import ProcessPoolExecutor
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'
def un(p):
    try: t=open(E+p,encoding='utf8',errors='replace').read()
    except OSError: return p,None
    i=t.find('<body'); t=re.sub(r'<(style|script)\b.*?</\1>|<svg.*?</svg>','',t[i:],flags=re.S); t=re.sub(r'<[^>]+>',' ',t); return p,re.sub(r'\s+',' ',html.unescape(t).replace("'",'’'))
if __name__=='__main__':
    L={r['chemin']:r for r in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t')}
    with ProcessPoolExecutor(8) as x: T=dict(x.map(un,L,chunksize=40))
    for m in sys.argv[1:]:
        o=[(L[p]['dossier'],int(L[p]['numero']),L[p]['code'],p.split('/')[-1],re.search(re.escape(m),t)) for p,t in T.items() if t and m in t]
        print(f'== {m} : {len(o)}')
        for d,n,c,f,k in sorted(o)[:14]: print('  ',d,n,c,f[:80],'|',k.string[max(0,k.start()-70):k.end()+110])
