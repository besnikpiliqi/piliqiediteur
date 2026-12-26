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
