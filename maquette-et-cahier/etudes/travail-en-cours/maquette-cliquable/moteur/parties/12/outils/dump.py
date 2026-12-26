import json,sys
d=json.load(open('inventaire.json'))
for p in d['pages']:
    if not any(sys.argv[1]==p['page'] or (sys.argv[1].endswith('*') and p['page'].startswith(sys.argv[1][:-1])) for _ in [0]): continue
    print('##',p['page'],p['compte'][:12],'fenetre' if p['a_fenetre'] else '')
    for e in p['elements']:
        if e['zone'] in('entete',) : continue
        if e['zone']=='menu' and not (len(sys.argv)>2): continue
        dc=e['decision']
        if dc.get('etat')!='a_decider' and len(sys.argv)<=3: continue
        print(' ',e['i'],e['zone'][:3],repr(e['libelle'][:45]),e['data_a'],dc.get('etat'),dc.get('action') or '',dc.get('cible') or dc.get('cible_hors') or '')
