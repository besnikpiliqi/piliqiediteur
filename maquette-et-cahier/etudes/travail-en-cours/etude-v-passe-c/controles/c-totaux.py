"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « totaux » (étude V) : le total du pied d'une liste et les tuiles qui la comptent suivent ses lignes.

Usage : python3 -I c-totaux.py [--commit <sha>] [--sortie resultats/<nom>/totaux.json]

Erreurs (pages suivies, liste entière seulement : pied « de 1 à N sur N » égal au nombre de lignes, ou liste sans pied) :
 - total du pied : « Total TTC : X » (ou HT, TVA) écrit sous le tableau, hors de ses lignes, différent de la somme de la colonne
   du même nom (« TTC », « Total TTC », « Montant TTC ») ;
 - tuile active : la tuile choisie (« on ») d'une liste compte n, alors que le pied dit « sur N » (ou, sans pied, que le tableau
   montre plus de n lignes) ;
 - tuile d'état : une tuile qui porte le mot d'un état (« Pièce manquante », « À valider ») compte n, alors que la liste entière,
   tuile générale choisie, montre m lignes avec ce mot dans leur pastille.
Pourquoi : `calculs` ne lit pas un total écrit hors d'un <tfoot> ni les tuiles, et `compteurs` ne lit que les onglets (suites
après U, E5.4 et E5.7).
Règle : nouveau-piliqi.md l. 35 (zéro erreur : compteurs, totaux, ordre des listes) ; ecrans.md l. 17 avec QM95, option a (sur
une page à part, le nombre suit les lignes, l'élément reste).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'nouveau-piliqi.md l. 35 (zéro erreur : compteurs, totaux, ordre des listes) ; QM95, option a'
PIED = re.compile(r'(?:de\s+)?(\d[\d ]*)\s*(?:à|–|-)\s*(\d[\d ]*)\s+sur\s+(\d[\d ]*)')
TOTAL = re.compile(r'Total (TTC|HT|TVA)\s*:\s*([−–-]?\s?\d{1,3}(?:[  ]\d{3})*,\d{2})\s?€')
PAS_UNE_LIGNE = re.compile(r'^(Solde d.ouverture|Solde de clôture|Solde à reporter|Report|À reporter|Totaux?\b|Total de la période|Sous-total)', re.I)


def lignes_donnees(t):
    return [l for l in t['lignes'] if not l['th'] and sum(1 for x in l['c'] if c.ns(x).strip()) >= 2 and len(l['c']) >= 2
            and not PAS_UNE_LIGNE.match(c.ns(l['c'][0]).strip())]


def entier(s):
    return int(re.sub(r'\D', '', s))


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    vus_total = 0
    for p, v in V.items():
        tabs = [t for t in v.get('tableaux', []) if lignes_donnees(t)]
        pieds = []
        for x in v.get('pieds', []):
            m = PIED.search(x)
            if m:
                pieds.append((entier(m.group(1)), entier(m.group(2)), entier(m.group(3)), x))
        entiere = (not pieds) or (len(pieds) == 1 and pieds[0][0] == 1 and pieds[0][1] == pieds[0][2]
                                  and len(tabs) == 1 and len(lignes_donnees(tabs[0])) == pieds[0][2])
        # 1. total du pied
        main_t = c.ns(v.get('main', ''))
        for m in TOTAL.finditer(main_t):
            lab, mt = m.group(1), m.group(2)
            if any(m.group(0) in c.ns(' '.join(l['c'])) for t in tabs for l in t['lignes'] + t['pied']):
                continue  # total écrit dans une ligne du tableau : relève de `calculs`
            cand = []
            for t in tabs:
                cols = [c.ns(x).replace('↓', '').replace('↑', '').replace('↕', '').strip() for x in t['cols']]
                ic = next((i for i, h in enumerate(cols) if re.fullmatch(r'(Total |Montant )?%s' % lab, h)), None)
                if ic is not None:
                    cand.append((t, ic))
            if len(cand) != 1 or not entiere:
                continue
            t, ic = cand[0]
            somme, ok = 0, True
            for l in lignes_donnees(t):
                if ic >= len(l['c']):
                    ok = False
                    break
                ms = c.montants(l['c'][ic])
                if not ms:
                    ok = False
                    break
                somme += ms[0]
            if not ok:
                continue
            vus_total += 1
            affiche = c.centimes(mt)
            if affiche != somme:
                err.append(c.erreur(p, '« Total %s : %s € » sous %d lignes' % (lab, mt, len(lignes_donnees(t))),
                                    'somme de la colonne « %s » : %s' % (t['cols'][ic], c.euros(somme)), SRC, genre='total du pied'))
        # 2. tuile active
        tuiles = v.get('tuiles', [])
        actives = [x for x in tuiles if x.get('on') and re.fullmatch(r'\d[\d ]*', c.ns(x.get('v', '')).strip())]
        mots_puces = {}
        for t in tabs:
            for l in lignes_donnees(t):
                for x in l.get('p', []):
                    mots_puces.setdefault(c.ns(x[0]).strip(), 0)
        for x in actives:
            n = entier(x['v'])
            if pieds:
                if n != pieds[0][2]:
                    err.append(c.erreur(p, 'tuile « %s » %d ; %s' % (x['k'], n, pieds[0][3]), 'la tuile choisie compte les lignes de la liste : %d' % pieds[0][2], SRC,
                                        genre='tuile active'))
            elif len(tabs) == 1 and len(lignes_donnees(tabs[0])) > n:
                err.append(c.erreur(p, 'tuile « %s » %d ; lignes montrées : %d' % (x['k'], n, len(lignes_donnees(tabs[0]))),
                                    'liste entière : la tuile choisie compte %d' % len(lignes_donnees(tabs[0])), SRC, genre='tuile active'))
        # 3. tuile d'état, liste entière sous la tuile générale
        if entiere and len(tabs) == 1 and actives and not any(c.ns(x['k']).strip() in mots_puces for x in actives):
            lig = lignes_donnees(tabs[0])
            for x in tuiles:
                k = c.ns(x.get('k', '')).strip()
                if x.get('on') or k not in mots_puces or not re.fullmatch(r'\d[\d ]*', c.ns(x.get('v', '')).strip()):
                    continue
                n = entier(x['v'])
                m_ = sum(1 for l in lig if any(c.ns(y[0]).strip() == k for y in l.get('p', [])))
                if m_ != n:
                    err.append(c.erreur(p, 'tuile « %s » %d ; lignes de la liste avec « %s » : %d' % (k, n, k, m_),
                                        'la tuile compte les lignes de son état : %d' % m_, SRC, genre='tuile d’état'))
    notes.append('%d totaux de pied comparés à leur colonne (liste entière)' % vus_total)
    c.finir('totaux', err, notes, commit)


if __name__ == '__main__':
    main()
