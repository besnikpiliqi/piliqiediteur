"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « ordre annoncé » (étude V) : une liste datée dont l'ordre est annoncé le suit, ligne par ligne, même quand la
majorité de ses paires voisines ne le dit pas.

Usage : python3 -I c-ordre-annonce.py [--commit <sha>] [--sortie resultats/<nom>/ordre-annonce.json]

L'ordre d'une liste est annoncé :
 - par la flèche de l'en-tête de sa colonne de date (« Date ↓ ») ;
 - par un texte de la page : « du plus récent au plus ancien », « plus récents d'abord » (sens descendant), « du plus ancien
   au plus récent », « plus anciens d'abord » (sens montant) ;
 - par la forme d'un journal : page « Journal d'audit », « Journal des dossiers », « Journal des événements », ou colonne
   « Date (heure de Paris) », « Horodatage » : du plus récent au plus ancien (QM95 : « l'ordre des dates, du plus
   récent au plus ancien, que le journal annonce »).
Erreur : chaque ligne qui sort de ce sens (une par rupture). Une liste triée sur une autre colonne (flèche ailleurs) est
laissée ; une colonne « Instant » seule n'annonce rien (pages lues d'une ouverture, dans l'ordre de la lecture ; appels d'un
jeton ; journaux du système, rangés par gravité). Les listes sans ordre annoncé restent au contrôle `ordre` (seuil de 75 % des paires voisines).
Pourquoi : `ordre` laisse passer une liste dont moins de 75 % des paires voisines vont dans le même sens (E14.5, suites après U).
Règle : nouveau-piliqi.md l. 35 (zéro erreur : ordre des listes) ; QM95, option a (les lignes ajoutées prennent leur place
dans l'ordre des dates).
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

SRC = 'nouveau-piliqi.md l. 35 (zéro erreur : ordre des listes) ; QM95, option a'
H_DATE = re.compile(r'^(Date|Journée|Jour|Reçu le|Émise? le|Émis le|Créée? le|Validée? le|Instant|Date et heure|Horodatage|'
                    r'Date \(heure de Paris\)|Date facture|Date de la pièce|Quand)\b', re.I)
H_JOURNAL = re.compile(r'^(Date \(heure de Paris\)|Horodatage)$', re.I)
DESC = re.compile(r'du plus récent au plus ancien|plus récent(e)?s d.abord|les plus récent(e)?s en premier|tri(é|ée|és|ées)? par date décroissante', re.I)
ASC = re.compile(r'du plus ancien au plus récent|plus ancien(ne)?s d.abord|tri(é|ée|és|ées)? par date croissante', re.I)
H1_JOURNAL = re.compile(r'^Journal (d.audit|des dossiers|des événements|des connexions|du dossier|de l.éditeur)', re.I)
DT = re.compile(r'(?<![\d/])(\d{2})/(\d{2})/(\d{4})(?:\s*(?:à\s*)?(\d{2})[:h](\d{2}))?')


def instant(s):
    m = DT.search(c.ns(s))
    if not m:
        return None
    try:
        return datetime.datetime(int(m.group(3)), int(m.group(2)), int(m.group(1)), int(m.group(4) or 0), int(m.group(5) or 0))
    except ValueError:
        return None


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    vues = 0
    for p, v in V.items():
        main_t = c.ns(v.get('main', ''))
        h1 = ' '.join(v.get('h1', []))
        for ti, t in enumerate(v.get('tableaux', [])):
            cols = [c.ns(x) for x in t['cols']]
            fl = [(i, h) for i, h in enumerate(cols) if '↓' in h or '↑' in h]
            idate = next((i for i, h in enumerate(cols) if H_DATE.match(h.replace('↓', '').replace('↑', '').replace('↕', '').strip())), None)
            if idate is None:
                continue
            if fl and fl[0][0] != idate:
                continue
            sens, pourquoi = None, ''
            if fl:
                sens, pourquoi = (-1 if '↓' in fl[0][1] else 1), 'flèche de la colonne « %s »' % cols[idate]
            elif DESC.search(main_t) and not ASC.search(main_t):
                sens, pourquoi = -1, 'texte de la page : « %s »' % DESC.search(main_t).group(0)
            elif ASC.search(main_t) and not DESC.search(main_t):
                sens, pourquoi = 1, 'texte de la page : « %s »' % ASC.search(main_t).group(0)
            elif H_JOURNAL.match(cols[idate].replace('↕', '').strip()) or H1_JOURNAL.match(h1.strip()):
                sens, pourquoi = -1, 'journal (« %s ») : du plus récent au plus ancien' % (h1.strip() or cols[idate])
            if sens is None:
                continue
            rangs = []
            for li, l in enumerate(t['lignes']):
                if idate < len(l['c']):
                    x = instant(l['c'][idate])
                    if x:
                        rangs.append((li, x, c.ns(l['c'][idate]).strip(), ' | '.join(c.ns(y) for y in l['c'])[:180]))
            if len(rangs) < 2:
                continue
            vues += 1
            for a, b in zip(rangs, rangs[1:]):
                if (sens == 1 and b[1] < a[1]) or (sens == -1 and b[1] > a[1]):
                    err.append(c.erreur(p, '%s puis %s (ligne %d : %s)' % (a[2], b[2], b[0] + 1, b[3]),
                                        'du %s (%s)' % ('plus ancien au plus récent' if sens == 1 else 'plus récent au plus ancien', pourquoi),
                                        SRC, genre='ordre annoncé', ou='tableau %d' % (ti + 1)))
    notes.append('%d listes datées à ordre annoncé lues' % vues)
    c.finir('ordre-annonce', err, notes, commit)


if __name__ == '__main__':
    main()
