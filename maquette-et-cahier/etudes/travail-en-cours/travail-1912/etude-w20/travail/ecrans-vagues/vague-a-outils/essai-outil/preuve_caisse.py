"""Preuve de la recette de l'entrée « Caisse » : sur chaque menu de la maquette qui a déjà « Caisse » en tête de « Ventes »,
la recette appliquée à l'entrée suivante redonne-t-elle l'entrée « Caisse » existante, octet pour octet ?"""
import importlib.util, os, re, collections, sys
spec = importlib.util.spec_from_file_location('va', '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/outils/vague_a.py')
va = importlib.util.module_from_spec(spec); spec.loader.exec_module(va)
EC = va.EC
c = collections.Counter(); ex = {}
for racine, _, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        s = open(os.path.join(racine, f), encoding='utf-8', errors='replace').read()
        if 'class="nl">Caisse</span>' not in s:
            continue
        for nav in va.P['NAV'].finditer(s):
            corps = nav.group(1)
            g = re.search(va.GROUPE_VENTES, corps)
            if not g:
                continue
            suite = corps[g.end():]
            b1 = va.BOUTON_NI.match(suite)
            if not b1 or 'class="nl">Caisse</span>' not in b1.group(0):
                continue
            b2 = va.BOUTON_NI.match(suite[b1.end():])
            if not b2:
                c['sans entrée suivante'] += 1; continue
            try:
                fait = va.bouton_caisse(b2.group(0))
            except va.Refus as e_:
                c['refus : %s' % e_] += 1; continue
            attendu = b1.group(0)
            if fait == attendu:
                c['identique'] += 1
            elif fait == attendu.replace('<button class="ni on"', '<button class="ni"', 1):
                c['identique sauf « on » (page de la caisse)'] += 1
            else:
                c['différent'] += 1; ex.setdefault('différent', (os.path.relpath(os.path.join(racine, f), EC), attendu[:300], fait[:300]))
print(dict(c))
for k, v in ex.items():
    print(k, v[0]); print('  attendu', v[1]); print('  fait   ', v[2])
