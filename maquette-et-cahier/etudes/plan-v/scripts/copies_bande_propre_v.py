"""Refait les copies d'un lot du plan V (copie adaptée de etude-u/scripts/copies_bande_propre.py).

Le script du plan U lisait la bande d'origine de chaque copie au commit 0d41c96e et le plan U. Ici, la base est l'état de
l'arbre de travail au début du lot, gardé par l'étape « avant » : la maquette a, depuis le plan U, des pages qui ne sont
pas encore dans un commit.

Usage :
  python3 -I copies_bande_propre_v.py V1 avant            # avant de corriger les sources du lot : garde sources et copies
  python3 -I copies_bande_propre_v.py V1 copier [--essai]  # après : refait chaque copie du lot

« copier » fait, pour chaque copie du lot (etude-v/plan.json, façon « copie ») : le HTML de sa source tel qu'il est
maintenant (écran corrigé) ; dans sa bande (<aside class="annotation">), les <li> de la copie gardés à l'étape « avant »,
tels quels, suivis des <li> nouveaux de la source (ceux qui n'étaient pas dans la bande de la source à l'étape « avant ») ;
le <title> et la description de la copie gardés, avec les seuls remplacements que le plan donne pour cette copie
(« remplacements_titre »). L'ancien fichier reste dans etude-v/lots/<lot>/avant/. Les quatre images se recapturent ensuite.
Le script écrit dans la maquette : il se lance pendant le dessin du lot, jamais pendant l'étude.
"""
import json
import os
import re
import shutil
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ICI = R + 'etude-v/'
ASIDE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)
UL = re.compile(r'(<ul\b[^>]*>)(.*?)(</ul>)', re.S)
TITRE = re.compile(r'<title>.*?</title>', re.S)
META = re.compile(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>')


def lis(txt):
    a = ASIDE.search(txt)
    if not a:
        return []
    m = UL.search(a.group(0))
    return re.findall(r'<li\b.*?</li>', m.group(2), re.S) if m else []


def copies_du_lot(lot):
    plan = json.load(open(ICI + 'plan.json', encoding='utf-8'))
    out = []
    for p in plan['lots'][lot]:
        if p['facon'] == 'copie':
            out.append((p['page'], p['source'], p.get('remplacements_titre') or []))
    return out


def main():
    lot, etape = sys.argv[1], sys.argv[2]
    essai = '--essai' in sys.argv
    avant = ICI + 'lots/%s/avant/' % lot
    copies = copies_du_lot(lot)
    if etape == 'avant':
        for copie, source, _ in copies:
            for rel in (copie, source):
                os.makedirs(os.path.dirname(avant + rel), exist_ok=True)
                shutil.copy2(EC + rel, avant + rel)
        print('%d copies et leurs sources gardées dans %s' % (len(copies), avant))
        return
    for copie, source, remp in copies:
        vieux = open(avant + copie, encoding='utf-8').read()
        src_avant = open(avant + source, encoding='utf-8').read()
        src = open(EC + source, encoding='utf-8').read()
        deja = {re.sub(r'\s+', ' ', x) for x in lis(src_avant)}
        nouveaux = [x for x in lis(src) if re.sub(r'\s+', ' ', x) not in deja]
        bande_copie = ASIDE.search(vieux).group(0)
        m = UL.search(bande_copie)
        bande = bande_copie[:m.start(2)] + m.group(2).rstrip() + ''.join(nouveaux) + bande_copie[m.end(2):]
        neuf = ASIDE.sub(lambda _: bande, src, count=1)
        titre = TITRE.search(vieux).group(0)
        meta = META.search(vieux)
        for a, b in remp:
            titre = titre.replace(a, b)
        neuf = TITRE.sub(lambda _: titre, neuf, count=1)
        if meta:
            mm = meta.group(0)
            for a, b in remp:
                mm = mm.replace(a, b)
            neuf = META.sub(lambda _: mm, neuf, count=1)
        print('%s ← %s : %d ligne(s) nouvelle(s) de la source' % (copie, source, len(nouveaux)))
        if not essai:
            with open(EC + copie, 'w', encoding='utf-8') as f:
                f.write(neuf)


if __name__ == '__main__':
    main()
