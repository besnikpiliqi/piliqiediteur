import json,sys,collections
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/07/inventaire.json'))
motifs=sys.argv[1:]
for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']=='a_decider' and any(m in e['cle'] for m in motifs):
            print(p['page'],e['i'],e['zone'],e['libelle'][:60],'|',e['cle'][-25:])
