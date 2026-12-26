"""Écrans dont l'image est la même au pixel près : écrit pareilles.json (chemin écarté → chemin gardé)."""
import csv,json,hashlib,os,re,collections,glob
from concurrent.futures import ThreadPoolExecutor
ICI='/tmp/claude-0/s/776445562285/scratchpad/dossiers-ecrans/'
ID=lambda c: hashlib.md5(c.encode()).hexdigest()[:12]
F={os.path.basename(f)[:-4]:f for f in glob.glob('/dev/shm/saisies[01]/*.png')}
r=[x for x in csv.DictReader(open(ICI+'lus.tsv',encoding='utf-8'),delimiter='\t') if ID(x['chemin']) in F]
with ThreadPoolExecutor(4) as ex: h=list(ex.map(lambda x: hashlib.md5(open(F[ID(x['chemin'])],'rb').read()).hexdigest(),r))
court=lambda x: re.sub(r'^images-module-[0-9a-z]+-','',os.path.basename(x['chemin'])[:-5])
g=collections.defaultdict(list)
for x,k in zip(r,h): g[(k,)].append(x)
d={}
for l in g.values():
    if len(l)<2: continue
    l.sort(key=lambda x:('correction' in x['titre'].lower(),'corrigé' in x['titre'],bool(re.match(r'[A-Z]+\d+[a-z]?(\.\d+[a-z]?)?([ -]|$)',x['titre'])),bool(re.match(r'[A-Z]\d+[a-z]?\.\d+[a-z]?-[A-Z]+\d',court(x))),len(court(x))))
    for x in l[1:]: d[x['chemin']]=l[0]['chemin']
json.dump(d,open(ICI+'pareilles.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(r),'images,',len(d),'en double')
