import json,sys,glob,re
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/travail-en-cours/maquette-cliquable/moteur/parties/'
nn=sys.argv[1]; pat=sys.argv[2]; pg=sys.argv[3] if len(sys.argv)>3 else None
w=json.load(open(base+nn+'/w20.json'))['entrees']
for x in w:
    if re.search(pat,x.get('libelle') or '',re.I) and (not pg or re.search(pg,x['page'])):
        print(x['page'],x['index'],x['libelle'][:40],'|',x['decision'],x.get('cible') or x.get('cible_hors'),'|',(x.get('au_plus_proche') and 'AUPP') or '','|',x['raison'][:90])
