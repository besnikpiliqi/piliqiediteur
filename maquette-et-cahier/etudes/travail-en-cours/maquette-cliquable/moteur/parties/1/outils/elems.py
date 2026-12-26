import json,sys
d=json.load(open(f'parties/{sys.argv[1]}/inventaire.json'))
for p in d['pages']:
    if p['page']!=sys.argv[2]: continue
    for i,e in enumerate(p['elements']):
        if e['zone']=='menu' and len(sys.argv)<4: continue
        de=e['decision']
        print(i,e['zone'][0],repr(e['libelle'][:45]),e.get('data_a'),e.get('href'),'->',de['etat'],de.get('action'),de.get('regle'),(de.get('cible') or de.get('cible_hors') or '')[:40], (de.get('motif') or '')[:50])
