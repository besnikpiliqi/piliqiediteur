import json,sys
d=json.load(open('parties/15/inventaire.json'))
P={p['page']:p for p in d['pages']}
for name in sys.argv[1:]:
    p=P[name]; print('==',name,p['titre'],p['compte'])
    for e in p['elements']:
        if e['zone'] in ('menu','entete') : continue
        dc=e['decision']
        print(e['i'],e['zone'],e['balise'],repr(e['libelle'][:60]),e.get('data_a') or '',e.get('data_r') or '', dc['etat'][:1], dc.get('action',''), dc.get('cible') or dc.get('cible_hors') or '')
