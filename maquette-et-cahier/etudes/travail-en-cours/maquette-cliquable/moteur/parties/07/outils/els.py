import json,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/07/inventaire.json'))
for p in d['pages']:
    if p['page'] in sys.argv[1:]:
        print('##',p['page'],p['titre'][:80])
        for e in p['elements']:
            if e['zone'] in('menu','entete'): continue
            x=e['decision']
            print('  ',e['i'],e['zone'],repr(e['libelle'][:50]),e['data_a'],e['data_r'] and e['data_r'][:40],'|',x['etat'],x.get('action') or '',x.get('cible') or '')
