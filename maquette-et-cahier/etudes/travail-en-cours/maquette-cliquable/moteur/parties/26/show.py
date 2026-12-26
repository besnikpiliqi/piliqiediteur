import json,sys
d=json.load(open('inventaire.json'))
P={v['page']:v for v in d['pages']}
for pg in sys.argv[1:]:
    v=P[pg]
    print('==',pg,v['titre'],'|',v['compte'])
    for e in v['elements']:
        dc=e['decision']
        print(e['i'],e['zone'][:4],repr(e['libelle'])[:55],e.get('data_r') or '',e.get('data_a') or '','|',dc.get('etat'),dc.get('action'),dc.get('cible') or '', '' if dc.get('etat')=='decide' else '<<<')
