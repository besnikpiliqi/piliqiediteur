"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « couleur des filtres et des tuiles » (étude V) : le point d'un filtre et l'icône d'une tuile qui nomment un état ont
la couleur de cet état.

Usage : python3 -I c-filtre-couleur.py [--commit <sha>] [--sortie resultats/<nom>/filtre-couleur.json]

Lit, dans l'écran de chaque page suivie (bande ôtée) :
 - les filtres : bouton qui porte un point de couleur (« filtre__point--ok ») et un libellé (« Ouverts 3 ») ;
 - les tuiles : tuile « chiffre » à icône de couleur (« chiffre__icone--ok ») et libellé (« Ouverts »).
Les pastilles d'une barre de filtres (« Tous », « Toutes ») ne sont pas lues : la pastille bleue y marque le filtre choisi, les
autres sont neutres (N7.2, N8.3, N11.2) ; leur couleur dit le choix, pas l'état.
Le libellé, ramené au singulier (« Ouverts » → « Ouvert »), est comparé :
 - au tableau des états (un mot, une couleur) ;
 - sinon aux pastilles de la même page dont le mot commence par lui (« Fermés » → « Fermé temporairement »).
Erreur : couleur différente. Une tuile qui compte 0 n'est pas lue (elle ne montre aucune ligne de cet état).
Pourquoi : `etats` écarte les filtres et ne lit pas les tuiles (E9.12, E24.5, E25.7 : point et tuile « Ouverts » verts,
« Ouvert » bleu, QM94, suites après U).
Règle : ecrans.md l. 65 (« chaque état a une couleur et un mot ») ; tableau des états (etude-u/etats-et-couleurs.md, QM94).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'ecrans.md l. 65 (« chaque état a une couleur et un mot »)'
FILTRE = re.compile(r'<button\b[^>]*>\s*<span class="filtre__point filtre__point--(\w+)"\s*>\s*</span>\s*([^<]*?)\s*(?:<span class="filtre__nombre">\s*(\d[\d ]*)\s*</span>)?\s*</button>', re.S)
TUILE = re.compile(r'<span class="chiffre__icone chiffre__icone--(\w+)">(?:(?!</div>).)*?</span>\s*<div class="chiffre__texte">\s*<span class="chiffre__libelle">([^<]*)</span>\s*<span class="chiffre__valeur">([^<]*)</span>', re.S)
PASTILLE = re.compile(r'class="pastille pastille--(\w+)[^"]*">(?:<span class="pastille__point"></span>)?(?:<svg\b.*?</svg>)?\s*([^<]+)', re.S)


def main():
    commit, S, V, reg = c.charger()
    tab = o.etats(reg)
    err, notes = [], []
    lus = 0
    for p in sorted(S):
        t = o.sans_bande(o.brut(p))
        t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S)
        pastilles = [(o.MOD_COULEUR.get(m.group(1), m.group(1)), c.ns(html.unescape(m.group(2))).strip()) for m in PASTILLE.finditer(t)]
        objets = [('filtre', m.group(1), m.group(2), m.group(3)) for m in FILTRE.finditer(t)]
        objets += [('tuile', m.group(1), m.group(2), m.group(3)) for m in TUILE.finditer(t)]
        for sorte, mod, lab, nb in objets:
            lab = c.ns(html.unescape(lab or '')).strip()
            if not lab:
                continue
            if sorte == 'tuile' and re.fullmatch(r'0', c.ns(nb or '').strip()):
                continue
            coul = o.MOD_COULEUR.get(mod)
            if coul is None:
                continue
            lus += 1
            mot = o.singulier(lab)
            attendu, ref = None, ''
            if mot in tab:
                attendu, ref = tab[mot], 'tableau des états : « %s »' % mot
            elif lab in tab:
                attendu, ref = tab[lab], 'tableau des états : « %s »' % lab
            else:
                memes = sorted({cc for cc, w in pastilles if w == mot or w.startswith(mot + ' ')})
                if len(memes) == 1:
                    attendu, ref = memes[0], 'pastille « %s » de la même page' % next(w for cc, w in pastilles if w == mot or w.startswith(mot + ' '))
            if attendu is None or attendu == o.neutre(coul):
                continue
            err.append(c.erreur(p, '%s « %s » en %s' % (sorte, lab, coul), 'en %s (%s)' % (attendu, ref), SRC + ' ; ' + o.source_etats(reg),
                                genre='%s d’une autre couleur que son état' % sorte, etat=mot, classe='%s--%s' % ('filtre__point' if sorte == 'filtre' else 'chiffre__icone', mod)))
    notes.append('%d filtres et tuiles de couleur lus' % lus)
    c.finir('filtre-couleur', err, notes, commit)


if __name__ == '__main__':
    main()
