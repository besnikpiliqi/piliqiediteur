import json, re
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lot = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W27i.json', encoding='utf-8'))
for e in lot['pages_a_corriger']:
    s = open(EC + e['chemin'], encoding='utf-8').read()
    a = s.find('<aside'); 
    while a != -1 and 'class="annotation"' not in s[a:s.find('>', a)]:
        a = s.find('<aside', a + 1)
    b = s.find('</aside>', a)
    hors = s[:a] + s[b + 8:]
    hors = re.sub(r'<(style|script)\b.*?</\1>', ' ', hors, flags=re.S)
    trouves = re.findall(r'<[a-zA-Z][^>]*\sstyle="[^"]*(?:outline|dashed|underline|#b45309|#B45309|background:#FEF)[^"]*"[^>]*>', hors)
    autres = re.findall(r'<(?:mark|ins|del)\b[^>]*>', hors)
    cls = sorted({c for v in re.findall(r'class="([^"]*)"', hors) for c in v.split() if re.search(r'ajout|correction|surligne|nouveau|change|modif|w2\d|maj', c, re.I)})
    print(e['id'], len(trouves), autres[:3], cls)
    for t in trouves: print('     ', t[:200])
