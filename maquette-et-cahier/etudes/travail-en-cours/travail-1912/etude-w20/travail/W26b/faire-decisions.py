"""Lot W26b : écrit travail/W26/decisions-w26b.json, la décision de chacun des 104 boutons restants du relevé 6
(travail/W25/releve-6.json : 103 visibles sur une page sans fenêtre ouverte, 1 dans une fenêtre).

Chaque entrée a la forme des fichiers de propositions du lot W25 (lue par travail/W25/controle-propositions.py et
travail/W25/reporter-propositions.py) : partie, page, index, libelle, decision (page | hors | affichage | laisser),
cible (decision page) ou cible_hors ("NN:page", decision hors), raison, au_plus_proche (facultatif) ;
et, pour la porte et le report après le dessin :
  zone, rang (rang du bouton parmi ceux de même libellé et de même zone sur sa page), contexte (texte autour) ;
  dessin : "W26b-n" quand la cible est une page nouvelle du lot W26b, encore à dessiner ;
  corriger : "NN:page" quand le bouton disparaît par la correction de sa page (decision laisser : rien à relier).

Usage : python3 -I faire-decisions.py        écrit travail/W26/decisions-w26b.json (refait de zéro, à chaque fois)
"""
import json
import os

ICI = os.path.dirname(os.path.abspath(__file__))
W = os.path.dirname(os.path.dirname(ICI))
SORTIE = os.path.join(W, 'travail', 'W26', 'decisions-w26b.json')

# Pages nouvelles du lot W26b (voir lots/W26b.json)
X1F = 'X1-inscription-close-telecharger-mes-donnees'                    # W26b-1, partie 2
N1710 = 'N17.10-impots-et-taxes-depot-note-expert-comptable-declare'    # W26b-2, partie 17
N1712 = 'N17.12-charge-validee-collaboratrice'                          # W26b-3, partie 17
ENC = 'R14.1-fenetre-encaissements-carte-troc-nantes'                   # W26b-4, partie 14
REGL = 'R14.1-fenetre-reglement-du-deposant'                            # W26b-5, partie 14

# Pages à corriger (voir lots/W26b.json, pages_a_corriger)
C_X1 = '2:X1-inscription-close-menu-du-compte'
C_N39 = '03:N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare'
C_N142 = '14:N14.2-tva-ca3-notee-vue-expert-comptable-declare'
C_N134 = '13:N13.4-comptabilite-tenue-par-le-cabinet-controles'

R_MENU_JP = ('ecrans.md l. 99 (l’expert-comptable déclaré n’a pas « Factures reçues ») ; cabinets.md l. 84 '
             '(il ouvre « Rémunérations » sous le partage « paie » et « Associés et dividendes » sous '
             '« juridique ») : la page garde l’ancien menu de E14.1 ; corrigée avec le menu de roles:REF-5-menu-expert-comptable-declare, '
             'l’entrée disparaît')
R_VIGIL = ('cabinets.md, vigilance anti-blanchiment : la carte « 1 vigilance à revoir » ouvre la revue de la vigilance du dossier '
           '0427, déjà dessinée pour Claire D. ; même lien que la même carte des pages R26.x (#88)')
R_DOSSIERS = 'fil « Dossiers › Dossier 0427 » : la liste des dossiers d’Inès B., même cible que l’entrée « Dossiers » du menu de la même page'
R_DOSSIERS_PR = 'fil « Dossiers › Dossier 0427 » : la liste des dossiers de Paul R., même cible que l’entrée « Dossiers » du menu de la même page'
R_MONTEMPS_C = ('production-comptable-du-cabinet.md, temps passé : une saisie non facturée se corrige ; la fenêtre « Corriger la saisie '
                'de temps » d’Inès B. est dessinée (ligne Hôtel des Tilleuls) : au plus proche pour les autres lignes')
R_MONTEMPS_R = 'une saisie non facturée se retire : fenêtre de confirmation du retrait déjà dessinée pour Inès B.'

T = {
    0: dict(decision='page', cible=X1F, dessin='W26b-1',
            raison='inscription-et-verification.md l. 50 et connexion-et-securite.md l. 59 : « Télécharger mes données » ouvre la '
                   'fenêtre de téléchargement (JSON ou PDF, mot de passe actuel) ; celle de C. Ferrand (2b:P16) n’est pas reliable '
                   '(compte d’une inscription close, sorte inconnue de relier.py) : fenêtre dessinée pour J. Lambert'),
    1: dict(decision='laisser', corriger=C_X1,
            raison='inscription-et-verification.md l. 50 : un compte d’une inscription close ne voit que « Télécharger mes données », '
                   '« Votre profil » et « Déconnexion » ; la cloche (et « Inscrire la société de nouveau », « Me déconnecter ») de '
                   'X1-inscription-close-menu-du-compte, dessinée sur l’ancien fond, disparaît par sa correction (fond 1d)'),
    2: dict(decision='page', cible=X1F, dessin='W26b-1', toutes_occurrences=True,
            raison='même geste que la page X1-inscription-close : fenêtre de téléchargement de J. Lambert (W26b-1) ; après la '
                   'correction de la page, chaque « Télécharger mes données » (menu ouvert et page) y mène'),
    3: dict(decision='page', cible='N2-fenetre-changer-mot-passe-expert-comptable-decla',
            raison='connexion-et-securite.md l. 53 : même fenêtre, même compte (S. Marchetti), après un premier changement'),
    4: dict(decision='page', cible='N2-fenetre-mettre-service-double-authentification-e',
            raison='connexion-et-securite.md, double authentification : même fenêtre, même compte (S. Marchetti)'),
    5: dict(decision='hors', cible_hors='26:N25.2-administration-societe-cabinet-vue-proprietaire',
            raison='ecrans.md l. 104 : Claire D. passe de l’espace du cabinet à l’administration de la société du cabinet '
                   '(passage entre ses deux espaces, permis par relier.py, niveau 0)'),
    6: dict(decision='hors', cible_hors='26:N26.1-revue-annuelle-vigilance-dossier-cabinet', raison=R_VIGIL),
    7: dict(decision='hors', cible_hors='26:N26.1-revue-annuelle-vigilance-dossier-cabinet', raison=R_VIGIL),
    8: dict(decision='hors', cible_hors='26:N26.1-revue-annuelle-vigilance-dossier-cabinet', raison=R_VIGIL),
    9: dict(decision='laisser', corriger=C_N39, raison=R_MENU_JP),
    10: dict(decision='laisser', corriger=C_N39, raison=R_MENU_JP),
    11: dict(decision='laisser', corriger=C_N39, raison=R_MENU_JP),
    12: dict(decision='hors', au_plus_proche=True, cible_hors='11:E11.1-tableau-de-bord-d-un-etablissement',
             raison='carte de l’établissement en tête du menu : elle suit l’entrée « Tableau de bord » qui la suit, comme la même '
                    'carte de N6.14-modele-repete (relier.py, carte EXCLUS)'),
    13: dict(decision='hors', au_plus_proche=True, cible_hors='11:E11.1-tableau-de-bord-d-un-etablissement',
             raison='carte de l’établissement en tête du menu : comme la même carte de N6.14-modele-repete'),
    14: dict(decision='page', cible='N10.4-mes-notes-de-frais', au_plus_proche=True,
             raison='entrée « Mes notes de frais » du vendeur : même page que l’entrée de N10.9-mes-vehicules (le nom changé en '
                    '« Nadia Roux » n’y est pas encore : autre exemple)'),
    15: dict(decision='page', cible='N11.4-grand-livre-telecharger',
             raison='même geste que « XLSX » et « Télécharger (PDF) » de la page : fenêtre de téléchargement du grand livre'),
    16: dict(decision='page', cible='N11.1-accueil-societe-vu-expert-comptable-declare-c-ma',
             raison='carte de la société en tête du menu de C. Martin : son accueil « Bonjour », même compte'),
    17: dict(decision='page', cible='N11.1-accueil-societe-vu-expert-comptable-declare-c-ma',
             raison='carte de la société en tête du menu de C. Martin : son accueil « Bonjour », même compte'),
    18: dict(decision='hors', cible_hors='18:N18.2-revue-annuelle-vigilance-dossier',
             raison='même carte « 1 vigilance à revoir » de l’accueil : même lien que F18.2-R13.1-accueil-proprietaire #82'),
    19: dict(decision='hors', cible_hors='16:N16.5-fenetre-figer-novembre-dossier-cote-cabinet', au_plus_proche=True,
             raison='production-comptable-du-cabinet.md : le chef de mission fige les mois ; fenêtre « Figer novembre » de Paul R. '
                    'déjà dessinée (dossier 0427 au lieu de 0633)'),
    20: dict(decision='hors', cible_hors='16:N16.4-fenetre-affecter-operation-cote-cabinet', au_plus_proche=True,
             raison='banque du dossier tenu par le cabinet : fenêtre « Affecter une opération » d’Inès B., comme « Affecter » #55 et '
                    '#57 de la même page'),
    25: dict(decision='laisser', corriger=C_N134,
             raison='livre-de-police-et-occasion.md l. 34 (un rachat sans pièce d’identité est refusé, une pièce ne se complète pas '
                    'après coup) et cabinet-hors-des-etablissements.md l. 19 (le cabinet ne voit ni le livre ni la pièce d’identité) : '
                    'le contrôle « pièce d’identité du vendeur non enregistrée » et son « Corriger » ne peuvent pas exister ; corrigé, '
                    'le contrôle se lit « Chaque rachat a son bon de rachat signé », sans bouton'),
    36: dict(decision='affichage', raison='case « Tout sélectionner » : geste d’affichage, comme sur les autres pages du suivi des pièces'),
    44: dict(decision='page', cible='R14.2-fenetre-ajouter-une-charge',
             raison='case vide du tableau des charges par mois : « Ajouter une charge », comme les autres cases vides (même compte)'),
    57: dict(decision='affichage',
             raison='methodes-du-cabinet.md l. 46 : « Expliquer » ouvre l’explication écrite sur la feuille, comme sur '
                    'N17.13-feuille-maitresse-d-un-cycle'),
    58: dict(decision='hors', cible_hors='14:N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob',
             raison='prorata-et-credit-de-tva.md, crédit de TVA de départ : fenêtre « Corriger » de Jean P. déjà dessinée'),
    59: dict(decision='page', cible='N17.12-correction-charge-validee-formulaire-charge-edit',
             raison='charges-et-tva.md : une charge validée se corrige ; fenêtre de Jean P. déjà dessinée'),
    60: dict(decision='page', cible='N17.12-correction-charge-validee-formulaire-charge-edit', au_plus_proche=True,
             raison='charges-et-tva.md : une charge validée se corrige ; fenêtre de Jean P. déjà dessinée (autre ligne)'),
    61: dict(decision='page', cible=N1712, dessin='W26b-3',
             raison='charges-et-tva.md l. 20 : la collaboratrice comptable valide ; « Valider » change l’état de la charge sans '
                    'fenêtre : page d’après dessinée (Transport de marchandises validée)'),
    80: dict(decision='page', cible=N1710, dessin='W26b-2',
             raison='cabinets.md l. 83 : l’expert-comptable déclaré note les dépôts de la société ; la page d’après de J. Masson '
                    '(N17.10-impots-et-taxes-depot-note) est d’une société (cabinet ↔ société refusé) : page d’après dessinée pour Jean P.'),
    83: dict(decision='page', cible='N19.2-fiche-comptage-brouillon',
             raison='achats-et-stock.md, comptages : la fiche de comptage en brouillon, même compte (H. Perrin)'),
    84: dict(decision='page', cible='N19.4-casse-motif-vide', au_plus_proche=True,
             raison='achats-et-stock.md, casses : la fiche de casse en brouillon (motif à choisir), même compte'),
    85: dict(decision='page', cible='N19.4-don-valide-attestation-attendue',
             raison='don CAS-MTR-2027-0003 : sa fiche, attestation attendue, comme le lien de N19.1-comptages-et-casses'),
    86: dict(decision='hors', cible_hors='07:E7.9-identite-de-la-societe-mediateur',
             raison='documents-de-vente.md, médiateur de la consommation : identité de la société, même compte (S. Haddad)'),
    87: dict(decision='hors', cible_hors='07:N7.5-preuves-et-visas-a-suivre', au_plus_proche=True,
             raison='territoires-et-ventes-hors-de-france.md, preuves d’exonération : page « Preuves et visas à suivre » '
                    '(autre compte de la société)'),
    88: dict(decision='page', cible='N19.4-don-valide-attestation-attendue', au_plus_proche=True,
             raison='don sans attestation : fiche du don, attestation attendue (autre établissement : autre exemple)'),
    89: dict(decision='hors', cible_hors='07:N7.9-ventes-dans-l-union',
             raison='état récapitulatif des ventes dans l’Union : page « Ventes dans l’Union », même compte (S. Haddad)'),
    90: dict(decision='affichage', raison='« Exporter (CSV ou Excel) » : téléchargement d’un fichier, bulle « Fichier téléchargé. »'),
    91: dict(decision='hors', au_plus_proche=True, cible_hors='11:E11.1-tableau-de-bord-d-un-etablissement',
             raison='carte de l’établissement en tête du menu : comme la même carte de N19.12-fiche-modele'),
    92: dict(decision='page', cible='N19.11-produits-groupes-par-modele',
             raison='« Annuler » d’un nouveau modèle : retour aux produits groupés par modèle, même compte (K. Benali)'),
    93: dict(decision='hors', cible_hors='13:N13.1-fiche-d-un-membre', au_plus_proche=True,
             raison='equipe-du-cabinet.md : fiche d’un membre, comme « Voir la fiche » #72 de R3.5 (même carte)'),
    94: dict(decision='hors', cible_hors='13:N13.1-fenetre-noter-date-fin-relation-avec-client-dont',
             raison='equipe-du-cabinet.md, vigilance et sa conservation : fenêtre « Noter la date de fin de la relation » de Café '
                    'Rivoli, même compte (Claire D.)'),
    95: dict(decision='hors', cible_hors='26:N26.1-revue-annuelle-vigilance-dossier-cabinet', raison=R_VIGIL),
    96: dict(decision='affichage', raison='filtre de mois : geste d’affichage, comme « Janv. » à « Nov. » de la même page'),
    97: dict(decision='page', au_plus_proche=True, cible='N26.2-palette-ctrl-k-ouverte-vue-s-haddad-proprietaire',
             raison='ecrans.md, palette Ctrl K : palette d’un propriétaire (autre exemple, même sorte), comme les autres pages de '
                    'Claire D. dans le panneau de Cabinet Exemple'),
    98: dict(decision='hors', cible_hors='07:F7.1-creer-devis-natures-et-mentions', au_plus_proche=True,
             raison='ecrans.md l. 101 et inscription-et-verification.md l. 72 : l’établissement du cabinet a les écrans de tout '
                    'établissement ; création d’un devis (autre exemple)'),
    99: dict(decision='hors', au_plus_proche=True, cible_hors='06:N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop',
             raison='ecrans.md l. 101 : « Les caisses » de l’établissement, comme l’entrée de menu « Les caisses » de la même page'),
    100: dict(decision='hors', cible_hors='06:E6.2-factures-nature-et-recherche', au_plus_proche=True,
              raison='facture d’honoraires en retard : liste des factures (compteur « En retard »), autre exemple'),
    101: dict(decision='hors', cible_hors='06:E6.2-factures-nature-et-recherche', au_plus_proche=True,
              raison='brouillon de facture : liste des factures (« À émettre », brouillons), autre exemple'),
    102: dict(decision='hors', au_plus_proche=True, cible_hors='06:N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr',
              raison='avoir non utilisé : liste des avoirs, comme l’entrée de menu « Avoirs » de la même page'),
    103: dict(decision='hors', cible_hors='2b:C1-connexion-v2',
              raison='bandeau de maintenance de la page de connexion : « Se connecter » mène à la connexion, comme sur les autres pages'),
}
# Groupes
for k in range(21, 25):
    T[k] = dict(T[20])
for k in range(26, 36):
    T[k] = None  # rempli plus bas selon le libellé (Z- ou FAC-)
T[37] = dict(decision='page', cible=ENC, dessin='W26b-4',
             raison='l’encaissement TK-NTE-2027-008041 (23/11/2027, carte, Nantes · Talensac, Troc Multimédia) n’a pas de fenêtre : '
                    'R14.1-fenetre-encaissements montre les pièces d’un autre client (Lebrun Mobile) ; fenêtre dessinée (W26b-4)')
T[39] = dict(decision='page', cible=REGL, dessin='W26b-5',
             raison='cabinet-hors-des-etablissements.md l. 20 : le règlement d’un déposant se lit sur sa pièce d’achat ; aucune fenêtre '
                    'ne montre ce règlement (DV-NTE-2027-0031, Étienne Gaillard) ; E12.4 est du côté de la société et montre d’autres dépôts : '
                    'fenêtre dessinée (W26b-5)')
PIECES = {
    38: '14:R14.1-fenetre-facture-d-achat-piece-manquante',
    40: '14:R14.1-piece-et-questions', 41: '14:R14.1-fenetre-piece-en-question',
    42: '14:R14.1-fenetre-rachat',
}
for k, c in PIECES.items():
    T[k] = dict(decision='page', cible=c.split(':', 1)[1], au_plus_proche=True,
                raison='pièce du suivi des pièces : sa fenêtre, comme le même numéro sur les autres pages d’Inès B.')
for k in (43, 45):
    T[k] = dict(decision='hors', cible_hors='17:N17.12-modification-charge-formulaire-edition', au_plus_proche=True,
                raison='charges-et-tva.md l. 20 et equipe-du-cabinet.md l. 39 : une charge « à valider » se modifie par qui la '
                       'saisit (l’assistant saisit sans valider ; sans signataire, la saisie reste possible) ; fenêtre « Modifier une '
                       'charge » d’Inès B. (autre exemple, même sorte)')
for k in (46, 47, 48):
    T[k] = dict(decision='laisser', corriger=C_N142, raison=R_MENU_JP)
for k in (51, 81):
    T[k] = dict(decision='hors', cible_hors='13:R13.3-dossiers-membre', raison=R_DOSSIERS)
for k in (49, 50, 53, 54, 55, 56, 82):
    T[k] = dict(decision='hors', cible_hors='13:N13.2-page-dossiers-vue-pr-paul-r', raison=R_DOSSIERS_PR)
T[52] = dict(decision='hors', cible_hors='13:N13.2-page-dossiers-vue-sv-sarah-v',
             raison='fil « Dossiers › Dossier 0427 » : la liste des dossiers de Sarah V., même cible que l’entrée « Dossiers » du menu')
for k in range(62, 80):
    T[k] = None  # rempli plus bas selon le libellé


def main():
    les = json.load(open(os.path.join(ICI, 'les-104.json'), encoding='utf8'))
    ctx = json.load(open(os.path.join(ICI, 'ctx104.json'), encoding='utf8'))
    assert len(les) == 104 and len(ctx) == 104
    sortie = []
    for k, e in enumerate(les):
        c = ctx[k]
        assert c['page'] == e['page'] and c['i'] == e['i']
        d = T.get(k)
        if d is None and 26 <= k <= 35:
            if e['libelle'].startswith('FAC-'):
                d = dict(decision='page', cible='R14.1-fenetre-facture', au_plus_proche=True,
                         raison='cabinet-hors-des-etablissements.md l. 33 : la lecture continue dans une société suspendue ; fenêtre '
                                'de la facture, même compte (Paul R.)')
            else:
                d = dict(decision='page', cible='R14.1-fenetre-ventes-au-comptoir', au_plus_proche=True,
                         raison='cabinet-hors-des-etablissements.md l. 33 : la lecture continue dans une société suspendue ; fenêtre '
                                'des ventes au comptoir d’une clôture, même compte (Paul R.)')
        if d is None and 62 <= k <= 79:
            if e['libelle'].strip() == 'Corriger':
                d = dict(decision='page', cible='N17.4-correction-saisie-temps-ligne-semaine-edition', au_plus_proche=True,
                         raison=R_MONTEMPS_C)
            elif e['libelle'].strip() == 'Retirer':
                d = dict(decision='page', cible='N17.4-retrait-saisie-temps-confirmation', au_plus_proche=True,
                         raison=R_MONTEMPS_R)
        if d is None:
            raise SystemExit('#%d %s:%s #%d sans décision' % (k, e['partie'], e['page'], e['i']))
        x = {'n': k, 'partie': e['partie'], 'page': e['page'], 'index': e['i'], 'libelle': e['libelle'],
             'zone': e['zone'], 'rang': c['rang'], 'contexte': (c.get('contexte') or '')[:160],
             'compte': e.get('compte') or '', 'a_fenetre': bool(e.get('a_fenetre'))}
        x.update(d)
        if x['decision'] == 'page' and x.get('cible') == x['page']:
            raise SystemExit('#%d : lien vers la page elle-même' % k)
        sortie.append(x)
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    with open(SORTIE, 'w', encoding='utf8') as h:
        json.dump(sortie, h, ensure_ascii=False, indent=1)
        h.write('\n')
    from collections import Counter
    print('écrit', SORTIE, len(sortie), 'décisions', dict(Counter(x['decision'] for x in sortie)))


if __name__ == '__main__':
    main()
