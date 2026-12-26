import json, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/'
for ident in sys.argv[1:]:
    lot = ident.split('-')[0]
    d = json.load(open(W + lot + '.json', encoding='utf-8'))
    for e in d['pages_a_corriger']:
        if e['id'] == ident:
            print(json.dumps(e, ensure_ascii=False, indent=1))
    for e in d['ecrans_nouveaux']:
        if lot + '-' + e['id'] == ident:
            print(json.dumps(e, ensure_ascii=False, indent=1))
