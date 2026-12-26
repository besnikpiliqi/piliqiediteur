"""Découpage par bouton de l'espace de l'établissement : écrit decoupage/etablissement.json."""
import csv, json, re, collections

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
W = f'{P}/travail-etablissement'
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
labels = json.load(open(f'{W}/labels-etab.json', encoding='utf-8'))
E = 'etablissement/'

# ---------------------------------------------------------------- rôles vus dans les menus
def role(a):
    if 'Propriétaire' in a and 'Cabinet' in a:
        return 'propriétaire d’un cabinet (établissement du cabinet)'
    for mot, r in (('Propriétaire', 'propriétaire'), ('Administrateur', 'administrateur'), ('Responsable', 'responsable'),
                   ('Vendeur', 'vendeur'), ('Observateur', 'observateur')):
        if mot in a:
            return r
    return 'autre'

ORDRE = ['propriétaire', 'administrateur', 'responsable', 'vendeur', 'observateur', 'propriétaire d’un cabinet (établissement du cabinet)']
def vus(label):
    rs = {role(a) for a in labels.get(label, [])}
    return ', '.join(r for r in ORDRE if r in rs)

def comptes(label, precision):
    v = vus(label)
    return (f'Menus de la maquette : {v}. Accès : ' if v else 'Accès : ') + precision

def b(label, precision, sorte='entrée de menu'):
    return {'libelle': label, 'sorte': sorte, 'comptes': comptes(label, precision)}

# ---------------------------------------------------------------- chemins (cahier/5 § 2.4 et 2.5, en-têtes des règles)
def mig(*tables):
    return [f'database/migrations/*_create_{t}_table.php' for t in tables]

def chemins(domaines=(), mots=(), tables=(), autres=()):
    out = []
    for d in domaines:
        out.append(f'app/Domain/{d}/**')
    for m in mots:
        out += [f'app/Filament/App/**/*{m}*', f'app/Policies/*{m}*', f'tests/**/*{m}*']
    out += mig(*tables)
    out += list(autres)
    return out

BASE = ['commun/isolation', 'commun/developpement-et-securite', 'commun/ecrans-et-gestes', 'commun/vitesse-et-tables-de-totaux',
        'commun/emails-audit-et-fichiers', 'commun/conservation', 'commun/outillage', 'commun/organisation']
VENTE = ['commun/documents-de-vente', 'commun/calcul-des-ventes', 'commun/tva-sur-la-marge', 'commun/ventes-hors-de-france',
         'commun/calculs', 'commun/versions-des-regles-fiscales', 'commun/demandes-repetees']

def communs(*extra):
    seen, out = set(), []
    for c in list(BASE) + [x for e in extra for x in (e if isinstance(e, list) else [e])]:
        if c not in seen:
            seen.add(c); out.append(c)
    return out

VEND = ('qui peut vendre dans l’établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », '
        'administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord.md`)')
AUT = 'selon les autorisations d’établissement cochées (`comptes-et-equipe.md`)'
# ---------------------------------------------------------------- correction après la relecture adversariale
import sys, glob

SORTIE = f'{P}/decoupage/etablissement.json' if '--ecrire' in sys.argv else f'{P}/travail-correction-etablissement/etablissement.json'
C = f'{P}/travail-correction-etablissement'

# Tables que le groupe de la société garde ou prend : lu au moment d'écrire, pour n'avoir jamais deux propriétaires.
def chemins_societe(pid):
    try:
        soc = json.load(open(f'{P}/decoupage/societe.json', encoding='utf-8'))
    except (OSError, ValueError):
        return []
    for p in soc.get('parties', []):
        if p['id'] == pid:
            return p.get('paths', [])
    return []

def migration(t):
    return f'database/migrations/*_create_{t}_table.php'

SOCIETE_GARDE_COMPTES = migration('comptes_paiement_en_ligne') in chemins_societe('societe/integrations')
SOCIETE_GARDE_FIN_EXERCICE = migration('changements_fin_exercice') in chemins_societe('societe/parametres-fiscaux')
SOCIETE_GARDE_PREFS = migration('preferences_tableau_de_bord') in chemins_societe('societe/tableau-de-bord')
SOCIETE_GARDE_VERSEMENTS = migration('versements_prestataire') in chemins_societe('societe/banque')
SOCIETE_GARDE_DECLARATIONS = all(migration(t) in chemins_societe('societe/stock-et-occasions')
                                 for t in ('declarations_prealables', 'pieces_declaration_prealable'))

# Commun du comptage, de la casse et de l'état du stock que propose la relecture du groupe de la société :
# nommé par `etablissement/produits` dès qu'un groupe le crée.
def commun_existe(cid):
    for fic in glob.glob(f'{P}/decoupage/*.json'):
        if fic.endswith('/etablissement.json'):
            continue
        try:
            dd = json.load(open(fic, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if any(x['id'] == cid for x in dd.get('communs_proposes', [])):
            return True
    return False

def ailleurs(t):
    """Vrai si un autre groupe liste déjà la migration de la table `t` dans ses chemins."""
    for fic in glob.glob(f'{P}/decoupage/*.json'):
        if fic.endswith('/etablissement.json'):
            continue
        try:
            dd = json.load(open(fic, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        for p in dd.get('parties', []):
            if migration(t) in p.get('paths', []):
                return p['id']
    return None

ATTESTATIONS_AILLEURS = ailleurs('attestations_editeur')
STOCK_COMPTAGE = 'commun/stock-comptage-et-etat'
STOCK_COMPTAGE_EXISTE = commun_existe(STOCK_COMPTAGE)

def accolades(mots):
    mots = list(mots)
    return mots[0] if len(mots) == 1 else '{' + ','.join(mots) + '}'

PARTAGES = ('Facturation', 'CaisseSecurisee', 'Catalogue', 'Achats', 'Stock')

def chemins(propres=(), partages=(), mots=(), tables=(), autres=()):
    """Chemins d'une partie : un domaine entier seulement quand la partie en est seule propriétaire ;
    dans un domaine partagé, les seuls fichiers dont le nom porte un mot de la partie."""
    out = [f'app/Domain/{d}/**' for d in propres]
    if mots:
        m = accolades(mots)
        out += [f'app/Domain/{d}/**/*{m}*' for d in partages]
        out += [f'app/Filament/App/**/*{m}*', f'app/Policies/*{m}*', f'tests/**/*{m}*']
    out += mig(*tables)
    out += list(autres)
    return out

def nom(n):
    return [f'**/*{accolades(n)}*', f'**/*{accolades(n)}*/**']

VENTE = ['commun/documents-de-vente', 'commun/calcul-des-ventes', 'commun/tva-sur-la-marge', 'commun/ventes-hors-de-france',
         'commun/calculs', 'commun/versions-des-regles-fiscales', 'commun/demandes-repetees']
ENC = 'commun/encaissements'
JDC = 'commun/journee-de-caisse'
HEB = 'commun/hebergement'
CHA = 'commun/chantiers'
SDV = 'commun/stock-des-ventes'
LDP = 'commun/lien-de-paiement'
LDD = 'commun/lien-du-devis'
LDPO = 'commun/livre-de-police'
TVM = 'commun/tva-sur-la-marge'

PARTIES = [
 dict(id=E+'tableau-de-bord', titre='Tableau de bord de l’établissement',
      boutons=[b('Tableau de bord', 'tout compte de l’établissement ; chacun n’y voit que ce que ses autorisations ouvrent (`tableau-de-bord.md`).')],
      description='Page d’accueil du panneau de l’établissement (route `/app/{uuid}`) : tuiles, « À faire », graphiques et chiffres lus dans les tables de totaux, vue d’un vendeur limitée à ses propres ventes (« Mes ventes »).',
      paths=chemins(['TableauDeBord'], [], ['TableauDeBord', 'Widget', 'AFaire'], [] if SOCIETE_GARDE_PREFS else ['preferences_tableau_de_bord'], ['app/Filament/App/**/Widgets/**', 'app/Domain/Facturation/**/*ChiffreDAffaires*']),
      communs=communs('commun/documents-de-vente', LDP), lots=['L29', 'L91', 'L92']),
 dict(id=E+'la-societe', titre='La société, vue depuis l’établissement',
      boutons=[b('La société', 'tout compte de l’établissement qui a cette entrée ; lecture de l’identité, du type et du régime de TVA de la société (`isolation-et-lectures.md`).')],
      description='Page `la-societe` du panneau : la société de l’établissement en lecture (identité, type, régime de TVA, territoire), sans rien des autres établissements.',
      paths=chemins(['Tenancy'], [], ['LaSociete'], []),
      communs=communs('commun/isolation-espace-de-la-societe'), lots=['L11', 'L10']),
 dict(id=E+'caisse', titre='Caisse',
      boutons=[b('Caisse', VEND + '.')],
      description='Vente au comptoir (route `caisse`) : panier, ticket, encaissement, ventes en attente, tables d’un établissement « Restauration », séjour et dépôts vendus à la caisse, déclinaisons et remise de fidélité, remise du ticket. Elle est propriétaire de la table des jetons uniques de l’établissement (`actions_traitees`), que lisent et écrivent toutes les parties qui portent un geste de la liste de `demandes-repetees.md`.',
      paths=chemins([], ['Facturation'], ['Caisse', 'Panier', 'Ticket', 'ContexteDeVente', 'GardesDeLaVente'], ['paniers_caisse', 'actions_traitees'],
                    ['app/Domain/**/*ActionTraitee*']),
      communs=communs(VENTE, ENC, JDC, HEB, SDV), lots=['L24', 'L30', 'L31', 'L33', 'L43', 'L94', 'L95', 'L96']),
 dict(id=E+'les-caisses', titre='Les caisses et Ma caisse',
      boutons=[b('Les caisses', 'qui voit les relevés de toute l’équipe, avec les caisses encore ouvertes (`caisse-et-clotures.md`, « Menus »).'),
               b('Ma caisse', 'qui tient une caisse sans voir les relevés de toute l’équipe : il n’y voit que sa caisse personnelle (`caisse-et-clotures.md`, « Menus »).'),
               {'libelle': 'Les caisses', 'sorte': 'entrée de menu',
                'comptes': 'Espace de la société (menu de la société dans la maquette) : le propriétaire et chaque administrateur, pour chaque établissement de sa portée où il voit les relevés de toute l’équipe (`caisse-et-clotures.md`, « Menus »).'}],
      description='Relevés des caisses personnelles (route `caisses`) : ouvrir, compter et fermer sa caisse ou celle d’un vendeur, espèces à part, « Hors des caisses » ; « Ma caisse » et « Les caisses » ouvrent les mêmes données, et la page « Les caisses » de l’espace de la société en est la vue de tous les établissements de la portée. Les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter » suivent `commun/journee-de-caisse` (« Calendrier » et « Clôture du jour »).',
      paths=chemins([], ['Facturation'], ['CaissePersonnelle', 'CaissesPersonnelles', 'FermerSaCaisse', 'ReleveDesEncaissements', 'CaissesDeLaSociete', 'Comptage'],
                    ['clotures_caisse_personnelles', 'clotures_caisse_personnelles_factures', 'clotures_caisse_personnelles_paiements', 'clotures_caisse_personnelles_rachats'],
                    ['app/Filament/Societe/**/*Caisse*', 'resources/views/encaissements/**']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/isolation-espace-de-la-societe', JDC, ENC), lots=['L24', 'L31', 'L33']),
 dict(id=E+'reglages-de-la-caisse', titre='Réglages de la caisse',
      boutons=[b('Réglages de la caisse', 'les modifie qui a l’autorisation de modifier les réglages de la caisse ; vue en lecture seule pour les autres (`caisse-et-clotures.md`, « Réglages de la caisse »).')],
      description='Réglages de la caisse de l’établissement : moyens de paiement acceptés (les espèces toujours), fond de caisse.',
      paths=chemins([], ['Facturation', 'CaisseSecurisee'], ['ReglagesCaisse', 'FondDeCaisse'], []),
      communs=communs('commun/demandes-repetees', ENC), lots=['L24']),
 dict(id=E+'clotures-de-caisse', titre='Clôtures de caisse',
      boutons=[b('Clôtures de caisse', AUT + ' ; « Clôturer la journée » selon les autorisations (`caisse-et-clotures.md`, « Clôture du jour »).')],
      description='Clôtures du jour (ticket Z), du mois et de l’exercice (route `clotures`) : « Clôturer la journée », clôture automatique, fiche d’une clôture, grands totaux perpétuels, PDF du ticket Z et des clôtures CLM et CLE, fin d’exercice, clôtures finales à la fermeture. La journée de caisse et la clôture du jour sont dans `commun/journee-de-caisse` ; la date de fin d’exercice se lit dans la table de `societe/parametres-fiscaux`.',
      paths=chemins([], ['Facturation', 'CaisseSecurisee'], ['Clotur', 'TicketZ', 'JourneesDeCaisse'],
                    ['clotures_caisse', 'clotures_periodes'] + ([] if SOCIETE_GARDE_FIN_EXERCICE else ['changements_fin_exercice']),
                    ['app/Console/Commands/*Caisse*', 'app/Console/Commands/*Cloture*', 'resources/views/clotures/**']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/documents-de-vente', JDC, 'commun/ventes-hors-de-france', TVM, LDP),
      lots=['L21', 'L26', 'L02', 'L31', 'L33', 'L82']),
 dict(id=E+'clients', titre='Clients',
      boutons=[b('Clients', AUT + '.')],
      description='Fiches des clients de l’établissement (route `clients`) : création, recherche, import, crédit d’avoir, anonymisation et limitation, documents du client, mode de paiement préféré.',
      paths=chemins(['Contacts', 'Recherche'], [], ['Client'], ['clients', 'consultations_vies'], ['app/Integrations/Vies/**']),
      communs=communs('commun/demandes-repetees', ENC), lots=['L13', 'L78', 'L96']),
 dict(id=E+'devis', titre='Devis',
      boutons=[b('Devis', VEND + ' ; lecture selon les autorisations.')],
      description='Devis de l’établissement (route `devis`) : création, états, envoi et lien, réponse notée par l’établissement, rétractation notée, devis de dépannage et signé hors de l’établissement, transformation en facture. La page publique du lien est la partie `etablissement/lien-du-devis` ; les règles du lien et de la réponse du client, que suivent aussi l’envoi, le PDF et la fiche du devis, sont dans `commun/lien-du-devis`.',
      paths=chemins([], ['Facturation'], ['Devis', 'Retractation', 'DepannageADomicile'], ['devis', 'lignes_devis'],
                    ['resources/views/**/*devis*']),
      communs=communs(VENTE, LDD, ENC, JDC, HEB, CHA, LDP), lots=['L25', 'L97', 'L90', 'L32', 'L27', 'L82']),
 dict(id=E+'lien-du-devis', titre='Lien du devis',
      boutons=[{'libelle': 'Lien du devis', 'sorte': 'page hors menu',
                'comptes': 'Le client qui a reçu le lien du devis, sans compte ni session (route publique `/devis/{jeton}`, `cahier/5` § 2.5).'}],
      description='Page publique du lien d’un devis envoyé : lecture du devis et de son PDF, acceptation en deux temps ou refus, confirmation, rétractation en ligne d’un particulier, et ses états (expiré, retiré, remplacé, inconnu, société suspendue).',
      paths=chemins([], ['Facturation'], ['LienDuDevis', 'ReponseDuDevis', 'ReponseAuDevis', 'RepondreAuDevis'], ['liens_des_devis', 'reponses_des_devis'],
                    ['app/Http/Controllers/**/*Devis*', 'resources/views/**/*lien-du-devis*', 'resources/views/**/*reponse-du-devis*', 'resources/views/devis/reponse*']),
      communs=communs(LDD, 'commun/documents-de-vente', 'commun/demandes-repetees', 'commun/calcul-des-ventes'), lots=['L25', 'L97']),
 dict(id=E+'factures', titre='Factures',
      boutons=[b('Factures', VEND + ' ; un vendeur ne voit que ses factures sans l’autorisation « voir celles de toute l’équipe » (`tableau-de-bord.md`).')],
      description='Factures et tickets faits hors de la caisse (route `factures`) : création, émission et encaissement, échéance, facture à un professionnel ou à une entité publique, factures répétées et « À émettre », ticket transformé en facture, bon de livraison, réservation non honorée, fiche d’une facture, son lien de paiement et ses envois. Elle est propriétaire des séries de numéros des documents (`sequences_documents`).',
      paths=chemins([], ['Facturation'], ['Facture', 'ModeleRepete', 'BonDeLivraison', 'Preuve', 'Detaxe', 'Bordereau', 'Regularisation', 'NatureOperation', 'CategorieOperation', 'TransportPar', 'SequenceDocument', 'IdentiteDeLaSociete', 'Transmission'],
                    ['factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'visas_detaxe', 'annulations_bordereau_detaxe', 'sequences_documents'],
                    ['resources/views/**/*facture*']),
      communs=communs(VENTE, ENC, JDC, HEB, CHA, SDV, LDP), lots=['L21', 'L98', 'L99', 'L22', 'L30', 'L32', 'L43', 'L45', 'L82', 'L97', 'L24', 'L27', 'L95', 'L31', 'L39']),
 dict(id=E+'avoirs', titre='Avoirs',
      boutons=[b('Avoirs', VEND + '.')],
      description='Avoirs de l’établissement (route `avoirs`) : retours, avoir d’annulation, crédit d’avoir et bons d’avoir, remboursement noté.',
      paths=chemins([], ['Facturation'], ['Avoir', 'BonDAvoir', 'ImputationDuCredit', 'LignesRetirees'], ['avoirs', 'lignes_avoir', 'avoir_allocations']),
      communs=communs(VENTE, ENC, JDC, HEB, CHA, SDV, LDP), lots=['L23', 'L39', 'L97']),
 dict(id=E+'paiements', titre='Paiements',
      boutons=[b('Paiements', AUT + ' ; encaisser : un compte autorisé à vendre (`paiements-et-avoirs.md`, « Qui encaisse »).')],
      description='Paiements de l’établissement (route `paiements`) : liste et fiche d’un paiement, « Nouveau paiement » (mode « Paiement en ligne » compris), reçus, contre-passations, paiements notés hors de la caisse. Les modes de règlement, les plafonds des espèces, l’acompte et le crédit d’avoir sont dans `commun/encaissements`.',
      paths=chemins([], ['Facturation'], ['Paiement', 'ContrePass', 'Recu', 'PartDeReglement', 'EncaisserEnPlusieursModes'],
                    ['paiements', 'paiement_allocations', 'recus_paiement', 'lignes_recu_paiement']),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente', 'commun/calculs', 'commun/versions-des-regles-fiscales', ENC, JDC, LDP),
      lots=['L22', 'L82']),
 dict(id=E+'e-reporting', titre='E-reporting',
      boutons=[b('E-reporting', AUT + '.')],
      description='E-reporting de l’établissement (route `e-reporting`) : journées transmises, fiche d’une journée, catégories et encaissements de services par taux.',
      paths=chemins([], ['Facturation'], ['EReporting', 'Ereporting', 'EncaissementsDesPrestations'], [], ['app/Integrations/Pdp/**']),
      communs=communs('commun/versions-des-regles-fiscales', 'commun/calcul-des-ventes', 'commun/ventes-hors-de-france'), lots=['L41']),
 dict(id=E+'caisse-securisee', titre='Caisse sécurisée',
      boutons=[b('Caisse sécurisée', AUT + '.')],
      description='Registre signé et journal des événements de l’établissement (route `caisse-securisee`) : suites signées et chaînées, contrôle d’intégrité, archives fiscales, attestation de l’éditeur (table `attestations_editeur`, qui ne se crée qu’avec la réponse de l’éditeur sur Q25.7).',
      paths=chemins(['CaisseSecurisee'], ['Facturation'], ['Registre', 'Archive', 'Integrite', 'AttestationEditeur'],
                    ['tetes_registre_fiscal', 'enregistrements_fiscaux', 'traces_evenements', 'archives_fiscales'] + ([] if ATTESTATIONS_AILLEURS else ['attestations_editeur'])),
      communs=communs('commun/versions-des-regles-fiscales'), lots=['L20', 'L26']),
 dict(id=E+'telecharger-les-documents', titre='Télécharger les documents',
      boutons=[b('Télécharger les documents', AUT + '.'),
               {'libelle': 'Télécharger les documents', 'sorte': 'entrée de menu',
                'comptes': 'Espace de la société (menu de la société dans la maquette) : propriétaire, administrateurs selon leur portée, expert-comptable déclaré selon ses partages.'},
               {'libelle': 'Télécharger les documents', 'sorte': 'entrée de menu',
                'comptes': 'Espace du cabinet (menu du cabinet dans la maquette) : propriétaire du cabinet et membres qui en ont le rôle, pour les clients qui l’accordent (`equipe-du-cabinet.md`).'}],
      description='Téléchargement des documents par période (route `telechargements`), une seule partie pour ses quatre vues (établissement, société, expert-comptable déclaré, cabinet) : choix des documents, préparation en file, lien valable 7 jours.',
      paths=chemins([], ['Facturation'], ['Telechargement', 'Telechargeable', 'DocumentsDeLaPeriode', 'RecapitulatifDesDocuments', 'ChoixDesCharges', 'AucunePieceDeCharge', 'OrigineDesAchats'], ['telechargements_documents'],
                    ['app/Filament/Societe/**/*Telechargement*', 'app/Filament/Cabinet/**/*Telechargement*']),
      communs=communs('commun/isolation-espace-de-la-societe', 'commun/isolation-cabinets'), lots=['L28', 'L105']),
 dict(id=E+'chantiers', titre='Chantiers',
      boutons=[b('Chantiers', 'établissement qui a coché « Chantiers » ; ' + AUT + '.')],
      description='Chantiers de l’établissement « Chantiers » : fiche du chantier, situations et facture de solde, avenant, réception et opposition. L’avoir sur une situation, la mention de certification et l’attestation d’assurance décennale, que suivent aussi les devis, les factures et les avoirs, sont dans `commun/chantiers`.',
      paths=chemins([], ['Facturation'], ['Chantier', 'Situation', 'Avenant', 'Certification'], ['chantiers']),
      communs=communs(VENTE, CHA), lots=['L32']),
 dict(id=E+'retenues-a-encaisser', titre='Retenues à encaisser',
      boutons=[b('Retenues à encaisser', 'établissement qui a coché « Chantiers » ; encaisser : un compte autorisé à encaisser.')],
      description='Retenues de garantie des situations, échues ou non, sous opposition ou consignées, et leur encaissement. Suit aussi le calcul et l’impression de la retenue, la réception et l’opposition (`hebergement-chantiers-location.md:69`, `:75`, `:76` et `:96` à `:100`), rangés dans `etablissement/chantiers`.',
      paths=chemins([], ['Facturation'], ['Retenue'], ['retenues_garantie']),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente', 'commun/calculs', CHA, ENC), lots=['L32']),
 dict(id=E+'attestations-d-assurance', titre='Attestations d’assurance',
      boutons=[b('Attestations d’assurance', 'établissement qui a coché « Chantiers » : il ne voit que l’attestation qui le couvre.')],
      description='Attestation d’assurance décennale qui couvre l’établissement, en lecture, jointe aux devis et aux factures de travaux soumis à l’assurance décennale. La société la dépose dans les onglets de son « Identité » (`societe/identite`) ; les règles de l’attestation sont dans `commun/chantiers`.',
      paths=chemins([], ['Facturation'], ['AttestationAssurance'], []),
      communs=communs('commun/documents-de-vente', 'commun/isolation-espace-de-la-societe', CHA), lots=['L32']),
 dict(id=E+'taxe-de-sejour', titre='Taxe de séjour',
      boutons=[b('Taxe de séjour', 'établissement qui a coché « Hébergement » ; saisir les tarifs et reverser : selon les autorisations (`comptes-et-equipe.md`).')],
      description='Taxe de séjour d’un établissement « Hébergement » : hébergements et prestations, tarifs, taxes additionnelles, état de chaque période et reversement, régime au forfait. Le calcul de la taxe au réel et les documents d’un hébergement, que font aussi la caisse et les factures, sont dans `commun/hebergement`.',
      paths=chemins([], ['Facturation'], ['TaxeDeSejour', 'Hebergement'], ['tarifs_taxe_sejour', 'taxes_sejour', 'etats_taxe_sejour']),
      communs=communs(VENTE, HEB), lots=['L31']),
 dict(id=E+'sejours-en-cours', titre='Séjours en cours',
      boutons=[b('Séjours en cours', 'établissement qui a coché « Hébergement » ; ' + VEND + '.')],
      description='Séjours ouverts d’un établissement « Hébergement » : ouvrir un séjour, mettre sur la chambre, note provisoire, facturer le séjour. La taxe de séjour de chaque nuitée suit `commun/hebergement`.',
      paths=chemins([], ['Facturation'], ['Sejour'], []),
      communs=communs(VENTE, HEB), lots=['L31']),
 dict(id=E+'contrats-de-location', titre='Contrats de location',
      boutons=[b('Contrats de location', 'établissement qui a coché « Location » ; ' + AUT + '.')],
      description='Contrats de location d’un établissement « Location » : contrat et son PDF, loyers préparés en brouillon, dépôts de garantie reçus, gardés ou rendus, reçu d’indemnité.',
      paths=chemins([], ['Facturation'], ['Location', 'DepotGarantie'], ['depots_garantie']),
      communs=communs(VENTE, ENC, JDC), lots=['L33']),
 dict(id=E+'produits', titre='Produits',
      boutons=[b('Produits', AUT + '.')],
      description='Produits de l’établissement (route `produits`) : fiches, stock, déclinaisons, articles fabriqués, fiches de stock (comptage, casse). Le grand livre du stock et la vente au-delà du stock, que suivent aussi la caisse, les factures, les avoirs et les achats, sont dans `commun/stock-des-ventes` ; le produit d’occasion dans `commun/tva-sur-la-marge`.',
      paths=chemins([], ['Catalogue', 'Stock'], ['Produit', 'Stock', 'Declinaison', 'Categorie', 'Unite', 'Mouvement', 'Origine'],
                    ['produits', 'categories_produits', 'unites_produits', 'mouvements_stock', 'fiches_stock', 'lignes_fiche_stock', 'pieces_fiche_stock', 'totaux_ajustements_stock_jour']),
      communs=communs('commun/demandes-repetees', 'commun/calcul-des-ventes', 'commun/calculs', SDV, TVM, *([STOCK_COMPTAGE] if STOCK_COMPTAGE_EXISTE else [])), lots=['L17', 'L78', 'L96']),
 dict(id=E+'services', titre='Services',
      boutons=[b('Services', AUT + '.')],
      description='Services de l’établissement (route `services`) : fiches, prix de référence, taux, import.',
      paths=['app/Domain/Catalogue/Models/Service.php', 'app/Domain/Catalogue/**/*TrouverOuCreerService*',
             'app/Filament/App/**/*ServiceResource*', 'app/Filament/App/Resources/ServiceResource/**', 'app/Policies/ServicePolicy.php',
             'tests/**/*{ServiceResource,ServicePolicy,TrouverOuCreerService}*'] + mig('services'),
      communs=communs('commun/demandes-repetees', 'commun/calcul-des-ventes'), lots=['L15']),
 dict(id=E+'factures-d-achat', titre='Factures d’achat',
      boutons=[b('Factures d’achat', AUT + '.')],
      description='Factures d’achat de l’établissement (route `factures-achat`), avec ses sous-onglets (dont « Reçues ») : saisie, validation qui crée les produits suivis en stock, lot d’occasion, frais d’approche, pièces et contrôle de leurs fichiers.',
      paths=chemins([], ['Achats', 'Stock'], ['Achat', 'Fournisseur', 'Piece', 'Ecart', 'FicheDeSaisie', 'FraisDApproche', 'FichierEnControle'],
                    ['factures_achat', 'lignes_achat', 'taux_factures_achat', 'pieces_fournisseur', 'frais_approche_achat', 'fichiers_en_controle']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/versions-des-regles-fiscales', SDV, TVM), lots=['L17', 'L40', 'L79']),
 dict(id=E+'commandes-aux-fournisseurs', titre='Commandes aux fournisseurs',
      boutons=[{'libelle': 'Commandes', 'sorte': 'page hors menu',
                'comptes': 'Bouton de la page « Factures d’achat » (`boutons-par-ecran.tsv`) ; ' + AUT + '.'}],
      description='Commandes aux fournisseurs (série « BC ») : nouvelle commande, proposition depuis le stock bas, commande reprise dans une facture d’achat.',
      paths=chemins([], ['Achats'], ['Commande'], ['commandes_fournisseur', 'lignes_commande_fournisseur']),
      communs=communs('commun/demandes-repetees'), lots=['L93']),
 dict(id=E+'avoirs-fournisseur', titre='Avoirs fournisseur',
      boutons=[b('Avoirs fournisseur', AUT + '.')],
      description='Avoirs reçus des fournisseurs (route `avoirs-fournisseur`) et modification d’un achat.',
      paths=chemins([], ['Achats', 'Stock'], ['AvoirFournisseur'], ['avoirs_fournisseur', 'lignes_avoir_fournisseur', 'taux_avoirs_fournisseur']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', SDV), lots=['L18']),
 dict(id=E+'inventaire-d-ouverture', titre='Inventaire d’ouverture',
      boutons=[b('Inventaire d’ouverture', AUT + '.')],
      description='Inventaire d’ouverture de l’établissement (route `inventaire-ouverture`) : saisie ou import, application qui crée les produits suivis en stock.',
      paths=chemins([], ['Stock'], ['Inventaire'], ['inventaires_ouverture', 'lignes_inventaire_ouverture', 'imports_fichiers', 'lignes_import_fichier']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', SDV), lots=['L19']),
 dict(id=E+'livre-de-police', titre='Livre de police',
      boutons=[b('Livre de police', 'établissement qui tient un livre de police ; lecture du livre et rachats selon les autorisations (`livre-de-police-et-occasion.md`, « Lecture du livre »).')],
      description='Livre de police de l’établissement (route `livre-de-police`) : rachats et bons de rachat, numéro d’ordre, lots, consultations et présentation du livre, registre des métaux précieux. Le livre, sa déclaration préalable, le registre des objets et le dépôt-vente, que montre aussi « Stock et occasions » de l’espace de la société, sont dans `commun/livre-de-police` ; la déclaration préalable et ses pièces sont des tables de `societe/stock-et-occasions`.',
      paths=chemins(['Occasion'], [], ['Rachat', 'LivreDePolice', 'Deposant', 'DepotVente', 'Occasion'],
                    ['livres_police', 'rachats', 'objets_rachetes', 'mentions_rachat', 'pieces_rachat', 'presentations_livre']
                    + ([] if SOCIETE_GARDE_DECLARATIONS else ['declarations_prealables', 'pieces_declaration_prealable'])),
      communs=communs('commun/demandes-repetees', TVM, 'commun/calcul-des-ventes', 'commun/calculs', LDPO, ENC, JDC, SDV),
      lots=['L42', 'L43', 'L44', 'L106']),
 dict(id=E+'equipe-de-l-etablissement', titre='Équipe de l’établissement',
      boutons=[b('Équipe de l’établissement', 'propriétaire, responsable et administrateur selon sa portée et ses autorisations (`comptes-et-equipe.md`).')],
      description='Comptes de l’établissement (route `equipe`) : vendeurs et observateurs, leurs autorisations, accès redonné, identifiant montré selon les règles.',
      paths=chemins(['Authorization'], [], ['Equipe', 'Affectation', 'Autorisation'], ['affectations', 'autorisations_affectations']),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente'), lots=['L04', 'L12']),
 dict(id=E+'postes-reconnus', titre='Postes reconnus',
      boutons=[b('Postes reconnus', 'propriétaire, responsable de l’établissement et administrateur autorisé à nommer et retirer les responsables (`connexion-et-securite.md`).')],
      description='Postes reconnus de l’établissement (route `postes-reconnus`) : reconnaître ce navigateur, retirer un poste et fermer ses sessions, retrait d’office après 13 mois.',
      paths=chemins(['Tenancy'], [], ['Poste'], ['postes_reconnus']),
      communs=communs(), lots=['L07']),
 dict(id=E+'factures-et-devis', titre='Réglages · Factures et devis',
      boutons=[b('Factures et devis', AUT + ' ; les autres le lisent (vue d’un observateur dans la maquette).')],
      description='Réglages des documents de l’établissement (route `reglages/factures-et-devis`) : délai de paiement et « Fin de mois », validité et conditions des devis, logo et aperçu du PDF, réglages d’un établissement « Chantiers ».',
      paths=chemins([], ['Facturation'], ['ReglagesFactures', 'Logo'], []),
      communs=communs('commun/documents-de-vente'), lots=['L21']),
 dict(id=E+'prix-de-vente', titre='Réglages · Prix de vente',
      boutons=[b('Prix de vente', AUT + '.')],
      description='Réglage des prix de vente de l’établissement (route `reglages/prix-de-vente`) : formules d’arrondi et essai, appliqués aux produits suivis en stock, seuil et pourcentage de la remise de fidélité (`commun/calcul-des-ventes`).',
      paths=chemins([], ['Catalogue'], ['PrixDeVente', 'Arrondi', 'Bareme'], []),
      communs=communs('commun/calcul-des-ventes', 'commun/calculs'), lots=['L19']),
 dict(id=E+'relances', titre='Réglages · Relances',
      boutons=[b('Relances', AUT + '.')],
      description='Relances des factures impayées (route `reglages/relances`) : réglage des relances et envois, lien de paiement joint à la relance.',
      paths=chemins([], ['Facturation'], ['Relance', 'Envoi', 'Envoy', 'DocumentMail', 'FacturesPasseesEnRetard'], ['envois_documents']),
      communs=communs('commun/documents-de-vente', LDP), lots=['L27', 'L22']),
 dict(id=E+'paiement-en-ligne', titre='Paiement en ligne',
      boutons=[b('Paiement en ligne', 'propriétaire et responsable, en lecture de l’état du compte Stripe qui sert à l’établissement (vue du responsable dans la maquette) ; le compte se connecte et se coupe dans « Intégrations » de l’espace de la société (`integrations-et-paiement-en-ligne.md`).')],
      description='Page « Paiement en ligne » de l’établissement : état du compte Stripe qui sert à l’établissement (compte de la société ou compte propre), paiements en ligne reçus, contestations, remboursements signalés et versements du prestataire, notifications de Stripe et leurs e-mails aux comptes de la société. Les règles du paiement d’une facture par un lien, que suivent aussi la page publique du lien, les factures, les paiements et les avoirs, sont dans `commun/lien-de-paiement`.',
      paths=['app/Integrations/PaiementEnLigne/**', 'app/Domain/PaiementEnLigne/**', 'app/Http/Controllers/PaiementEnLigne/**',
             'app/Filament/App/**/*PaiementEnLigne*', 'tests/**/*PaiementEnLigne*']
            + mig(*((['comptes_paiement_en_ligne'] if not SOCIETE_GARDE_COMPTES else []) + ['paiements_en_ligne', 'versements_prestataire', 'remboursements_signales'])),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente', LDP), lots=['L82', 'L22']),
 dict(id=E+'lien-de-paiement', titre='Lien de paiement',
      boutons=[{'libelle': 'Lien de paiement', 'sorte': 'page hors menu',
                'comptes': 'Tout visiteur qui a le lien d’une facture (`/payer/<uuid public>.<secret>`), sans compte ni session ; puis la page de Stripe et le retour de Stripe (`integrations-et-paiement-en-ligne.md`).'}],
      description='Page publique du lien de paiement d’une facture : ce qu’elle montre de la facture, choix des traceurs de Stripe, passage à la page de Stripe et retour (réussi, refusé, en attente), et ses états (payée, réglée autrement, expirée, sept jours d’un devis signé hors de l’établissement, indisponible, introuvable).',
      paths=['app/Domain/PaiementEnLigne/**/*{LienDePaiement,LienPaiement,Passage}*', 'app/Http/Controllers/**/*{LienDePaiement,Payer}*',
             'resources/views/**/*{lien-de-paiement,payer}*', 'tests/**/*{LienDePaiement,PageDuLien,Passage}*'] + mig('liens_paiement'),
      communs=communs(LDP, 'commun/demandes-repetees', 'commun/documents-de-vente'), lots=['L82']),
]
IDS = [p['id'] for p in PARTIES]

COMMUNS = [
 dict(id='commun/calcul-des-ventes', sujet='Calcul des ventes : prix TTC et arrondis, TVA ligne par ligne, taux, remises (remise de fidélité comprise), barème et seuil de revente à perte, éco-contribution et copie privée, débours, acomptes, autoliquidation ; suit chaque ticket, facture, avoir et devis de toutes les parties qui vendent.',
      paths=nom(['Prix', 'Tva', 'Taux', 'Arrondi', 'Remise', 'Montant', 'Bareme', 'Calcul', 'Exoneration', 'Acompte', 'Fidelite'])
            + ['app/Domain/Facturation/**/*{ConstructeurLigne,TableauDesLignes,NatureLigne,Derogation,Quantite,SaisieDecimale,VentileLaTva}*']),
 dict(id='commun/ventes-hors-de-france', sujet='Ventes hors de France et territoires : natures des ventes hors de France, exportation et détaxe, livraisons intracommunautaires, ventes à distance, prestations à l’étranger, territoires (DOM, Guyane, Mayotte, Saint-Martin et sa TGCA, Saint-Barthélemy, Saint-Pierre-et-Miquelon) ; suit la caisse, les factures, les avoirs, les devis, les clôtures et l’e-reporting.',
      paths=nom(['Territoire', 'Tgca', 'Export', 'Vies', 'Nature', 'Detaxe', 'VenteADistance', 'Collectivite'])),
 dict(id='commun/tva-sur-la-marge', sujet='TVA sur la marge des biens d’occasion : base et calcul objet par objet, dépôt-vente, option pour le régime général, globalisation et relevé de la marge globale, facture d’un particulier et lot d’un professionnel, produit d’occasion ; suit la caisse, les factures, les avoirs, les devis, les clôtures, les produits, les factures d’achat et le livre de police.',
      paths=nom(['Marge', 'Occasion', 'DepotVente', 'Globalisation'])),
 dict(id='commun/documents-de-vente', sujet='Documents de vente communs au ticket, à la facture, à l’avoir et au devis : qui vend et ce que voit un vendeur, client figé, numérotation et séries, date de la livraison ou de la prestation, identité imprimée, PDF et modèles, mentions de TVA, ligne sur la marge, Saint-Martin, émission et règlements imprimés, acomptes, autres lignes et notes, une ligne par produit, documents de la caisse sécurisée et remise du ticket.',
      paths=['resources/views/{factures,devis,avoirs,recus}/pdf.blade.php', 'resources/views/devis/document.blade.php', 'resources/views/documents/pdf/**']
            + nom(['Sequence', 'Numerotation', 'Mention'])
            + ['app/Domain/Facturation/**/*{FacturePdf,AvoirPdf,DevisPdf,RecuPaiementPdf,MiseEnPage,PiedDePage,Emetteur,FigeLeClient,FigeSonEmetteur,CopieClient,GardesDesDocumentsEmis,DocumentNumbering,TypeDocument,DocumentChiffre,DocumentTrouve,FactureEmise,AvoirEmis}*']),
 dict(id=LDP, sujet='Paiement d’une facture par un lien Stripe : prestataire et principes (hors des services de paiement, Stripe.js sur la seule page publique, données envoyées), lien de paiement, passage et confirmation, après le paiement (contestation, contre-passation, remboursement signalé), société suspendue, mode « Paiement en ligne » des paiements, entrées de l’« À faire », lois à relire du lot L82 ; suit la page publique du lien, la page « Paiement en ligne », les factures, les paiements, les avoirs, les relances, les devis, les clôtures et le tableau de bord.',
      paths=nom(['PaiementEnLigne', 'LienDePaiement', 'PassageAuPrestataire', 'Prestataire', 'VersementPrestataire', 'RemboursementSignale', 'Stripe'])),
 dict(id=LDD, sujet='Lien d’un devis envoyé et réponse du client (lien secret, lecture du devis, acceptation en deux temps, refus, rétractation en ligne, cachet du PDF, e-mail d’un envoi dont le lien ne vaut plus, aucun relevé des ouvertures) ; suit la page publique du lien et la fiche, l’envoi et le PDF du devis.',
      paths=nom(['LienDuDevis', 'ReponseDuDevis', 'ReponseAuDevis', 'RepondreAuDevis'])),
 dict(id=LDPO, sujet='Livre de police partagé entre l’établissement et l’espace de la société : le livre et sa déclaration préalable, lecture et présentation du livre, registre des objets, dépôt-vente (contrat, « Régler le déposant », « Prolonger », « Rendre l’objet ») ; suit `etablissement/livre-de-police` et « Stock et occasions » de l’espace de la société.',
      paths=nom(['LivreDePolice', 'LivrePolice', 'DeclarationPrealable', 'DepotVente', 'Deposant', 'Restitution', 'RegistreDesObjets', 'PresentationLivre', 'ConsultationLivre'])),
 dict(id=ENC, sujet='Encaissements : modes de règlement, titres-restaurant et chèques-vacances, espèces et leurs plafonds, qui encaisse, acompte, crédit d’avoir, mode préféré d’un client ; suit la caisse, les factures, les devis, les paiements, les avoirs, les clients, le livre de police, les retenues et les contrats de location.',
      paths=nom(['Encaiss', 'ModePaiement', 'Reglement', 'Especes', 'TitreRestaurant', 'CreditDAvoir'])),
 dict(id=JDC, sujet='Journée de caisse : calendrier de l’établissement (journée de caisse, date des documents, année des numéros) et clôture du jour (« Fermer ma caisse », relevé d’une caisse personnelle, refus des ventes après la clôture, clôture automatique, ticket Z de chaque jour) ; suit les clôtures, les caisses, la caisse, les factures, les avoirs, les paiements, les devis, les contrats de location et le livre de police.',
      paths=nom(['JourneeDeCaisse', 'JourneesDeCaisse', 'CloturerLesJournees', 'GardesDesClotures', 'FermerSaCaisse'])),
 dict(id=HEB, sujet='Hébergement : taxe de séjour au réel (tarifs, calcul par nuit, ligne « Taxe de séjour » de chaque ticket ou facture, exonérations) et documents d’un hébergement ; suit la caisse, les factures, les avoirs, les devis, la taxe de séjour et les séjours en cours.',
      paths=nom(['TaxeDeSejour', 'Sejour', 'Hebergement', 'Nuitee'])),
 dict(id=CHA, sujet='Chantiers : avoir sur une situation, mention de certification du taux réduit ou intermédiaire, attestation d’assurance décennale jointe aux documents ; suit les chantiers, les retenues, les devis, les factures, les avoirs, les attestations d’assurance et l’identité de la société.',
      paths=nom(['Chantier', 'Situation', 'Certification', 'AttestationAssurance', 'Avenant'])),
 dict(id=SDV, sujet='Stock des ventes : grand livre du stock et ses mouvements (vente, avoir, achat, inventaire, livre de police), vente au-delà du stock disponible ; suit les produits, la caisse, les factures, les avoirs, les factures d’achat, les avoirs fournisseur, l’inventaire d’ouverture et le livre de police.',
      paths=nom(['VenteSansStock', 'StockInsuffisant', 'ManqueDeStock', 'MouvementStock', 'StockLedger', 'DecrementerStock', 'RestaurerStock', 'IncrementerStock'])),
]
CIDS = [c['id'] for c in COMMUNS]

# ---------------------------------------------------------------- destinations
DEFAUT = {
    'tableau-de-bord': 'tableau-de-bord', 'la-societe': 'la-societe', 'caisse': 'caisse', 'restauration': 'caisse',
    'clients': 'clients', 'devis': 'devis', 'factures': 'factures', 'avoirs': 'avoirs', 'paiements': 'paiements',
    'caisses-et-clotures': 'clotures-de-caisse', 'e-reporting': 'e-reporting', 'caisse-securisee': 'caisse-securisee',
    'telecharger-les-documents': 'telecharger-les-documents', 'chantiers': 'chantiers', 'hebergement': 'taxe-de-sejour',
    'location': 'contrats-de-location', 'produits': 'produits', 'services': 'services', 'factures-d-achat': 'factures-d-achat',
    'commandes-aux-fournisseurs': 'commandes-aux-fournisseurs', 'avoirs-fournisseur': 'avoirs-fournisseur',
    'inventaire-d-ouverture': 'inventaire-d-ouverture', 'livre-de-police': 'livre-de-police', 'equipe': 'equipe-de-l-etablissement',
    'postes-reconnus': 'postes-reconnus', 'reglages-factures-et-devis': 'factures-et-devis', 'prix-de-vente': 'prix-de-vente',
    'relances': 'relances', 'paiement-en-ligne': 'paiement-en-ligne',
}
DEFAUT = {E + k: (E + v) for k, v in DEFAUT.items()}
DEFAUT[E + 'calcul-des-ventes'] = 'commun/calcul-des-ventes'
DEFAUT[E + 'ventes-hors-de-france'] = 'commun/ventes-hors-de-france'

def plage(f, a, z):
    return [f'{f}:{n}' for n in range(a, z + 1)]

lignes_par_id = {l['id']: l for l in lignes}
R = {}  # ligne -> destination
def mettre(dest, ids):
    for i in ids:
        if i in lignes_par_id:   # les lignes vides n'ont pas d'id
            R[i] = dest

CC = 'caisse-et-clotures.md'
HCL = 'hebergement-chantiers-location.md'
DV = 'documents-de-vente.md'
PA = 'paiements-et-avoirs.md'
LP = 'livre-de-police-et-occasion.md'
IPL = 'integrations-et-paiement-en-ligne.md'
AS = 'achats-et-stock.md'

# --- découpage de l'étude précédente, gardé
mettre(E + 'reglages-de-la-caisse', plage(CC, 23, 26) + ['lois-a-relire.md:80'])
mettre(E + 'les-caisses', [f'{CC}:28'])
mettre(E + 'les-caisses', plage(CC, 83, 85) + ['tableau-de-bord.md:15'])
mettre('commun/documents-de-vente', plage(CC, 97, 106))
mettre(E + 'clotures-de-caisse', plage(CC, 107, 110))
mettre(E + 'retenues-a-encaisser', plage(PA, 77, 80))
mettre(E + 'sejours-en-cours', plage(HCL, 53, 59))
mettre(E + 'factures', plage(HCL, 60, 64))
mettre('commun/tva-sur-la-marge', plage('tva-sur-la-marge.md', 17, 45))
mettre('commun/calcul-des-ventes', ['prix-et-tva.md:143'])
mettre('commun/documents-de-vente', [f'{DV}:16'] + plage(DV, 17, 21) + plage(DV, 27, 43) + plage(DV, 74, 77) + plage(DV, 97, 114)
       + plage(DV, 131, 144) + ['comptes-et-equipe.md:92', 'lois-a-relire.md:68', 'lois-a-relire.md:69'])
mettre('commun/documents-de-vente', plage(DV, 22, 24))
mettre('commun/documents-de-vente', plage(DV, 52, 73) + plage(DV, 78, 96) + ['outillage.md:77'])

# --- corrections de la relecture adversariale
# 1. paiement en ligne : la page publique du lien devient sa partie ; les règles du lien, du passage et de l'après-paiement vont dans un commun
mettre(LDP, plage(IPL, 16, 22) + plage(IPL, 32, 47) + plage(IPL, 49, 53) + plage(PA, 32, 40) + ['tableau-de-bord.md:58'] + plage('lois-a-relire.md', 170, 176))
mettre(E + 'lien-de-paiement', [f'{IPL}:61', f'{IPL}:63'])
mettre(E + 'paiement-en-ligne', [f'{IPL}:57', f'{IPL}:59', f'{IPL}:62', f'{IPL}:64'])
# 2. devis : le lien et la réponse du client, suivis par la page publique et par la fiche du devis
mettre(LDD, plage('devis.md', 37, 51) + ['abonnements-formules.md:25'])
# 4. livre de police : ce que montre aussi l'espace de la société
mettre(LDPO, plage(LP, 15, 24) + [f'{LP}:77'] + plage(LP, 78, 87))
# 5 et 10. chantiers et attestation d'assurance décennale
mettre(CHA, [f'{HCL}:68', f'{HCL}:74'] + plage(HCL, 80, 90) + plage(HCL, 91, 95) + ['lois-a-relire.md:106'])
# 6. encaissements
mettre(ENC, plage(PA, 15, 24) + plage(PA, 25, 29) + plage(PA, 30, 31) + plage(PA, 41, 48) + plage(PA, 49, 51)
       + plage(CC, 19, 22) + ['lois-a-relire.md:76', 'catalogue.md:29'])
# 7. journée de caisse
mettre(JDC, plage(CC, 35, 36) + plage(CC, 37, 48))
# 8. qui vend et ce que voit un vendeur
mettre('commun/documents-de-vente', ['tableau-de-bord.md:13', 'tableau-de-bord.md:14'])
# 9. hébergement
mettre(HEB, plage(HCL, 24, 35) + plage(HCL, 50, 52))
# 11. stock des ventes
mettre(SDV, plage(AS, 61, 65) + plage(AS, 67, 71))
# 12. produit d'occasion, facture d'un particulier, lot d'un professionnel
mettre(TVM, [f'{LP}:55'] + plage(LP, 56, 60) + plage(LP, 71, 76))
# 13. remise de fidélité
mettre('commun/calcul-des-ventes', ['catalogue.md:83'])

# écrans
EC = {}
def ec(dest, motifs, partie):
    for e in ecrans:
        if e['partie proposée'] == partie and any(re.search(m, e['chemin']) for m in motifs):
            EC[e['chemin']] = dest
ec(E + 'les-caisses', [r'/E6\.6-ma-caisse', r'/F6\.14-ma-caisse', r'/F6\.8-ma-caisse'], E + 'caisse')
ec(E + 'reglages-de-la-caisse', [r'/N6\.4-reglages-de-la-caisse'], E + 'caisse')
ec(E + 'les-caisses', [r'/E26\.5-liste-releves', r'/E6\.13-caisses-de-la-societe', r'/E6\.6-releves', r'/E8\.9-releves',
                       r'/F6\.13-caisses-de-la-societe', r'/N26\.20-caisses-panneau', r'/N6\.10-caisses-etablissement', r'/N6\.10-compter-la-caisse'],
   E + 'caisses-et-clotures')
ec(E + 'attestations-d-assurance', [r'/N8\.10-attestation-de-l-etablissement'], E + 'chantiers')
ec(E + 'retenues-a-encaisser', [r'/N8\.6-'], E + 'chantiers')
ec(E + 'sejours-en-cours', [r'/N8\.11-'], E + 'hebergement')
ec(E + 'telecharger-les-documents', [r'/N5\.12-fichier-pdf-etat-stock'], E + 'commandes-aux-fournisseurs')
ec(E + 'paiement-en-ligne', [r'/E23\.6-menu-etablissement'], E + 'factures')
# 1. la page publique du lien de paiement, la page de Stripe, la notice des traceurs et le retour de Stripe
ec(E + 'lien-de-paiement', [r'/N23\.3-page-publique-', r'/N23\.3-page-du-prestataire', r'/N23\.3-notice-savoir-plus'], E + 'factures')
ec(E + 'lien-de-paiement', [r'/N23\.4-retour-'], E + 'paiement-en-ligne')
# 2. la page publique du lien du devis
ec(E + 'lien-du-devis', [r'/N7\.1-lien-devis-', r'/N7\.1-pdf-des-la-premiere-visite', r'/N7\.1-retractation-'], E + 'devis')
# ---------------------------------------------------------------- calcul
dest_r, dest_e = {}, {}
for l in lignes:
    p = l['partie_etude']
    if l['id'] in R:
        dest_r[l['id']] = R[l['id']]
    elif p in DEFAUT:
        dest_r[l['id']] = DEFAUT[p]
for e in ecrans:
    p = e['partie proposée']
    if e['chemin'] in EC:
        dest_e[e['chemin']] = EC[e['chemin']]
    elif p in DEFAUT:
        dest_e[e['chemin']] = DEFAUT[p]

part_r = {l['id']: l['partie_etude'] for l in lignes}
part_e = {e['chemin']: e['partie proposée'] for e in ecrans}
assert all(i in part_r for i in R), [i for i in R if i not in part_r]
# chaque ligne déplacée vient d'une ancienne partie de l'établissement
assert all(part_r[i] in DEFAUT for i in R), [i for i in R if part_r[i] not in DEFAUT]
# Lignes de l'établissement qu'un autre groupe range explicitement dans un de ses fichiers communs :
# ce groupe ne les liste plus (sinon « ligne réaffectée deux fois ») et ses parties qui les suivaient nomment ce commun.
# Une ligne d'ici prise par une partie (et non un commun) d'un autre groupe, ou un écran d'ici pris ailleurs, arrête le générateur.
LECTEURS_EXT = {
    'tableau-de-bord.md:13': ['caisse', 'factures', 'devis', 'paiements', 'tableau-de-bord', 'equipe-de-l-etablissement', 'les-caisses'],
    'tableau-de-bord.md:14': ['caisse', 'factures', 'devis', 'paiements', 'tableau-de-bord', 'les-caisses'],
    'tableau-de-bord.md:58': ['paiement-en-ligne', 'tableau-de-bord'],
}
EXT_R = {}
IMPORTS = {}            # lignes d'un autre groupe qu'il range dans un fichier commun ou une partie d'ici
communs_ext = set()     # fichiers communs des autres groupes
vient_ext = set()       # anciennes parties déjà suivies par une partie d'un autre groupe
ext_lecteurs = collections.defaultdict(set)
for fic in sorted(glob.glob(f'{P}/decoupage/*.json')):
    if fic.endswith('/etablissement.json'):
        continue
    try:
        dd = json.load(open(fic, encoding='utf-8'))
    except (OSError, ValueError):
        continue
    communs_ext |= {c['id'] for c in dd.get('communs_proposes', [])}
    vient_ext |= {v for x in dd.get('parties', []) + dd.get('communs_proposes', []) for v in x.get('vient_de', [])}
    for r in dd.get('regles', []):
        if r['id'] not in dest_r and r['partie'] in IDS + CIDS:
            IMPORTS[r['id']] = r['partie']
            continue
        if r['id'] in dest_r and r['partie'] != dest_r[r['id']]:
            assert r['partie'].startswith('commun/'), (fic, r)
            avant = dest_r[r['id']]
            lecteurs = {avant} | {E + x for x in LECTEURS_EXT.get(r['id'], [])}
            ext_lecteurs[r['partie']] |= {x for x in lecteurs if x in IDS}
            EXT_R[r['id']] = r['partie']
    for e in dd.get('ecrans', []):
        assert not (e['chemin'] in dest_e and e['partie'] != dest_e[e['chemin']]), (fic, e)
dest_r.update(EXT_R)
# `commun/calculs` fondu dans `commun/calcul-des-ventes` par le groupe des autres espaces : les parties d'ici nomment celui-ci
CALCULS_FONDU = 'commun/calculs' not in communs_ext
DOUBLE_AUTH = 'commun/double-authentification' in communs_ext
for p in PARTIES:
    if CALCULS_FONDU and 'commun/calculs' in p['communs']:
        p['communs'] = [c for c in p['communs'] if c != 'commun/calculs']
        if 'commun/calcul-des-ventes' not in p['communs']:
            p['communs'].append('commun/calcul-des-ventes')
    if DOUBLE_AUTH and p['id'] == E + 'paiement-en-ligne' and 'commun/double-authentification' not in p['communs']:
        p['communs'].append('commun/double-authentification')
A_FAIRE_EXT = EXT_R.get('tableau-de-bord.md:13') == 'commun/a-faire' and EXT_R.get('tableau-de-bord.md:14') == 'commun/a-faire'
L58_EXT = 'tableau-de-bord.md:58' in EXT_R
L15_EXT = 'tableau-de-bord.md:15' in EXT_R
for p in PARTIES:
    for c, lecteurs in ext_lecteurs.items():
        if p['id'] in lecteurs and c not in p['communs']:
            p['communs'].append(c)
    if A_FAIRE_EXT and p['id'] in (E + 'tableau-de-bord', E + 'equipe-de-l-etablissement'):
        p['communs'] = [c for c in p['communs'] if c != 'commun/documents-de-vente']
    if L58_EXT and p['id'] == E + 'tableau-de-bord':
        p['communs'] = [c for c in p['communs'] if c != LDP]

def plages(ids):
    """« fichier.md:a à :b, :c » pour une liste d'identifiants de lignes."""
    par = collections.defaultdict(list)
    for i in ids:
        fi, n = i.rsplit(':', 1)
        par[fi].append(int(n))
    morceaux = []
    for fi, ns in sorted(par.items()):
        ns.sort()
        runs, debut, prec = [], ns[0], ns[0]
        for n in ns[1:] + [None]:
            if n is not None and n == prec + 1:
                prec = n
                continue
            runs.append(f'`:{debut}`' if debut == prec else (f'`:{debut}` et `:{prec}`' if prec == debut + 1 else f'`:{debut}` à `:{prec}`'))
            if n is not None:
                debut = prec = n
        runs[0] = runs[0].replace('`:', f'`{fi}:', 1)
        morceaux.append(', '.join(runs))
    return ' ; '.join(morceaux)

dests = collections.defaultdict(set)   # ancienne -> nouvelles
for i, d in dest_r.items():
    dests[part_r[i]].add(d)
for c, d in dest_e.items():
    dests[part_e[c]].add(d)
vient = collections.defaultdict(set)
for a, ds in dests.items():
    for d in ds:
        vient[d].add(a)
# une ancienne partie dont un autre groupe range des lignes ici n'entre dans `vient_de` que si aucune partie d'un autre groupe ne la suit
for i, c in IMPORTS.items():
    if part_r[i] not in vient_ext:
        vient[c].add(part_r[i])
coupees = sorted(a for a, ds in dests.items() if len(ds) > 1)

regles = [{'id': l['id'], 'partie': dest_r[l['id']]} for l in lignes if l['partie_etude'] in coupees and l['id'] not in EXT_R]
ecr = [{'chemin': e['chemin'], 'partie': dest_e[e['chemin']]} for e in ecrans if e['partie proposée'] in coupees]

for p in PARTIES:
    p['espace'] = 'etablissement'
    p['vient_de'] = sorted(vient.get(p['id'], []))
for c in COMMUNS:
    c['vient_de'] = sorted(vient.get(c['id'], []))
    c['taille_estimee'] = sum(len(l['texte']) + 1 for l in lignes if dest_r.get(l['id'], IMPORTS.get(l['id'])) == c['id'])

json.dump({'dest_r': dest_r, 'dest_e': dest_e, 'coupees': coupees}, open(f'{C}/calcul.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------------------------------------------------------------- contrôles
# a) un bloc (ligne de niveau 1 ou plus et ses sous-points) n'est jamais coupé ; seule une mère de niveau 0 peut avoir des sous-points ailleurs
_src = {}
def source(f):
    if f not in _src:
        _src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return _src[f]

def finale(i):
    return dest_r.get(i, IMPORTS.get(i, part_r.get(i, '')))

coupures, paires_n0 = [], []
for i in part_r:
    f, n = i.rsplit(':', 1)
    src = source(f)
    n = int(n)
    t = src[n - 1]
    ind = len(t) - len(t.lstrip(' '))
    if ind == 0 or not t.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if src[k].strip() and len(src[k]) - len(src[k].lstrip(' ')) < ind:
            mere = f'{f}:{k + 1}'
            ind_m = len(src[k]) - len(src[k].lstrip(' '))
            if (i in dest_r or mere in dest_r or i in IMPORTS or mere in IMPORTS) and finale(mere) != finale(i):
                (paires_n0 if ind_m == 0 else coupures).append((i, finale(i), mere, finale(mere)))
            break
assert not coupures, coupures

# b) les pages publiques
nb_ldp = sum(1 for d in dest_e.values() if d == E + 'lien-de-paiement')
nb_ldd = sum(1 for d in dest_e.values() if d == E + 'lien-du-devis')
assert (nb_ldp, nb_ldd) == (15, 20), (nb_ldp, nb_ldd)

# c) taille de chaque fichier commun
for c in COMMUNS:
    assert c['taille_estimee'] < 40000, (c['id'], c['taille_estimee'])

# d) chaque commun nommé existe, dans ce fichier ou dans un autre groupe
communs_connus = set(CIDS)
for f in glob.glob(f'{P}/decoupage/*.json'):
    if f.endswith('/etablissement.json'):
        continue
    for c in json.load(open(f, encoding='utf-8')).get('communs_proposes', []):
        communs_connus.add(c['id'])
for p in PARTIES:
    for c in p['communs']:
        assert c in communs_connus, (p['id'], c)

# e) chaque table n'a qu'une partie propriétaire dans ce fichier
proprio = collections.defaultdict(list)
for p in PARTIES + COMMUNS:
    for pa in p['paths']:
        m = re.match(r'database/migrations/\*_create_(.+)_table\.php', pa)
        if m:
            proprio[m.group(1)].append(p['id'])
assert all(len(v) == 1 for v in proprio.values()), {k: v for k, v in proprio.items() if len(v) > 1}
assert not any(p['id'].startswith('commun/') for v in proprio.values() for p in [{'id': v[0]}]), 'table dans un commun'

# e bis) propriétaires des autres groupes : seul `versements_prestataire` peut rester en double, tant que `societe/banque` la liste
autres_proprio = collections.defaultdict(list)
for fic in sorted(glob.glob(f'{P}/decoupage/*.json')):
    if fic.endswith('/etablissement.json'):
        continue
    try:
        dd = json.load(open(fic, encoding='utf-8'))
    except (OSError, ValueError):
        continue
    for p in dd.get('parties', []) + dd.get('communs_proposes', []):
        for pa in p.get('paths', []):
            m = re.match(r'database/migrations/\*_create_(.+)_table\.php$', pa)
            if m:
                autres_proprio[m.group(1)].append(p['id'])
doubles = {t: proprio[t] + autres_proprio[t] for t in proprio if t in autres_proprio}
print('tables aussi dans un autre groupe :', doubles)
assert set(doubles) <= {'versements_prestataire'}, doubles

paires_base = 0
for i, fi, mere, fm in paires_n0:
    if part_r.get(i) != part_r.get(mere):
        paires_base += 1

# ---------------------------------------------------------------- parties d'autres espaces
AUTRES = [
 {'bouton': 'Charges de l’établissement', 'partie': 'societe/charges',
  'raison': 'Mêmes données que la page « Charges » de la société (charges et notes de frais), lues pour cet établissement : une partie, deux vues (étude précédente, cas 1).'},
 {'bouton': 'Mes notes de frais', 'partie': 'societe/charges',
  'raison': 'Le vendeur y saisit ses notes de frais, qui sont des charges de la société : mêmes données que « Charges » (`charges-et-tva.md`).'},
 {'bouton': 'Fournisseurs', 'partie': 'societe/fournisseurs',
  'raison': 'Les fournisseurs sont des fiches de la société (`BelongsToSociete`), montrées dans le panneau : mêmes données que « Fournisseurs » de la société.'},
 {'bouton': 'Coordonnées', 'partie': 'societe/etablissements',
  'raison': 'Coordonnées de l’établissement : mêmes données que sa fiche dans « Établissements » de la société.'},
 {'bouton': 'Données personnelles', 'partie': 'societe/donnees-personnelles',
  'raison': 'Demandes des personnes : la demande est de la société ; le responsable n’y voit que celles notées depuis une fiche de son établissement (`donnees-personnelles.md`).'},
 {'bouton': 'Stock et occasions · Registres et occasions (espace de la société) : récépissé de la déclaration préalable, livres de la société, registre des objets, dépôt-vente',
  'partie': 'societe/stock-et-occasions',
  'raison': 'Ces écrans (E12.2-avant-recepisse, E12.2-livre-societe, E12.2-ouvrir-un-livre, N12.2-historique-recepisses-declaration-prealable, N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph, E12.3-registre-des-objets, N12.3-registre-objets-*, E12.4-*, F12.12-depot-vente) restent dans la partie de la société ; leurs règles, que suit aussi `etablissement/livre-de-police`, sont dans `commun/livre-de-police` (`livre-de-police-et-occasion.md:15` à `:24`, `:77`, `:78` à `:87`), et la déclaration préalable, qui appartient à la société (`:16`), a ses tables `declarations_prealables` et `pieces_declaration_prealable` ' + ('dans `societe/stock-et-occasions`.' if SOCIETE_GARDE_DECLARATIONS else 'à faire passer dans `societe/stock-et-occasions` : elles restent dans `etablissement/livre-de-police` tant que cette partie ne les liste pas.')},
 {'bouton': 'Identité · Attestations d’assurance (espace de la société)', 'partie': 'societe/identite',
  'raison': 'Les onglets de dépôt des attestations d’assurance décennale (E8.7-identite-attestations, N8.10-attestations-d-assurance*, N8.10-deposer-une-attestation*, N8.10-etablissements-couverts, N8.10-apercu-pdf-attestation-assurance-deposee) sont des onglets de l’écran « Identité » et restent dans sa partie ; l’établissement lit l’attestation qui le couvre dans `etablissement/attestations-d-assurance`, et les règles sont dans `commun/chantiers` (`hebergement-chantiers-location.md:91` à `:95`, S031).'},
]

# ---------------------------------------------------------------- remarques
def fr(n):
    return f'{n:,}'.replace(',', '\u202f')
taille_p = collections.Counter()
for l in lignes:
    if l['id'] in dest_r:
        taille_p[dest_r[l['id']]] += len(l['texte']) + 1
    elif l['id'] in IMPORTS:
        taille_p[IMPORTS[l['id']]] += len(l['texte']) + 1
nb_e = collections.Counter(dest_e.values())

texte_comptes = ('`comptes_paiement_en_ligne` quitte `etablissement/paiement-en-ligne` pour `societe/integrations`, où le propriétaire seul connecte, coupe et reconnecte le compte (`integrations-et-paiement-en-ligne.md:23`), comme le proposent les relectures des deux groupes ; `etablissement/paiement-en-ligne` la lit comme table d’une autre partie (état du compte qui sert à l’établissement)'
                 if SOCIETE_GARDE_COMPTES else
                 '`comptes_paiement_en_ligne` reste dans `etablissement/paiement-en-ligne` tant que `societe/integrations` ne la liste pas ; les relectures des deux groupes la donnent à `societe/integrations`, où le propriétaire seul connecte, coupe et reconnecte le compte (`integrations-et-paiement-en-ligne.md:23`) : elle doit y passer')
texte_fin = ('`changements_fin_exercice` quitte `etablissement/clotures-de-caisse` pour `societe/parametres-fiscaux`, où la date de fin d’exercice se change'
             if SOCIETE_GARDE_FIN_EXERCICE else
             '`changements_fin_exercice` reste dans `etablissement/clotures-de-caisse` tant que `societe/parametres-fiscaux` ne la liste pas ; elle doit y passer')
texte_prefs = ('`preferences_tableau_de_bord` (niveau Société dans `cahier/2`) quitte `etablissement/tableau-de-bord` pour `societe/tableau-de-bord`, comme le propose la relecture du groupe de la société ; le tableau de bord de l’établissement la lit comme table d’une autre partie'
               if SOCIETE_GARDE_PREFS else
               '`preferences_tableau_de_bord` reste dans `etablissement/tableau-de-bord` tant que `societe/tableau-de-bord` ne la liste pas ; la relecture du groupe de la société la lui donne (niveau Société dans `cahier/2`) : elle doit y passer')
texte_versements = ('`versements_prestataire` (niveau Établissement) reste dans `etablissement/paiement-en-ligne`, qui reçoit les notifications de Stripe, comme le propose la relecture du groupe de la société ; `societe/banque` la liste encore et doit la retirer de ses chemins pour la lire comme table d’une autre partie'
                    if SOCIETE_GARDE_VERSEMENTS else
                    '`versements_prestataire` (niveau Établissement) reste dans `etablissement/paiement-en-ligne`, qui reçoit les notifications de Stripe, comme le propose la relecture du groupe de la société ; `societe/banque` la lit comme table d’une autre partie')

TEXTE_13 = ('Celle-ci n’est pas un titre : c’est une règle (qui vend). Le groupe du cabinet la range, avec `:14` (ce que voit un vendeur) et tous ses autres sous-points, dans son `commun/a-faire` ; les parties d’ici qui les suivent le nomment (`tableau-de-bord`, `equipe-de-l-etablissement`, `caisse`, `factures`, `devis`, `paiements`, `les-caisses`, `paiement-en-ligne`) ; ses sous-points de la société (`:42` à `:49`, `:60`) sont à départager entre ce commun et `societe/tableau-de-bord`.'
            if A_FAIRE_EXT else
            'Celle-ci n’est pas un titre : c’est une règle (qui vend), rangée avec `:14` dans `commun/documents-de-vente` ; ses autres sous-points restent dans leurs parties (`:15` dans `les-caisses`, `:16` et la suite dans `tableau-de-bord`, `:58` dans `commun/lien-de-paiement`), et elle garde donc l’exception des lignes de niveau 0.')
REMARQUES = [
 'Méthode : chaque ancienne partie de l’établissement a une destination par défaut ; les écrans et les lignes qui en sortent sont nommés un à un ; `vient_de` est tiré de ces destinations, et toute ancienne partie qui a plus d’une destination (nouvelle partie ou fichier commun) a tous ses écrans et toutes ses lignes dans `ecrans` et `regles`, même ceux qui restent dans la partie par défaut. Le générateur (`travail-correction-etablissement/generer.py`) refuse un bloc coupé : une ligne de niveau 1 ou plus et ses sous-points vont toujours ensemble.',
 '« Ma caisse » et « Les caisses » (panneau et espace de la société) ouvrent les mêmes données, les relevés des caisses personnelles (`caisse-et-clotures.md`, « Menus ») : une seule partie, `etablissement/les-caisses`, qui décrit les trois vues. La page « Les caisses » de l’espace de la société y est rangée : le groupe de la société la nomme comme un bouton qui l’ouvre.',
 '« Calendrier » (`caisse-et-clotures.md:35` et `:36`) et « Clôture du jour » (`:37` à `:48`), blocs entiers, vont dans `commun/journee-de-caisse` : les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter » sont sur les pages de `etablissement/les-caisses`, et le refus des tickets, factures, avoirs, acomptes et dépôts après la clôture (`:46`) vaut pour toutes les ventes. Ce commun est nommé par `clotures-de-caisse`, `les-caisses`, `caisse`, `factures`, `avoirs`, `paiements`, `devis`, `contrats-de-location` et `livre-de-police`. Restent dans `etablissement/les-caisses` « Comptage de la caisse » (`:28`), « Menus » (`:83` à `:85`)' + (' ; le relevé de caisse de chaque vendeur (`tableau-de-bord.md:15`) est dans `commun/a-faire`, que la partie nomme.' if L15_EXT else ' et le relevé de caisse de chaque vendeur (`tableau-de-bord.md:15`).'),
 f'Lignes de niveau 0 dont les sous-points vont dans plusieurs parties : `caisse-et-clotures.md:16`, `documents-de-vente.md:16`, `paiements-et-avoirs.md:14`, `catalogue.md:18`, `comptes-et-equipe.md:16`, `prix-et-tva.md:22`, `hebergement-chantiers-location.md:23` et `:65`, `livre-de-police-et-occasion.md:14`, `achats-et-stock.md:21`, `devis.md:16`, `integrations-et-paiement-en-ligne.md:44` (sa sous-puce `:48` est dans `societe/banque`) et `tableau-de-bord.md:13`. {TEXTE_13} Le contrôle « sous-puce dans une autre partie que sa ligne mère » signale {len(paires_n0)} paires pour les lignes de ce fichier, dont {paires_base} déjà séparées dans l’étude précédente, toutes sous une ligne de niveau 0 ; aucun bloc de niveau 1 ou plus n’est coupé. Le script `appliquer_decoupage.py` a besoin d’une exception pour ces lignes de niveau 0.',
 'Fichiers communs proposés par ce groupe (douze, chacun sous 40 000 caractères, voir `taille_estimee`) : `commun/calcul-des-ventes` (avec la remise de fidélité, `catalogue.md:83`, réglée dans « Prix de vente » et appliquée à la caisse) ; `commun/ventes-hors-de-france` ; `commun/tva-sur-la-marge` (avec la facture d’un particulier et le lot d’un professionnel, `livre-de-police-et-occasion.md:55` à `:60`, et le produit d’occasion, `:71` à `:76`, que suivent la caisse, les factures, les produits et les factures d’achat) ; `commun/documents-de-vente`' + ('' if A_FAIRE_EXT else ' (avec `tableau-de-bord.md:13` et `:14` : qui vend et ce que voit un vendeur)') + ' ; `commun/lien-de-paiement` ; `commun/lien-du-devis` ; `commun/livre-de-police` ; `commun/encaissements` ; `commun/journee-de-caisse` ; `commun/hebergement` (`hebergement-chantiers-location.md:24` à `:35` et `:50` à `:52`, gardé à part de `commun/calcul-des-ventes`, qui passerait 35 000 caractères) ; `commun/chantiers` ; `commun/stock-des-ventes` (`achats-et-stock.md:61` à `:65` et `:67` à `:71`).',
 'Restent dans `etablissement/factures` les blocs propres à la facture : brouillon (`documents-de-vente.md:25` et `:26`), facture à un professionnel et à une entité publique (`:44` à `:51`), factures répétées (`:116` à `:121`), ticket transformé en facture (`:122` à `:128`), bon de livraison (`:130`), S030, et la réservation non honorée (`hebergement-chantiers-location.md:60` à `:64`, écran E8.3 de « Créer Facture », lot L99). L’échéance et son délai réglable (`documents-de-vente.md:22` à `:24`) vont dans `commun/documents-de-vente`, que lisent `etablissement/factures` et `etablissement/factures-et-devis` : la partie « Factures et devis » n’a ainsi que des écrans. Les séries de numéros (`sequences_documents`) passent de `commun/documents-de-vente` à `etablissement/factures`, un fichier commun n’ayant pas de tables ; les autres parties la lisent comme table d’une autre partie.',
 'Encaissements : les blocs entiers `paiements-et-avoirs.md:15` à `:24` (« Modes de règlement »), `:25` à `:29` (« Espèces »), `:30` et `:31` (« Qui encaisse »), `:41` à `:48` (« Acompte ») et `:49` à `:51` (« Crédit d’avoir »), `caisse-et-clotures.md:19` à `:22` (titres-restaurant), S074 (`lois-a-relire.md:76`) et le mode préféré d’un client (`catalogue.md:29`) vont dans `commun/encaissements`, que nomment `caisse`, `factures`, `devis`, `paiements`, `avoirs`, `clients`, `reglages-de-la-caisse`, `les-caisses`, `livre-de-police` (règlement d’un déposant, `:24`), `retenues-a-encaisser` et `contrats-de-location`. Restent dans `etablissement/paiements` la ligne de niveau 0 (`:14`) et « Correction d’un paiement » (`:52` et la suite) ; « Paiement en ligne » (`:32` à `:40`) va dans `commun/lien-de-paiement`.',
 'Paiement en ligne : la page publique du lien devient `etablissement/lien-de-paiement` (un bouton, « Lien de paiement », page hors menu), avec ses quinze écrans (N23.3-page-publique-*, dix états, N23.3-page-du-prestataire, la notice des traceurs et N23.4-retour-*), sa table `liens_paiement` et ses lectures (`integrations-et-paiement-en-ligne.md:61` et `:63`). Restent dans `etablissement/paiement-en-ligne` le menu (E23.6), les états du compte (N23.1-*), N23.9, les e-mails EM23.*, les lectures `:57`, `:59`, `:62` et `:64`, et les tables `paiements_en_ligne`, `remboursements_signales` et `versements_prestataire`. Le bloc du lien (`:32` à `:37`) va dans `commun/lien-de-paiement` avec, plus large que ce que demandait la relecture, `:16` à `:22` (dont `:19`, Stripe.js et les traceurs sur la seule page publique), `:38` à `:43` (passage et confirmation, faits par la page publique et par la réception des notifications), `:44` à `:47`, `:49` et `:50` (contestation, « Contre-passer » caché, remboursement signalé, que montrent la fiche d’une facture, la liste des paiements et le remboursement d’un avoir), `:51` à `:53` (message « indisponible » de la page publique), `paiements-et-avoirs.md:32` à `:40`' + ('' if L58_EXT else ', `tableau-de-bord.md:58`') + ' et les lois du lot L82 (`lois-a-relire.md:170` à `:176`). Les états de la fiche d’une facture (E23.1, N23.1-fiche-facture-*, N23.13, N23.3-fiche-facture-*) restent dans `etablissement/factures`.',
 'Pages hors menu : la réponse du client à un devis (`/devis/{jeton}`) devient `etablissement/lien-du-devis`, avec ses vingt écrans (N7.1-lien-devis-*, N7.1-pdf-des-la-premiere-visite, N7.1-retractation-*) et les tables `liens_des_devis` et `reponses_des_devis` ; les deux fiches N7.1-fiche-devis-* restent dans `etablissement/devis`. Le bloc « Réponse du client à un devis envoyé » va entier, `devis.md:37` à `:51` (`:51` en est un sous-point), avec `abonnements-formules.md:25` (aucun relevé des ouvertures du lien), dans `commun/lien-du-devis` et non dans la seule partie du lien : l’envoi qui crée le lien, le cachet du PDF accepté en ligne (`:47`), l’e-mail d’un envoi dont le lien ne vaut plus (`:48`) et la conversion (`:50`) sont des gestes de `etablissement/devis`. La partie du lien n’a donc aucune ligne propre. Le groupe du site public ne reprend ni cette page ni celle du lien de paiement.',
 'Attestation d’assurance décennale : les écrans de dépôt (E8.7-identite-attestations, N8.10-attestations-d-assurance*, N8.10-deposer-une-attestation*, N8.10-etablissements-couverts, N8.10-apercu-pdf-attestation-assurance-deposee) sont des onglets de l’écran « Identité » et restent dans `societe/identite`. Le bloc `hebergement-chantiers-location.md:91` à `:95` et S031 (`lois-a-relire.md:106`) vont dans `commun/chantiers`, avec l’avoir sur une situation (`:68`, `:74`) et la mention de certification (`:80` à `:90`) ; ce commun est nommé par `attestations-d-assurance`, `devis`, `factures`, `avoirs`, `chantiers` et `retenues-a-encaisser`, et doit l’être par `societe/identite`. Point ouvert : aucune table de l’attestation n’est nommée dans `cahier/2` ni dans un lot ; `societe/identite`, où elle se dépose, en sera propriétaire.',
 'Les lignes `territoires-et-ventes-hors-de-france.md:70`, `:71` et `:114` à `:118` touchent aussi les écrans de la TVA de la société (N7.8, N7.9) : `societe/tva` liste `commun/ventes-hors-de-france` dans ses communs.',
 'Les tables des chantiers, des retenues, de la taxe de séjour et des contrats de location ne sont pas encore dans `cahier/2` : leurs noms viennent des lots L31, L32 et L33 (`cahier/5`) ; la table des contrats de location n’y est pas nommée.',
 'Les identifiants `societe/charges`, `societe/fournisseurs`, `societe/etablissements`, `societe/donnees-personnelles`, `societe/stock-et-occasions` et `societe/identite` de `parties_d_autres_espaces` sont ceux de `decoupage/societe.json`.',
 'Restent dans `etablissement/caisse-securisee` : « Tout établissement a la caisse sécurisée » (`caisse-et-clotures.md:17`), le journal des événements (`:86` à `:89`), l’attestation (`:113` à `:118`), le registre signé (`:120`) et S073.' + (f' La table `attestations_editeur` (niveau Établissement, écrans N6.7-pdf-attestation-editeur-etablissement et N25.9-pdf-attestation-individuelle-editeur-version-maj, réponse de l’éditeur sur Q25.7 attendue) appartient à `{ATTESTATIONS_AILLEURS}`, où l’éditeur la remplit ; `caisse-securisee` la lit comme table d’une autre partie.' if ATTESTATIONS_AILLEURS else ' Elle prend la table `attestations_editeur` (niveau Établissement, écrans N6.7-pdf-attestation-editeur-etablissement et N25.9-pdf-attestation-individuelle-editeur-version-maj), qui ne se crée qu’avec la réponse de l’éditeur sur Q25.7 (point ouvert).'),
 'Livre de police : les blocs entiers `livre-de-police-et-occasion.md:15` à `:24` (« Le livre », dont la déclaration préalable de la société, la lecture et la présentation du livre ; le bloc va jusqu’à `:24`, ses sous-points `:21` à `:24` étant de même niveau que `:16` à `:20`), `:77` (registre des objets) et `:78` à `:87` (dépôt-vente) vont dans `commun/livre-de-police`, que nomment `etablissement/livre-de-police` et, dans l’espace de la société, `societe/stock-et-occasions`, où restent les écrans du récépissé, des livres de la société, du registre des objets et du dépôt-vente. ' + ('Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` quittent `etablissement/livre-de-police` pour `societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse).' if SOCIETE_GARDE_DECLARATIONS else 'Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` doivent passer de `etablissement/livre-de-police` à `societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse) ; comme `societe/stock-et-occasions` ne les liste pas encore, elles restent ici, pour n’être jamais sans partie propriétaire, et le générateur les retire de lui-même dès que la partie de la société les liste.'),
 'Tables, une seule partie propriétaire : ' + texte_fin + ' ; ' + texte_comptes + ' ; ' + texte_prefs + ' ; ' + texte_versements + ' ; nouvelles tables prises ici : ' + ('' if ATTESTATIONS_AILLEURS else '`attestations_editeur` (`caisse-securisee`), ') + '`fichiers_en_controle` (`factures-d-achat`, contrôle des fichiers de la pièce d’un achat ou d’un avoir fournisseur, `achats-et-stock.md:30`), `actions_traitees` (`caisse`, jeton unique de l’établissement, lu et écrit par l’action de chaque geste de la liste de `demandes-repetees.md`) et `sequences_documents` (`factures`).',
 'Chemins : `etablissement/services` suit le code existant (`Service`, et non `Prestation`) ; `app/Domain/LivreDePolice/**` est retiré, le domaine de `cahier/5` § 2.4 étant `Occasion` ; le code des clôtures et des caisses personnelles du domaine `Facturation` (`CloturerCaisseAction`, `FermerSaCaisseAction`, `ClotureCaissePersonnelle`, `CaissesDeLaSociete`…) est pris par `clotures-de-caisse` et `les-caisses`. Dans un domaine partagé (`Facturation`, `CaisseSecurisee`, `Catalogue`, `Achats`, `Stock`), une partie ne prend que les fichiers dont le nom porte ses mots ; seule `caisse-securisee` prend tout `CaisseSecurisee`, et les fichiers communs ne prennent plus de domaine entier ; `commun/documents-de-vente` ne garde que les séries, la numérotation, les mentions, les générateurs et les vues PDF des tickets, factures, avoirs, devis et reçus (`FacturePdf`, `AvoirPdf`, `DevisPdf`, `RecuPaiementPdf`, `resources/views/{factures,devis,avoirs,recus}/pdf.blade.php`, `resources/views/documents/pdf/**`) ; les PDF de clôture et du relevé des encaissements vont à `clotures-de-caisse` et `les-caisses`, la page de réponse du devis à `lien-du-devis`, le récapitulatif CSV du téléchargement à `telecharger-les-documents`. Point ouvert : `app/Domain/PaiementEnLigne/` et `app/Integrations/PaiementEnLigne/` ne sont pas dans `cahier/5` § 2.4 ; l’en-tête de `integrations-et-paiement-en-ligne.md` les nomme : à ajouter aux domaines que les lots ajoutent et aux intégrations de § 2.4 (recommandé), le plan les gardant en attendant.',
 'À faire dans `decoupage/societe.json` (ce groupe ne l’écrit pas) : ' + ('garder `*_create_declarations_prealables_table.php` et `*_create_pieces_declaration_prealable_table.php` dans `societe/stock-et-occasions`' if SOCIETE_GARDE_DECLARATIONS else 'ajouter `database/migrations/*_create_declarations_prealables_table.php` et `database/migrations/*_create_pieces_declaration_prealable_table.php` aux chemins de `societe/stock-et-occasions`, puis relancer le générateur de ce groupe, qui les retire alors de `etablissement/livre-de-police`') + ', et nommer `commun/livre-de-police` dans ses communs ; ' + ('' if STOCK_COMPTAGE_EXISTE else 'si `commun/stock-comptage-et-etat` (relecture du groupe de la société) se crée, le générateur de ce groupe-ci le nomme dans `etablissement/produits` ; ') + 'ajouter `commun/chantiers` aux communs de `societe/identite` ; ' + ('garder `*_create_changements_fin_exercice_table.php` dans `societe/parametres-fiscaux`, sa seule partie propriétaire' if SOCIETE_GARDE_FIN_EXERCICE else 'ajouter `*_create_changements_fin_exercice_table.php` à `societe/parametres-fiscaux`') + ' ; ' + ('garder `*_create_comptes_paiement_en_ligne_table.php` dans `societe/integrations`' if SOCIETE_GARDE_COMPTES else 'laisser `*_create_comptes_paiement_en_ligne_table.php` hors de `societe/integrations`') + ' ; ' + ('retirer `*_create_versements_prestataire_table.php` des chemins de `societe/banque`' if SOCIETE_GARDE_VERSEMENTS else 'laisser `*_create_versements_prestataire_table.php` hors de `societe/banque`') + ' ; ' + ('garder `*_create_preferences_tableau_de_bord_table.php` dans `societe/tableau-de-bord`' if SOCIETE_GARDE_PREFS else 'ajouter `*_create_preferences_tableau_de_bord_table.php` à `societe/tableau-de-bord`') + ' ; ' + ('`societe/integrations` gagne à nommer `commun/lien-de-paiement` (lien, passage, contestations et remboursements signalés, que montre l’espace de la société).' if L58_EXT else '`societe/integrations` et `societe/tableau-de-bord` gagnent à nommer `commun/lien-de-paiement` (`tableau-de-bord.md:58`, entrées de l’« À faire »).'),
]
if EXT_R:
    par_commun = collections.defaultdict(list)
    for i, c in EXT_R.items():
        par_commun[c].append(i)
    REMARQUES.append('Lignes de ce groupe qu’un autre groupe range dans un de ses fichiers communs (le groupe du cabinet, dans `decoupage/cabinet.json`) : '
                     + ' ; '.join(f'{plages(ids)} dans `{c}`, que nomment ' + ', '.join(f'`{x[len(E):]}`' for x in sorted(ext_lecteurs[c]))
                                  for c, ids in sorted(par_commun.items()))
                     + '. Ce fichier ne les liste plus, pour qu’aucune ligne ne soit rangée deux fois, et chaque partie d’ici qui les suivait nomme ce commun.'
                     + (' `tableau-de-bord.md:13` et `:14` quittent donc `commun/documents-de-vente`, que `tableau-de-bord` et `equipe-de-l-etablissement` ne nomment plus.' if A_FAIRE_EXT else '')
                     + (' `tableau-de-bord.md:58` quitte `commun/lien-de-paiement`, que `tableau-de-bord` ne nomme plus.' if L58_EXT else ''))
if IMPORTS:
    par_dest = collections.defaultdict(list)
    for i, c in IMPORTS.items():
        par_dest[c].append(i)
    REMARQUES.append('Lignes qu’un autre groupe range dans un fichier commun d’ici, en les listant dans ses propres `regles` (ce fichier ne les liste pas, et la taille estimée du commun les compte) : '
                     + ' ; '.join(f'{plages(ids)} (venues de ' + ', '.join(f'`{a}`' for a in sorted({part_r[i] for i in ids})) + f') dans `{c}`' for c, ids in sorted(par_dest.items()))
                     + ('. Les lignes de l’ancien `commun/calculs` viennent du groupe des autres espaces, qui fond ce commun dans `commun/calcul-des-ventes` : `vient_de` de celui-ci nomme `commun:calculs`, et chaque partie d’ici qui nommait `commun/calculs` nomme `commun/calcul-des-ventes`.' if CALCULS_FONDU else '.'))
if DOUBLE_AUTH:
    REMARQUES.append('`etablissement/paiement-en-ligne` nomme `commun/double-authentification` (groupe des autres espaces) : le code est redemandé pour connecter, reconnecter ou couper le compte Stripe d’un établissement (`connexion-et-securite.md:43`). Le compte bancaire d’un fournisseur (`:42`) est dans l’espace de la société, hors de ce groupe.')
grands = [x for x in IDS + CIDS if taille_p[x] > 20000 or nb_e[x] > 100]
REMARQUES.append('Tailles calculées (texte des lignes de règles seul) et écrans des plus grandes parties : '
                 + ' ; '.join(f'`{x}` {fr(taille_p[x])} caractères, {nb_e[x]} écrans' for x in sorted(grands, key=lambda k: -taille_p[k]))
                 + ' ; avec leurs sections d’écrans et de données, ces parties auront besoin des annexes `<partie>.ecrans.md` et `<partie>.donnees.md` prévues par les consignes.')

sortie = {
    'groupe': 'etablissement',
    'parties': [{k: p[k] for k in ('id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots')} for p in PARTIES],
    'parties_d_autres_espaces': AUTRES,
    'communs_proposes': [{k: c[k] for k in ('id', 'sujet', 'vient_de', 'paths', 'taille_estimee')} for c in COMMUNS],
    'ecrans': ecr,
    'regles': regles,
    'remarques': REMARQUES,
}
json.dump(sortie, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sortie', SORTIE)
print('parties', len(PARTIES), 'communs', len(COMMUNS), 'coupées', coupees)
print('écrans', len(ecr), 'règles', len(regles), 'paires niveau 0', len(paires_n0), 'dont base', paires_base)
print('attestations ailleurs', ATTESTATIONS_AILLEURS, 'lignes importées', len(IMPORTS), 'calculs fondu', CALCULS_FONDU, 'double auth', DOUBLE_AUTH, 'lignes prises par un autre groupe', len(EXT_R), sorted(set(EXT_R.values())), 'déclarations', SOCIETE_GARDE_DECLARATIONS, 'stock-comptage', STOCK_COMPTAGE_EXISTE, 'société garde comptes', SOCIETE_GARDE_COMPTES, 'fin exercice', SOCIETE_GARDE_FIN_EXERCICE, 'préférences', SOCIETE_GARDE_PREFS, 'versements', SOCIETE_GARDE_VERSEMENTS)
for c in COMMUNS:
    print(c['id'], c['taille_estimee'], c['vient_de'])
for x in IDS:
    print(x, taille_p[x], nb_e[x])
