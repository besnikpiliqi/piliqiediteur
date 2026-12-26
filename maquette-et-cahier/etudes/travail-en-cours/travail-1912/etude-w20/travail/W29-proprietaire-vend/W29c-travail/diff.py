import difflib, json, re, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
LOT = json.load(open(W + 'lots/W29c.json', encoding='utf-8'))
def toks(s):
    s = re.sub(r'<svg\b.*?</svg>', '<svg/>', s, flags=re.S)
    return [x for x in re.split(r'(?<=>)|(?=<)|(?<=\})|(?<= ; )', s) if x]
for e in LOT['pages_a_corriger']:
    k = e['id'].split('-')[1]
    if sys.argv[1:] and k not in sys.argv[1:]:
        continue
    a = toks(open(W + LOT['copies_avant'] + e['chemin'].replace('/', '__'), encoding='utf-8').read())
    b = toks(open(EC + e['chemin'], encoding='utf-8').read())
    print('=====', e['id'])
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != 'equal':
            x = re.sub(r'\s+', ' ', ''.join(a[i1:i2])); y = re.sub(r'\s+', ' ', ''.join(b[j1:j2]))
            cut = lambda t: t if len(t) < 330 else t[:220] + ' […] ' + t[-100:]
            print(' -', cut(x)); print(' +', cut(y))
