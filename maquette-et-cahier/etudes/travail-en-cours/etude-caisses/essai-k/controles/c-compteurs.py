"""Contrôle « compteurs » : les nombres des onglets, des pastilles et des pieds de liste (« Affichage de 1 à 20 sur 52 ») s'accordent
avec les lignes montrées quand la liste est entière.

Usage : python3 -I c-compteurs.py [--commit 4f55a495] [--sortie resultats/<date>/compteurs.json]

Erreurs :
 - pied : « de A à B sur N » avec A > B, B > N, ou B − A + 1 différent du nombre de lignes du tableau de la liste ;
 - onglet : l'onglet (ou le filtre) actif compte n alors que le pied de la liste dit « sur N » ;
 - liste entière : sans pied ni pagination, l'onglet actif compte n alors que la liste unique de la page montre plus de n lignes
   (moins de lignes sans pagination ne prouve rien : l'image peut couper la liste ; les filtres des cartes « À faire », qui
   comptent des cartes et non les lignes d'un tableau d'aperçu, sont laissés) ;
 - somme : un onglet « Tout » (« Tous », « Toutes ») qui ne vaut pas la somme des autres onglets du même groupe, quand ceux-ci
   se partagent la liste (chaque ligne est d'un seul onglet : types de documents) ;
 - en-tête : un en-tête « N entrées » (journal d'audit) qui ne dit pas le même nombre que le pied de la liste (« sur N »).
Règle : nouveau-piliqi.md l. 35 (zéro erreur : compteurs, totaux et ordre des listes) ; aucun écran ne lit plus que ce qu'il
montre (developpement.md).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

PIED = re.compile(r'(?:de\s+)?(\d[\d ]*)\s*(?:à|–|-)\s*(\d[\d ]*)\s+sur\s+(\d[\d ]*)')
SRC = 'nouveau-piliqi.md l. 35 (zéro erreur : compteurs, totaux et ordre des listes) ; pied « Affichage de … » de la maquette'
# en-tête d'un journal : « Journal d'audit 18 entrées. »
ENTREES = re.compile(r'(?<![\d,])(\d{1,3}(?:[ \u202f\u00a0]\d{3})*)\s+entrées?\b')


# Lignes qui ne sont pas des lignes de la liste : solde d'ouverture ou de clôture, report, totaux de la période (grand livre,
# balance, relevé). Un pied « Lignes 1 à 10 sur 24 » ne les compte pas.
PAS_UNE_LIGNE = re.compile(r'^(Solde d.ouverture|Solde de clôture|Solde à reporter|Report|À reporter|Totaux?\b|Total de la période|Totaux de la période|Sous-total)', re.I)


def lignes_donnees(t):
    return [l for l in t['lignes'] if not l['th'] and sum(1 for x in l['c'] if c.ns(x).strip()) >= 2 and len(l['c']) >= 2
            and not PAS_UNE_LIGNE.match(c.ns(l['c'][0]).strip())]


def entier(s):
    return int(re.sub(r'\D', '', s))


def main():
    commit, S, V, reg = c.charger()
    err = []
    for p, v in V.items():
        tabs = [t for t in v.get('tableaux', []) if lignes_donnees(t)]
        tailles = [len(lignes_donnees(t)) for t in tabs]
        pieds = []
        for x in v.get('pieds', []):
            m = PIED.search(x)
            if m:
                pieds.append((entier(m.group(1)), entier(m.group(2)), entier(m.group(3)), x))
        for a, b, n, x in pieds:
            if a > b or b > n:
                err.append(c.erreur(p, x, 'de A à B sur N avec A ≤ B ≤ N', SRC, genre='pied'))
                continue
            vu = b - a + 1
            if tabs and vu not in tailles:
                err.append(c.erreur(p, '%s ; lignes montrées : %s' % (x, ', '.join(map(str, tailles))), '%d lignes montrées (de %d à %d)' % (vu, a, b), SRC, genre='pied'))
        actifs = [k for k in v.get('compteurs', []) if k['on']]
        if pieds and actifs:
            n = pieds[0][2]
            for k in actifs:
                if k['n'] != n and not re.search(r'(retard|attente|traiter|non lus?|nouveau|à faire)', k['l'], re.I):
                    err.append(c.erreur(p, '« %s » %d ; %s' % (k['l'], k['n'], pieds[0][3]), 'l’onglet actif compte les lignes de la liste : %d' % n, SRC, genre='onglet'))
        elif actifs and not pieds and len(tabs) == 1 and not re.search(r'(Suivant|Précédent|›|»)\s*$', c.ns(v.get('main', ''))[-200:]) \
                and not any(re.fullmatch(r'(Urgent|En attente|Pour information)', k['l'].strip()) for k in v.get('compteurs', [])):
            # (les filtres « Tout · Urgent · En attente · Pour information » comptent les cartes « À faire », pas les lignes d'un aperçu)
            nb = tailles[0]
            for k in actifs:
                if nb > k['n'] and not re.search(r'(retard|attente|traiter|non lus?|nouveau|à faire)', k['l'], re.I):
                    err.append(c.erreur(p, '« %s » %d ; lignes montrées : %d' % (k['l'], k['n'], nb), 'liste entière : l’onglet actif compte %d' % nb, SRC, genre='liste entière'))
        # en-tête « N entrées » : le même nombre que le pied de la liste
        if pieds:
            for m in ENTREES.finditer(c.ns(v.get('main', ''))):
                if entier(m.group(1)) != pieds[0][2]:
                    err.append(c.erreur(p, '« %s » ; %s' % (m.group(0).strip(), pieds[0][3]), 'l’en-tête compte les lignes de la liste : %d' % pieds[0][2], SRC, genre='en-tête'))
        # « Tout » = somme des autres onglets quand ils sont des types de documents
        comp = v.get('compteurs', [])
        for i, k in enumerate(comp):
            if re.fullmatch(r'(Tout|Tous|Toutes)', k['l'].strip()):
                autres = []
                for x in comp[i + 1:]:
                    if re.fullmatch(r'(Tout|Tous|Toutes)', x['l'].strip()):
                        break
                    autres.append(x)
                if autres and all(re.fullmatch(r'(Factures?|Tickets?|Avoirs?|Devis|Reçus?.*|Acomptes?|Contrats?)', x['l'].strip()) for x in autres):
                    s = sum(x['n'] for x in autres)
                    if s != k['n']:
                        err.append(c.erreur(p, ' ; '.join('« %s » %d' % (x['l'], x['n']) for x in [k] + autres), '« %s » = %d (somme des autres onglets)' % (k['l'], s), SRC, genre='somme'))
    c.finir('compteurs', err, [], commit)


if __name__ == '__main__':
    main()
