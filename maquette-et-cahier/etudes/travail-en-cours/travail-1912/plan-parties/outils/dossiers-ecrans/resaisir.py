"""Listes de saisie : python3 -I resaisir.py <dossier>… → /dev/shm/ed/s0.json et s1.json (les pages déjà saisies et inchangées sont laissées)."""
import csv,hashlib,json,os,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'; M=R+'maquette/maquette-et-cahier/en-cours/'
L=[];vus=set()
for r in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t'):
    if r['dossier'] not in sys.argv[1:] or r['chemin'] in vus: continue
    vus.add(r['chemin']); i=hashlib.md5(r['chemin'].encode()).hexdigest()[:12]
    f=[p for p in (f'/dev/shm/saisies{k}/{i}.png' for k in '012') if os.path.exists(p)]
    if f and min(map(os.path.getmtime,f))>os.path.getmtime(M+r['chemin']): continue
    for p in f: os.remove(p)
    L.append({'id':i,'chemin':r['chemin'],'largeur':int(r['largeur'])})
os.makedirs('/dev/shm/ed',exist_ok=True)
for k in (0,1): json.dump(L[k::2],open(f'/dev/shm/ed/s{k}.json','w'))
print(len(vus),'pages,',len(L),'à saisir')
