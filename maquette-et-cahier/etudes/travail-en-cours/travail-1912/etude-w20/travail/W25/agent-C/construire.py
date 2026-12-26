import json, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/'
reste = json.load(open(W + 'reste-C.json', encoding='utf8'))
D = {}  # index dans reste -> dict de décision


def sans(k, raison):
    D[k] = {'decision': 'sans_effet', 'raison': raison}


def aff(k, raison):
    D[k] = {'decision': 'affichage', 'raison': raison}


def hors(k, cible, raison, proche=False):
    D[k] = {'decision': 'hors', 'cible_hors': cible, 'au_plus_proche': proche, 'raison': raison}


def dess(k, ecran, raison):
    D[k] = {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


# --- partie 2 : X1 inscription close, Terminer des codes de secours de l'expert-comptable déclaré
dess(0, 'Menu du compte ouvert, vu par J. Lambert dont l’inscription est close : trois entrées seulement, « Télécharger mes données », « Votre profil » et « Déconnexion ».',
     'Le bouton d’en-tête ouvre le menu du compte ; aucune page ne montre ce menu pour ce compte (la page du menu d’un propriétaire de société en montre un autre, avec toutes ses entrées) : un compte d’une inscription close n’en a que trois (inscription-et-verification.md l. 50).')
hors(1, '2b:P16-profil-telecharger-mes-donnees',
     '« Télécharger mes données » ouvre l’écran du téléchargement des données du compte ; la page P16 de la partie 2b le montre pour un propriétaire de société, du même côté (inscription-et-verification.md l. 50 ; connexion-et-securite.md l. 59).', True)
dess(2, 'Profil de S. Marchetti, expert-comptable déclaré de SAS Maison Ferrand, après « Terminer » : la double authentification est en service, les codes de secours sont gardés et la fenêtre des codes est fermée.',
     '« Terminer » clôt la mise en service (un lot de codes n’est en service qu’après « Terminer », connexion-et-securite.md l. 37) et rend le profil avec la double authentification en service ; aucune page de ce compte ni d’un compte du même côté ne montre cet état (la page P7 est celle d’un propriétaire de société, de l’autre côté).')
hors(3, '21:E21.2-101-comptes-colonne-paie',
     'Le fil d’Ariane « Comptes » de la fiche d’un administrateur revient à la liste des comptes du propriétaire S. Haddad, que montre la page E21.2-101 (même compte, liste « Comptes »).')

# --- partie 06 : page retirée SP16 (site public)
SP = {1: ('SP6', 'SP6-cabinets.html'), 3: ('SP1', 'SP1-accueil.html'), 4: ('SP2', 'SP2-ce-que-fait-piliqi.html'),
      5: ('SP5', 'SP5-pour-votre-activite.html'), 6: ('SP3', 'SP3-facture-electronique.html'),
      7: ('SP4', 'SP4-caisse-securisee.html'), 8: ('SP8', 'SP8-abonnements.html'),
      10: ('SP11', 'SP11-demonstration.html'), 12: ('SP2', 'SP2-ce-que-fait-piliqi.html'),
      13: ('SP5', 'SP5-pour-votre-activite.html'), 14: ('SP3', 'SP3-facture-electronique.html'),
      15: ('SP4', 'SP4-caisse-securisee.html'), 16: ('SP8', 'SP8-abonnements.html'), 17: ('SP6', 'SP6-cabinets.html'),
      20: ('SP14', 'SP14-aide.html'), 21: ('SP10', 'SP10-aide-et-contact.html'), 22: ('SP14', 'SP14-aide.html'),
      23: ('SP1', 'SP1-accueil.html'), 25: ('SP7', 'SP7-securite-et-donnees.html'),
      26: ('SP13', 'SP13-avec-votre-comptable.html'), 27: ('SP9', 'SP9-commencer.html'),
      28: ('SP10', 'SP10-aide-et-contact.html'), 29: ('SP11', 'SP11-demonstration.html'),
      30: ('SP12', 'SP12-etat-du-service.html')}
for k, x in enumerate(reste):
    if x['page'].startswith('N6.11-ecran-page-retiree-sp16'):
        sp, f = SP[x['i']]
        sans(k, 'lien du site public, hors de la maquette cliquable (page %s : %s)' % (sp, f) + (' ; le lien ouvre la démonstration publique, que présente cette page' if x['i'] == 10 else ''))

# --- partie 06 : tableau de bord de Lyon 3e, modèle répété, remise de fidélité
aff(28, 'La carte de l’établissement en tête du menu ouvre le tableau de bord de Lyon 3e, que la page montre déjà : même geste que l’entrée « Tableau de bord » (tableau-de-bord.md l. 16 et l. 25).')
dess(29, 'Fiche du modèle répété de SAS Nettoyage Pro Est après « Suspendre » : pastille « Suspendu » à la place de « Actif », « Reprendre » à la place de « Suspendre », aucun brouillon préparé à la prochaine date, « Arrêter » toujours proposé.',
     'Un modèle répété se suspend, reprend ou s’arrête et ne se supprime jamais (documents-de-vente.md l. 118) ; les pages N6.13 et N6.14 ne montrent que des modèles actifs ou « À revoir », jamais un modèle suspendu.')
dess(30, 'Fenêtre de confirmation « Arrêter ce modèle répété ? » (il ne prépare plus aucun brouillon, il ne se supprime jamais), puis la fiche du modèle de SAS Nettoyage Pro Est à l’état « Arrêté », sans « Suspendre » ni « Arrêter ».',
     'Un modèle répété s’arrête et ne se supprime jamais (documents-de-vente.md l. 118) ; aucune page ne montre la confirmation de l’arrêt ni le modèle arrêté.')
aff(31, 'Le nom du client choisi est le bouton de la liste des clients de la caisse (liste déroulante avec « Chercher un client » et « Nouveau client », déjà dans la page) : il change seulement l’affichage.')
dess(32, 'Caisse de Montreuil après « Appliquer 5 % » : la remise de fidélité −2,99 € s’inscrit au ticket de Lucas Bernard (ligne « Fidélité »), le total à payer passe à 56,81 € et le bandeau de proposition disparaît.',
     '« Appliquer 5 % » inscrit la remise de fidélité sur le total, marquée « Fidélité » (catalogue.md l. 83) ; aucune page de la caisse ne montre le ticket avec la remise appliquée (N6.16 montre la proposition, « sous le seuil » et le refus).')
aff(33, 'Le nom du client choisi est le bouton de la liste des clients de la caisse (liste déroulante avec « Chercher un client » et « Nouveau client », déjà dans la page) : il change seulement l’affichage.')
aff(34, 'Le nom du client choisi est le bouton de la liste des clients de la caisse (liste déroulante avec « Chercher un client » et « Nouveau client », déjà dans la page) : il change seulement l’affichage.')

# --- partie 09 : dossier du cabinet, mise en place
dess(35, 'Fenêtre « Identification du client » du dossier 0719 (SARL Boulangerie des Quais), ouverte par « Vérifier l’identité » : pièce d’identité du dirigeant, bénéficiaire effectif, niveau de risque, décision d’accepter la mission, avant la lettre de mission.',
     'Étape 1 de « Mise en place du dossier » : le signataire tient l’identification du client et son niveau de risque avant la lettre de mission (equipe-du-cabinet.md l. 30) ; la seule page de vigilance de Claire D. (N18.2) est la revue annuelle du dossier 0427, un autre geste et un autre état.')
dess(36, 'Écritures de création du dossier 0719 proposées au cabinet (bilan d’ouverture : apport du capital, frais de constitution, compte courant du dirigeant), avec « Passer les écritures » et le résultat.',
     'Étape 3 « Bilan d’ouverture » de la mise en place : les écritures de création sont proposées au cabinet ; aucune page de Claire D. ni d’un compte du cabinet ne montre ce bilan d’ouverture d’un nouveau dossier.')

# --- partie 09-exemples
hors(37, '13:E13.2-inviter-votre-expert-comptable',
     '« L’inviter à créer son espace » ouvre la fenêtre « Inviter votre expert-comptable », dessinée pour le propriétaire de SARL Troc Multimédia, du même côté que S. Haddad (cabinets.md l. 73).', True)

# --- partie 24
sans(38, '« Demander un devis » ouvre « Écrire à l’éditeur » : la messagerie de l’appareil, avec le sujet « Devis pour plus de 510 factures par mois », sans écran de PILIQI (abonnements-formules.md l. 34 ; ecrans.md l. 76).')

# --- partie 25 : opérateur B dans le cadre rouge
for k in (39, 44):
    sans(k, 'La carte de la société lue, en tête du menu, ne mène à aucune page : l’espace lu ne montre que la comptabilité, les charges, la TVA, l’équipe et les réglages, jamais un tableau de bord ni un accueil (administration-de-l-editeur.md l. 42).')
LIB = {40: ('Charges', 'Charges de SAS Mobile Express lues'), 41: ('TVA', 'TVA de SAS Mobile Express lue'),
       42: ('Paramètres fiscaux', 'Paramètres fiscaux de SAS Mobile Express lus'), 43: ('Identité', 'Identité de SAS Mobile Express lue')}
for base in (0, 5):
    for k, (nom, t) in LIB.items():
        kk = k + base if base else k
        # 40..43 -> page cadre rouge ; 45..48 -> page interdite
        if base == 5:
            kk = k + 5
        dess(kk, 'Page « %s » dans le cadre rouge, vue par l’Opérateur B : %s en lecture seule sous le bandeau « Lecture seule de l’éditeur », sans aucun bouton d’écriture, ni e-mail, ni téléchargement.' % (nom, t),
             'L’espace de la société que l’éditeur ouvre montre ses pages en lecture seule, dont « %s » (administration-de-l-editeur.md l. 42) ; seules « Équipe » et « Comptabilité » (refusée) en sont dessinées, aucune page d’un compte de l’éditeur ne montre celle-ci.' % nom)
hors(49, '24:N24.6-facture-de-piliqi-deux-territoires',
     '« Télécharger le PDF » rend le PDF de la facture de PILIQI : la page N24.6 le montre pour une facture de la même société, SAS Mobile Express (même série K7Q2XD9M4PTH8WRC, facture du 01/12/2027), ouvert depuis « Télécharger le PDF » de « Factures de PILIQI » (abonnements.md l. 96).', True)

# --- partie 26 : palette, menus du compte
hors(50, '2c:VC2-verification-cabinet-verifiee',
     'L’entrée « Vérification Cabinet Exemple » de la palette mène à la page « Vérification » du cabinet, vérifié, vue par Claire D. (même compte).')
hors(51, '2b:P10-profil-expert-comptable-v2',
     '« Votre profil » ouvre le profil du compte (ecrans.md l. 75) ; aucune page n’en montre un pour un membre du cabinet : la page la plus proche du même côté est le profil de l’expert-comptable déclaré, compte lui aussi du côté du cabinet.', True)
hors(52, '2b:P10-profil-expert-comptable-v2',
     '« Votre profil » ouvre le profil du compte (ecrans.md l. 75) ; aucune page n’en montre un pour un membre du cabinet : la page la plus proche du même côté est le profil de l’expert-comptable déclaré, compte lui aussi du côté du cabinet.', True)
hors(53, '2c:VC7-membre-verifiee',
     'L’entrée « Vérification Cabinet Exemple » de la palette mène à la page « Vérification » du cabinet vue par un membre du cabinet (Paul R., même côté et même sorte de compte).', True)
hors(54, '03:E3.4-veille-du-cabinet-versions',
     'L’entrée « Veille et mises à jour » de la palette mène à la page « Veille et mises à jour » du cabinet ; la page E3.4 la montre pour Claire D., du même côté.', True)
dess(55, 'Profil de l’Opérateur A dans l’espace de l’éditeur : son nom, son mot de passe, sa double authentification et ses appareils, sous l’en-tête et le menu de l’espace de l’éditeur.',
     '« Votre profil » ouvre le profil du compte (ecrans.md l. 75) ; aucune page ne montre un profil dans l’espace de l’éditeur (les pages N25.14 traitent des opérateurs vus par l’administrateur), et les profils dessinés portent le menu d’une société ou d’un établissement, qui n’est pas celui d’un compte de l’éditeur.')
for k in (56, 80):
    hors(k, '2b:P10-profil-expert-comptable-v2',
         '« Votre profil » ouvre le profil du compte (ecrans.md l. 75) ; aucune page n’en montre un pour la propriétaire d’un cabinet : la page la plus proche du même côté est le profil de l’expert-comptable déclaré, compte lui aussi du côté du cabinet.', True)

# --- partie 26 : panneau de l'établissement du cabinet (Claire D.)
P = 'du panneau de l’établissement où le cabinet facture ses honoraires (Cabinet Exemple · Lyon 2e), vu par Claire D., propriétaire du cabinet : le même écran que celui d’un établissement de société, avec les données fictives du cabinet.'
raison_menu = 'Entrée de menu du panneau de l’établissement du cabinet : aucune page du compte de Claire D. ni d’un compte du même côté ne la montre (les pages de ce menu sont dessinées pour des comptes de société, de l’autre côté) ; le cabinet facture ses honoraires avec le même moteur que toute société (cabinets.md l. 24).'
MEN = {57: 'La société', 58: 'Clients', 59: 'Devis', 60: 'Factures', 61: 'Avoirs', 62: 'Paiements', 63: 'Les caisses',
       64: 'Clôtures de caisse', 65: 'E-reporting', 66: 'Caisse sécurisée', 67: 'Télécharger les documents', 68: 'Produits',
       69: 'Services', 70: 'Factures d’achat', 72: 'Équipe de l’établissement', 73: 'Factures et devis', 74: 'Relances'}
for k, nom in MEN.items():
    dess(k, 'Écran « %s » %s' % (nom, P), raison_menu)
dess(71, 'Écran « Coordonnées » %s' % P, raison_menu)
rc = 'Raccourci du tableau de bord de l’établissement du cabinet : l’écran mène au même écran que l’entrée de menu du même nom, qu’aucune page du compte de Claire D. ni d’un compte du même côté ne montre (cabinets.md l. 24).'
dess(75, 'Écran « Nouveau devis » (création d’un devis, état vide) %s' % P, rc)
dess(76, 'Écran « Les caisses » %s' % P, rc)
dess(77, 'Écran « Factures » filtré sur les factures en retard %s' % P, rc)
dess(78, 'Écran « Factures » filtré sur les brouillons %s' % P, rc)
dess(79, 'Écran « Factures » %s' % P, rc)

# --- partie 26b
for k in (81, 82, 83):
    hors(k, '14:R14.1-journal-encaissements',
         'La ligne de mode de paiement de « Mois par mois » ouvre le journal « Encaissements » du dossier, filtrable par mode (Espèces, Carte bancaire, Virement, Chèque) : la page R14.1-journal-encaissements, même compte (Inès B.).')

# --- partie roles
hors(84, '21:N21.3-comptes-atelier-morel-vu-j-morel',
     '« Comptes et rôles » ouvre la liste des comptes de SAS Atelier Morel, que montre la page « Comptes · vu par J. Morel » (même compte).')
hors(85, '07:E7.9-identite-de-la-societe-mediateur',
     '« Identité et paramètres fiscaux » ouvre l’identité de la société ; aucune page de J. Morel ne la montre, la page la plus proche est celle d’un autre propriétaire de société (comme les autres pages de J. Morel qui ont cette entrée).', True)
hors(86, '04:N4.1-nouveau-fournisseur',
     '« Nouveau fournisseur » ouvre la fenêtre de création d’un fournisseur de la société, dessinée pour le propriétaire (autre exemple), l’administrateur d’une sélection ayant « Gérer les fournisseurs de la société » (catalogue.md l. 89).', True)
for k in (87, 88):
    hors(k, '20:E20.7-fournisseurs-de-la-societe-filtres-compte',
         'Le filtre ouvre la liste des fournisseurs de la société filtrée sur le compte bancaire, que montre la page E20.7 pour le propriétaire (autre exemple), comme « Archivés » ouvre la page des archivés.', True)
for k in (89, 92, 95, 98, 101, 104, 107):
    hors(k, '04:N4.2-fiche-fournisseur-administrateur',
         '« Voir » ouvre la fiche du fournisseur vue par l’administrateur d’une sélection : la page N4.2, même compte (A. Morel).')
for k in (90, 93, 96, 99, 102, 105, 108):
    hors(k, '04:N4.1-modification-fournisseur-societe-formulaire-remp',
         '« Modifier » ouvre la fenêtre de modification d’un fournisseur de la société, remplie avec sa fiche : la page N4.1 la montre pour le propriétaire (autre exemple) ; l’administrateur d’une sélection la peut avec « Gérer les fournisseurs de la société » (catalogue.md l. 89).', True)
for k in (91, 94, 97, 100, 103, 106, 109):
    hors(k, '04:N4.2-archiver-un-fournisseur',
         '« Archiver » ouvre la fenêtre « Archiver ce fournisseur », dessinée pour le propriétaire (autre exemple) ; l’administrateur d’une sélection la peut avec « Gérer les fournisseurs de la société » (catalogue.md l. 89).', True)
hors(110, '13:R13.3-nouveau-dossier',
     '« Nouveau dossier » du menu de Claire D., propriétaire du cabinet, ouvre la page « Nouveau dossier » du cabinet : la page R13.3, même compte.')

out = []
manque = [k for k in range(len(reste)) if k not in D]
if manque:
    print('MANQUE', manque, [reste[k]['page'] + '#' + str(reste[k]['i']) for k in manque]); sys.exit(1)
for k, x in enumerate(reste):
    d = dict(D[k])
    o = {'partie': x['partie'], 'page': x['page'], 'index': x['i'], 'libelle': x['libelle']}
    o.update(d)
    if o['decision'] == 'hors' and not o.get('au_plus_proche'):
        o['au_plus_proche'] = False
    out.append(o)
json.dump(out, open(W + 'propositions-C.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(out))
