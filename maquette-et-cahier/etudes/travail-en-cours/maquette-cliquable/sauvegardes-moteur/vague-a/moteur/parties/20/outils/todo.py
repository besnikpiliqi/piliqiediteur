import json,sys
p=sys.argv[1]
d=json.load(open(f'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/{p}/inventaire.json'))
for pg in d['pages']:
    if any(pg['page'].startswith(a) for a in sys.argv[2:]):
        print('##',pg['page'],'|',pg['compte'][:22],'|',pg['titre'][:70],'| fen' if pg['a_fenetre'] else '')
        for e in pg['elements']:
            dc=e['decision']
            if dc.get('etat')!='decide':
                print('  ',e['i'],e['zone'],repr(e['libelle'][:45]),e['data_a'] or '',e['href'] or '')
