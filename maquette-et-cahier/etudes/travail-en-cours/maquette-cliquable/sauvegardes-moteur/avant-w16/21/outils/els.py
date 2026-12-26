import json,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/21/inventaire.json'))
pat=sys.argv[1]
zones=sys.argv[2].split(',') if len(sys.argv)>2 else ['contenu','fenetre']
alls=len(sys.argv)>3
for p in d['pages']:
    if not p['page'].startswith(pat): continue
    print('==',p['page'],p['compte'][:30])
    for e in p['elements']:
        if e['zone'] not in zones: continue
        dc=e['decision']
        if not alls and dc['etat']=='decide': continue
        print(' ',e['i'],e['zone'][:3],e['balise'],repr(e['libelle'][:50]),e['data_a'] or '',e['data_r'] or '',e['href'] or '', '' if dc['etat']!='decide' else dc['action'])
