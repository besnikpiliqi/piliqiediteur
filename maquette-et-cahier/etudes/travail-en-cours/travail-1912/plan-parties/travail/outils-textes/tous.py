"""python3 -I tous.py : lit mots.txt (une expression régulière par ligne) et montre les écrans des dossiers qui la portent, groupés par phrase."""
import csv,re,sys,collections,os; D=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'; sys.path.insert(0,D)
from registre import un; from concurrent.futures import ProcessPoolExecutor
S='/tmp/claude-0/s/776445562285/scratchpad/'
if __name__=='__main__':
    L=[r for r in csv.DictReader(open(S+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t') if os.path.exists(S+'maquette/maquette-et-cahier/en-cours/'+r['chemin'])]
    P=[r['chemin'] for r in L]
    with ProcessPoolExecutor(8) as x: T=dict(zip(P,x.map(un,P,chunksize=40)))
    for m in open(D+'mots.txt',encoding='utf-8').read().split('\n'):
        if not m.strip(): continue
        G=collections.OrderedDict()
        for r in L:
            t=T[r['chemin']]; t=t if isinstance(t,str) else ' '.join(map(str,t or ''))
            for k in re.finditer(m,t):
                c=t[max(0,k.start()-75):k.end()+95]; G.setdefault(re.sub(r'\d','#',c),[]).append((r['dossier'][:4],r['numero'],r['code'],c))
        print(f'\n== {m} : {sum(map(len,G.values()))}')
        for g in list(G.values())[:7]: print('  ',len(g),' '.join(f'{a}{b}' for a,b,_,_ in g[:6]),g[0][2],'|',g[0][3])
