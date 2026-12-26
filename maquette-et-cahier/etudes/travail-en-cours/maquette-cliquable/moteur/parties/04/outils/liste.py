import json,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/04/inventaire.json'))
P={p['page']:p for p in d['pages']}
for n in sys.argv[1:]:
    p=P[n]; print('=====',n,p['compte'][:30],p['titre'])
    for e in p['elements']:
        if e['zone'] in('note',): continue
        if e['zone']=='menu' or e['zone']=='entete': continue
        dd=e['decision']
        print(e['i'],e['zone'][:3],repr(e['libelle'][:40]),e.get('data_a'),e.get('href') or e.get('data_r') or '',dd['etat'][:3],dd.get('action',''),dd.get('cible','') or dd.get('cible_hors',''))
