import csv,sys,re; sys.path.insert(0,'/dev/shm/ed')
from registre import un
S='/tmp/claude-0/s/776445562285/scratchpad/'
L={(r['dossier'][:4],r['numero']):r for r in csv.DictReader(open(S+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t')}
for a in sys.argv[1:]:
    k,m,n=a.split('|'); r=L[(k[:4],k[4:])]; t=un(r['chemin'])[1]; i=t.find(m); print(f'\n## {k} {r["code"]} {r["titre"]} | {r["chemin"].split("/")[-1]}\n…',t[max(0,i-int(n)):i+int(n)])
