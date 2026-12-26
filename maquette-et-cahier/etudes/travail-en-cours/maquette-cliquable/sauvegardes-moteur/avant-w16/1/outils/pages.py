import json,sys
d=json.load(open(f'parties/{sys.argv[1]}/inventaire.json'))
for p in d['pages']:
    print(p['page'],'|',p['titre'],'|',p['compte'],'| fenetre' if p['a_fenetre'] else '','| menu:',p['menu_actif'])
    print('   ',(p.get('desc') or '')[:400])
