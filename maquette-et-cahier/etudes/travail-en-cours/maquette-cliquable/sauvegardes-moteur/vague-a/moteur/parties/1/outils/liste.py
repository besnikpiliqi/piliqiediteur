import json,sys
d=json.load(open(f'parties/{sys.argv[1]}/inventaire.json'))
for p in d['pages']:
    out=[]
    for i,e in enumerate(p['elements']):
        if e['decision']['etat']=='a_decider':
            out.append(f"#{i}[{e['zone'][0]}]{e['libelle'][:40]}")
    if out: print(p['page'],':',' ; '.join(out))
