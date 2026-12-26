"""Mesure des entrées que vague_a.py fait en entier, sans retouche : la porte superposée (sortie dans DIR/o-porte.txt) n'a
pour elles aucune ligne en B ni en C, la page n'est plus « à dessiner », et la section E n'a pour elle que les images à
capturer (absentes) : les contrôles d'écran sans image (marques, « magasin », citations à l'écran) sont refaits par page,
avec la fonction de la porte, sur le chemin de l'entrée (deux entrées peuvent avoir le même nom de page)."""
import ast, json, os, re, sys, collections
D = sys.argv[1].rstrip('/') + '/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
PORTE = W + 'verif/porte-lot-w29.py'
arbre = ast.parse(open(PORTE, encoding='utf-8').read())
garde = [x for x in arbre.body if isinstance(x, (ast.Import, ast.ImportFrom)) or (isinstance(x, ast.FunctionDef) and x.name in ('controle_ecran', 'visible', 'tx', 'n'))
         or (isinstance(x, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ('BANDE', 'MARQ', 'MAUV') for t in x.targets))]
ns = {}
exec(compile(ast.Module(body=garde, type_ignores=[]), PORTE, 'exec'), ns)
t = open(D + 'o-porte.txt', encoding='utf-8').read()
sec, L = None, collections.defaultdict(list)
for l in t.split('\n'):
    m = re.match(r'^== ([A-G])\.', l)
    if m:
        sec = m.group(1); continue
    if l.startswith('== Reste à dessiner'):
        sec = 'R'; continue
    if l.startswith('== ') or l.startswith('TOTAL'):
        sec = None; continue
    if sec and l.startswith('   '):
        L[sec].append(l.strip())
ids = lambda sec: collections.Counter(re.match(r'(W\d+\w*-C\d+)', x).group(1) for x in L[sec] if re.match(r'W\d+\w*-C\d+', x))
idB, idC, idR = ids('B'), ids('C'), ids('R')
LOTS = ['W29' + x for x in 'abcdefghij'] + ['W27i']
ok, ko, raisons = [], [], collections.Counter()
eimg = 0
total_e_non_image = 0
for lot in LOTS:
    for e in json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))['pages_a_corriger']:
        p = D + 'ec/' + e['chemin']
        r = []
        if e['id'] in idB: r.append('B')
        if e['id'] in idC: r.append('C')
        if e['id'] in idR or not os.path.isfile(p): r.append('à dessiner')
        if os.path.isfile(p) and e.get('sorte') != 'index':
            ns['probs'] = {'E': []}
            s = open(p, encoding='utf-8').read()
            ns['controle_ecran'](e['page'], p, s, {})
            autres = [x for x in ns['probs']['E'] if not re.search(r' : image absente |plus vieille que la page', x)]
            total_e_non_image += len(autres)
            if autres: r.append('E : ' + '; '.join(autres))
        (ko if r else ok).append(e['id'])
        for x in r: raisons[x.split(' :')[0]] += 1
gate_e = [x for x in L['E'] if not re.search(r' : image absente |plus vieille que la page', x)]
print('entrées faites en entier par l’outil (porte superposée) :', len(ok))
print('par lot :', dict(collections.Counter(x.split('-C')[0] for x in ok)))
print('raisons des autres :', dict(raisons))
print('lignes E sans image : porte %d, refaites par chemin %d' % (len(gate_e), total_e_non_image))
out = open(D + 'sortie-outil.txt', encoding='utf-8').read()
annonce = set(m.group(1) for m in re.finditer(r'^(W\d+\w*-C\d+) \S+ : faite par', out, re.M))
print('annoncées par l’outil :', len(annonce), '; communes :', len(annonce & set(ok)), '; annoncées non confirmées :', sorted(annonce - set(ok)), '; confirmées non annoncées :', sorted(set(ok) - annonce))
json.dump(sorted(ok), open(D + 'faites-par-outil.json', 'w'), ensure_ascii=False, indent=0)
