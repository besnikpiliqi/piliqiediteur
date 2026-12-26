import json,sys,fnmatch
i=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/inventaire.json'))
for p in i['pages']:
    if any(fnmatch.fnmatchcase(p['page'],m) for m in sys.argv[1:]):
        print('==',p['page'],'|',p['titre'][:70],'|',(p['compte'] or '')[:30])
        for e in p['elements']:
            if e['decision']['etat']!='decide' and e['zone']!='menu':
                d=e['decision']
                print('  ',e['i'],e['zone'][:3],e['libelle'][:55],'|',d.get('motif','')[:30], '|prop' if d.get('proposition') else '')
