"""Pour chaque entrée (hors index) des lots de la vague A : citations de la bande actuelle que la section C de la porte refusera
après le dessin (fichier inconnu, ligne au-delà de la fin), avec les fonctions de la porte."""
import importlib.util, json, re, sys
spec = importlib.util.spec_from_file_location('va', '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/outils/vague_a.py')
va = importlib.util.module_from_spec(spec); spec.loader.exec_module(va)
import ast
src = open(va.PORTE, encoding='utf-8').read()
arbre = ast.parse(src)
garde = [x for x in arbre.body if isinstance(x, (ast.Import, ast.ImportFrom)) or (isinstance(x, ast.FunctionDef) and x.name in ('citations', 'lignes_regle', 'lire'))
         or (isinstance(x, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ('REGLES', 'EN_COURS_MD', 'EC', 'REGLES_LUES', 'R') for t in x.targets))]
ns = {}
exec(compile(ast.Module(body=garde, type_ignores=[]), va.PORTE, 'exec'), ns)
tot = 0
for lot in va.LOTS:
    d = json.load(open(va.W + 'lots/%s.json' % lot, encoding='utf-8'))
    for e in d['pages_a_corriger']:
        if e.get('sorte') == 'index':
            continue
        s = va.lire_texte(va.EC + e['chemin'])
        m = va.P['BANDE'].search(s)
        if not m:
            continue
        ns['probs'] = {'C': []}
        ns['citations'](m.group(0), e['id'], 'C')
        # ce que l'entrée ôte de la bande n'y sera plus
        if ns['probs']['C']:
            otees = [x['texte'] for x in e.get('bande_doit_disparaitre', [])]
            lis = [va.P['tx'](x) for x in re.findall(r'<li\b[^>]*>.*?</li>', m.group(0), re.S)]
            restent = [x for x in lis if not any(va.P['n'](o) in va.P['n'](x) for o in otees)]
            ns['probs'] = {'C': []}
            ns['citations'](' '.join(restent), e['id'], 'C')
            for p in ns['probs']['C']:
                tot += 1
                print(p, '|', e['chemin'])
print('total', tot)
