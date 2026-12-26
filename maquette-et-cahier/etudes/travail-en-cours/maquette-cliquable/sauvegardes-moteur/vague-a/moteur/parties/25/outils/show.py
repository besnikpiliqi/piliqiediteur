import json,sys
d=json.load(open('parties/25/inventaire.json'))
P={x['page']:x for x in d['pages']}
for pat in sys.argv[1:]:
    import fnmatch
    for n,p in P.items():
        if not fnmatch.fnmatch(n,pat): continue
        print('==',n,'|',p['titre'],'|',p['compte'][:30],'|',p['menu_actif'], 'F' if p['a_fenetre'] else '')
        for e in p['elements']:
            dd=e['decision']
            if e['zone']=='menu' : continue
            print(' ',e['i'],e['zone'][:3],e['balise'],repr(e['libelle'])[:45],e['data_a'] or '',e['href'] or '',dd['etat'][:3],dd.get('action') or '',dd.get('cible_hors') or '')
