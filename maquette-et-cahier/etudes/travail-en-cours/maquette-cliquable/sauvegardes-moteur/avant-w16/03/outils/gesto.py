import json,sys
d=json.load(open('../inventaire.json'))
cle=sys.argv[1]
for p in d['pages']:
    for e in p['elements']:
        if e['cle']==cle and e['decision']['etat']!='decide':
            print(p['page'],e['i'],repr(e['libelle'][:80]))
