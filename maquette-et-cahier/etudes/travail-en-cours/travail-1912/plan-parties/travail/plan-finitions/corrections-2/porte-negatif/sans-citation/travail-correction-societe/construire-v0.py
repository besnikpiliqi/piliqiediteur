"""Construit decoupage/societe.json : le découpage de l'espace de la société, une partie par bouton."""
import csv
import json
import re
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
S = 'societe/'

ecr = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
lig = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
glob_ = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json', encoding='utf-8'))


def menu_de(e):
    v = glob_.get(e['page de la maquette cliquable'] or '', {})
    return (v.get('sp', ''), (v.get('menu_actif') or [''])[0])


# ---------------------------------------------------------------- communs
BASE = ['commun/isolation', 'commun/isolation-espace-de-la-societe', 'commun/developpement-et-securite',
        'commun/ecrans-et-gestes', 'commun/emails-audit-et-fichiers', 'commun/conservation',
        'commun/vitesse-et-tables-de-totaux', 'commun/outillage']
REPET = 'commun/demandes-repetees'
CAB = 'commun/isolation-cabinets'
COMPTA = 'commun/ecritures-comptables'
VERS = 'commun/versions-des-regles-fiscales'
CALC = 'commun/calculs'
HORS = 'commun/ventes-hors-de-france'


def communs(*autres):
    return BASE + [a for a in autres if a not in BASE]


PROPRIO = 'Propriétaire'
ADMIN_TOUS = 'administrateur de tous les établissements'
ECD = 'expert-comptable déclaré'
ADMINS = 'chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée'
TABLES = {x['table'] for x in json.load(open(f'{P}/donnees/tables.json', encoding='utf-8'))['tables']}


def b(libelle, sorte, comptes):
    return {'libelle': libelle, 'sorte': sorte, 'comptes': comptes}


def chemins(domaine, pages, tables, tests):
    p = [f'app/Domain/{d}/**' for d in domaine]
    p += [f'app/Filament/Societe/**/{x}*' for x in pages]
    for t in tables:
        assert t in TABLES, t
    p += [f'database/migrations/*_create_{t}_table.php' for t in tables]
    p += [f'tests/**/{t}*' for t in tests]
    return p


parties = [
    dict(id=S + 'tableau-de-bord', titre='Tableau de bord',
         boutons=[b('Tableau de bord', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chacun avec son « À faire » ; « Bonjour [nom] », rôle, À faire, chiffres clés et graphiques selon ses autorisations ; route `/societe/{{uuid}}`'),
                  b('Ouvrir l’administration de la société (bloc « Votre société » de l’accueil du cabinet)', 'page hors menu', 'Propriétaire d’un cabinet d’expertise comptable, pour la société de son cabinet'),
                  b('Premières étapes', 'page hors menu', f'{PROPRIO} d’une société pas encore validée ou qui commence son abonnement')],
         vient_de=[S + 'tableau-de-bord'],
         description="Page d'arrivée de l'espace de la société : « À faire » de chaque compte (achats à vérifier, comptes bancaires de fournisseurs à vérifier, TVA à déclarer, comptabilité, médiateur, données personnelles, actes de l'éditeur, abonnement et bandeaux), chiffres clés et graphiques lus dans les tables de totaux, états de la société (suspendue, résiliée, révoquée), premières étapes.",
         paths=chemins(['TableauDeBord'], ['TableauDeBord', 'Accueil', 'PremieresEtapes'], ['preferences_tableau_de_bord', 'actions_traitees_de_la_societe'], ['TableauDeBordSociete']),
         communs=communs(REPET, CAB, VERS), lots=['L36', 'L79', 'L84']),
    dict(id=S + 'bonjour', titre='Bonjour (expert-comptable déclaré)',
         boutons=[b('Bonjour', 'entrée de menu', f'{ECD} seul : sa page d’arrivée dans l’espace de la société')],
         vient_de=[S + 'expert-comptable-declare'],
         description="Page d'arrivée de l'expert-comptable déclaré : son « À faire » (pièces à traiter du mois, réponses reçues, charges à valider, crédit de TVA de départ et CA3 à vérifier) et les pages qu'il ouvre selon sa déclaration et ses partages (Échanges, Pièces, Impôts et taxes, Rémunérations) ; règles de son compte (cabinets.md:79-84).",
         paths=chemins(['Cabinets', 'TableauDeBord'], ['Bonjour'], [], ['BonjourExpertComptable']),
         communs=communs(REPET, CAB), lots=['L50']),
    dict(id=S + 'ventes', titre='Ventes',
         boutons=[b('Ventes', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/ventes`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Ventes de la société, établissement par établissement (factures, avoirs, tickets et caisses), lues sans jamais ouvrir un établissement : liste des documents par période, totaux lus dans les tables de totaux, portée limitée d'un administrateur.",
         paths=chemins(['TableauDeBord', 'Facturation'], ['VentesSociete'], [], ['VentesSociete']),
         communs=communs(CALC), lots=['L36']),
    dict(id=S + 'recettes', titre='Recettes',
         boutons=[b('Recettes', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/finances/recettes`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Recettes encaissées de la société : documents payés et opérations de banque, recette marquée à la main, mention que la liste ne remplace pas le livre-journal des recettes et des dépenses ; lecture des encaissements dans la répartition des encaissements.",
         paths=chemins(['TableauDeBord', 'Facturation'], ['Recettes'], [], ['RecettesSociete']),
         communs=communs(REPET, CALC), lots=['L36']),
    dict(id=S + 'achats-et-depenses', titre='Achats et dépenses',
         boutons=[b('Achats et dépenses', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/achats-et-depenses`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Achats et dépenses de la société réunis : factures d'achat de chaque établissement, charges et notes de frais, avec leur origine (saisie, facture électronique reçue, cabinet), lus sans ouvrir les établissements.",
         paths=chemins(['TableauDeBord', 'Achats', 'Charges'], ['AchatsEtDepenses'], [], ['AchatsEtDepenses']),
         communs=communs(CALC), lots=['L36']),
    dict(id=S + 'cabinet-comptable', titre='Cabinet comptable, liaison et partage',
         boutons=[b('Cabinet comptable', 'entrée de menu', f'{PROPRIO} seul : désigner un cabinet, accepter ou refuser son invitation, déclarer un expert-comptable et créer, suspendre, réactiver, retirer et réintégrer les comptes de ses personnes, régler les huit cases, les établissements et les partages, mettre fin au lien (ecrans.md, menu « Cabinet comptable »)'),
                  b('Liaison et partage (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule : le lien, les cases, les établissements ouverts, les partages et l’équipe du dossier lue par le lien'),
                  b('Invitation de votre cabinet (`/invitation-cabinet/{jeton}`)', 'page hors menu', 'Société invitée par un cabinet : le propriétaire accepte ou refuse le lien, ou crée sa société'),
                  b('Refuser l’invitation (carte de l’« À faire »)', 'page hors menu', PROPRIO)],
         vient_de=[S + 'mon-cabinet', S + 'expert-comptable-declare'],
         description="Lien de la société avec son cabinet d'expertise comptable ou déclaration de son expert-comptable : désignation, invitation reçue, déclaration par le SIREN et comptes des personnes déclarées, huit cases et partages, établissements ouverts, rattachement quand le cabinet arrive dans PILIQI, fin du lien et ce que chacun garde. « Liaison et partage » montre les mêmes données en lecture.",
         paths=chemins(['Cabinets'], ['CabinetComptable', 'LiaisonEtPartage', 'InvitationCabinet'], ['liens_cabinet', 'invitations_cabinet', 'invitations_cabinet_etablissements', 'autorisations_cabinet', 'partages_dossier', 'comptes_expert_comptable'], ['CabinetComptable', 'LiaisonEtPartage', 'InvitationCabinet', 'ExpertComptableDeclare']),
         communs=communs(REPET, CAB), lots=['L48', 'L49', 'L50', 'L70']),
    dict(id=S + 'vue-d-ensemble', titre='Vue d’ensemble (Mon cabinet)',
         boutons=[b('Vue d’ensemble (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule ; route `/societe/{{uuid}}/mon-cabinet/vue-d-ensemble`')],
         vient_de=[S + 'mon-cabinet'],
         description="Page d'entrée du groupe « Mon cabinet » : le cabinet lié et son état (vérifié ou non), ce que le cabinet attend de la société (demandes et questions, avec « Répondre »), les derniers messages, documents remis et échéances, chacun menant à sa page.",
         paths=chemins(['Cabinets'], ['MonCabinet/VueDEnsemble', 'VueDEnsemble'], [], ['VueDEnsembleMonCabinet']),
         communs=communs(CAB), lots=['L52']),
    dict(id=S + 'comptabilite', titre='Comptabilité',
         boutons=[b('Comptabilité (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule'),
                  b('Comptabilité (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture ; il y ouvre aussi le grand livre et le FEC')],
         vient_de=[S + 'mon-cabinet', S + 'ecritures-et-livres'],
         description="Page « Comptabilité » (093) : tenue de chaque exercice (dans PILIQI, par le cabinet, hors de PILIQI), FEC remis, chiffre d'affaires, résultat provisoire, trésorerie, clients et fournisseurs lus dans les soldes, dernières écritures du cabinet, téléchargement de la documentation « Comptabilité tenue par PILIQI · description ».",
         paths=chemins(['Comptabilite'], ['Comptabilite/Synthese', 'ComptabiliteSociete'], [], ['ComptabiliteSociete']),
         communs=communs(CAB, COMPTA), lots=['L52', 'L102']),
    dict(id=S + 'le-dossier-vu-par-le-cabinet', titre='Le dossier vu par le cabinet',
         boutons=[b('Le dossier vu par le cabinet (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule ; route `/societe/{{uuid}}/mon-cabinet/dossier`'),
                  b('Onglets du miroir : Synthèse, Fiche, Pièces, Charges, Banque, Écritures, Comptes, TVA, Contrôles, Paie et DSN, Juridique, Échanges', 'onglet du dossier', 'Mêmes comptes, en lecture seule ; chaque onglet n’apparaît que si le dossier l’a'),
                  b('Poser une question sur cet écran', 'page hors menu', PROPRIO)],
         vient_de=[S + 'mon-cabinet'],
         description="Miroir en lecture seule du dossier de la société dans l'espace de son cabinet : les mêmes écrans que voit le comptable (révision et ses visas compris), sans aucun geste du cabinet, avec « Poser une question sur cet écran » ; page « lien terminé ».",
         paths=chemins(['Cabinets', 'Production'], ['MonCabinet/Dossier', 'DossierVuParLeCabinet'], [], ['DossierVuParLeCabinet', 'Miroir']),
         communs=communs(CAB), lots=['L70']),
    dict(id=S + 'comptes', titre='Comptes',
         boutons=[b('Comptes', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations : comptes de la société, rôles et autorisations ; route `/societe/{{uuid}}/societe/comptes`. À ne pas confondre avec l’onglet « Comptes » du dossier (comptabilité)'),
                  b('Transmettre la propriété', 'page hors menu', f'{PROPRIO}, puis l’administrateur actif qui suit le lien de 24 heures et confirme'),
                  b('Nomination gardée ou annulée (carte de l’« À faire »)', 'page hors menu', PROPRIO)],
         vient_de=[S + 'comptes', S + 'transmission-de-la-propriete'],
         description="Comptes de la société : création, rôles, autorisations, suspension, retrait et réintégration, nomination d'un administrateur et son alerte, transmission de la propriété.",
         paths=chemins(['Authorization', 'Tenancy'], ['Comptes', 'TransmettreLaPropriete'], ['users', 'autorisations_societe', 'referentiel_autorisations_societe', 'transmissions_propriete'], ['ComptesSociete', 'TransmissionDeLaPropriete']),
         communs=communs(REPET), lots=['L04', 'L12', 'L47']),
    dict(id=S + 'verification', titre='Vérification',
         boutons=[b('Vérification', 'entrée de menu', f'{PROPRIO}, qui fait la vérification ; {ADMINS}, qui lit son état')],
         vient_de=[S + 'verification'],
         description="Vérification de la société par l'éditeur : courrier recommandé et son code, pièces déposées, contrôle de chaque établissement au répertoire Sirene, états et refus.",
         paths=chemins(['Tenancy'], ['Verification'], ['verifications_societe', 'pieces_verification', 'ecarts_sirene'], ['VerificationSociete']),
         communs=communs(REPET), lots=['L09', 'L11', 'L107']),
    dict(id=S + 'identite', titre='Identité',
         boutons=[b('Identité', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, chaque geste selon ses autorisations'),
                  b('La société · Identité (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture seule')],
         vient_de=[S + 'identite'],
         description="Identité de la société : SIREN, dénomination, forme, siège, type et code d'activité, médiateur de la consommation, mentions de ses documents.",
         paths=chemins(['Tenancy'], ['Identite'], ['societes', 'beneficiaires_effectifs'], ['IdentiteSociete']),
         communs=communs(REPET, CAB), lots=['L11', 'L09', 'L10']),
    dict(id=S + 'etablissements', titre='Établissements',
         boutons=[b('Établissements', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations'),
                  b('Coordonnées (panneau de l’établissement)', 'entrée de menu', 'Responsable de l’établissement et comptes qui peuvent modifier ses coordonnées')],
         vient_de=[S + 'etablissements'],
         description="Établissements de la société : ouverture par le SIRET, territoire, activités cochées, coordonnées, suspension, fermeture, réouverture et cession.",
         paths=chemins(['Tenancy'], ['Etablissements', 'Coordonnees'], ['etablissements', 'sirets_etablissements', 'periodes_activite'], ['EtablissementsSociete', 'Coordonnees']),
         communs=communs(REPET, VERS), lots=['L11', 'L09', 'L33', 'L106', 'L03']),
    dict(id=S + 'parametres-fiscaux', titre='Paramètres fiscaux',
         boutons=[b('Paramètres fiscaux', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, chaque geste selon ses autorisations'),
                  b('La société · Paramètres fiscaux (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture seule')],
         vient_de=[S + 'parametres-fiscaux'],
         description="Réglages fiscaux communs de la société : régime de TVA et son rythme, régime d'imposition, exercice, options datées, territoires de ses établissements ; chaque réglage enregistré se signale dans le fil du dossier.",
         paths=chemins(['Tva', 'Tenancy'], ['ParametresFiscaux'], ['regimes_tva_societe', 'changements_fin_exercice'], ['ParametresFiscaux']),
         communs=communs(REPET, VERS, HORS, CAB), lots=['L10', 'L35', 'L16', 'L11']),
    dict(id=S + 'fournisseurs', titre='Fournisseurs',
         boutons=[b('Fournisseurs', 'entrée de menu', f'{PROPRIO} et l’administrateur coché « Gérer les fournisseurs de la société »'),
                  b('Fournisseurs (panneau de l’établissement)', 'entrée de menu', 'Comptes de l’établissement qui peuvent lire ou gérer les fournisseurs')],
         vient_de=[S + 'fournisseurs'],
         description="Fiches des fournisseurs, propres à la société et partagées par ses établissements : identité, comptes bancaires et leur confirmation par le propriétaire, contacts.",
         paths=chemins(['Contacts'], ['Fournisseurs'], ['fournisseurs', 'rib_fournisseurs', 'pieces_jointes_fournisseurs', 'imports_fournisseurs', 'lignes_import_fournisseurs'], ['Fournisseurs']),
         communs=communs(REPET), lots=['L14']),
    dict(id=S + 'stock-et-occasions', titre='Stock et occasions',
         boutons=[b('Stock et occasions', 'entrée de menu', f'{PROPRIO} et {ADMINS}'),
                  b('Registres et occasions', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} d’une société qui tient un livre de police'),
                  b('État du stock à une date, comptages et casses (depuis « Ventes et achats » de l’expert-comptable déclaré)', 'page hors menu', f'{ECD}, en lecture')],
         vient_de=[S + 'stock-et-occasions'],
         description="Stock de la société lu établissement par établissement : état du stock à une date, comptages, casses et dons, valeur du stock, objets d'occasion et registres.",
         paths=chemins(['Stock', 'Occasion'], ['StockEtOccasions', 'RegistresEtOccasions'], [], ['StockSociete']),
         communs=communs(REPET, CAB, COMPTA), lots=['L78']),
    dict(id=S + 'charges', titre='Charges',
         boutons=[b('Charges', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations'),
                  b('Charges de l’établissement (panneau de l’établissement)', 'entrée de menu', 'Responsable et comptes de l’établissement qui ajoutent des charges'),
                  b('Mes notes de frais (panneau de l’établissement)', 'entrée de menu', 'Vendeur et tout compte qui a des notes de frais'),
                  b('Charges (onglet du dossier, espace du cabinet)', 'onglet du dossier', 'Équipe du dossier, sous la case « Charges »'),
                  b('Charges (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous la case « Charges »')],
         vient_de=[S + 'charges', 'cabinet/charges-et-tva'],
         description="Charges de la société : ajout et circuit d'une charge, justificatif, validation, indemnités kilométriques, notes de frais, propositions, état des charges ; la même page s'ouvre dans l'onglet « Charges » du dossier et pour l'expert-comptable déclaré.",
         paths=chemins(['Charges'], ['Charges', 'NotesDeFrais'], ['charges', 'lignes_de_charge', 'pieces_de_charge', 'types_de_charge_de_la_societe'], ['Charges', 'NotesDeFrais']),
         communs=communs(REPET, CAB, COMPTA, VERS, CALC), lots=['L34', 'L40', 'L100']),
    dict(id=S + 'tva', titre='TVA',
         boutons=[b('TVA', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('TVA (onglet du dossier, espace du cabinet)', 'onglet du dossier', 'Équipe du dossier'),
                  b('TVA (menu de l’expert-comptable déclaré)', 'entrée de menu', ECD)],
         vient_de=[S + 'tva', 'cabinet/charges-et-tva'],
         description="Page « TVA » de la société : TVA de chaque période, exigibilité, échéances, crédit de départ à vérifier, accord du propriétaire sur une déclaration préparée, ventes dans l'Union et e-reporting ; elle mène à la déclaration CA3, au crédit de TVA et au guichet unique.",
         paths=chemins(['Tva'], ['Tva'], [], ['TvaSociete']),
         communs=communs(REPET, CAB, COMPTA, VERS, HORS), lots=['L35', 'L22', 'L23', 'L60']),
    dict(id=S + 'declaration-ca3', titre='Déclaration de TVA (CA3)',
         boutons=[b('Déclaration de TVA (depuis « TVA »)', 'page hors menu', f'{PROPRIO}, qui tient la comptabilité, expert-comptable déclaré et équipe du dossier selon leur rôle')],
         vient_de=[S + 'declaration-ca3'],
         description="Déclaration de TVA CA3 préparée depuis les montants enregistrés : lignes et cadres, régularisations, dépôt et paiement notés, rectificative, accord du propriétaire.",
         paths=chemins(['Tva'], ['DeclarationCa3', 'Ca3'], ['ca3_societe', 'valeurs_declaration'], ['DeclarationCa3']),
         communs=communs(REPET, CAB, COMPTA, VERS), lots=['L60', 'L35']),
    dict(id=S + 'credit-de-tva-et-prorata', titre='Crédit de TVA et prorata',
         boutons=[b('Crédit de TVA, remboursement et prorata (depuis « TVA »)', 'page hors menu', f'{PROPRIO} et qui tient la comptabilité'),
                  b('Indiquer mon crédit de TVA de départ', 'page hors menu', f'{PROPRIO}, aussi depuis l’administration de la société d’un cabinet')],
         vient_de=[S + 'credit-de-tva-et-prorata'],
         description="Société mixte et prorata de déduction, report du crédit de TVA et demandes de remboursement, crédit de TVA de départ et sa vérification.",
         paths=chemins(['Tva'], ['CreditDeTva', 'Prorata'], ['credits_de_tva', 'remboursements_credit_tva'], ['CreditDeTva', 'Prorata']),
         communs=communs(REPET, COMPTA, VERS), lots=['L35']),
    dict(id=S + 'guichet-unique-oss', titre='Guichet unique (OSS)',
         boutons=[b('Guichet unique (OSS) et Ventes à distance dans l’Union (depuis « TVA »)', 'page hors menu', f'{PROPRIO} et qui voit la TVA de la société')],
         vient_de=[S + 'guichet-unique-oss'],
         description="Ventes à distance dans l'Union et leur seuil, inscription au guichet unique notée et sa fin, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre.",
         paths=chemins(['Tva'], ['GuichetUnique', 'VentesADistance'], [], ['GuichetUnique']),
         communs=communs(REPET, COMPTA, VERS, HORS), lots=['L45']),
    dict(id=S + 'facture-electronique', titre='Facture électronique',
         boutons=[b('Facture électronique', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}')],
         vient_de=[S + 'facture-electronique'],
         description="Plateforme agréée de la société, réception des factures électroniques, annuaire, e-reporting de la société et leurs états.",
         paths=chemins(['Facturation'], ['FactureElectronique'], ['connexions_pdp', 'adresses_reception_pdp', 'transmissions_pdp', 'evenements_transmission_pdp'], ['FactureElectronique']),
         communs=communs(REPET, CAB), lots=['L39', 'L38', 'L40']),
    dict(id=S + 'journal-d-audit', titre='Journal d’audit',
         boutons=[b('Journal d’audit', 'entrée de menu', f'{PROPRIO} seul (absent du menu de l’administrateur)')],
         vient_de=[S + 'journal-d-audit'],
         description="Journal d'audit de la société : chaque geste inscrit, filtré par période, compte et établissement, sans donnée effacée.",
         paths=chemins(['Tenancy'], ['JournalDAudit'], ['journal_audit', 'tetes_journal_audit', 'traces_audit'], ['JournalAuditSociete']),
         communs=communs(CAB), lots=['L05', 'L38', 'L51', 'L83', 'L84']),
    dict(id=S + 'banque', titre='Banque et lettrage',
         boutons=[b('Banque', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Lettrage', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)'),
                  b('Banque (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous le partage « banque en lecture seule »'),
                  b('Banque (onglet du dossier, espace du cabinet), quand il montre la banque de la société', 'onglet du dossier', 'Équipe du dossier, exercice en « Tenue dans PILIQI » ou partage « banque en lecture seule » ; la banque propre au dossier en « Tenue par mon cabinet » est cabinet/banque'),
                  b('Lettrage (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'banque'],
         description="Relevés importés, opérations et leur affectation (facture, charge, CA3, versement du prestataire de paiement, remboursement), compte d'attente, remboursements à rapprocher, état de rapprochement ; lettrage des comptes de tiers, dont la règle est dans le même bloc « Banque ».",
         paths=chemins(['Comptabilite'], ['Banque', 'Lettrage'], ['comptes_bancaires_societe', 'releves_bancaires', 'operations_bancaires', 'rapprochements_bancaires', 'versements_prestataire', 'lettrages', 'lignes_lettrage'], ['BanqueSociete', 'Lettrage']),
         communs=communs(REPET, CAB, COMPTA), lots=['L82', 'L37', 'L103']),
    dict(id=S + 'tresorerie', titre='Trésorerie, impôts et taxes',
         boutons=[b('Trésorerie', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Impôts et taxes', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Impôts et taxes (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD} : il lit et note les échéances et les dépôts')],
         vient_de=[S + 'tresorerie', S + 'impots-et-taxes'],
         description="Trésorerie de la société (solde de la banque tiré des relevés, espèces, semaines à venir, échéance de la CA3) et page « Impôts et taxes » (échéances notées par la société ou remises par le cabinet, dépôts notés, dernière estimation de l'impôt sur les sociétés remise). Les deux pages sont les sous-puces d'un même bloc marqué « décision de Claude, option recommandée » (comptabilite-cloture-banque-et-tresorerie.md:48) : une seule partie, qui nomme ses deux boutons.",
         paths=chemins(['Comptabilite'], ['Tresorerie', 'ImpotsEtTaxes'], [], ['Tresorerie', 'ImpotsEtTaxes']),
         communs=communs(REPET, CAB, COMPTA, VERS), lots=['L36']),
    dict(id=S + 'remunerations', titre='Rémunérations',
         boutons=[b('Rémunérations', 'entrée de menu', f'{PROPRIO} et l’administrateur qui a l’autorisation de la paie, de tous les établissements ou d’une sélection, sur sa portée'),
                  b('Rémunérations (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous le partage « paie », pour les établissements de sa déclaration')],
         vient_de=[S + 'remunerations'],
         description="Paie de la société : pièces de paie déposées, salariés, variables, sans jamais lire le numéro de sécurité sociale.",
         paths=chemins(['Paie'], ['Remunerations'], ['pieces_paie'], ['Remunerations']),
         communs=communs(REPET, CAB), lots=['L04', 'L71']),
    dict(id=S + 'associes-et-dividendes', titre='Associés et dividendes',
         boutons=[b('Associés et dividendes', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Associés et dividendes (menu de l’expert-comptable déclaré)', 'entrée de menu', ECD)],
         vient_de=[S + 'associes-et-dividendes'],
         description="Associés de la société, décisions, dividendes décidés et versés.",
         paths=chemins(['Juridique'], ['AssociesEtDividendes'], ['associes', 'distributions', 'lignes_distribution', 'decisions_associes', 'mouvements_titres'], ['AssociesEtDividendes']),
         communs=communs(REPET, CAB), lots=['L72']),
    dict(id=S + 'tenue-de-l-exercice', titre='Tenue de l’exercice',
         boutons=[b('Tenue de l’exercice', 'entrée de menu', f'{PROPRIO}, qui choisit la tenue de chaque exercice dans la Complète ; {ADMIN_TOUS} en lecture'),
                  b('Bilan d’ouverture', 'page hors menu', 'Qui tient la comptabilité de la société')],
         vient_de=[S + 'tenue-de-l-exercice'],
         description="Tenue de chaque exercice (dans PILIQI, par mon cabinet, hors de PILIQI), changement et reprise, conditions de la formule, bilan d'ouverture importé et validé, sortie du régime micro.",
         paths=chemins(['Comptabilite'], ['TenueDeLExercice', 'BilanDOuverture'], ['periodes_comptables', 'imports_ecritures'], ['TenueDeLExercice', 'BilanDOuverture']),
         communs=communs(REPET, CAB, COMPTA), lots=['L102', 'L21', 'L104']),
    dict(id=S + 'livres-du-micro-entrepreneur', titre='Livres du micro-entrepreneur',
         boutons=[b('Livre des recettes', 'entrée de menu', f'{PROPRIO} d’une entreprise individuelle au régime micro'),
                  b('Registre des achats', 'entrée de menu', f'{PROPRIO} d’une entreprise individuelle au régime micro (micro-BIC de vente)')],
         vient_de=[S + 'livres-du-micro-entrepreneur'],
         description="Régime micro d'une entreprise individuelle : livre des recettes et registre des achats édités depuis les documents, cumuls et plafonds, alertes, passage au régime réel et retour au micro. Les deux boutons lisent les mêmes règles et les mêmes tables de cumuls : une seule partie.",
         paths=chemins(['Comptabilite'], ['LivreDesRecettes', 'RegistreDesAchats'], [], ['LivreDesRecettes', 'RegistreDesAchats', 'RegimeMicro']),
         communs=communs(VERS), lots=['L105']),
    dict(id=S + 'ecritures', titre='Écritures',
         boutons=[b('Écritures', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} ; saisie et validation pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)'),
                  b('Écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société ; les écritures propres au dossier en « Tenue par mon cabinet » sont cabinet/ecritures'),
                  b('Livre-journal des recettes et des dépenses (BNC à la déclaration contrôlée)', 'page hors menu', 'Qui tient la comptabilité')],
         vient_de=[S + 'ecritures-et-livres'],
         description="Écritures de la société : liste par journal et par mois, saisie au brouillard, pièce, validation, suppression d'un brouillard, aperçu du livre-journal en PDF et livre-journal des recettes et des dépenses d'un BNC. Les règles des écritures sont dans commun/ecritures-comptables.",
         paths=chemins(['Comptabilite'], ['Ecritures', 'LivreJournal'], ['ecritures', 'lignes_ecriture'], ['EcrituresSociete', 'LivreJournal']),
         communs=communs(REPET, CAB, COMPTA), lots=['L37', 'L102', 'L105']),
    dict(id=S + 'grand-livre-et-balance', titre='Grand livre et balance',
         boutons=[b('Grand livre', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} ; {ECD} en téléchargement depuis « Comptabilité »'),
                  b('Balance', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Grand livre et Balance (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société ; les comptes propres au dossier sont cabinet/comptes'),
                  b('Plan de comptes (bouton du grand livre et de la saisie)', 'page hors menu', 'Qui tient la comptabilité')],
         vient_de=[S + 'ecritures-et-livres'],
         description="Grand livre et balance de la société, lus des mêmes lignes d'écritures par compte (soldes d'ouverture, mouvements, totaux), éditions en PDF et en tableur ; plan de comptes de la société, subdivisions et désignations.",
         paths=chemins(['Comptabilite'], ['GrandLivre', 'Balance', 'PlanDeComptes'], ['pcg_comptes'], ['GrandLivre', 'Balance', 'PlanDeComptes']),
         communs=communs(REPET, CAB, COMPTA), lots=['L37', 'L102']),
    dict(id=S + 'immobilisations', titre='Immobilisations',
         boutons=[b('Immobilisations', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité'),
                  b('Immobilisations (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'immobilisations'],
         description="Fiches d'immobilisation, plan d'amortissement, registre des immobilisations et des amortissements.",
         paths=chemins(['Comptabilite'], ['Immobilisations'], ['immobilisations', 'annuites_amortissement'], ['Immobilisations']),
         communs=communs(REPET, COMPTA), lots=['L104']),
    dict(id=S + 'controles', titre='Contrôles',
         boutons=[b('Contrôles', 'entrée de menu', f'{PROPRIO} (absent du menu de l’administrateur)'),
                  b('Contrôles (menu de l’expert-comptable déclaré)', 'entrée de menu', ECD)],
         vient_de=[S + 'controles'],
         description="Contrôles de la comptabilité de la société, les mêmes que ceux du dossier, sans cycles ni visas.",
         paths=chemins(['Comptabilite'], ['Controles'], [], ['ControlesSociete']),
         communs=communs(CAB, COMPTA), lots=['L104']),
    dict(id=S + 'cloture-de-l-exercice', titre='Clôture de l’exercice',
         boutons=[b('Clôture de l’exercice', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité'),
                  b('Arrêter les comptes', 'page hors menu', 'Qui tient la comptabilité'),
                  b('Travaux d’inventaire, Clôture, Comptes annuels et liasse (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'cloture-de-l-exercice'],
         description="Travaux d'inventaire, arrêté des comptes, comptes annuels et liasse, clôture et à-nouveaux.",
         paths=chemins(['Comptabilite'], ['ClotureDeLExercice', 'ArreterLesComptes'], ['travaux_inventaire'], ['ClotureExercice']),
         communs=communs(REPET, CAB, COMPTA, VERS), lots=['L104']),
    dict(id=S + 'fichier-des-ecritures', titre='Fichier des écritures',
         boutons=[b('Fichier des écritures', 'entrée de menu', f'{PROPRIO} (absent du menu de l’administrateur) ; {ECD} depuis « Comptabilité »'),
                  b('Fichier des écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'fichier-des-ecritures'],
         description="FEC de la société : production, contrôle, production à nouveau, téléchargement.",
         paths=chemins(['Comptabilite'], ['FichierDesEcritures'], ['fec_generes'], ['FichierDesEcritures']),
         communs=communs(REPET, CAB, COMPTA), lots=['L37']),
    dict(id=S + 'donnees-personnelles', titre='Données personnelles',
         boutons=[b('Données personnelles', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Données personnelles (panneau de l’établissement)', 'entrée de menu', 'Responsable de l’établissement, pour noter une demande'),
                  b('Données personnelles (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet, pour les données du cabinet'),
                  b('Après votre départ', 'entrée de menu', f'{PROPRIO} d’une société résiliée, jusqu’à son effacement')],
         vient_de=[S + 'donnees-personnelles'],
         description="Demandes des personnes et leur réponse, export d'une personne, limitation, registres, avis de violation, effacement au bout des dix ans et départ de la société.",
         paths=chemins(['Rgpd'], ['DonneesPersonnelles', 'ApresVotreDepart'], ['demandes_personnes', 'exports_personnes', 'violations_signalees', 'sous_traitants_ulterieurs'], ['DonneesPersonnelles', 'ApresVotreDepart']),
         communs=communs(REPET, CAB), lots=['L80', 'L05']),
    dict(id=S + 'integrations', titre='Intégrations',
         boutons=[b('Intégrations', 'entrée de menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture')],
         vient_de=[S + 'integrations'],
         description="Compte Stripe de la société connecté par Stripe Connect et son état, au niveau de la société.",
         paths=chemins(['Facturation'], ['Integrations'], ['comptes_paiement_en_ligne'], ['Integrations']),
         communs=communs(REPET), lots=['L82']),
    dict(id=S + 'abonnement', titre='Abonnement',
         boutons=[b('Abonnement', 'entrée de menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture'),
                  b('Abonnement (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet')],
         vient_de=[S + 'abonnement'],
         description="Abonnement de la société : formule en vigueur, factures de PILIQI, moyen de paiement, impayé et suspension, résiliation, réactivation, changement de prix.",
         paths=chemins(['Abonnements'], ['Abonnement'], ['abonnements', 'factures_editeur', 'lignes_facture_editeur', 'moyens_paiement_abonnement', 'paiements_factures_editeur', 'relances_factures_editeur', 'suspensions_societe'], ['Abonnement']),
         communs=communs(REPET, VERS), lots=['L83', 'L21', 'L11', 'L90']),
    dict(id=S + 'formules-et-fonctions', titre='Changer votre formule',
         boutons=[b('Changer votre formule (depuis « Abonnement »)', 'page hors menu', f'{PROPRIO}'),
                  b('Prendre la Complète (carte « Changer votre formule »)', 'page hors menu', f'{PROPRIO}')],
         vient_de=[S + 'formules-et-fonctions'],
         description="Les quatre formules et leurs fonctions, options, forfait, factures comptées et alertes, changement de formule et ses gardes, prix gardés, paiement à l'année.",
         paths=chemins(['Abonnements'], ['ChangerDeFormule', 'Formules'], ['formules_abonnement'], ['Formules', 'ChangerDeFormule']),
         communs=communs(REPET, VERS), lots=['L90', 'L83', 'L09', 'L48', 'L84']),
    dict(id=S + 'assistance', titre='Assistance de PILIQI',
         boutons=[b('Assistance de PILIQI', 'entrée de menu', f'{PROPRIO} seul (refusé à un administrateur)'),
                  b('Assistance de PILIQI (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet'),
                  b('Aide et contact (menu du compte)', 'page hors menu', 'Tout compte : demande à l’éditeur (exercer ses droits, récupération ou transfert)')],
         vient_de=[S + 'assistance'],
         description="Ouvertures de l'espace par l'éditeur (assistance demandée, incident, réquisition), leurs pages lues et leur fermeture par le propriétaire ; page « Aide et contact ».",
         paths=chemins(['Editeur'], ['AssistanceDePiliqi', 'AideEtContact'], ['ouvertures_editeur', 'lectures_ouverture'], ['AssistanceDePiliqi', 'AideEtContact']),
         communs=communs(REPET), lots=['L84']),
]

ORDRE = ['id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots']
parties = [{k: ({**p, 'espace': 'societe'})[k] for k in ORDRE} for p in parties]
PIDS = {p['id'] for p in parties}

# ---------------------------------------------------------------- écrans
reaff_e = []
pris = set()


def met(chemin, partie):
    assert chemin not in pris, chemin
    pris.add(chemin)
    reaff_e.append({'chemin': chemin, 'partie': partie})


def ecran_tdb(e):
    c = e['chemin']
    sp, m = menu_de(e)
    if m == 'Ventes':
        return S + 'ventes'
    if m == 'Recettes':
        return S + 'recettes'
    if m == 'Achats et dépenses':
        return S + 'achats-et-depenses'
    regles = [
        (r'N15\.3-repondre|F20\.1-N15\.3|E15\.2-089|F15\.7-089|F21b\.2-F15\.7-089', 'cabinet/echanges'),
        (r'N15\.2-signature-lettre-mission', 'cabinet/mission'),
        (r'N3\.5-saisie|R13\.1-credit-de-tva', S + 'credit-de-tva-et-prorata'),
        (r'T3-transmission|nomination', S + 'comptes'),
        (r'N24\.14-changer-votre-formule', S + 'formules-et-fonctions'),
        (r'N24\.14-refuser-l-invitation-fenetre', S + 'cabinet-comptable'),
        (r'N21\.1-donnees-personnelles-compte-sans-acces', S + 'donnees-personnelles'),
        (r'N11\.16-(apercu-pdf-)?livre-journal', S + 'ecritures'),
        (r'E23\.10-menu-societe-integrations', S + 'integrations'),
        (r'E24\.4-menu-societe-abonnement|E24\.3-societe-resiliee-factures', S + 'abonnement'),
    ]
    for motif, cible in regles:
        if re.search(motif, c):
            return cible
    return S + 'tableau-de-bord'


def ecran_mc(e):
    c = e['chemin']
    sp, m = menu_de(e)
    if re.search(r'N17\.7-comptes-arretes|Q17\.7-arreter-les-comptes', c):
        return S + 'cloture-de-l-exercice'
    if sp == 'cab':
        return 'cabinet/synthese'
    if re.search(r'N13\.5-invitation|EM13\.1-email-invitation', c):
        return S + 'cabinet-comptable'
    if re.search(r'N17\.17-revision-vue-par-la-societe', c):
        return S + 'le-dossier-vu-par-le-cabinet'
    table = {
        'Comptabilité': S + 'comptabilite',
        'Liaison et partage': S + 'cabinet-comptable',
        'Cabinet comptable': S + 'cabinet-comptable',
        'Vue d’ensemble': S + 'vue-d-ensemble',
        'Messages': 'cabinet/echanges',
        'Documents': 'cabinet/echanges',
        'À faire': 'cabinet/echanges',
        'Déclarations': 'cabinet/echeancier',
        'Mission et honoraires': 'cabinet/mission',
        'Paie': 'cabinet/paie-et-dsn',
        'Juridique': 'cabinet/juridique',
        'Le dossier vu par le cabinet': S + 'le-dossier-vu-par-le-cabinet',
    }
    if m in table:
        return table[m]
    raise SystemExit(f'mon-cabinet sans cible : {c} {sp} {m}')


def ecran_ecd(e):
    c = e['chemin']
    sp, m = menu_de(e)
    if m == 'La société':
        return S + ('parametres-fiscaux' if 'parametres-fiscaux' in c else 'identite')
    if m == 'Ventes et achats':
        if re.search(r'etat-du-stock|N19\.1-', c):
            return S + 'stock-et-occasions'
        return 'cabinet/ventes-et-achats'
    table = {'Bonjour': S + 'bonjour', 'Justificatifs': 'cabinet/echanges', 'Échanges': 'cabinet/echanges',
             'Pièces': 'cabinet/pieces'}
    if m in table:
        return table[m]
    raise SystemExit(f'expert-comptable sans cible : {c} {sp} {m}')


def ecran_el(e):
    c = e['chemin']
    sp, m = menu_de(e)
    if re.search(r'/C11\.1-(fec-|fenetre-produire-a-nouveau-fec)', c):
        return S + 'fichier-des-ecritures'
    if re.search(r'/C11\.1-grand-livre|/N11\.1-fenetre-telecharger-grand-livre', c):
        return S + 'grand-livre-et-balance'
    if re.search(r'E14\.4-comptabilite', c):
        return S + 'comptabilite'
    if m == 'Écritures':
        return S + 'ecritures'
    if m in ('Grand livre', 'Balance'):
        return S + 'grand-livre-et-balance'
    raise SystemExit(f'écritures sans cible : {c} {sp} {m}')


coupe = {S + 'tableau-de-bord': ecran_tdb, S + 'mon-cabinet': ecran_mc,
         S + 'expert-comptable-declare': ecran_ecd, S + 'ecritures-et-livres': ecran_el}
for e in ecr:
    f = coupe.get(e['partie proposée'])
    if f:
        met(e['chemin'], f(e))

# écrans isolés d'une partie non coupée
for e in ecr:
    c = e['chemin']
    if e['partie proposée'] == S + 'banque' and re.search(r'N23\.7-paiement-en-ligne-page-non-ouverte|N23\.7-.*page-non-ouverte', c):
        met(c, 'etablissement/paiement-en-ligne')
    if e['partie proposée'] == S + 'tva' and re.search(r'/N7\.8-ventes-(a-)?distance', c):
        met(c, S + 'guichet-unique-oss')

# ---------------------------------------------------------------- règles
reaff_r = []
prises = set()


def regle(i, partie):
    assert i not in prises, i
    prises.add(i)
    reaff_r.append({'id': i, 'partie': partie})


def plage(f, a, z):
    return [f'{f}:{n}' for n in range(a, z + 1)]


ids_ok = {l['id'] for l in lig}
par_anc = defaultdict(list)
for l in lig:
    par_anc[l['partie_etude']].append(l['id'])

for i in par_anc[S + 'tableau-de-bord']:
    regle(i, S + 'tableau-de-bord')
for i in par_anc[S + 'mon-cabinet'] + par_anc[S + 'expert-comptable-declare']:
    regle(i, S + ('bonjour' if i in plage('cabinets.md', 79, 84) else 'cabinet-comptable'))
EL = {}
for i in plage('comptabilite-cloture-banque-et-tresorerie.md', 55, 61):
    EL[i] = S + 'grand-livre-et-balance'
EL['comptabilite.md:77'] = S + 'comptabilite'
EL['lois-a-relire.md:193'] = S + 'cloture-de-l-exercice'
EL['lois-a-relire.md:195'] = S + 'cloture-de-l-exercice'
EL['lois-a-relire.md:196'] = S + 'tenue-de-l-exercice'
for i in par_anc[S + 'ecritures-et-livres']:
    if i in EL:
        regle(i, EL[i])
    elif i.startswith('comptabilite.md:') and 24 <= int(i.split(':')[1]) <= 70:
        regle(i, COMPTA)
    else:
        raise SystemExit(f'ligne d’écritures sans cible : {i}')
# lignes isolées de parties non coupées
regle('comptabilite.md:64', COMPTA)
for i in ['comptes-et-equipe.md:48']:
    if i in prises:
        reaff_r[:] = [x for x in reaff_r if x['id'] != i]
        prises.discard(i)
    regle(i, S + 'comptes')
for i in ['charges-et-tva.md:81', 'charges-et-tva.md:82']:
    regle(i, S + 'charges')
for i in plage('societe-et-etablissements.md', 18, 21) + plage('societe-et-etablissements.md', 54, 55):
    regle(i, S + 'etablissements')
regle('regime-micro-et-reel.md:31', S + 'ecritures')
for i in plage('territoires-et-ventes-hors-de-france.md', 15, 44):
    regle(i, HORS)
for i in plage('abonnements-formules.md', 33, 41) + plage('abonnements-formules.md', 47, 52):
    regle(i, S + 'formules-et-fonctions')
anc_attendue = {'comptabilite.md:64': S + 'banque', 'regime-micro-et-reel.md:31': S + 'livres-du-micro-entrepreneur',
                'comptes-et-equipe.md:48': S + 'expert-comptable-declare',
                'charges-et-tva.md:81': S + 'credit-de-tva-et-prorata', 'charges-et-tva.md:82': S + 'tva',
                'societe-et-etablissements.md:54': S + 'abonnement', 'societe-et-etablissements.md:55': S + 'abonnement'}
for i in plage('societe-et-etablissements.md', 18, 21):
    anc_attendue[i] = S + 'identite'
partie_etude = {l['id']: l['partie_etude'] for l in lig}
for i in plage('territoires-et-ventes-hors-de-france.md', 15, 44):
    anc_attendue[i] = S + 'parametres-fiscaux'
for i in plage('abonnements-formules.md', 33, 41) + plage('abonnements-formules.md', 47, 52):
    anc_attendue[i] = S + 'abonnement'
for i, a in anc_attendue.items():
    assert partie_etude.get(i) == a, (i, partie_etude.get(i), a)
for r in reaff_r:
    assert r['id'] in ids_ok, r

# ---------------------------------------------------------------- autres espaces
autres = [
    {'bouton': 'Messages (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echanges', 'raison': 'Fils du dossier de la société avec son cabinet lié, ses fils « Paie » compris : les mêmes données que la Messagerie et l’onglet « Échanges » du dossier ; propriétaire, administrateur de tous les établissements en lecture.'},
    {'bouton': 'Documents (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echanges', 'raison': 'Dépôts de la société, leur retrait, documents remis et copie des échanges à la fin du lien (echanges-cabinet-client.md).'},
    {'bouton': '« À faire » de « Mon cabinet » (page 089, cartes « Répondre » du tableau de bord) et « Mon expert-comptable »', 'partie': 'cabinet/echanges', 'raison': 'Demandes de documents et questions du dossier auxquelles la société répond, et page des échanges avec l’expert-comptable déclaré (comptes-et-equipe.md, « Mon expert-comptable »).'},
    {'bouton': 'Échanges (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/echanges', 'raison': 'Échanges de l’expert-comptable déclaré avec la société, mêmes fils et mêmes demandes que le cabinet lié (cabinets.md, « Il ouvre aussi la page « Échanges » »).'},
    {'bouton': 'Justificatifs (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/echanges', 'raison': 'Liste en lecture, par mois, des dépôts de la société : les mêmes données que « Documents » ; les gestes sur un dépôt se font depuis « Pièces ».'},
    {'bouton': 'Paie (sous-menu « Mon cabinet »)', 'partie': 'cabinet/paie-et-dsn', 'raison': 'Pièces de paie, DSN et corrections que le cabinet tient pour la société : données de la mission paie.'},
    {'bouton': 'Juridique (sous-menu « Mon cabinet »)', 'partie': 'cabinet/juridique', 'raison': 'Décisions des associés, approbation des comptes, formalités notées par la société : données de la mission juridique.'},
    {'bouton': 'Mission et honoraires (sous-menu « Mon cabinet »)', 'partie': 'cabinet/mission', 'raison': 'Lettre de mission, sa signature par le client, équipe, mandats et factures d’honoraires : données de la mission ; la signature se fait aussi depuis l’« À faire ».'},
    {'bouton': 'Déclarations (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echeancier', 'raison': 'Échéances et dépôts du dossier (CA3 en attente d’accord, télétransmise, rejetée, liasse, comptes au greffe) que le cabinet tient : production-comptable-du-cabinet.md, échéances lues dans « Déclarations ».'},
    {'bouton': 'Ventes et achats (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/ventes-et-achats', 'raison': 'Même écran que l’onglet « Ventes et achats » du dossier (journaux, mois par mois, suivi des pièces, pièce ouverte) ; l’état du stock et les comptages qu’il ouvre restent à societe/stock-et-occasions.'},
    {'bouton': 'Pièces (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/pieces', 'raison': 'La même page que les pièces du dossier d’un cabinet lié (cabinets.md, « la même que celle du dossier »).'},
    {'bouton': 'Ma déclaration de revenus', 'partie': 'cabinet/foyer-fiscal', 'raison': 'Pages du foyer fiscal du dirigeant tenu par le cabinet (anciennement cabinet/conseil-et-is), sans rien lire de la société.'},
    {'bouton': 'Les caisses (espace de la société)', 'partie': 'etablissement/les-caisses', 'raison': 'Relevés des caisses personnelles de chaque établissement : les mêmes données que « Ma caisse » et « Les caisses » du panneau.'},
    {'bouton': 'Télécharger les documents (espace de la société et menu de l’expert-comptable déclaré)', 'partie': 'etablissement/telecharger-les-documents', 'raison': 'Même fonction de téléchargement par période que dans l’établissement, sur les établissements de la portée du compte.'},
    {'bouton': 'Paiement en ligne (panneau de l’établissement, page non ouverte)', 'partie': 'etablissement/paiement-en-ligne', 'raison': 'L’écran N23.7 « Paiement en ligne : page non ouverte » est une page du panneau de l’établissement ; il quitte societe/banque.'},
    {'bouton': 'Règles fiscales [version] · Veille et mises à jour (pied du menu)', 'partie': 'commun/versions-des-regles-fiscales', 'raison': 'Page des versions des règles fiscales, commune à tous les espaces.'},
    {'bouton': 'Dossier du menu (espace du cabinet) : dossier sans signataire, geste refusé par le rôle, gestionnaire de paie', 'partie': 'cabinet/synthese', 'raison': 'Quatre écrans de l’espace du cabinet rangés à tort dans l’ancienne partie societe/mon-cabinet.'},
]

communs_proposes = [
    {'id': 'commun/ecritures-comptables',
     'sujet': 'Écritures comptables de PILIQI : enregistrement en ajout seul, brouillard, pièce et validation, numérotation continue, mois figés, éditions du livre-journal et du grand livre (comptabilite.md:24-38) ; écritures générées par chaque document et chaque événement et leurs journaux (:39-60) ; remboursement noté et liste « Remboursements à rapprocher » (:61-64) ; comptes de PILIQI (:65-70). Suivi par tout ce qui crée ou lit une écriture : documents de vente, achats, charges, TVA, banque, stock, immobilisations, clôture, FEC, écritures, grand livre et balance, et la comptabilité d’un dossier du cabinet (production-comptable-du-cabinet.md, « même code et mêmes règles »).',
     'vient_de': [],
     'paths': ['app/Domain/Comptabilite/**', 'database/migrations/*_create_ecritures_table.php', 'database/migrations/*_create_lignes_ecriture_table.php', 'database/migrations/*_create_pcg_comptes_table.php', 'tests/**/Ecriture*'],
     'taille_estimee': 0},
]

# ---------------------------------------------------------------- tailles
texte = {l['id']: l['texte'] for l in lig}
dest = {}
for l in lig:
    a = l['partie_etude']
    if a.startswith(S):
        dest[l['id']] = a
for r in reaff_r:
    dest[r['id']] = r['partie']
anc_vers = defaultdict(set)
for p in parties:
    for v in p['vient_de']:
        anc_vers[v].add(p['id'])
taille = Counter()
for i, a in dest.items():
    if i in {r['id'] for r in reaff_r}:
        cible = a
    else:
        cibles = anc_vers.get(a, set())
        cible = next(iter(cibles)) if len(cibles) == 1 else a
    taille[cible] += len(texte[i]) + 1
communs_proposes[0]['taille_estimee'] = taille[COMPTA]

remarques = [
    "Une partie par bouton de l'espace de la société : chaque entrée du menu du propriétaire, de l'administrateur et de l'expert-comptable déclaré, et chaque entrée du sous-menu « Mon cabinet », a sa partie ou est nommée dans parties_d_autres_espaces. Deux boutons qui ouvrent les mêmes données forment une seule partie, qui les nomme tous les deux.",
    "Parties réunies (mêmes données) : « Cabinet comptable » et « Liaison et partage » (le lien, les huit cases, les établissements ouverts et les partages ; la seconde en lecture) dans societe/cabinet-comptable ; « Grand livre » et « Balance » (les mêmes lignes d'écritures par compte, comme l'onglet « Comptes » du dossier qui les a pour sous-onglets) dans societe/grand-livre-et-balance ; « Livre des recettes » et « Registre des achats » (mêmes cumuls et mêmes règles du régime micro) dans societe/livres-du-micro-entrepreneur ; « Après votre départ » dans societe/donnees-personnelles (mêmes règles, donnees-personnelles.md:49-51) ; « Transmettre la propriété » dans societe/comptes (la transmission est une sous-puce de comptes-et-equipe.md:16, qui est à societe/comptes : la réunion supprime ce partage) ; « Trésorerie » et « Impôts et taxes » dans societe/tresorerie, leurs règles étant les sous-puces d'un même bloc marqué (comptabilite-cloture-banque-et-tresorerie.md:48).",
    "« Lettrage » est un bouton de societe/banque : ses règles (comptabilite-cloture-banque-et-tresorerie.md:41-46, « Rapprochement et lettrage ») sont des sous-puces du bloc « Banque (décision de Claude, option recommandée) » (:34) ; les séparer perdrait la marque et ferait une sous-puce sans sa ligne mère.",
    "Partie coupée societe/tableau-de-bord : Ventes, Recettes et Achats et dépenses deviennent trois parties (L36). Ses 9 lignes restent à societe/tableau-de-bord ; les écrans « Répondre » (N15.3, F20.1) et la page 089 « À faire · Mon cabinet » vont à cabinet/echanges, la signature de la lettre de mission (N15.2) à cabinet/mission, le crédit de TVA de départ (N3.5, R13.1) à societe/credit-de-tva-et-prorata, les nominations et T3 à societe/comptes, le livre-journal des recettes et des dépenses (N11.16) à societe/ecritures avec sa ligne regime-micro-et-reel.md:31.",
    "Partie coupée societe/mon-cabinet : ses 16 lignes vont à societe/cabinet-comptable ; ses écrans suivent l'entrée allumée du sous-menu ; N17.7 « comptes arrêtés » et Q17.7 « Arrêter les comptes » vont à societe/cloture-de-l-exercice (comptabilite-cloture-banque-et-tresorerie.md:15).",
    "Partie coupée societe/expert-comptable-declare : « Bonjour », sa page d'arrivée, devient societe/bonjour avec ses trois écrans et le bloc cabinets.md:79-84 entier (son compte et les pages qu'il ouvre) ; 20 de ses autres lignes (déclaration par le SIREN, comptes des personnes déclarées, rattachement, fin) vont à societe/cabinet-comptable, où le propriétaire déclare, et comptes-et-equipe.md:48 à societe/comptes, avec sa ligne mère ; ses autres écrans suivent son menu (La société, Ventes et achats, Pièces, Échanges, Justificatifs).",
    "Partie coupée societe/ecritures-et-livres : comptabilite.md:24-70 (dont :64, venue de societe/banque, pour garder la sous-puce avec sa ligne mère :61) va au commun proposé commun/ecritures-comptables ; le plan de comptes (comptabilite-cloture-banque-et-tresorerie.md:55-61) à societe/grand-livre-et-balance ; la documentation (comptabilite.md:77, « se télécharge depuis la comptabilité de la société ») à societe/comptabilite ; lois-a-relire.md:193 et :195 à societe/cloture-de-l-exercice, :196 à societe/tenue-de-l-exercice.",
    "Déplacements isolés pour la taille (parties non coupées, lignes listées dans regles sans changer vient_de) : territoires-et-ventes-hors-de-france.md:15-44 (bloc « Territoires » entier) de societe/parametres-fiscaux vers commun/ventes-hors-de-france, proposé par le groupe de l'établissement, dont le sujet couvre les territoires ; abonnements-formules.md:33-41 et :47-52 (lignes de premier niveau : options, forfait, comptes et factures comptés, alertes, prix gardés, paiement à l'année) de societe/abonnement vers societe/formules-et-fonctions. Sans eux, ces deux parties passaient 40 000 caractères.",
    "Écrans isolés : les six écrans N7.8 « Ventes à distance dans l'Union » passent de societe/tva à societe/guichet-unique-oss (même page que l'inscription au guichet unique notée et sa fin) ; N23.7 « Paiement en ligne : page non ouverte » passe de societe/banque à etablissement/paiement-en-ligne.",
    "cabinet/charges-et-tva est ajoutée au vient_de de societe/charges et de societe/tva, comme le propose le groupe du cabinet, qui réaffecte lui-même ses 50 écrans (aucune ligne).",
    "Onglets du dossier : « Charges » et « TVA » sont des boutons de societe/charges et societe/tva. « Banque » est aussi un bouton de societe/banque quand il montre la banque de la société (exercice en « Tenue dans PILIQI » ou partage « banque en lecture seule »). En « Tenue dans PILIQI », l'onglet « Comptabilité » (cabinet/comptes) ouvre la comptabilité de la société ; chacun de ses sous-onglets est un bouton de la partie dont il montre les données : Écritures → societe/ecritures, Grand livre et Balance → societe/grand-livre-et-balance, Lettrage → societe/banque, Immobilisations → societe/immobilisations, Travaux d'inventaire, Clôture, Comptes annuels et liasse → societe/cloture-de-l-exercice, Fichier des écritures → societe/fichier-des-ecritures. Les écritures, comptes et banque propres au dossier en « Tenue par mon cabinet » restent cabinet/ecritures, cabinet/comptes et cabinet/banque, qui suivent commun/ecritures-comptables. L'onglet « Stock et occasions » est retiré du dossier (groupe du cabinet). « Comptes » du menu de la société est la partie des comptes des utilisateurs, sans rapport avec l'onglet « Comptes » du dossier.",
    "Identifiants d'autres groupes utilisés : cabinet/echanges, cabinet/paie-et-dsn, cabinet/juridique, cabinet/mission, cabinet/echeancier, cabinet/ventes-et-achats, cabinet/pieces, cabinet/foyer-fiscal, cabinet/synthese, etablissement/les-caisses, etablissement/telecharger-les-documents, etablissement/paiement-en-ligne, commun/ventes-hors-de-france, commun/versions-des-regles-fiscales et les communs de l'étude (commun/isolation, isolation-espace-de-la-societe, isolation-cabinets, developpement-et-securite, demandes-repetees, calculs, ecrans-et-gestes, emails-audit-et-fichiers, conservation, vitesse-et-tables-de-totaux, outillage) : à suivre si ces groupes les renomment.",
    "Les dix lignes « changee » (missions-du-cabinet.md:15 ; nouveau-piliqi.md:30, :31, :34 ; organisation-du-travail.md:23, :50, :52 à :55) ne sont d'aucune ancienne partie de la société : rien à vérifier ici.",
    "Sous-puces remises avec leur ligne mère (déplacements isolés) : comptes-et-equipe.md:48 à societe/comptes (mère :16) ; charges-et-tva.md:81 et :82, deux renvois, à societe/charges (mère :12) ; societe-et-etablissements.md:18-21 (bloc « Société ou établissement suspendu… » entier) et :54-55 à societe/etablissements (mère :36) ; comptabilite.md:64 avec :61 dans commun/ecritures-comptables ; Trésorerie et Impôts et taxes réunies. Aucun nouveau partage d'un bloc.",
    "Grandes parties (règles proches de 30 000 caractères ou écrans nombreux) : societe/charges, societe/guichet-unique-oss, societe/etablissements, societe/facture-electronique, societe/declaration-ca3, societe/parametres-fiscaux, societe/abonnement : leurs écrans et leurs tables iront en annexes `.ecrans.md` et `.donnees.md`.",
]

out = {
    'groupe': 'societe',
    'parties': parties,
    'parties_d_autres_espaces': autres,
    'communs_proposes': communs_proposes,
    'ecrans': reaff_e,
    'regles': reaff_r,
    'remarques': remarques,
}
json.dump(out, open(f'{P}/travail-correction-societe/societe-v0.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(parties), 'parties ;', len(reaff_e), 'écrans réaffectés ;', len(reaff_r), 'lignes réaffectées')
for pid, t in sorted(taille.items(), key=lambda x: -x[1]):
    print(f'{t:7d}  {pid}')
print(Counter(r['partie'] for r in reaff_e))
