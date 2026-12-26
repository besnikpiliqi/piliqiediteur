import csv, json, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
lignes=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
fich=sys.argv[2] if len(sys.argv)>2 else None
d=json.load(open(sys.argv[1],encoding='utf-8'))
rr={r['id']:r['partie'] for r in d['regles']}
anc={}
for p in d['parties']+d['communs_proposes']:
    for v in p['vient_de']:
        anc.setdefault(v.replace('commun/','commun:') if v.startswith('commun/') else v,set()).add(p['id']); anc.setdefault(v,set()).add(p['id'])
for l in lignes:
    if fich and l['fichier']!=fich: continue
    n=rr.get(l['id'])
    if not n:
        c=anc.get(l['partie_etude'],set())
        n=next(iter(c)) if len(c)==1 else ('?'+str(sorted(c)) if c else '(autre groupe)')
    print(l['id'],'|',l['partie_etude'],'->',n,'|',l['etat'],'|',l['texte'][:70])
