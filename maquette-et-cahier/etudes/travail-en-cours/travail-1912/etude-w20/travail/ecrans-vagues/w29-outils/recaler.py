"""Recale la colonne « changement » du relevé W29 (fait sur le commit 9e5a6807 de la maquette) sur les règles
actuelles (commit 84734c3d de /home/user/piliqiediteur/.claude/rules), et tranche les points « À VÉRIFIER »
du relevé d'après ces règles.

Lancer avec : cd ecrans-vagues/w29-releve && python3 -I ../w29-outils/recaler.py
Lit releve-maquette.tsv et rows.json ; écrit releve-recale.tsv et releve-recale.md.
Rien d'autre n'est écrit. Les lignes des copies depart-* restent hors du relevé recalé (jamais touchées).
"""
import csv
import collections
import json
import os
import re

ICI = os.getcwd()
REGLES = '/home/user/piliqiediteur/.claude/rules/'


def ligne_regle(fichier, numero):
    """Texte de la ligne citée (pour vérifier que la citation tombe juste)."""
    with open(REGLES + fichier, encoding='utf-8') as f:
        lignes = f.read().split('\n')
    return lignes[numero - 1]


# Chaque citation est vérifiée : le mot clé doit être sur la ligne citée, sinon le script s'arrête.
CITATIONS = {
    ('comptes-et-equipe.md', 33): 'il a d\'office',
    ('comptes-et-equipe.md', 34): 'Facturer',
    ('comptes-et-equipe.md', 35): 'contre-passe',
    ('comptes-et-equipe.md', 36): 'lecture seule',
    ('comptes-et-equipe.md', 103): 'une caisse vide se fermant d\'elle-même',
    ('comptes-et-equipe.md', 107): 'sauf celles de vente',
    ('caisse-et-clotures.md', 18): 'Le propriétaire a',
    ('caisse-et-clotures.md', 40): 'Fermer ma caisse',
    ('societe-et-etablissements.md', 18): 'lecture seule',
    ('societe-et-etablissements.md', 20): 'Une société suspendue',
    ('paiements-et-avoirs.md', 31): 'le propriétaire dans chaque établissement',
    ('paiements-et-avoirs.md', 62): 'Le remboursement se note',
    ('api-et-webhooks.md', 16): 'L\'API publique',
    ('nouveau-piliqi.md', 35): 'Menus des images de la maquette',
    ('cabinets.md', 25): 'Facturer',
}
for (fichier, numero), mot in CITATIONS.items():
    if mot not in ligne_regle(fichier, numero):
        raise SystemExit('citation fausse : %s l. %d ne contient pas « %s »' % (fichier, numero, mot))

AJOUT_TRANSMISSION = (
    " ; ajout (règles actuelles) : la proposition n'attend que les caisses personnelles du propriétaire "
    "qui portent une vente, un encaissement ou un mouvement d'espèces, une caisse vide se fermant d'elle-même "
    "avec la mention « fermée automatiquement » (comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40) ; "
    "le nouveau propriétaire vend d'office et garde la caisse qu'il avait déjà ouverte (comptes-et-equipe.md "
    "l. 103) ; l'ancien propriétaire devient administrateur avec toutes les autorisations d'établissement sauf "
    "celles de vente (comptes-et-equipe.md l. 107)"
)
# T1, T2, T5, T6 ne parlent des caisses que par l'entrée « Les caisses » du menu : la phrase sur la caisse vide y
# est un rappel de règle, sans rien à dessiner ; la phrase sur les deux propriétaires reste à faire.
AJOUT_TRANSMISSION_RAPPEL = (
    " ; rappel de règle, rien à dessiner (la page ne parle pas des caisses) : la proposition n'attend que les "
    "caisses personnelles du propriétaire qui portent une vente, un encaissement ou un mouvement d'espèces, une "
    "caisse vide se fermant d'elle-même (comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40) ; à faire si "
    "le texte en parle : le nouveau propriétaire vend d'office et garde la caisse qu'il avait déjà ouverte "
    "(comptes-et-equipe.md l. 103) ; l'ancien propriétaire devient administrateur avec toutes les autorisations "
    "d'établissement sauf celles de vente (comptes-et-equipe.md l. 107)"
)
AJOUT_T7 = (
    " ; T7 : la caisse de S. Haddad qui retient la proposition doit porter une vente, un encaissement ou un "
    "mouvement d'espèces (vide, elle se fermerait d'elle-même et ne retiendrait rien) : le message ou la bande "
    "le dit (caisse-et-clotures.md l. 40)"
)
SUSPENDU_AVANT = ("À VÉRIFIER : société suspendue ou établissement cédé, garder « Caisse » seulement si le menu "
                  "d'un vendeur la garde en lecture seule")
SUSPENDU_APRES = (
    "tranché : « Caisse » se garde au menu, en lecture seule, comme au menu d'un responsable ou d'un vendeur "
    "d'un établissement en lecture seule (modèles images-module-06/E6.1-caisse-lecture-seule et "
    "images-module-19/E19.10-bandeau-cession-en-cours) : les règles qui valent pour tous, lecture seule comprise, "
    "s'appliquent au propriétaire (comptes-et-equipe.md l. 36 ; societe-et-etablissements.md l. 18 et l. 20)"
)
CAISSES_AVANT = ("pas de « Fermer ma caisse » à ajouter (aucune caisse ouverte à son nom sur l'image) : la bande le "
                 "justifie par là et non plus par la case")
CAISSES_APRES = (
    "« Fermer ma caisse » ajouté, toujours visible, grisé avec la bulle « Aucune vente, aucun encaissement ni "
    "aucun mouvement d'espèces à fermer. » puisqu'aucune caisse n'est ouverte à son nom sur l'image "
    "(caisse-et-clotures.md l. 18 et l. 40 ; modèle images-module-1d/images-module-06-E6.6-releves-aucune-caisse) ; "
    "la bande se récrit"
)
F610_APRES = (
    "tranché (décision de Claude, option recommandée, questions.md Q1) : le propriétaire crée toujours un avoir "
    "(comptes-et-equipe.md l. 33 et l. 35), la correction F6.10 ne le vise plus ; l'écran se redessine pour un "
    "compte sans l'autorisation « créer un avoir » (un vendeur de Montreuil), seul écran de la maquette qui montre "
    "un ticket sans le bouton « Avoir » : menu de ce vendeur, bouton « Avoir » absent, bande récrite (le bouton "
    "suit l'autorisation « créer un avoir »)"
)
N610_AVOIRS_AJOUT = " (paiements-et-avoirs.md l. 31 et l. 62)"
N222_APRES = (
    "hors vague : écran de l'API publique, refusée (api-et-webhooks.md l. 16) ; il ne se redessine pas, il se "
    "retire avec les autres pages de l'API, dans un lot à part (décision de Claude, option recommandée, "
    "questions.md Q2)"
)
INDEX06_APRES = (
    "index : récrire la légende F6.10 (ticket vu par un vendeur sans l'autorisation « créer un avoir »), "
    "la légende « sans « Fermer ma caisse » » (le bouton est toujours visible, grisé sans caisse ouverte : "
    "caisse-et-clotures.md l. 40) et la légende « sans « Nouveau paiement » » du propriétaire (il encaisse : "
    "comptes-et-equipe.md l. 33)"
)


def main():
    with open('releve-maquette.tsv', encoding='utf-8') as f:
        lignes = list(csv.reader(f, delimiter='\t'))
    tete, corps = lignes[0], lignes[1:]
    with open('rows.json', encoding='utf-8') as f:
        rows = {r['f']: r for r in json.load(f)}
    sortie = []
    compte = collections.Counter()
    hors_rows = []
    for chemin, nature, changement in corps:
        r = rows.get(chemin)
        if r is None:
            hors_rows.append(chemin)
        nom = chemin.rsplit('/', 1)[-1]
        nouveau = changement
        statut = 'à faire'
        regles = ''
        if nom.startswith('depart-'):
            statut = 'exclu : copie depart-*, jamais touchée'
            compte['depart'] += 1
        elif r is not None and r.get('retire'):
            statut = 'à retirer'
            regles = 'pages-retirees.tsv'
            compte['retirer'] += 1
        elif r is not None and r.get('cab'):
            statut = 'à faire avec W28 (cabinet)'
            regles = 'cabinets.md l. 25 ; « Ce que voit un cabinet »'
            compte['cabinet'] += 1
        if statut == 'à faire':
            if re.search(r'/(images-module-2-)?T[1-7]-transmission|N4\.13-transmission', chemin):
                if 'transmission' in chemin and 'T3-transmission-acceptee' not in chemin:
                    if re.search(r'T[1256]-transmission', chemin):
                        nouveau = changement + AJOUT_TRANSMISSION_RAPPEL
                        compte['transmission (rappel)'] += 1
                    else:
                        nouveau = changement + AJOUT_TRANSMISSION
                    if 'T7-transmission-caisse-ouverte' in chemin:
                        nouveau += AJOUT_T7
                    regles = 'comptes-et-equipe.md l. 103, l. 107 ; caisse-et-clotures.md l. 40'
                    compte['transmission'] += 1
            if SUSPENDU_AVANT in nouveau:
                nouveau = nouveau.replace(SUSPENDU_AVANT, SUSPENDU_APRES)
                regles = 'comptes-et-equipe.md l. 36 ; societe-et-etablissements.md l. 18, l. 20'
                compte['lecture seule'] += 1
            if CAISSES_AVANT in nouveau:
                nouveau = nouveau.replace(CAISSES_AVANT, CAISSES_APRES)
                regles = 'caisse-et-clotures.md l. 18, l. 40'
                compte['Fermer ma caisse'] += 1
            if 'F6.10-fiche-ticket-sans-bouton-avoir' in chemin:
                nouveau = F610_APRES
                regles = 'comptes-et-equipe.md l. 33, l. 35 ; questions.md Q1'
                compte['F6.10'] += 1
            if 'N6.10-avoirs-etablissement' in chemin and 'il peut rembourser' in nouveau:
                nouveau = nouveau + N610_AVOIRS_AJOUT
                regles = 'paiements-et-avoirs.md l. 31, l. 62'
                compte['N6.10 avoirs'] += 1
            if 'N22.2-api-et-webhooks' in chemin:
                nouveau = N222_APRES
                statut = 'hors vague (API refusée)'
                regles = 'api-et-webhooks.md l. 16 ; questions.md Q2'
                compte['API'] += 1
            if chemin == 'images-module-06/index.html':
                nouveau = INDEX06_APRES
                regles = 'caisse-et-clotures.md l. 40 ; comptes-et-equipe.md l. 33'
                compte['index 06'] += 1
            if 'À VÉRIFIER' in nouveau:
                compte['reste à vérifier'] += 1
        sortie.append([chemin, nature, nouveau, statut, regles, 'oui' if nouveau != changement else 'non'])
    with open('releve-recale.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['chemin', 'nature', 'changement', 'statut', 'regles', 'recale'])
        w.writerows(sortie)
    statuts = collections.Counter(s[3] for s in sortie)
    recales = [s for s in sortie if s[5] == 'oui']
    with open('releve-recale.md', 'w', encoding='utf-8') as f:
        f.write('# Relevé W29 recalé sur les règles actuelles\n\n')
        f.write('Relevé refait sur le commit 9e5a6807 de la maquette (`releve-maquette.tsv`, %d lignes), '
                'colonne « changement » recalée sur les règles du commit 84734c3d par `w29-outils/recaler.py`. '
                'Fichier : `releve-recale.tsv` (colonnes chemin, nature, changement, statut, regles, recale).\n\n'
                % len(corps))
        f.write('## Statuts\n\n')
        for k, v in sorted(statuts.items()):
            f.write('- %s : %d\n' % (k, v))
        f.write('\n## Recalages\n\n')
        for k, v in sorted(compte.items()):
            f.write('- %s : %d\n' % (k, v))
        f.write('\nLignes recalées : %d.\n\n' % len(recales))
        f.write('## Points « À trancher ou à vérifier par Claude » du relevé, tranchés par les règles\n\n')
        f.write('- F6.10 : le propriétaire crée toujours un avoir (comptes-et-equipe.md l. 33 et l. 35) ; '
                'l\'écran se redessine pour un vendeur sans l\'autorisation « créer un avoir », seul écran de la '
                'maquette qui montre un ticket sans « Avoir » (questions.md Q1, décision de Claude, option '
                'recommandée).\n')
        f.write('- N22.2 et N22.3 : l\'API publique est refusée (api-et-webhooks.md l. 16). N22.3 se retire (liste '
                'des retraits W29) ; N22.2 ne se redessine dans aucune vague et se retire avec les autres pages '
                'de l\'API (questions.md Q2).\n')
        f.write('- « Caisse » au menu d\'une société suspendue ou d\'un établissement cédé (PR5, '
                'N23.1-compte-societe-suspendue) : elle se garde, en lecture seule, comme au menu d\'un '
                'responsable ou d\'un vendeur (comptes-et-equipe.md l. 36 ; societe-et-etablissements.md l. 18 et '
                'l. 20 ; modèles E6.1-caisse-lecture-seule et E19.10-bandeau-cession-en-cours).\n')
        f.write('- Transmission (T1, T2, T5, T6, T7, N4.13) : la proposition n\'attend que les caisses personnelles '
                'du propriétaire qui ne sont pas vides, une caisse vide se fermant d\'elle-même '
                '(comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40) ; le nouveau propriétaire vend '
                'd\'office et garde sa caisse ouverte ; l\'ancien devient administrateur sans les autorisations '
                'de vente (l. 107). Sur T1, T2, T5 et T6, qui ne parlent des caisses que par l\'entrée « Les caisses » '
                'du menu, la phrase sur la caisse vide est un rappel de règle, sans rien à dessiner. T3 : l\'entrée '
                '« Cochez « Je vends moi-même ici » » s\'ôte (déjà au relevé).\n')
        f.write('- N6.10-caisses (propriétaire, « Les caisses ») : « Fermer ma caisse » s\'ajoute, toujours visible, '
                'grisé avec sa bulle, puisqu\'il a une caisse personnelle dans chaque établissement '
                '(caisse-et-clotures.md l. 18 et l. 40) ; l\'ancien relevé disait l\'inverse.\n')
        f.write('- Modèle « Retiré · « Caisse » » des copies depart-* : sans objet, les copies depart-* ne se '
                'touchent jamais (%d lignes exclues).\n' % statuts.get('exclu : copie depart-*, jamais touchée', 0))
        f.write('\n## Lignes absentes de rows.json\n\n')
        for c in hors_rows:
            f.write('- `%s` (index ajouté par ecrire.py, gardé tel quel)\n' % c)
        if not hors_rows:
            f.write('Aucune.\n')
        f.write('\n## Recalées\n\n')
        for s in recales:
            f.write('- `%s` (%s) : %s\n' % (s[0], s[3], s[2]))
    print('lignes', len(corps), dict(statuts), dict(compte), 'recalees', len(recales), 'hors rows', hors_rows)


main()
