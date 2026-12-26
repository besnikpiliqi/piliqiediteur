"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « cellule d'état » (étude V) : dans une colonne « État » ou « Statut », chaque mot d'état de la cellule est dans sa
pastille, même quand une autre pastille est déjà dans la cellule.

Usage : python3 -I c-cellule-etat.py [--commit <sha>] [--sortie resultats/<nom>/cellule-etat.json]

Erreur : une cellule d'une colonne « État », « Statut » ou « Etat » qui a au moins une pastille, et dont le texte, pastilles
ôtées, a un morceau qui commence par un mot du tableau des états (suivi d'une fin de mot, ou d'un complément collé : « En
stockdepuis 7 jours ») : ce mot est écrit en texte nu à côté d'une pastille. Le mot de la pastille repris dans une précision
(« ✓ Validée », puis « Validée par le cabinet ») n'est pas un second état. Une erreur par mot, par tableau et par page (le nombre de lignes est donné).
Pourquoi : `etats` (genre « sans pastille ») ne lit que les cellules sans aucune pastille ; une pastille voisine (« Prix à
fixer ») cache le mot nu (« En stock », E12.3, suites après U).
Règle : ecrans.md l. 65 (« chaque état a une couleur et un mot ») ; tableau des états (etude-u/etats-et-couleurs.md, QM94).
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

H_ETAT = re.compile(r'^(État|Statut|Etat|État de la ligne)\s*[↓↑↕]?$', re.I)
SRC = 'ecrans.md l. 65 (« chaque état a une couleur et un mot »)'


def main():
    commit, S, V, reg = c.charger()
    tab = o.etats(reg)
    mots = sorted(tab, key=len, reverse=True)
    err, notes = [], []
    trouves = collections.defaultdict(list)
    lues = 0
    for p, v in V.items():
        for ti, t in enumerate(v.get('tableaux', [])):
            cols = [c.ns(x).strip() for x in t['cols']]
            ie = next((i for i, h in enumerate(cols) if H_ETAT.match(h)), None)
            if ie is None:
                continue
            for li, l in enumerate(t['lignes']):
                if l['th'] or ie >= len(l['c']):
                    continue
                tx = c.ns(l['c'][ie]).strip()
                ps = [c.ns(x[0]).strip() for x in l.get('p', []) if x[0] and c.ns(x[0]).strip() in tx]
                if not ps:
                    continue
                lues += 1
                reste = tx
                for x in sorted(ps, key=len, reverse=True):
                    reste = reste.replace(x, ' | ')
                reste = c.ns(reste).strip(' |')
                if not reste:
                    continue
                for m in mots:
                    # le mot au début d'un morceau, suivi d'une fin de mot ou d'un complément collé (« En stockdepuis 7 jours »)
                    if re.search(r'(^|\|\s*)%s(?![a-zà-ÿ’\'])|(^|\|\s*)%s(?=depuis|le\b|par\b|du\b)' % (re.escape(m), re.escape(m)), reste):
                        # le même mot que la pastille, repris dans une précision (« ✓ Validée » puis « Validée par le cabinet ») :
                        # ce n'est pas un second état
                        if any(m.lower() in x.lower() for x in ps):
                            break
                        trouves[(p, ti, m, cols[ie])].append((li, tx, ' | '.join(l['c'])[:160]))
                        break
    for (p, ti, m, col), ls in sorted(trouves.items()):
        li, tx, lig = ls[0]
        err.append(c.erreur(p, '« %s » en texte nu à côté d’une pastille (%d ligne%s ; ex. : %s)' % (m, len(ls), 's' if len(ls) > 1 else '', lig),
                            '« %s » dans sa pastille %s' % (m, tab[m]), SRC + ' ; ' + o.source_etats(reg), genre='mot nu à côté d’une pastille',
                            ou='tableau %d, colonne « %s », lignes %s' % (ti + 1, col, ', '.join(str(x[0] + 1) for x in ls)), etat=m, lignes=len(ls)))
    notes.append('%d cellules d’état avec au moins une pastille lues' % lues)
    c.finir('cellule-etat', err, notes, commit)


if __name__ == '__main__':
    main()
