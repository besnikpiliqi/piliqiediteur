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
CALC = 'commun/calcul-des-ventes'
HORS = 'commun/ventes-hors-de-france'
AFAIRE = 'commun/a-faire'
LIENS = 'commun/cabinets-et-liens'
HORSET = 'commun/cabinet-hors-des-etablissements'
CLOT = 'commun/cloture-et-comptes-annuels'
BANQ = 'commun/banque-et-rapprochement'
CTRL = 'commun/controles-comptables'
PLAN = 'commun/plan-de-comptes-et-editions'
FEC = 'commun/fichier-des-ecritures'
PAIE = 'commun/paie-du-dossier'
JUR = 'commun/juridique-du-dossier'
FE = 'commun/facture-electronique'
LIENP = 'commun/lien-de-paiement'
POLICE = 'commun/livre-de-police'
CHANT = 'commun/chantiers'
A2F = 'commun/double-authentification'
CG = 'commun/conditions-generales'
OUV = 'commun/ouvertures-de-l-editeur'
TRES = 'commun/tresorerie-et-impots'
STOCK = 'commun/stock-comptage-et-etat'
LECT = 'commun/lecture-seule-et-fermeture'


def communs(*autres):
    return BASE + [a for a in autres if a not in BASE]


PROPRIO = 'Propriétaire'
ADMIN_TOUS = 'administrateur de tous les établissements'
ECD = 'expert-comptable déclaré'
ADMINS = 'chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée'
TABLES = {x['table'] for x in json.load(open(f'{P}/donnees/tables.json', encoding='utf-8'))['tables']}


def b(libelle, sorte, comptes):
    return {'libelle': libelle, 'sorte': sorte, 'comptes': comptes}


def chemins(domaine, pages, tables, tests, autres=()):
    """domaine : « Domaine/Motif » → app/Domain/Domaine/**/Motif* (jamais un dossier entier)."""
    p = []
    for d in domaine:
        dom, motif = d.split('/', 1)
        p.append(f'app/Domain/{dom}/**/{motif}*')
    p += [f'app/Filament/Societe/**/{x}*' for x in pages]
    p += list(autres)
    for t in tables:
        assert t in TABLES, t
    p += [f'database/migrations/*_create_{t}_table.php' for t in tables]
    p += [f'tests/**/{t}*' for t in tests]
    return p




MIROIR = 'onglet du miroir « Le dossier vu par le cabinet », espace de la société'

parties = [
    dict(id=S + 'tableau-de-bord', titre='Tableau de bord',
         boutons=[b('Tableau de bord', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chacun avec son « À faire » ; « Bonjour [nom] », rôle, À faire, chiffres clés et graphiques selon ses autorisations ; route `/societe/{{uuid}}`'),
                  b('Administration de la société (menu du compte)', 'entrée de menu', f'{PROPRIO} et {ADMINS}, depuis le panneau d’un établissement : passage à l’espace de la société'),
                  b('Ouvrir l’administration de la société (bloc « Votre société » de l’accueil du cabinet)', 'page hors menu', 'Propriétaire d’un cabinet d’expertise comptable, pour la société de son cabinet'),
                  b('Premières étapes', 'page hors menu', f'{PROPRIO} d’une société pas encore validée ou qui commence son abonnement')],
         vient_de=[S + 'tableau-de-bord'],
         description="Page d'arrivée de l'espace de la société : « À faire » de chaque compte (achats à vérifier, comptes bancaires de fournisseurs à vérifier, TVA à déclarer, comptabilité, médiateur, données personnelles, actes de l'éditeur, abonnement et bandeaux), dont les règles sont dans commun/a-faire, chiffres clés et graphiques lus dans les tables de totaux, états de la société (suspendue, résiliée, révoquée), premières étapes.",
         paths=chemins(['TableauDeBord/TableauDeBordSociete', 'TableauDeBord/PremieresEtapes'], ['TableauDeBord', 'Accueil', 'PremieresEtapes'], ['preferences_tableau_de_bord', 'actions_traitees_de_la_societe'], ['TableauDeBordSociete', 'PremieresEtapes']),
         communs=communs(REPET, CAB, VERS, AFAIRE, LIENP), lots=['L36', 'L79', 'L84']),
    dict(id=S + 'bonjour', titre='Bonjour (expert-comptable déclaré)',
         boutons=[b('Bonjour', 'entrée de menu', f'{ECD} seul : sa page d’arrivée dans l’espace de la société')],
         vient_de=[S + 'expert-comptable-declare'],
         description="Page d'arrivée de l'expert-comptable déclaré : son « À faire » (pièces à traiter du mois, réponses reçues, charges à valider, crédit de TVA de départ et CA3 à vérifier) et les pages qu'il ouvre selon sa déclaration et ses partages (Échanges, Pièces, Impôts et taxes, Rémunérations) ; les règles de son compte (cabinets.md:79-84) sont dans commun/cabinets-et-liens.",
         paths=chemins(['TableauDeBord/BonjourExpertComptable'], ['Bonjour'], [], ['BonjourExpertComptable']),
         communs=communs(REPET, CAB, LIENS, HORSET, AFAIRE), lots=['L50']),
    dict(id=S + 'ventes', titre='Ventes',
         boutons=[b('Ventes', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/ventes`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Ventes de la société, établissement par établissement (factures, avoirs, tickets et caisses), lues sans jamais ouvrir un établissement : liste des documents par période, totaux lus dans les tables de totaux, portée limitée d'un administrateur.",
         paths=chemins(['TableauDeBord/VentesSociete'], ['VentesSociete'], [], ['VentesSociete']),
         communs=communs(CALC), lots=['L36']),
    dict(id=S + 'recettes', titre='Recettes',
         boutons=[b('Recettes', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/finances/recettes`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Recettes encaissées de la société : documents payés et opérations de banque, recette marquée à la main, mention que la liste ne remplace pas le livre-journal des recettes et des dépenses ; lecture des encaissements dans la répartition des encaissements.",
         paths=chemins(['TableauDeBord/RecettesSociete', 'Facturation/RecetteMarquee'], ['Recettes'], [], ['RecettesSociete']),
         communs=communs(REPET, CALC), lots=['L36']),
    dict(id=S + 'achats-et-depenses', titre='Achats et dépenses',
         boutons=[b('Achats et dépenses', 'entrée de menu', f'{PROPRIO} et {ADMINS} ; route `/societe/{{uuid}}/achats-et-depenses`')],
         vient_de=[S + 'tableau-de-bord'],
         description="Achats et dépenses de la société réunis : factures d'achat de chaque établissement, charges et notes de frais, avec leur origine (saisie, facture électronique reçue, cabinet), lus sans ouvrir les établissements.",
         paths=chemins(['TableauDeBord/AchatsEtDepenses'], ['AchatsEtDepenses'], [], ['AchatsEtDepenses']),
         communs=communs(CALC), lots=['L36']),
    dict(id=S + 'cabinet-comptable', titre='Cabinet comptable, liaison et partage',
         boutons=[b('Cabinet comptable', 'entrée de menu', f'{PROPRIO} seul : désigner un cabinet, accepter ou refuser son invitation, déclarer un expert-comptable et créer, suspendre, réactiver, retirer et réintégrer les comptes de ses personnes, régler les huit cases, les établissements et les partages, mettre fin au lien (ecrans.md, menu « Cabinet comptable »)'),
                  b('Liaison et partage (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule : le lien, les cases, les établissements ouverts, les partages et l’équipe du dossier lue par le lien'),
                  b('Invitation de votre cabinet (`/invitation-cabinet/{jeton}`)', 'page hors menu', 'Société invitée par un cabinet : le propriétaire accepte ou refuse le lien, ou crée sa société'),
                  b('Refuser l’invitation (carte de l’« À faire »)', 'page hors menu', PROPRIO)],
         vient_de=[S + 'mon-cabinet', S + 'expert-comptable-declare'],
         description="Lien de la société avec son cabinet d'expertise comptable ou déclaration de son expert-comptable : désignation, invitation reçue et son acceptation, déclaration par le SIREN et comptes des personnes déclarées, huit cases et partages, établissements ouverts, rattachement quand le cabinet arrive dans PILIQI, fin du lien et ce que chacun garde. « Liaison et partage » montre les mêmes données en lecture. Les règles du lien sont dans commun/cabinets-et-liens et commun/cabinet-hors-des-etablissements ; l'envoi de l'invitation et ses tables sont à cabinet/inviter-le-client.",
         paths=chemins(['Cabinets/DesignationDuCabinet', 'Cabinets/AcceptationInvitation', 'Cabinets/ExpertComptableDeclare', 'Cabinets/CompteExpertComptable', 'Cabinets/AutorisationCabinet', 'Cabinets/PartageDossier', 'Cabinets/FinDuLien'], ['CabinetComptable', 'LiaisonEtPartage', 'InvitationCabinet'], ['liens_cabinet', 'autorisations_cabinet', 'partages_dossier', 'comptes_expert_comptable'], ['CabinetComptable', 'LiaisonEtPartage', 'InvitationCabinet', 'ExpertComptableDeclare']),
         communs=communs(REPET, CAB, LIENS, HORSET, A2F), lots=['L48', 'L49', 'L50']),
    dict(id=S + 'vue-d-ensemble', titre='Vue d’ensemble (Mon cabinet)',
         boutons=[b('Vue d’ensemble (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule ; route `/societe/{{uuid}}/mon-cabinet/vue-d-ensemble`')],
         vient_de=[S + 'mon-cabinet'],
         description="Page d'entrée du groupe « Mon cabinet » : le cabinet lié et son état (vérifié ou non), ce que le cabinet attend de la société (demandes et questions, avec « Répondre »), les derniers messages, documents remis et échéances, chacun menant à sa page.",
         paths=chemins(['Cabinets/VueDEnsemble'], ['MonCabinet/VueDEnsemble', 'VueDEnsemble'], [], ['VueDEnsembleMonCabinet']),
         communs=communs(CAB, LIENS, HORSET), lots=['L52']),
    dict(id=S + 'comptabilite', titre='Comptabilité',
         boutons=[b('Comptabilité (sous-menu « Mon cabinet »)', 'sous-menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture seule'),
                  b('Comptabilité (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture ; il y ouvre aussi le grand livre et le FEC')],
         vient_de=[S + 'mon-cabinet', S + 'ecritures-et-livres'],
         description="Page « Comptabilité » (093) : tenue de chaque exercice (dans PILIQI, par le cabinet, hors de PILIQI), FEC remis, chiffre d'affaires, résultat provisoire, trésorerie, clients et fournisseurs lus dans les soldes, dernières écritures du cabinet, téléchargement de la documentation « Comptabilité tenue par PILIQI · description » (comptabilite.md:77).",
         paths=chemins(['Comptabilite/SyntheseComptabilite', 'Comptabilite/Documentation'], ['Comptabilite/Synthese', 'ComptabiliteSociete'], [], ['ComptabiliteSociete']),
         communs=communs(CAB, COMPTA, HORSET, FEC), lots=['L52', 'L102']),
    dict(id=S + 'comptes', titre='Comptes',
         boutons=[b('Comptes', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations : comptes de la société, rôles et autorisations ; route `/societe/{{uuid}}/societe/comptes`. À ne pas confondre avec l’onglet « Comptes » du dossier (comptabilité)'),
                  b('Transmettre la propriété', 'page hors menu', f'{PROPRIO}, puis l’administrateur actif qui suit le lien de 24 heures et confirme'),
                  b('Nomination gardée ou annulée (carte de l’« À faire »)', 'page hors menu', PROPRIO)],
         vient_de=[S + 'comptes', S + 'transmission-de-la-propriete'],
         description="Comptes de la société : création, rôles, autorisations, suspension, retrait et réintégration, nomination d'un administrateur et son alerte, transmission de la propriété.",
         paths=chemins(['Authorization/AutorisationSociete', 'Authorization/RoleSociete', 'Tenancy/CompteSociete', 'Tenancy/TransmissionPropriete', 'Tenancy/NominationAdministrateur'], ['Comptes', 'TransmettreLaPropriete'], ['users', 'autorisations_societe', 'referentiel_autorisations_societe', 'transmissions_propriete'], ['ComptesSociete', 'TransmissionDeLaPropriete']),
         communs=communs(REPET, A2F), lots=['L04', 'L12', 'L47']),
    dict(id=S + 'verification', titre='Vérification',
         boutons=[b('Vérification', 'entrée de menu', f'{PROPRIO}, qui fait la vérification ; {ADMINS}, qui lit son état'),
                  b('Saisir le code du courrier (K1 à K6)', 'page hors menu', f'{PROPRIO}, après l’inscription : validation de la société par le code du courrier recommandé')],
         vient_de=[S + 'verification'],
         description="Vérification de la société par l'éditeur : courrier recommandé et son code, pièces déposées, contrôle de chaque établissement au répertoire Sirene, états et refus.",
         paths=chemins(['Tenancy/VerificationSociete', 'Tenancy/PieceVerification', 'Tenancy/EcartSirene', 'Tenancy/CodeDuCourrier'], ['Verification', 'CodeDuCourrier'], ['verifications_societe', 'pieces_verification', 'ecarts_sirene'], ['VerificationSociete', 'CodeDuCourrier'], autres=['app/Integrations/Sirene/**/Siret*', 'app/Integrations/EnvoiRecommande/**']),
         communs=communs(REPET, CG), lots=['L09', 'L11', 'L107']),
    dict(id=S + 'identite', titre='Identité',
         boutons=[b('Identité', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, chaque geste selon ses autorisations'),
                  b('La société · Identité (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture seule')],
         vient_de=[S + 'identite'],
         description="Identité de la société : SIREN, dénomination, forme, siège, type et code d'activité, médiateur de la consommation, mentions de ses documents, attestations d'assurance déposées (onglet de l'écran, règles dans commun/chantiers).",
         paths=chemins(['Tenancy/IdentiteSociete', 'Tenancy/BeneficiaireEffectif', 'Tenancy/Mediateur'], ['Identite'], ['societes', 'beneficiaires_effectifs'], ['IdentiteSociete'], autres=['app/Integrations/Sirene/**/Siren*', 'app/Integrations/Rne/**']),
         communs=communs(REPET, CAB, CHANT, LECT), lots=['L11', 'L09', 'L10']),
    dict(id=S + 'etablissements', titre='Établissements',
         boutons=[b('Établissements', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations'),
                  b('Coordonnées (panneau de l’établissement)', 'entrée de menu', 'Responsable de l’établissement et comptes qui peuvent modifier ses coordonnées')],
         vient_de=[S + 'etablissements'],
         description="Établissements de la société : ouverture par le SIRET, territoire, activités cochées, coordonnées, suspension, fermeture, réouverture et cession (fenêtre de cession et sortie du stock, achats-et-stock.md:89-93) ; la lecture seule d'une société ou d'un établissement suspendu, fermé, résilié ou révoqué est dans commun/lecture-seule-et-fermeture ; bandeau « Suspendu par l'éditeur » d'un établissement.",
         paths=chemins(['Tenancy/OuvertureEtablissement', 'Tenancy/FermetureEtablissement', 'Tenancy/ReouvertureEtablissement', 'Tenancy/CessionEtablissement', 'Tenancy/PeriodeActivite', 'Tenancy/SiretEtablissement', 'Tenancy/Coordonnees'], ['Etablissements', 'Coordonnees'], ['etablissements', 'sirets_etablissements', 'periodes_activite'], ['EtablissementsSociete', 'Coordonnees', 'CessionEtablissement']),
         communs=communs(REPET, VERS, LECT, STOCK), lots=['L11', 'L09', 'L33', 'L106', 'L03']),
    dict(id=S + 'parametres-fiscaux', titre='Paramètres fiscaux',
         boutons=[b('Paramètres fiscaux', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, chaque geste selon ses autorisations'),
                  b('La société · Paramètres fiscaux (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, en lecture seule')],
         vient_de=[S + 'parametres-fiscaux'],
         description="Réglages fiscaux communs de la société : régime de TVA et son rythme, régime d'imposition, exercice, options datées, territoires de ses établissements ; chaque réglage enregistré se signale dans le fil du dossier.",
         paths=chemins(['Tva/RegimeTvaSociete', 'Tenancy/ParametresFiscaux', 'Tenancy/ChangementFinExercice'], ['ParametresFiscaux'], ['regimes_tva_societe', 'changements_fin_exercice'], ['ParametresFiscaux']),
         communs=communs(REPET, VERS, HORS, CAB, A2F), lots=['L10', 'L35', 'L16', 'L11']),
    dict(id=S + 'fournisseurs', titre='Fournisseurs',
         boutons=[b('Fournisseurs', 'entrée de menu', f'{PROPRIO} et l’administrateur coché « Gérer les fournisseurs de la société »'),
                  b('Fournisseurs (panneau de l’établissement)', 'entrée de menu', 'Comptes de l’établissement qui peuvent lire ou gérer les fournisseurs')],
         vient_de=[S + 'fournisseurs'],
         description="Fiches des fournisseurs, propres à la société et partagées par ses établissements : identité, comptes bancaires et leur confirmation par le propriétaire, pièces jointes, contacts.",
         paths=chemins(['Contacts/Fournisseur', 'Contacts/RibFournisseur', 'Contacts/PieceJointeFournisseur', 'Contacts/ImportFournisseur'], ['Fournisseurs'], ['fournisseurs', 'rib_fournisseurs', 'pieces_jointes_fournisseurs', 'imports_fournisseurs', 'lignes_import_fournisseurs'], ['Fournisseurs']),
         communs=communs(REPET, A2F), lots=['L14', 'L79']),
    dict(id=S + 'stock-et-occasions', titre='Stock et occasions',
         boutons=[b('Stock et occasions', 'entrée de menu', f'{PROPRIO} et {ADMINS}'),
                  b('Registres et occasions', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} d’une société qui tient un livre de police'),
                  b('État du stock à une date, comptages et casses (depuis « Ventes et achats » de l’expert-comptable déclaré)', 'page hors menu', f'{ECD}, en lecture'),
                  b('État du stock à une date, comptages et casses (depuis « Ventes et achats » du dossier, espace du cabinet)', 'page hors menu', 'Équipe du dossier d’un cabinet lié, en lecture, selon les huit cases')],
         vient_de=[S + 'stock-et-occasions'],
         description="Stock de la société lu établissement par établissement : état du stock à une date, comptages, casses et dons (règles dans commun/stock-comptage-et-etat), valeur du stock ; objets d'occasion, récépissé de la déclaration préalable, livres de la société, registre des objets et dépôt-vente (règles dans commun/livre-de-police). Le cabinet lié et l'expert-comptable déclaré y lisent les mêmes fenêtres (pages jumelles « -cabinet » et « -expert-comptable »).",
         paths=chemins(['Stock/StockSociete', 'Stock/ValeurDuStock', 'Occasion/RegistresSociete', 'Occasion/RecepisseDeclarationPrealable'], ['StockEtOccasions', 'RegistresEtOccasions'], ['declarations_prealables', 'pieces_declaration_prealable'], ['StockSociete', 'RegistresEtOccasions']),
         communs=communs(REPET, CAB, COMPTA, STOCK, POLICE), lots=['L78']),
    dict(id=S + 'charges', titre='Charges',
         boutons=[b('Charges', 'entrée de menu', f'{PROPRIO} et {ADMINS}, chaque geste selon ses autorisations'),
                  b('Charges de l’établissement (panneau de l’établissement)', 'entrée de menu', 'Responsable et comptes de l’établissement qui ajoutent des charges'),
                  b('Mes notes de frais (panneau de l’établissement)', 'entrée de menu', 'Vendeur et tout compte qui a des notes de frais'),
                  b('Mes véhicules (dans « Votre profil »)', 'page hors menu', 'Comptes qui saisissent des indemnités kilométriques'),
                  b('Charges (onglet du dossier, espace du cabinet)', 'onglet du dossier', 'Équipe du dossier, sous la case « Charges »'),
                  b(f'Charges ({MIROIR})', 'onglet du dossier', f'{PROPRIO} et {ADMIN_TOUS} de la société cliente liée, en lecture seule ; l’onglet n’apparaît que si le dossier l’a'),
                  b('Charges (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous la case « Charges »')],
         vient_de=[S + 'charges', 'cabinet/charges-et-tva'],
         description="Charges de la société : ajout et circuit d'une charge, justificatif, validation, indemnités kilométriques et véhicules, notes de frais, propositions, état des charges ; la même page s'ouvre dans l'onglet « Charges » du dossier, dans le miroir et pour l'expert-comptable déclaré.",
         paths=chemins(['Charges/Charge', 'Charges/LigneDeCharge', 'Charges/PieceDeCharge', 'Charges/TypeDeCharge', 'Charges/NoteDeFrais', 'Charges/IndemniteKilometrique', 'Charges/Vehicule', 'Charges/PropositionDeCharge', 'Charges/EtatDesCharges'], ['Charges', 'NotesDeFrais', 'MesVehicules'], ['charges', 'lignes_de_charge', 'pieces_de_charge', 'types_de_charge_de_la_societe'], ['Charges', 'NotesDeFrais', 'MesVehicules']),
         communs=communs(REPET, CAB, COMPTA, VERS, CALC), lots=['L34', 'L40', 'L100']),
    dict(id=S + 'tva', titre='TVA',
         boutons=[b('TVA', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('TVA (onglet du dossier, espace du cabinet)', 'onglet du dossier', 'Équipe du dossier'),
                  b(f'TVA ({MIROIR})', 'onglet du dossier', f'{PROPRIO} et {ADMIN_TOUS} de la société cliente liée, en lecture seule ; l’onglet n’apparaît que si le dossier l’a'),
                  b('TVA (menu de l’expert-comptable déclaré)', 'entrée de menu', ECD)],
         vient_de=[S + 'tva', 'cabinet/charges-et-tva'],
         description="Page « TVA » de la société : TVA de chaque période, exigibilité, échéances, crédit de départ à vérifier, accord du propriétaire sur une déclaration préparée et compte de paiement des impôts, ventes dans l'Union et e-reporting ; elle mène à la déclaration CA3, au crédit de TVA et au guichet unique.",
         paths=chemins(['Tva/PageTva', 'Tva/TvaDeLaPeriode', 'Tva/Exigibilite', 'Tva/EcheanceTva', 'Tva/CompteDePaiementDesImpots'], ['Tva'], [], ['TvaSociete']),
         communs=communs(REPET, CAB, COMPTA, VERS, HORS, A2F), lots=['L35', 'L22', 'L23', 'L60']),
    dict(id=S + 'declaration-ca3', titre='Déclaration de TVA (CA3)',
         boutons=[b('Déclaration de TVA (depuis « TVA »)', 'page hors menu', f'{PROPRIO}, qui tient la comptabilité, expert-comptable déclaré et équipe du dossier selon leur rôle')],
         vient_de=[S + 'declaration-ca3'],
         description="Déclaration de TVA CA3 préparée depuis les montants enregistrés : lignes et cadres, régularisations, dépôt et paiement notés, rectificative, accord du propriétaire.",
         paths=chemins(['Tva/DeclarationCa3', 'Tva/ValeurDeclaration', 'Tva/AccordCa3'], ['DeclarationCa3', 'Ca3'], ['ca3_societe', 'valeurs_declaration'], ['DeclarationCa3']),
         communs=communs(REPET, CAB, COMPTA, VERS, A2F), lots=['L60', 'L35']),
    dict(id=S + 'credit-de-tva-et-prorata', titre='Crédit de TVA et prorata',
         boutons=[b('Crédit de TVA, remboursement et prorata (depuis « TVA »)', 'page hors menu', f'{PROPRIO} et qui tient la comptabilité'),
                  b('Indiquer mon crédit de TVA de départ', 'page hors menu', f'{PROPRIO}, aussi depuis l’administration de la société d’un cabinet')],
         vient_de=[S + 'credit-de-tva-et-prorata'],
         description="Société mixte et prorata de déduction, report du crédit de TVA et demandes de remboursement, crédit de TVA de départ et sa vérification.",
         paths=chemins(['Tva/CreditDeTva', 'Tva/Prorata', 'Tva/RemboursementCreditTva'], ['CreditDeTva', 'Prorata'], ['credits_de_tva', 'remboursements_credit_tva'], ['CreditDeTva', 'Prorata']),
         communs=communs(REPET, COMPTA, VERS), lots=['L35']),
    dict(id=S + 'guichet-unique-oss', titre='Guichet unique (OSS)',
         boutons=[b('Guichet unique (OSS) et Ventes à distance dans l’Union (depuis « TVA »)', 'page hors menu', f'{PROPRIO} et qui voit la TVA de la société')],
         vient_de=[S + 'guichet-unique-oss'],
         description="Ventes à distance dans l'Union et leur seuil, inscription au guichet unique notée et sa fin, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre.",
         paths=chemins(['Tva/GuichetUnique', 'Tva/VentesADistance', 'Tva/DeclarationOss'], ['GuichetUnique', 'VentesADistance'], [], ['GuichetUnique']),
         communs=communs(REPET, COMPTA, VERS, HORS), lots=['L45']),
    dict(id=S + 'facture-electronique', titre='Facture électronique',
         boutons=[b('Facture électronique', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}')],
         vient_de=[S + 'facture-electronique'],
         description="Plateforme agréée de la société, réception des factures électroniques, annuaire, e-reporting de la société et leurs états ; les règles partagées avec le cabinet sont dans commun/facture-electronique.",
         paths=chemins(['Facturation/PlateformeAgreee', 'Facturation/AdresseDeReception', 'Facturation/TransmissionPdp'], ['FactureElectronique'], ['connexions_pdp', 'adresses_reception_pdp', 'transmissions_pdp', 'evenements_transmission_pdp'], ['FactureElectronique'], autres=['app/Integrations/Pdp/**/Connexion*', 'app/Integrations/Pdp/**/Annuaire*', 'app/Integrations/Pdp/**/Reception*']),
         communs=communs(REPET, CAB, FE, AFAIRE), lots=['L39', 'L38', 'L40']),
    dict(id=S + 'journal-d-audit', titre='Journal d’audit',
         boutons=[b('Journal d’audit', 'entrée de menu', f'{PROPRIO} seul (absent du menu de l’administrateur)'),
                  b('Opposition à une récupération ou à un transfert (e-mail, « À faire », cloche)', 'page hors menu', f'{PROPRIO} et {ADMIN_TOUS}, pendant les sept jours de la procédure')],
         vient_de=[S + 'journal-d-audit'],
         description="Journal d'audit de la société : chaque geste inscrit, filtré par période, compte et établissement, sans donnée effacée ; page d'opposition à une récupération ou à un transfert demandé à l'éditeur.",
         paths=chemins(['Tenancy/JournalAudit', 'Tenancy/TeteJournalAudit', 'Tenancy/TraceAudit', 'Tenancy/Opposition'], ['JournalDAudit', 'Opposition'], ['journal_audit', 'tetes_journal_audit', 'traces_audit'], ['JournalAuditSociete', 'Opposition']),
         communs=communs(CAB, A2F), lots=['L05', 'L38', 'L51', 'L83', 'L84']),
    dict(id=S + 'banque', titre='Banque',
         boutons=[b('Banque', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Banque (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous le partage « banque en lecture seule »')],
         vient_de=[S + 'banque'],
         description="Banque de la société : relevés importés, opérations et leur affectation (facture, charge, CA3, versement du prestataire de paiement, remboursement), compte d'attente, remboursements à rapprocher, état de rapprochement ; les règles du bloc « Banque » sont dans commun/banque-et-rapprochement. L'onglet « Banque » du dossier, état « Tenue dans PILIQI » compris, est cabinet/banque.",
         paths=chemins(['Comptabilite/CompteBancaireSociete', 'Comptabilite/ReleveBancaire', 'Comptabilite/OperationBancaire', 'Comptabilite/AffectationOperation', 'Comptabilite/RemboursementARapprocher', 'Comptabilite/EtatDeRapprochement'], ['Banque'], ['comptes_bancaires_societe', 'releves_bancaires', 'operations_bancaires', 'rapprochements_bancaires'], ['BanqueSociete']),
         communs=communs(REPET, CAB, COMPTA, BANQ, LIENP), lots=['L37', 'L82', 'L103']),
    dict(id=S + 'lettrage', titre='Lettrage',
         boutons=[b('Lettrage', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)'),
                  b('Lettrage (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'banque'],
         description="Lettrage des comptes de tiers de la société : lettrer, lettrage partiel, écart, délettrer, tout lettré, lecture seule ; ses règles (comptabilite-cloture-banque-et-tresorerie.md:41-46, « Rapprochement et lettrage ») sont dans commun/banque-et-rapprochement.",
         paths=chemins(['Comptabilite/Lettrage'], ['Lettrage'], ['lettrages', 'lignes_lettrage'], ['Lettrage']),
         communs=communs(REPET, CAB, COMPTA, BANQ, PLAN), lots=['L102']),
    dict(id=S + 'tresorerie', titre='Trésorerie',
         boutons=[b('Trésorerie', 'entrée de menu', f'{PROPRIO}, {ADMIN_TOUS} et l’administrateur d’une sélection qui voit les finances de la société')],
         vient_de=[S + 'tresorerie'],
         description="Trésorerie de la société : solde de la banque tiré des relevés, espèces, onglet « Semaines à venir » dans les formules qui l'ont, échéance de la CA3 (comptabilite-cloture-banque-et-tresorerie.md:54) ; le bloc « Trésorerie, impôts et taxes » est dans commun/tresorerie-et-impots.",
         paths=chemins(['Comptabilite/Tresorerie', 'Comptabilite/SemainesAVenir'], ['Tresorerie'], [], ['Tresorerie']),
         communs=communs(REPET, CAB, COMPTA, VERS, TRES, BANQ), lots=['L36', 'L103']),
    dict(id=S + 'impots-et-taxes', titre='Impôts et taxes',
         boutons=[b('Impôts et taxes', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Impôts et taxes (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD} : il lit et note les échéances et les dépôts')],
         vient_de=[S + 'impots-et-taxes'],
         description="Page « Impôts et taxes » : échéances notées par la société ou remises par le cabinet, dépôts notés, quatrième acompte, dernière estimation de l'impôt sur les sociétés remise ; le bloc « Trésorerie, impôts et taxes » est dans commun/tresorerie-et-impots.",
         paths=chemins(['Comptabilite/ImpotsEtTaxes', 'Comptabilite/EcheanceFiscale'], ['ImpotsEtTaxes'], [], ['ImpotsEtTaxes']),
         communs=communs(REPET, CAB, VERS, TRES), lots=['L77', 'L68']),
    dict(id=S + 'remunerations', titre='Rémunérations',
         boutons=[b('Rémunérations', 'entrée de menu', f'{PROPRIO} et l’administrateur qui a l’autorisation de la paie, de tous les établissements ou d’une sélection, sur sa portée'),
                  b('Rémunérations (menu de l’expert-comptable déclaré)', 'entrée de menu', f'{ECD}, sous le partage « paie », pour les établissements de sa déclaration')],
         vient_de=[S + 'remunerations'],
         description="Paie de la société : pièces de paie déposées, salariés, variables, sans jamais lire le numéro de sécurité sociale ; les règles partagées avec la paie du dossier sont dans commun/paie-du-dossier.",
         paths=chemins(['Paie/PieceDePaie', 'Paie/RemunerationsSociete'], ['Remunerations'], ['pieces_paie'], ['Remunerations']),
         communs=communs(REPET, CAB, PAIE), lots=['L04', 'L71']),
    dict(id=S + 'associes-et-dividendes', titre='Associés et dividendes',
         boutons=[b('Associés et dividendes', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Associés et dividendes (menu de l’expert-comptable déclaré)', 'entrée de menu', ECD)],
         vient_de=[S + 'associes-et-dividendes'],
         description="Associés de la société, décisions, dividendes décidés et versés ; les règles partagées avec le juridique du dossier sont dans commun/juridique-du-dossier.",
         paths=chemins(['Juridique/Associe', 'Juridique/Dividende', 'Juridique/Distribution', 'Juridique/DecisionDesAssocies', 'Juridique/MouvementDeTitres'], ['AssociesEtDividendes'], ['associes', 'distributions', 'lignes_distribution', 'decisions_associes', 'mouvements_titres'], ['AssociesEtDividendes']),
         communs=communs(REPET, CAB, JUR), lots=['L72']),
    dict(id=S + 'tenue-de-l-exercice', titre='Tenue de l’exercice',
         boutons=[b('Tenue de l’exercice', 'entrée de menu', f'{PROPRIO}, qui choisit la tenue de chaque exercice dans la Complète ; {ADMIN_TOUS} en lecture'),
                  b('Bilan d’ouverture', 'page hors menu', 'Qui tient la comptabilité de la société')],
         vient_de=[S + 'tenue-de-l-exercice'],
         description="Tenue de chaque exercice (dans PILIQI, par mon cabinet, hors de PILIQI), changement et reprise, conditions de la formule, bilan d'ouverture importé et validé (règles dans commun/cloture-et-comptes-annuels), sortie du régime micro.",
         paths=chemins(['Comptabilite/TenueDeLExercice', 'Comptabilite/PeriodeComptable', 'Comptabilite/ImportEcritures'], ['TenueDeLExercice', 'BilanDOuverture'], ['periodes_comptables', 'imports_ecritures'], ['TenueDeLExercice', 'BilanDOuverture']),
         communs=communs(REPET, CAB, COMPTA, CLOT, HORSET, PLAN), lots=['L102', 'L104', 'L105']),
    dict(id=S + 'livres-du-micro-entrepreneur', titre='Livres du micro-entrepreneur',
         boutons=[b('Livre des recettes', 'entrée de menu', f'{PROPRIO} d’une entreprise individuelle au régime micro'),
                  b('Registre des achats', 'entrée de menu', f'{PROPRIO} d’une entreprise individuelle au régime micro (micro-BIC de vente)')],
         vient_de=[S + 'livres-du-micro-entrepreneur'],
         description="Régime micro d'une entreprise individuelle : livre des recettes et registre des achats édités depuis les documents, cumuls et plafonds, alertes, passage au régime réel et retour au micro. Les deux boutons lisent les mêmes règles et les mêmes tables de cumuls : une seule partie.",
         paths=chemins(['Comptabilite/LivreDesRecettes', 'Comptabilite/RegistreDesAchats', 'Comptabilite/RegimeMicro'], ['LivreDesRecettes', 'RegistreDesAchats'], [], ['LivreDesRecettes', 'RegistreDesAchats', 'RegimeMicro']),
         communs=communs(VERS), lots=['L105']),
    dict(id=S + 'ecritures', titre='Écritures',
         boutons=[b('Écritures', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} ; saisie et validation pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)'),
                  b('Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société : l’onglet ouvre d’abord « Écritures » ; ses autres sous-onglets sont les boutons de societe/lettrage, societe/grand-livre-et-balance, societe/immobilisations, societe/cloture-de-l-exercice et societe/fichier-des-ecritures'),
                  b('Écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société ; les écritures propres au dossier en « Tenue par mon cabinet » sont cabinet/ecritures'),
                  b('Livre-journal des recettes et des dépenses (BNC à la déclaration contrôlée)', 'page hors menu', 'Qui tient la comptabilité')],
         vient_de=[S + 'ecritures-et-livres'],
         description="Écritures de la société : liste par journal et par mois, saisie au brouillard, pièce, validation, suppression d'un brouillard, aperçu du livre-journal en PDF et livre-journal des recettes et des dépenses d'un BNC ; c'est aussi la page d'arrivée de l'onglet « Comptabilité » du dossier en « Tenue dans PILIQI ». Les règles des écritures sont dans commun/ecritures-comptables, ses tables aussi.",
         paths=chemins(['Comptabilite/SaisieEcriture', 'Comptabilite/Brouillard', 'Comptabilite/LivreJournal'], ['Ecritures', 'LivreJournal'], [], ['EcrituresSociete', 'LivreJournal']),
         communs=communs(REPET, CAB, COMPTA, PLAN), lots=['L37', 'L102', 'L105']),
    dict(id=S + 'grand-livre-et-balance', titre='Grand livre et balance',
         boutons=[b('Grand livre', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS} ; {ECD} en téléchargement depuis « Comptabilité »'),
                  b('Balance', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Grand livre et Balance (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société ; les comptes propres au dossier sont cabinet/comptes'),
                  b('Plan de comptes (bouton du grand livre et de la saisie)', 'page hors menu', 'Qui tient la comptabilité')],
         vient_de=[S + 'ecritures-et-livres'],
         description="Grand livre et balance de la société, lus des mêmes lignes d'écritures par compte (soldes d'ouverture, mouvements, totaux), éditions en PDF et en tableur ; page du plan de comptes de la société, subdivisions et désignations, dont les règles sont dans commun/plan-de-comptes-et-editions.",
         paths=chemins(['Comptabilite/GrandLivre', 'Comptabilite/Balance', 'Comptabilite/PlanDeComptesSociete'], ['GrandLivre', 'Balance', 'PlanDeComptes'], [], ['GrandLivre', 'Balance', 'PlanDeComptes']),
         communs=communs(REPET, CAB, COMPTA, PLAN), lots=['L37', 'L102']),
    dict(id=S + 'immobilisations', titre='Immobilisations',
         boutons=[b('Immobilisations', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité'),
                  b('Immobilisations (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'immobilisations'],
         description="Fiches d'immobilisation, plan d'amortissement, registre des immobilisations et des amortissements.",
         paths=chemins(['Comptabilite/Immobilisation', 'Comptabilite/Amortissement'], ['Immobilisations'], ['immobilisations', 'annuites_amortissement'], ['Immobilisations']),
         communs=communs(REPET, COMPTA, CLOT), lots=['L104', 'L61']),
    dict(id=S + 'cloture-de-l-exercice', titre='Clôture de l’exercice',
         boutons=[b('Clôture de l’exercice', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}, gestes pour qui tient la comptabilité'),
                  b('Arrêter les comptes', 'page hors menu', 'Qui tient la comptabilité'),
                  b('Travaux d’inventaire, Clôture, Comptes annuels et liasse (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'cloture-de-l-exercice'],
         description="Travaux d'inventaire, arrêté des comptes, comptes annuels et liasse, clôture et à-nouveaux ; leurs règles sont dans commun/cloture-et-comptes-annuels.",
         paths=chemins(['Comptabilite/ArreteDesComptes', 'Comptabilite/ANouveaux'], ['ClotureDeLExercice', 'ArreterLesComptes'], ['travaux_inventaire'], ['ClotureExercice', 'ArreterLesComptes']),
         communs=communs(REPET, CAB, COMPTA, VERS, CLOT, BANQ, CTRL), lots=['L104']),
    dict(id=S + 'fichier-des-ecritures', titre='Fichier des écritures',
         boutons=[b('Fichier des écritures', 'entrée de menu', f'{PROPRIO} (absent du menu de l’administrateur) ; {ECD} depuis « Comptabilité »'),
                  b('Fichier des écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'onglet du dossier', 'Équipe du dossier qui tient la comptabilité de la société')],
         vient_de=[S + 'fichier-des-ecritures'],
         description="FEC de la société : production, contrôle, production à nouveau, téléchargement ; ses règles sont dans commun/fichier-des-ecritures.",
         paths=chemins(['Comptabilite/FichierDesEcritures'], ['FichierDesEcritures'], ['fec_generes'], ['FichierDesEcritures']),
         communs=communs(REPET, CAB, COMPTA, FEC, BANQ), lots=['L37']),
    dict(id=S + 'donnees-personnelles', titre='Données personnelles',
         boutons=[b('Données personnelles', 'entrée de menu', f'{PROPRIO} et {ADMIN_TOUS}'),
                  b('Données personnelles (panneau de l’établissement)', 'entrée de menu', 'Responsable de l’établissement, pour noter une demande'),
                  b('Données personnelles (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet, pour les données du cabinet'),
                  b('Après votre départ', 'entrée de menu', f'{PROPRIO} d’une société résiliée, jusqu’à son effacement')],
         vient_de=[S + 'donnees-personnelles'],
         description="Demandes des personnes et leur réponse, export d'une personne, limitation, registres, avis de violation, effacement au bout des dix ans et départ de la société.",
         paths=chemins(['Rgpd/ReponseDemande', 'Rgpd/ExportPersonne', 'Rgpd/Limitation', 'Rgpd/RegistreDesTraitements', 'Rgpd/AvisDeViolation', 'Rgpd/ApresVotreDepart'], ['DonneesPersonnelles', 'ApresVotreDepart'], ['demandes_personnes', 'exports_personnes', 'violations_signalees'], ['DonneesPersonnelles', 'ApresVotreDepart']),
         communs=communs(REPET, CAB, AFAIRE), lots=['L80', 'L05']),
    dict(id=S + 'integrations', titre='Intégrations',
         boutons=[b('Intégrations', 'entrée de menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture')],
         vient_de=[S + 'integrations'],
         description="Compte Stripe de la société connecté par Stripe Connect et son état, au niveau de la société ; le lien de paiement, le passage, les contestations et les remboursements signalés sont dans commun/lien-de-paiement.",
         paths=chemins(['Facturation/ConnexionStripe', 'Facturation/CompteStripeSociete'], ['Integrations'], ['comptes_paiement_en_ligne'], ['Integrations']),
         communs=communs(REPET, LIENP, A2F), lots=['L82']),
    dict(id=S + 'abonnement', titre='Abonnement',
         boutons=[b('Abonnement', 'entrée de menu', f'{PROPRIO} ; {ADMIN_TOUS} en lecture'),
                  b('Abonnement (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet'),
                  b('Changer le moyen de paiement (carte de l’« À faire » de l’accueil du cabinet)', 'page hors menu', 'Propriétaire du cabinet')],
         vient_de=[S + 'abonnement'],
         description="Abonnement de la société : formule en vigueur, factures de PILIQI lues (émises par editeur/abonnements), moyen de paiement, impayé et suspension, résiliation, réactivation, changement de prix.",
         paths=chemins(['Abonnements/AbonnementSociete', 'Abonnements/MoyenDePaiement', 'Abonnements/Impaye', 'Abonnements/Resiliation', 'Abonnements/Reactivation'], ['Abonnement'], ['abonnements', 'moyens_paiement_abonnement'], ['Abonnement']),
         communs=communs(REPET, VERS, LIENS, AFAIRE, A2F, CG, LECT), lots=['L83', 'L11', 'L90']),
    dict(id=S + 'formules-et-fonctions', titre='Changer votre formule',
         boutons=[b('Changer votre formule (depuis « Abonnement »)', 'page hors menu', f'{PROPRIO}'),
                  b('Prendre la Complète (carte « Changer votre formule »)', 'page hors menu', f'{PROPRIO}')],
         vient_de=[S + 'formules-et-fonctions'],
         description="Les quatre formules et leurs fonctions, options, forfait, factures comptées et alertes, changement de formule et ses gardes, prix gardés, paiement à l'année.",
         paths=chemins(['Abonnements/Formule', 'Abonnements/ChangementDeFormule', 'Abonnements/OptionAbonnement', 'Abonnements/FacturesComptees'], ['ChangerDeFormule', 'Formules'], ['formules_abonnement'], ['Formules', 'ChangerDeFormule']),
         communs=communs(REPET, VERS, A2F), lots=['L90', 'L83', 'L09', 'L48', 'L84']),
    dict(id=S + 'assistance', titre='Assistance de PILIQI',
         boutons=[b('Assistance de PILIQI', 'entrée de menu', f'{PROPRIO} seul (refusé à un administrateur)'),
                  b('Assistance de PILIQI (menu de l’espace du cabinet)', 'entrée de menu', 'Propriétaire du cabinet')],
         vient_de=[S + 'assistance'],
         description="Ouvertures de l'espace par l'éditeur vues par la société (assistance demandée, incident, réquisition), leurs pages lues et leur fermeture par le propriétaire ; les règles des ouvertures sont dans commun/ouvertures-de-l-editeur et leurs tables à editeur/ouvertures.",
         paths=chemins(['Editeur/DemandeDAssistance', 'Editeur/FermetureOuverture'], ['AssistanceDePiliqi'], [], ['AssistanceDePiliqi']),
         communs=communs(REPET, OUV), lots=['L84']),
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
    if re.search(r'E25\.7-etablissement-bandeau-suspendu', c):
        return S + 'etablissements'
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
    # miroir « Le dossier vu par le cabinet » : chaque écran va à la partie de son onglet
    if re.search(r'N17\.17-revision-vue-par-la-societe|N21b\.2-onglet-controles-dossier-vu-cabinet', c):
        return 'cabinet/controles'
    if re.search(r'098-echanges-lecture-seule|F15\.6-098-poser-une-question', c):
        return 'cabinet/echanges'
    if re.search(r'F15\.7-098-administrateur|N15\.7-dossier-vu-cabinet', c):
        return 'cabinet/synthese'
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


def ecran_banque(e):
    c = e['chemin']
    if re.search(r'/N11\.6-lettrage|/F16\.23-lettrage|/N11\.17-page-lettrage', c):
        return S + 'lettrage'
    if re.search(r'/N23\.7-page-non-ouverte', c):
        return 'etablissement/paiement-en-ligne'
    return S + 'banque'


coupe = {S + 'tableau-de-bord': ecran_tdb, S + 'mon-cabinet': ecran_mc,
         S + 'expert-comptable-declare': ecran_ecd, S + 'ecritures-et-livres': ecran_el,
         S + 'banque': ecran_banque}
for e in ecr:
    f = coupe.get(e['partie proposée'])
    if f:
        met(e['chemin'], f(e))

# écrans isolés de parties non coupées
for e in ecr:
    c = e['chemin']
    a = e['partie proposée']
    if a == S + 'tva' and re.search(r'/N7\.8-ventes-(a-)?distance', c):
        met(c, S + 'guichet-unique-oss')
    if a == S + 'assistance' and re.search(r'/E21\.5-n13-aide-et-contact-exercer-mes-droits|/E25\.5-aide-et-contact-(demande|formulaire)', c):
        met(c, 'site-public/aide-et-contact')
    if a == S + 'controles' and re.search(r'/N17\.9-controles-de-la-comptabilite', c):
        met(c, 'cabinet/controles')
attendus_e = {'site-public/aide-et-contact': 3, 'cabinet/controles': 2 + 4 + 1, S + 'lettrage': 7, 'etablissement/paiement-en-ligne': 1}
for cible, n in attendus_e.items():
    assert sum(1 for r in reaff_e if r['partie'] == cible) == n, (cible, [r['chemin'] for r in reaff_e if r['partie'] == cible])
# toutes les pages de l'ancienne partie societe/controles sont réaffectées (partie supprimée)
for e in ecr:
    if e['partie proposée'] in (S + 'controles',):
        assert e['chemin'] in pris, e['chemin']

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
partie_etude = {l['id']: l['partie_etude'] for l in lig}

# ancienne partie societe/tableau-de-bord : ses 9 lignes (sous-points de tableau-de-bord.md:13) suivent leur mère dans commun/a-faire
for i in par_anc[S + 'tableau-de-bord']:
    assert i.startswith('tableau-de-bord.md:'), i
    regle(i, AFAIRE)
# anciennes parties societe/mon-cabinet et societe/expert-comptable-declare
for i in par_anc[S + 'mon-cabinet'] + par_anc[S + 'expert-comptable-declare']:
    f, n = i.split(':')
    n = int(n)
    if f == 'cabinets.md' and 59 <= n <= 95:
        regle(i, LIENS)
    elif f == 'cabinet-hors-des-etablissements.md':
        regle(i, HORSET)
    elif i in ('cabinets.md:15', 'cabinets.md:16'):
        regle(i, S + 'cabinet-comptable')
    elif i == 'comptes-et-equipe.md:48':
        regle(i, S + 'comptes')
    else:
        raise SystemExit(f'ligne de Mon cabinet sans cible : {i}')
# ancienne partie societe/ecritures-et-livres
EL = {}
for i in plage('comptabilite-cloture-banque-et-tresorerie.md', 55, 61):
    EL[i] = PLAN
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
# ancienne partie societe/banque (coupée en banque et lettrage)
for i in par_anc[S + 'banque']:
    f, n = i.split(':')
    n = int(n)
    if f == 'comptabilite-cloture-banque-et-tresorerie.md' and 34 <= n <= 46:
        regle(i, BANQ)
    elif i == 'comptabilite.md:64':
        regle(i, COMPTA)
    elif i == 'integrations-et-paiement-en-ligne.md:48':
        regle(i, LIENP)
    elif i in ('integrations-et-paiement-en-ligne.md:66', 'integrations-et-paiement-en-ligne.md:68'):
        regle(i, S + 'banque')
    else:
        raise SystemExit(f'ligne de la banque sans cible : {i}')
# ancienne partie societe/controles (supprimée : même page que celle du cabinet)
for i in par_anc[S + 'controles']:
    assert i == 'comptabilite-cloture-banque-et-tresorerie.md:47', i
    regle(i, CTRL)
# lignes isolées de parties non coupées
for i in plage('comptabilite-cloture-banque-et-tresorerie.md', 48, 53):
    regle(i, TRES)
for i in ['charges-et-tva.md:81', 'charges-et-tva.md:82']:
    regle(i, S + 'charges')
for i in plage('societe-et-etablissements.md', 18, 28):
    regle(i, LECT)
for i in plage('societe-et-etablissements.md', 54, 55):
    regle(i, S + 'etablissements')
regle('regime-micro-et-reel.md:31', S + 'ecritures')
for i in plage('territoires-et-ventes-hors-de-france.md', 15, 44):
    regle(i, HORS)
for i in plage('abonnements-formules.md', 33, 41) + plage('abonnements-formules.md', 47, 52):
    regle(i, S + 'formules-et-fonctions')
for i in plage('achats-et-stock.md', 72, 88) + ['achats-et-stock.md:94', 'achats-et-stock.md:95']:
    regle(i, STOCK)
for i in plage('achats-et-stock.md', 89, 93):
    regle(i, S + 'etablissements')
regle('administration-de-l-editeur.md:32', 'commun/espace-de-l-editeur')
regle('administration-de-l-editeur.md:44', OUV)

anc_attendue = {'regime-micro-et-reel.md:31': S + 'livres-du-micro-entrepreneur',
                'charges-et-tva.md:81': S + 'credit-de-tva-et-prorata', 'charges-et-tva.md:82': S + 'tva',
                'societe-et-etablissements.md:54': S + 'abonnement', 'societe-et-etablissements.md:55': S + 'abonnement',
                'administration-de-l-editeur.md:32': S + 'formules-et-fonctions', 'administration-de-l-editeur.md:44': S + 'assistance'}
for i in plage('societe-et-etablissements.md', 18, 21):
    anc_attendue[i] = S + 'identite'
for i in plage('societe-et-etablissements.md', 22, 28):
    anc_attendue[i] = S + 'etablissements'
for i in plage('territoires-et-ventes-hors-de-france.md', 15, 44):
    anc_attendue[i] = S + 'parametres-fiscaux'
for i in plage('abonnements-formules.md', 33, 41) + plage('abonnements-formules.md', 47, 52):
    anc_attendue[i] = S + 'abonnement'
for i in plage('achats-et-stock.md', 72, 95):
    anc_attendue[i] = S + 'stock-et-occasions'
for i in plage('comptabilite-cloture-banque-et-tresorerie.md', 48, 50):
    anc_attendue[i] = S + 'tresorerie'
for i in plage('comptabilite-cloture-banque-et-tresorerie.md', 51, 53):
    anc_attendue[i] = S + 'impots-et-taxes'
for i, a in anc_attendue.items():
    assert partie_etude.get(i) == a, (i, partie_etude.get(i), a)
for r in reaff_r:
    assert r['id'] in ids_ok, r
# chaque ancienne partie coupée a toutes ses lignes et tous ses écrans réaffectés
anc_vers = defaultdict(set)
for p in parties:
    for v in p['vient_de']:
        anc_vers[v].add(p['id'])
for a, nv in anc_vers.items():
    if len(nv) > 1:
        manque_r = [i for i in par_anc.get(a, []) if i not in prises]
        manque_e = [e['chemin'] for e in ecr if e['partie proposée'] == a and e['chemin'] not in pris]
        if a.startswith(S):
            assert not manque_r and not manque_e, (a, manque_r, manque_e)

# ---------------------------------------------------------------- autres espaces
autres = [
    {'bouton': 'Le dossier vu par le cabinet (sous-menu « Mon cabinet »)', 'partie': 'cabinet/synthese', 'raison': 'Le miroir s’ouvre sur l’onglet « Synthèse » du dossier, en lecture seule (cabinet-hors-des-etablissements.md:39, « sur les mêmes écrans (vue miroir) ») ; chaque autre onglet du miroir est un bouton de la partie de son onglet : Fiche → cabinet/fiche, Pièces → cabinet/pieces, Banque → cabinet/banque, Écritures → cabinet/ecritures, Comptes → cabinet/comptes, Contrôles → cabinet/controles, Paie et DSN → cabinet/paie-et-dsn, Juridique → cabinet/juridique, Échanges → cabinet/echanges ; Charges et TVA sont des boutons de societe/charges et societe/tva.'},
    {'bouton': 'Poser une question sur cet écran (miroir « Le dossier vu par le cabinet »)', 'partie': 'cabinet/echanges', 'raison': 'La fenêtre crée une question du dossier dans les échanges avec le cabinet lié (écrans F15.6-098-poser-une-question et leurs reprises F17.22, F18.9).'},
    {'bouton': 'Contrôles (menu de la société) et Contrôles (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/controles', 'raison': 'Même page que celle du cabinet (cahier/5, lot L104 : N17.9 « Contrôles » (même page que celle du cabinet)), calculée par le même code sur les soldes de la société, sans cycles ni visas (comptabilite-cloture-banque-et-tresorerie.md:47, rangée dans commun/controles-comptables) ; ses deux écrans N17.9 y vont par « ecrans ».'},
    {'bouton': 'Messages (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echanges', 'raison': 'Fils du dossier de la société avec son cabinet lié, ses fils « Paie » compris : les mêmes données que la Messagerie et l’onglet « Échanges » du dossier ; propriétaire, administrateur de tous les établissements en lecture.'},
    {'bouton': 'Documents (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echanges', 'raison': 'Dépôts de la société, leur retrait, documents remis et copie des échanges à la fin du lien (echanges-cabinet-client.md).'},
    {'bouton': '« À faire » de « Mon cabinet » (page 089, cartes « Répondre » du tableau de bord) et « Mon expert-comptable »', 'partie': 'cabinet/echanges', 'raison': 'Demandes de documents et questions du dossier auxquelles la société répond, et page des échanges avec l’expert-comptable déclaré (comptes-et-equipe.md, « Mon expert-comptable »).'},
    {'bouton': 'Échanges (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/echanges', 'raison': 'Échanges de l’expert-comptable déclaré avec la société, mêmes fils et mêmes demandes que le cabinet lié (cabinets.md, « Il ouvre aussi la page « Échanges » »).'},
    {'bouton': 'Justificatifs (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/echanges', 'raison': 'Liste en lecture, par mois, des dépôts de la société : les mêmes données que « Documents » ; les gestes sur un dépôt se font depuis « Pièces ».'},
    {'bouton': 'Paie (sous-menu « Mon cabinet »)', 'partie': 'cabinet/paie-et-dsn', 'raison': 'Pièces de paie, DSN et corrections que le cabinet tient pour la société : données de la mission paie.'},
    {'bouton': 'Juridique (sous-menu « Mon cabinet »)', 'partie': 'cabinet/juridique', 'raison': 'Décisions des associés, approbation des comptes, formalités notées par la société : données de la mission juridique.'},
    {'bouton': 'Mission et honoraires (sous-menu « Mon cabinet »)', 'partie': 'cabinet/mission', 'raison': 'Lettre de mission, sa signature par le client, équipe, mandats et factures d’honoraires : données de la mission ; la signature se fait aussi depuis l’« À faire ».'},
    {'bouton': 'Déclarations (sous-menu « Mon cabinet »)', 'partie': 'cabinet/echeancier', 'raison': 'Échéances et dépôts du dossier (CA3 en attente d’accord, télétransmise, rejetée, liasse, comptes au greffe) que le cabinet tient : production-comptable-du-cabinet.md, échéances lues dans « Déclarations ».'},
    {'bouton': 'Ventes et achats (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/ventes-et-achats', 'raison': 'Même écran que l’onglet « Ventes et achats » du dossier (journaux, mois par mois, suivi des pièces, pièce ouverte) ; l’état du stock à une date, les comptages et les casses qu’il ouvre sont à societe/stock-et-occasions, avec leurs pages jumelles du cabinet.'},
    {'bouton': 'Pièces (menu de l’expert-comptable déclaré)', 'partie': 'cabinet/pieces', 'raison': 'La même page que les pièces du dossier d’un cabinet lié (cabinets.md, « la même que celle du dossier »).'},
    {'bouton': 'Ma déclaration de revenus', 'partie': 'cabinet/foyer-fiscal', 'raison': 'Pages du foyer fiscal du dirigeant tenu par le cabinet, sans rien lire de la société.'},
    {'bouton': 'Les caisses (espace de la société)', 'partie': 'etablissement/les-caisses', 'raison': 'Relevés des caisses personnelles de chaque établissement : les mêmes données que « Ma caisse » et « Les caisses » du panneau.'},
    {'bouton': 'Télécharger les documents (espace de la société et menu de l’expert-comptable déclaré)', 'partie': 'etablissement/telecharger-les-documents', 'raison': 'Même fonction de téléchargement par période que dans l’établissement, sur les établissements de la portée du compte.'},
    {'bouton': 'Paiement en ligne (panneau de l’établissement, page non ouverte)', 'partie': 'etablissement/paiement-en-ligne', 'raison': 'L’écran N23.7 « Paiement en ligne : page non ouverte » est une page du panneau de l’établissement ; il quitte l’ancienne partie societe/banque.'},
    {'bouton': 'Aide et contact (menu du compte)', 'partie': 'site-public/aide-et-contact', 'raison': 'Le menu du compte ouvre dans un nouvel onglet la page publique de ce nom (ecrans.md:75) ; ses écrans E21.5-n13-aide-et-contact-exercer-mes-droits, E25.5-aide-et-contact-demande et E25.5-aide-et-contact-formulaire (en-tête public) y vont par « ecrans ».'},
    {'bouton': 'Règles fiscales [version] · Veille et mises à jour (pied du menu)', 'partie': 'commun/veille-et-mises-a-jour', 'raison': 'Page des versions des règles fiscales, commune à tous les espaces ; ses règles sont dans commun/versions-des-regles-fiscales, que nomment les parties de la société qui en dépendent.'},
    {'bouton': 'Dossier du menu (espace du cabinet) : dossier sans signataire, geste refusé par le rôle, gestionnaire de paie', 'partie': 'cabinet/synthese', 'raison': 'Quatre écrans de l’espace du cabinet rangés à tort dans l’ancienne partie societe/mon-cabinet.'},
]

communs_proposes = [
    {'id': COMPTA,
     'sujet': 'Écritures comptables de PILIQI : enregistrement en ajout seul, brouillard, pièce et validation, numérotation continue, mois figés, éditions du livre-journal et du grand livre (comptabilite.md:24-38) ; écritures générées par chaque document et chaque événement et leurs journaux (:39-60) ; remboursement noté et liste « Remboursements à rapprocher » (:61-64) ; comptes de PILIQI (:65-70). Suivi par tout ce qui crée ou lit une écriture : documents de vente, achats, charges, TVA, banque, lettrage, stock, immobilisations, clôture, FEC, écritures, grand livre et balance, et la comptabilité d’un dossier du cabinet (production-comptable-du-cabinet.md, « même code et mêmes règles »). Seul propriétaire des tables ecritures, lignes_ecriture et pcg_comptes.',
     'vient_de': [],
     'paths': ['app/Domain/Comptabilite/**/Ecriture*', 'app/Domain/Comptabilite/**/Journal*', 'app/Domain/Comptabilite/**/CompteDePiliqi*', 'database/migrations/*_create_ecritures_table.php', 'database/migrations/*_create_lignes_ecriture_table.php', 'database/migrations/*_create_pcg_comptes_table.php', 'tests/**/Ecriture*'],
     'taille_estimee': 0},
    {'id': TRES,
     'sujet': 'Bloc « Trésorerie, impôts et taxes (décision de Claude, option recommandée) » entier (comptabilite-cloture-banque-et-tresorerie.md:48-53) : la ligne mère et ses sous-points, page « Trésorerie » et son onglet « Semaines à venir » (:49-50), page « Impôts et taxes », ce qu’y fait l’expert-comptable déclaré et l’estimation de l’impôt sur les sociétés remise par le cabinet (:51-53). Nommé par societe/tresorerie et societe/impots-et-taxes, qui gardent chacune leurs écrans.',
     'vient_de': [],
     'paths': ['app/Domain/Comptabilite/**/Tresorerie*', 'app/Domain/Comptabilite/**/ImpotsEtTaxes*', 'app/Filament/Societe/**/Tresorerie*', 'app/Filament/Societe/**/ImpotsEtTaxes*', 'tests/**/Tresorerie*', 'tests/**/ImpotsEtTaxes*'],
     'taille_estimee': 0},
    {'id': STOCK,
     'sujet': 'Ajustement du stock à la main, comptage, casse et don, état du stock à une date, limites et isolation du stock avancé (achats-et-stock.md:72-88, :94, :95) : documents de l’établissement dont les gestes sont dans « Produits », lus dans l’espace de la société, par le cabinet lié et par l’expert-comptable déclaré. Nommé par societe/stock-et-occasions et societe/etablissements ; etablissement/produits, etablissement/telecharger-les-documents et cabinet/ventes-et-achats ont à le nommer.',
     'vient_de': [],
     'paths': ['app/Domain/Stock/**/FicheDeStock*', 'app/Domain/Stock/**/Comptage*', 'app/Domain/Stock/**/Casse*', 'app/Domain/Stock/**/DonDeStock*', 'app/Domain/Stock/**/AjustementDuStock*', 'app/Domain/Stock/**/EtatDuStock*', 'tests/**/Comptage*', 'tests/**/EtatDuStock*'],
     'taille_estimee': 0},
    {'id': LECT,
     'sujet': 'Société ou établissement suspendu, fermé, résilié ou révoqué : lecture seule partout (consultation et téléchargements), ce qui continue (clôtures, statuts, e-reporting, preuves d’exonération), fermeture et réouverture d’un établissement par la société, carte d’un établissement fermé, cession par le propriétaire, aucune suppression d’une société ni d’un établissement, SIRET réservé (societe-et-etablissements.md:18-28, la ligne mère :18 et tous ses sous-points). Nommé par societe/etablissements, societe/identite et societe/abonnement ; chaque partie qui écrit, dans le panneau de l’établissement, dans l’espace de la société et pour un cabinet sur un client, a à le nommer.',
     'vient_de': [],
     'paths': ['app/Domain/Tenancy/**/LectureSeule*', 'app/Domain/Tenancy/**/FermetureEtablissement*', 'app/Domain/Tenancy/**/ReouvertureEtablissement*', 'app/Domain/Tenancy/**/CessionEtablissement*', 'app/Http/Middleware/*LectureSeule*', 'tests/**/LectureSeule*'],
     'taille_estimee': 0},
]

# ---------------------------------------------------------------- remarques
REM = f'{P}/travail-correction-societe/remarques-v1.json'
import os
remarques = json.load(open(REM, encoding='utf-8')) if os.path.exists(REM) else ['(remarques à écrire)']
TAILLES = f'{P}/travail-correction-societe/tailles-v1.json'
tailles = json.load(open(TAILLES, encoding='utf-8')) if os.path.exists(TAILLES) else {}
for c in communs_proposes:
    c['taille_estimee'] = tailles.get(c['id'], 0)

out = {
    'groupe': 'societe',
    'parties': parties,
    'parties_d_autres_espaces': autres,
    'communs_proposes': communs_proposes,
    'ecrans': reaff_e,
    'regles': reaff_r,
    'remarques': remarques,
}
import sys
SORTIE = sys.argv[1] if len(sys.argv) > 1 else f'{P}/travail-correction-societe/societe-v1.json'
json.dump(out, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(parties), 'parties ;', len(reaff_e), 'écrans réaffectés ;', len(reaff_r), 'lignes réaffectées ->', SORTIE)
print(Counter(r['partie'] for r in reaff_e))
print(Counter(r['partie'] for r in reaff_r))
