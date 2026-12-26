import json,sys
d=json.load(open('../inventaire.json'))
for p in d['pages']:
    if p['page']==sys.argv[1]:
        print(p['titre'],'|',p['compte'],'| fen' if p['a_fenetre'] else '')
        for e in p['elements']:
            if e['zone'] in ('entete','menu') and not (len(sys.argv)>2): continue
            dc=e['decision']
            print(e['i'],e['zone'],e['balise'],repr(e['libelle'][:60]),e['data_a'],e['data_r'],e['href'],'->',dc.get('etat'),dc.get('action'),dc.get('cible') or dc.get('cible_hors') or '')
