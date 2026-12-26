import json,sys,fnmatch
i=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/inventaire.json'))
motif=sys.argv[1]
for p in i['pages']:
    for e in p['elements']:
        if e['decision']['etat']!='decide' and fnmatch.fnmatchcase(e['cle'],motif):
            print(p['page'],e['i'],e['libelle'][:60],'|',e['decision'].get('motif','')[:40])
