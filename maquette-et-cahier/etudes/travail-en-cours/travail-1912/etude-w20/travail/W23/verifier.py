#!/usr/bin/env python3
import os, re, json
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23/'
PAGES = [
    ('images-module-14', 'R14.1-suivi-des-pieces', 'R14.1-suivi-des-pieces', 'p1'),
    ('images-module-14', 'N14.1-ventes-et-achats-suivi-des-pieces', 'N14.1-ventes-et-achats-suivi-des-pieces', 'p2'),
    ('images-module-1d', 'images-module-14-N14.1-ventes-et-achats-suivi-des-pieces', 'images-module-14-N14.1-ventes-et-achats-suivi-des-pieces', 'p3'),
    ('images-module-14', 'R14.1-role-assistante', 'R14.1-role-assistante', 'p4'),
    ('images-module-14', 'R14.1-mois-sans-piece', 'R14.1-mois-sans-piece', 'p5'),
    ('images-module-14', 'R14.1-avant-votre-lien', 'R14.1-avant-votre-lien', 'p6'),
    ('images-module-14', 'R14.1-piece-et-questions', 'R14.1-piece-et-questions', 'p7'),
]
pb = 0
def err(m):
    global pb; pb += 1; print('   PROBLÈME :', m)
def sans_bande(s):
    a = s.find('<aside class="annotation"'); b = s.find('</aside>', a) + len('</aside>')
    r = s[:a] + s[b:]
    r = re.sub(r'<style id="suivi-w23">.*?</style>\n?', '', r, flags=re.S)   # le CSS ajouté par ce lot
    return r, s[a:b]
def avant_choix(o):
    o, _ = sans_bande(o)
    for m in ('<div class="bar14">', '<section class="card">'):
        i = o.find(m)
        if i > 0: return o[:i], m
    return None, None
def num_apres(s):
    return re.findall(r'<button type="button" class="cpt-num">(.*?)</button>', s)
MARQUES = ['class="ajout', 'ajout-col', 'ajout-ligne', 'correction', 'data-etiquette']
for dossier, nom, avant_nom, cle in PAGES:
    p = EC + dossier + '/' + nom + '.html'
    s = open(p, encoding='utf-8').read()
    o = open(W + 'avant/' + avant_nom + '.html', encoding='utf-8').read()
    print(cle, dossier + '/' + nom)
    t1 = re.search(r'<title>(.*?)</title>', s).group(1); t0 = re.search(r'<title>(.*?)</title>', o).group(1)
    print('   title :', t1, '(identique)' if t1 == t0 else '')
    if t1 != t0: err('title changé')
    a0, m0 = avant_choix(o)
    if a0 is not None:
        if not sans_bande(s)[0].startswith(a0): err('HTML avant le choix de l\'exercice différent')
        else: print('   HTML avant « %s » identique (%d car.)' % (m0, len(a0)))
    if cle == 'p7':
        # la fenêtre ne change pas : tout hors bande identique
        if sans_bande(s)[0] != sans_bande(o)[0]: err('p7 : autre chose que la bande a changé')
        else: print('   p7 : seule la bande a changé')
    else:
        for mot in ['Questions au client', 'Traitées', 'Toutes', 'Journées de caisse', 'Encaissements']:
            if mot not in s: err('manque « %s »' % mot)
        cartes = len(re.findall(r'<li class="cpt-it ', s))
        n0 = re.findall(r'<span class="mono13"[^>]*>(.*?)</span>', o) or re.findall(r'<td[^>]*data-l="Pièce"><span class="mono">(.*?)</span>', o)
        if cle == 'p5': n0 = []
        n1 = num_apres(s)
        print('   cartes : %d, lignes de l\'ancien tableau : %d' % (cartes, len(n0)))
        if cartes != len(n0): err('nombre de cartes différent')
        if sorted(n0) != sorted(n1): err('numéros différents : %s / %s' % (n0, n1))
        else: print('   mêmes numéros :', ', '.join(sorted(n1)) or '(aucun)')
    a, band = sans_bande(s)
    corps = a[a.index('<div id="app">'):]
    for mk in MARQUES:
        if mk in corps: err('marque de travail « %s » hors de la bande' % mk)
    if 'Corrigé le 20/12/2026' not in band: err('ligne « Corrigé » absente de la bande')
    mt = os.path.getmtime(p)
    for v in ['clair-1280', 'clair-390', 'sombre-1280', 'sombre-390']:
        f = EC + dossier + '/' + nom + '-' + v + '.webp'
        if not os.path.exists(f): err('image absente ' + f)
        elif os.path.getmtime(f) <= mt: err('image plus ancienne que la page : ' + v)
    print('   quatre images plus récentes que la page : ok' if pb == 0 else '')
print('\nBILAN : %d problème(s)' % pb)
