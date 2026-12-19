import json,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json'))
ids=sys.argv[1:]
for e in d:
    if e['id'] in ids:
        print('='*100)
        print(e['id'], e['classe'], e['sorte'], e['points'], e.get('gravite'))
        print('RESUME:', e['resume'])
        print('FICHIERS:', json.dumps(e['fichiers'],ensure_ascii=False))
        print('OPTION_A:', e['option_a'])
        print('DISPARAIT:', e.get('disparait'))
        print('OPTION_B:', e.get('option_b'))
        for k in e:
            if k not in ('id','points','sorte','classe','abonnements','fichiers','resume','option_a','disparait','option_b','ou','gravite'):
                print(k.upper()+':', json.dumps(e[k],ensure_ascii=False))
        for o in e['ou']:
            print('-- OU:', json.dumps(o,ensure_ascii=False,indent=1))
