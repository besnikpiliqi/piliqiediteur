import json,sys
p,page=sys.argv[1],sys.argv[2]
d=json.load(open(f'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/{p}/inventaire.json'))
for pg in d['pages']:
    if pg['page']==page or (len(sys.argv)>3 and pg['page'].startswith(page)):
        print(pg['page'],pg['titre'],'|',pg['compte'],'|',pg['desc'],'|fen',pg['a_fenetre'])
        for e in pg['elements']:
            dc=e['decision']
            print(e['i'],e['zone'],repr(e['libelle'][:50]),e['data_a'],e['data_r'],e['href'] and e['href'][:40],'->',dc.get('etat'),dc.get('action'),dc.get('cible') or dc.get('cible_hors') or '')
