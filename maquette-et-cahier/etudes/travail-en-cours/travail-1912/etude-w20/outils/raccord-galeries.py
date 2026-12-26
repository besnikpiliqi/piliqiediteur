# Raccord des galeries (20/12/2026) : retire les sections des copies de W20k et ajoute les pages des lots
# W1, W2, W3, W6, K2 et K3 qui n'étaient listées dans aucune galerie (donc absentes de la maquette cliquable).
import html, json, os, re, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, W + 'outils')
import integrer
RETIRER = {'images-module-05': ['N5.4-liste-commandes-fournisseur', 'N5.6-fenetre-noter-paiement-facture-achat',
                                'N5.6-fenetre-noter-paiement-facture-achat-apres'],
           'images-module-06': ['N6.2-liste-modeles-factures-repetees']}
def lire(d): return open(EC + d + '/index.html', encoding='utf8').read()
def ecrire(d, s): open(EC + d + '/index.html', 'w', encoding='utf8').write(s)
for d, ids in RETIRER.items():
    s = lire(d)
    for i in ids:
        m = re.search(r'\n\s*<section class="ecran" id="%s">' % re.escape(i), s)
        if not m:
            print('pas de section', d, i); continue
        k = s.index('</section>', m.end()) + len('</section>')
        s = s[:m.start()] + s[k:]
        print('section retirée', d, i)
    ecrire(d, s)
# titres et descriptions des pages des lots du 19/12
info = {}
for lot in ('W1', 'W2', 'W3', 'W6', 'K2', 'K3'):
    tete = None
    for ligne in open(EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot, encoding='utf8'):
        if not ligne.startswith('|'): continue
        cols = [c.strip() for c in ligne.strip().strip('|').split('|')]
        if tete is None:
            if 'Page' in cols: tete = cols
            continue
        if set(''.join(cols)) <= set('-: ') or len(cols) < len(tete): continue
        r = dict(zip(tete, cols)); p = re.sub(r'\.html$', '', r['Page'].strip('`'))
        info[p] = r.get('Ce qui change', '')
pages = [x for x in json.load(open(W + 'verif/retirees-classees.json')) if x['etat'] == 'jamais-listee'
         and x['page'] != 'N17.2-feuille-maitresse-cycle-revision']
n = 0
for d in sorted({x['dossier'] for x in pages}):
    s = lire(d)
    for x in sorted((x for x in pages if x['dossier'] == d), key=lambda x: x['page']):
        p = x['page']
        if re.search(r'<section class="ecran" id="%s"' % re.escape(p), s): continue
        assert os.path.isfile(EC + d + '/' + p + '.html'), p
        for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
            assert os.path.isfile(EC + d + '/%s-%s.webp' % (p, v)), (p, v)
        h = open(EC + d + '/' + p + '.html', encoding='utf8').read()
        m = re.search(r'<title>(.*?)</title>', h, re.S)
        titre = html.unescape(m.group(1)).strip() if m else p
        montre = re.sub(r'`', '', info.get(p, '')) or titre
        bloc = integrer.section(p, titre, montre)
        # après la dernière section du même écran (même numéro), sinon à la fin
        num = re.match(r'([A-Z]+\d+\.\d+)', p).group(1)
        prev = [mm for mm in re.finditer(r'<section class="ecran" id="(%s(?:-[^"]*)?)"' % re.escape(num), s)]
        if prev:
            k = s.index('</section>', prev[-1].end()) + len('</section>')
        else:
            tous = [mm.end() for mm in re.finditer(r'</section>', s)]
            k = tous[-1] if tous else s.rindex('</main>')
        s = s[:k] + '\n  ' + bloc + s[k:]
        n += 1
    ecrire(d, s)
    print(d, 'ok')
print(n, 'pages ajoutées aux galeries')
