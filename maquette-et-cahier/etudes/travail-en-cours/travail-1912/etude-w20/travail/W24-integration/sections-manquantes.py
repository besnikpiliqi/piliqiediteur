"""Pages des LISEZMOI des lots W22 à W24 qui ont leur fichier dans la maquette mais pas de section dans la galerie de leur dossier.
Usage : python3 -I sections-manquantes.py [ajouter]"""
import glob
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402

EC = I.EC
ajouter = len(sys.argv) > 1 and sys.argv[1] == 'ajouter'
manque = []
for f in sorted(glob.glob(os.path.join(EC, 'images-module-1d', 'LISEZMOI-ECH-W2[234]*.md'))):
    nom = os.path.basename(f)[len('LISEZMOI-ECH-'):-3]
    lz = I.lisezmoi(nom)
    for ligne in open(f, encoding='utf8'):
        cols = [c.strip() for c in ligne.strip().strip('|').split('|')]
        if len(cols) < 3 or not cols[1].startswith('images-module-'):
            continue
        dossier, page = cols[1], cols[2]
        if not os.path.isfile(os.path.join(EC, dossier, page + '.html')):
            continue
        idx = os.path.join(EC, dossier, 'index.html')
        if not os.path.isfile(idx):
            continue
        s = open(idx, encoding='utf8').read()
        if re.search(r'<section class="ecran" id="%s"' % re.escape(page), s):
            continue
        manque.append((nom, dossier, page))
        if ajouter:
            info = lz.get(page)
            if not info:
                print('sans titre dans le LISEZMOI :', nom, page)
                continue
            # après la dernière section de la même famille (même début de nom avant le dernier tiret), sinon en fin de liste
            fam = page.rsplit('-', 1)[0]
            ids = [m.group(1) for m in re.finditer(r'<section class="ecran" id="([^"]+)"', s)]
            prec = [i for i in ids if i.startswith(page.split('-')[0] + '-') and os.path.commonprefix([i, page]) >= os.path.commonprefix([fam, page])]
            apres = prec[-1] if prec else (ids[-1] if ids else None)
            if apres is None:
                print('galerie sans section :', idx)
                continue
            m = re.search(r'<section class="ecran" id="%s".*?</section>' % re.escape(apres), s, re.S)
            s = s[:m.end()] + '\n\n  ' + I.section(page, info['titre'], info['montre']) + s[m.end():]
            open(idx, 'w', encoding='utf8').write(s)
            print('ajoutée', dossier, page, 'après', apres)
for x in manque:
    print('manque', *x)
print('total', len(manque))
