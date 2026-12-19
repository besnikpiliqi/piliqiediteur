"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « par page » (étude V) : une liste ne montre jamais plus de lignes que son « Par page ».

Usage : python3 -I c-par-page.py [--commit <sha>] [--sortie resultats/<nom>/par-page.json]

Erreurs (pages suivies) :
 - lignes : la page montre un choix « Par page N » (option choisie de la liste déroulante, ou texte « N par page ») et un tableau
   de plus de N lignes de données ;
 - pied : le pied dit « de A à B sur M » avec B − A + 1 plus grand que N.
Une liste d'une page de la maquette qui en compte plus se coupe à N lignes, le pied disant « de 1 à N sur M » (QM95, option a :
le compteur garde sa forme, son nombre suit ce que la liste montre).
Pourquoi : aucun contrôle ne lisait le « Par page » (journaux E20.12, E23.11, E24.11, E25.1, E26.6 : de 28 à 51 lignes pour
« par page 25 », suites après U).
Règle : nouveau-piliqi.md l. 35 (zéro erreur : compteurs, ordre des listes) ; ecrans.md l. 33 (changer de page dans les lignes
de la période) ; QM95, option a.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

SRC = 'nouveau-piliqi.md l. 35 (zéro erreur) ; ecrans.md l. 33 ; QM95, option a'
PIED = re.compile(r'(?:de\s+)?(\d[\d ]*)\s*(?:à|–|-)\s*(\d[\d ]*)\s+sur\s+(\d[\d ]*)')
PAR_PAGE = re.compile(r'[Pp]ar page\s*:?\s*(\d{1,3})\b')
PAR_PAGE_2 = re.compile(r'(?<!sur )\b(\d{1,3}) (?:lignes |éléments )?par page\b')
PAS_UNE_LIGNE = re.compile(r'^(Solde d.ouverture|Solde de clôture|Solde à reporter|Report|À reporter|Totaux?\b|Total de la période|Sous-total)', re.I)


def lignes_donnees(t):
    return [l for l in t['lignes'] if not l['th'] and sum(1 for x in l['c'] if c.ns(x).strip()) >= 2 and len(l['c']) >= 2
            and not PAS_UNE_LIGNE.match(c.ns(l['c'][0]).strip())]


def entier(s):
    return int(re.sub(r'\D', '', s))


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    lus = 0
    for p, v in V.items():
        main_t = c.ns(v.get('main', ''))
        pp = [int(m.group(1)) for m in PAR_PAGE.finditer(main_t)] or [int(m.group(1)) for m in PAR_PAGE_2.finditer(main_t)]
        if not pp:
            continue
        n = pp[0]
        if len(set(pp)) > 1:
            notes.append('%s : plusieurs « par page » (%s), le premier lu' % (p, ', '.join(map(str, pp))))
        lus += 1
        tabs = [t for t in v.get('tableaux', []) if lignes_donnees(t)]
        for ti, t in enumerate(tabs):
            k = len(lignes_donnees(t))
            if k > n:
                err.append(c.erreur(p, '%d lignes montrées ; « par page %d »' % (k, n), 'au plus %d lignes ; pied « de 1 à %d sur %d »' % (n, n, k), SRC,
                                    genre='lignes', ou='tableau %d' % (ti + 1)))
        for x in v.get('pieds', []):
            m = PIED.search(x)
            if m:
                a, b = entier(m.group(1)), entier(m.group(2))
                if b - a + 1 > n:
                    err.append(c.erreur(p, '%s ; « par page %d »' % (x, n), 'au plus %d lignes par page' % n, SRC, genre='pied'))
    notes.append('%d pages avec un « par page » lues' % lus)
    c.finir('par-page', err, notes, commit)


if __name__ == '__main__':
    main()
