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

PARTIES = [
 dict(id=E+'tableau-de-bord', titre='Tableau de bord de l’établissement',
      boutons=[b('Tableau de bord', 'tout compte de l’établissement ; chacun n’y voit que ce que ses autorisations ouvrent (`tableau-de-bord.md`).')],
      description='Page d’accueil du panneau de l’établissement (route `/app/{uuid}`) : tuiles, « À faire », graphiques et chiffres lus dans les tables de totaux, vue d’un vendeur limitée à ses propres ventes.',
      paths=chemins(['TableauDeBord'], ['TableauDeBord', 'Widget', 'AFaire'], ['preferences_tableau_de_bord'], ['app/Filament/App/**/Widgets/**']),
      communs=communs(), lots=['L29', 'L91', 'L92']),
 dict(id=E+'la-societe', titre='La société, vue depuis l’établissement',
      boutons=[b('La société', 'tout compte de l’établissement qui a cette entrée ; lecture de l’identité, du type et du régime de TVA de la société (`isolation-et-lectures.md`).')],
      description='Page `la-societe` du panneau : la société de l’établissement en lecture (identité, type, régime de TVA, territoire), sans rien des autres établissements.',
      paths=chemins(['Tenancy'], ['LaSociete'], []),
      communs=communs('commun/isolation-espace-de-la-societe'), lots=['L11', 'L10']),
 dict(id=E+'caisse', titre='Caisse',
      boutons=[b('Caisse', VEND + '.')],
      description='Vente au comptoir (route `caisse`) : panier, ticket, encaissement, ventes en attente, tables d’un établissement « Restauration », séjour et dépôts vendus à la caisse, déclinaisons et remise de fidélité, remise du ticket.',
      paths=chemins(['Facturation', 'CaisseSecurisee'], ['Caisse', 'Panier', 'Ticket'], ['paniers_caisse']),
      communs=communs(VENTE), lots=['L24', 'L30', 'L31', 'L33', 'L43', 'L94', 'L95', 'L96']),
 dict(id=E+'les-caisses', titre='Les caisses et Ma caisse',
      boutons=[b('Les caisses', 'qui voit les relevés de toute l’équipe, avec les caisses encore ouvertes (`caisse-et-clotures.md`, « Menus »).'),
               b('Ma caisse', 'qui tient une caisse sans voir les relevés de toute l’équipe : il n’y voit que sa caisse personnelle (`caisse-et-clotures.md`, « Menus »).'),
               {'libelle': 'Les caisses', 'sorte': 'entrée de menu',
                'comptes': 'Espace de la société (menu de la société dans la maquette) : le propriétaire et chaque administrateur, pour chaque établissement de sa portée où il voit les relevés de toute l’équipe (`caisse-et-clotures.md`, « Menus »).'}],
      description='Relevés des caisses personnelles (route `caisses`) : ouvrir, compter et fermer sa caisse ou celle d’un vendeur, espèces à part, « Hors des caisses » ; « Ma caisse » et « Les caisses » ouvrent les mêmes données, et la page « Les caisses » de l’espace de la société en est la vue de tous les établissements de la portée. Les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter » suivent aussi `caisse-et-clotures.md:37` à `:48` (« Clôture du jour »), rangé dans `etablissement/clotures-de-caisse`.',
      paths=chemins(['CaisseSecurisee'], ['CaissePersonnelle', 'Comptage'],
                    ['clotures_caisse_personnelles', 'clotures_caisse_personnelles_factures', 'clotures_caisse_personnelles_paiements', 'clotures_caisse_personnelles_rachats'],
                    ['app/Filament/Societe/**/*Caisse*']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/isolation-espace-de-la-societe'), lots=['L24']),
 dict(id=E+'reglages-de-la-caisse', titre='Réglages de la caisse',
      boutons=[b('Réglages de la caisse', 'les modifie qui a l’autorisation de modifier les réglages de la caisse ; vue en lecture seule pour les autres (`caisse-et-clotures.md`, « Réglages de la caisse »).')],
      description='Réglages de la caisse de l’établissement : moyens de paiement acceptés (les espèces toujours), fond de caisse.',
      paths=chemins(['CaisseSecurisee'], ['ReglagesCaisse', 'FondDeCaisse'], []),
      communs=communs('commun/demandes-repetees'), lots=['L24']),
 dict(id=E+'clotures-de-caisse', titre='Clôtures de caisse',
      boutons=[b('Clôtures de caisse', AUT + ' ; « Clôturer la journée » selon les autorisations (`caisse-et-clotures.md`, « Clôture du jour »).')],
      description='Clôtures du jour (ticket Z), du mois et de l’exercice (route `clotures`) : « Clôturer la journée », clôture automatique, fiche d’une clôture, grands totaux perpétuels, PDF du ticket Z et des clôtures CLM et CLE, fin d’exercice, clôtures finales à la fermeture.',
      paths=chemins(['CaisseSecurisee', 'Calendrier'], ['Cloture', 'TicketZ'], ['clotures_caisse', 'clotures_periodes', 'changements_fin_exercice'],
                    ['app/Console/Commands/*Caisse*', 'app/Console/Commands/*Cloture*']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/documents-de-vente'), lots=['L21', 'L26', 'L02']),
 dict(id=E+'clients', titre='Clients',
      boutons=[b('Clients', AUT + '.')],
      description='Fiches des clients de l’établissement (route `clients`) : création, recherche, import, crédit d’avoir, anonymisation et limitation, documents du client.',
      paths=chemins(['Contacts', 'Recherche'], ['Client'], ['clients', 'consultations_vies'], ['app/Integrations/Vies/**']),
      communs=communs('commun/demandes-repetees'), lots=['L13', 'L78', 'L96']),
 dict(id=E+'devis', titre='Devis',
      boutons=[b('Devis', VEND + ' ; lecture selon les autorisations.'),
               {'libelle': 'Lien du devis (réponse du client)', 'sorte': 'page publique',
                'comptes': 'Le client qui reçoit le lien du devis, sans compte (route publique `/devis/{jeton}`, cahier/5 § 2.5).'}],
      description='Devis de l’établissement (route `devis`) : création, envoi et lien, réponse du client par la page publique du lien, rétractation, devis de dépannage et signé hors de l’établissement, transformation en facture.',
      paths=chemins(['Facturation'], ['Devis', 'Retractation'], ['devis', 'lignes_devis', 'liens_des_devis', 'reponses_des_devis'],
                    ['resources/views/**/*devis*', 'app/Http/Controllers/**/*Devis*']),
      communs=communs(VENTE), lots=['L25', 'L97', 'L90']),
 dict(id=E+'factures', titre='Factures',
      boutons=[b('Factures', VEND + ' ; un vendeur ne voit que ses factures sans l’autorisation « voir celles de toute l’équipe » (`tableau-de-bord.md`).')],
      description='Factures et tickets faits hors de la caisse (route `factures`) : création, émission et encaissement, échéance, facture à un professionnel ou à une entité publique, factures répétées et « À émettre », ticket transformé en facture, bon de livraison, réservation non honorée, fiche d’une facture et ses envois.',
      paths=chemins(['Facturation'], ['Facture', 'ModeleRepete', 'BonDeLivraison'],
                    ['factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'visas_detaxe', 'annulations_bordereau_detaxe'],
                    ['resources/views/**/*facture*']),
      communs=communs(VENTE), lots=['L21', 'L98', 'L99', 'L22', 'L30', 'L32', 'L43', 'L45']),
 dict(id=E+'avoirs', titre='Avoirs',
      boutons=[b('Avoirs', VEND + '.')],
      description='Avoirs de l’établissement (route `avoirs`) : retours, avoir d’annulation, crédit d’avoir et bons d’avoir, remboursement noté.',
      paths=chemins(['Facturation'], ['Avoir', 'BonDAvoir'], ['avoirs', 'lignes_avoir', 'avoir_allocations']),
      communs=communs(VENTE), lots=['L23']),
 dict(id=E+'paiements', titre='Paiements',
      boutons=[b('Paiements', AUT + ' ; encaisser : un compte autorisé à vendre (`paiements-et-avoirs.md`, « Qui encaisse »).')],
      description='Paiements de l’établissement (route `paiements`) : modes de règlement, plafonds des espèces, acomptes, reçus, contre-passations, paiements notés hors de la caisse.',
      paths=chemins(['Facturation'], ['Paiement', 'ContrePassation'], ['paiements', 'paiement_allocations', 'recus_paiement', 'lignes_recu_paiement']),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente', 'commun/calculs', 'commun/versions-des-regles-fiscales'), lots=['L22']),
 dict(id=E+'e-reporting', titre='E-reporting',
      boutons=[b('E-reporting', AUT + '.')],
      description='E-reporting de l’établissement (route `e-reporting`) : journées transmises, fiche d’une journée, catégories et encaissements de services par taux.',
      paths=chemins([], ['EReporting', 'Ereporting'], [], ['app/Integrations/Pdp/**']),
      communs=communs('commun/versions-des-regles-fiscales', 'commun/calcul-des-ventes', 'commun/ventes-hors-de-france'), lots=['L41']),
 dict(id=E+'caisse-securisee', titre='Caisse sécurisée',
      boutons=[b('Caisse sécurisée', AUT + '.')],
      description='Registre signé et journal des événements de l’établissement (route `caisse-securisee`) : suites signées et chaînées, contrôle d’intégrité, archives fiscales, attestation de l’éditeur.',
      paths=chemins(['CaisseSecurisee'], ['Registre', 'Archive', 'Integrite'],
                    ['tetes_registre_fiscal', 'enregistrements_fiscaux', 'traces_evenements', 'archives_fiscales']),
      communs=communs('commun/versions-des-regles-fiscales'), lots=['L20', 'L26']),
 dict(id=E+'telecharger-les-documents', titre='Télécharger les documents',
      boutons=[b('Télécharger les documents', AUT + '.'),
               {'libelle': 'Télécharger les documents', 'sorte': 'entrée de menu',
                'comptes': 'Espace de la société (menu de la société dans la maquette) : propriétaire, administrateurs selon leur portée, expert-comptable déclaré selon ses partages.'},
               {'libelle': 'Télécharger les documents', 'sorte': 'entrée de menu',
                'comptes': 'Espace du cabinet (menu du cabinet dans la maquette) : propriétaire du cabinet et membres qui en ont le rôle, pour les clients qui l’accordent (`equipe-du-cabinet.md`).'}],
      description='Téléchargement des documents par période (route `telechargements`), une seule partie pour ses quatre vues (établissement, société, expert-comptable déclaré, cabinet) : choix des documents, préparation en file, lien valable 7 jours.',
      paths=chemins([], ['Telechargement'], ['telechargements_documents'], ['app/Filament/Societe/**/*Telechargement*', 'app/Filament/Cabinet/**/*Telechargement*']),
      communs=communs('commun/isolation-espace-de-la-societe', 'commun/isolation-cabinets'), lots=['L28', 'L105']),
 dict(id=E+'chantiers', titre='Chantiers',
      boutons=[b('Chantiers', 'établissement qui a coché « Chantiers » ; ' + AUT + '.')],
      description='Chantiers de l’établissement « Chantiers » : fiche du chantier, situations et facture de solde, mention de certification, avenant, réception et opposition.',
      paths=chemins(['Facturation'], ['Chantier', 'Situation', 'Avenant', 'Certification'], ['chantiers']),
      communs=communs(VENTE), lots=['L32']),
 dict(id=E+'retenues-a-encaisser', titre='Retenues à encaisser',
      boutons=[b('Retenues à encaisser', 'établissement qui a coché « Chantiers » ; encaisser : un compte autorisé à encaisser.')],
      description='Retenues de garantie des situations, échues ou non, sous opposition ou consignées, et leur encaissement. Suit aussi le calcul et l’impression de la retenue, la réception et l’opposition (`hebergement-chantiers-location.md:69`, `:75`, `:76` et `:96` à `:100`), rangés dans `etablissement/chantiers`.',
      paths=chemins(['Facturation'], ['Retenue'], ['retenues_garantie']),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente', 'commun/calculs'), lots=['L32']),
 dict(id=E+'attestations-d-assurance', titre='Attestations d’assurance',
      boutons=[b('Attestations d’assurance', 'établissement qui a coché « Chantiers » : il ne voit que l’attestation qui le couvre.')],
      description='Attestation d’assurance décennale qui couvre l’établissement, jointe aux devis et aux factures de travaux soumis à l’assurance décennale ; la société la dépose dans son identité (écrans de l’identité de la société, même donnée).',
      paths=chemins(['Facturation'], ['AttestationAssurance'], []),
      communs=communs('commun/documents-de-vente', 'commun/isolation-espace-de-la-societe'), lots=['L32']),
 dict(id=E+'taxe-de-sejour', titre='Taxe de séjour',
      boutons=[b('Taxe de séjour', 'établissement qui a coché « Hébergement » ; saisir les tarifs et reverser : selon les autorisations (`comptes-et-equipe.md`).')],
      description='Taxe de séjour d’un établissement « Hébergement » : hébergements et prestations, tarifs, taxes additionnelles, état de chaque période et reversement, régime au forfait.',
      paths=chemins(['Facturation'], ['TaxeDeSejour', 'Hebergement'], ['tarifs_taxe_sejour', 'taxes_sejour', 'etats_taxe_sejour']),
      communs=communs(VENTE), lots=['L31']),
 dict(id=E+'sejours-en-cours', titre='Séjours en cours',
      boutons=[b('Séjours en cours', 'établissement qui a coché « Hébergement » ; ' + VEND + '.')],
      description='Séjours ouverts d’un établissement « Hébergement » : ouvrir un séjour, mettre sur la chambre, note provisoire, facturer le séjour. La taxe de séjour de chaque nuitée suit `etablissement/taxe-de-sejour` (`hebergement-chantiers-location.md:24` à `:52`).',
      paths=chemins(['Facturation'], ['Sejour'], []),
      communs=communs(VENTE), lots=['L31']),
 dict(id=E+'contrats-de-location', titre='Contrats de location',
      boutons=[b('Contrats de location', 'établissement qui a coché « Location » ; ' + AUT + '.')],
      description='Contrats de location d’un établissement « Location » : contrat et son PDF, loyers préparés en brouillon, dépôts de garantie reçus, gardés ou rendus, reçu d’indemnité.',
      paths=chemins(['Facturation'], ['Location', 'DepotGarantie'], ['depots_garantie']),
      communs=communs(VENTE), lots=['L33']),
 dict(id=E+'produits', titre='Produits',
      boutons=[b('Produits', AUT + '.')],
      description='Produits de l’établissement (route `produits`) : fiches, stock, déclinaisons, articles fabriqués, fiches de stock (comptage, casse).',
      paths=chemins(['Catalogue', 'Stock'], ['Produit', 'Stock', 'Declinaison'],
                    ['produits', 'categories_produits', 'unites_produits', 'mouvements_stock', 'fiches_stock', 'lignes_fiche_stock', 'pieces_fiche_stock', 'totaux_ajustements_stock_jour']),
      communs=communs('commun/demandes-repetees', 'commun/calcul-des-ventes', 'commun/calculs'), lots=['L17', 'L78', 'L96']),
 dict(id=E+'services', titre='Services',
      boutons=[b('Services', AUT + '.')],
      description='Services de l’établissement (route `services`) : fiches, prix de référence, taux, import.',
      paths=chemins(['Catalogue'], ['Prestation'], ['services']),
      communs=communs('commun/demandes-repetees', 'commun/calcul-des-ventes'), lots=['L15']),
 dict(id=E+'factures-d-achat', titre='Factures d’achat',
      boutons=[b('Factures d’achat', AUT + '.')],
      description='Factures d’achat de l’établissement (route `factures-achat`), avec ses sous-onglets (dont « Reçues ») : saisie, validation qui crée les produits suivis en stock, frais d’approche, pièces.',
      paths=chemins(['Achats', 'Stock'], ['Achat', 'FactureAchat'], ['factures_achat', 'lignes_achat', 'taux_factures_achat', 'pieces_fournisseur', 'frais_approche_achat']),
      communs=communs('commun/demandes-repetees', 'commun/calculs', 'commun/versions-des-regles-fiscales'), lots=['L17', 'L40', 'L79']),
 dict(id=E+'commandes-aux-fournisseurs', titre='Commandes aux fournisseurs',
      boutons=[{'libelle': 'Commandes', 'sorte': 'page hors menu',
                'comptes': 'Bouton de la page « Factures d’achat » (`boutons-par-ecran.tsv`) ; ' + AUT + '.'}],
      description='Commandes aux fournisseurs (série « BC ») : nouvelle commande, proposition depuis le stock bas, commande reprise dans une facture d’achat.',
      paths=chemins(['Achats'], ['Commande'], ['commandes_fournisseur', 'lignes_commande_fournisseur']),
      communs=communs('commun/demandes-repetees'), lots=['L93']),
 dict(id=E+'avoirs-fournisseur', titre='Avoirs fournisseur',
      boutons=[b('Avoirs fournisseur', AUT + '.')],
      description='Avoirs reçus des fournisseurs (route `avoirs-fournisseur`) et modification d’un achat.',
      paths=chemins(['Achats'], ['AvoirFournisseur'], ['avoirs_fournisseur', 'lignes_avoir_fournisseur', 'taux_avoirs_fournisseur']),
      communs=communs('commun/demandes-repetees', 'commun/calculs'), lots=['L18']),
 dict(id=E+'inventaire-d-ouverture', titre='Inventaire d’ouverture',
      boutons=[b('Inventaire d’ouverture', AUT + '.')],
      description='Inventaire d’ouverture de l’établissement (route `inventaire-ouverture`) : saisie ou import, application qui crée les produits suivis en stock.',
      paths=chemins(['Stock'], ['Inventaire'], ['inventaires_ouverture', 'lignes_inventaire_ouverture', 'imports_fichiers', 'lignes_import_fichier']),
      communs=communs('commun/demandes-repetees', 'commun/calculs'), lots=['L19']),
 dict(id=E+'livre-de-police', titre='Livre de police',
      boutons=[b('Livre de police', 'établissement qui tient un livre de police ; lecture du livre et rachats selon les autorisations (`livre-de-police-et-occasion.md`, « Lecture du livre »).')],
      description='Livre de police de l’établissement (route `livre-de-police`) : déclaration préalable, rachats et bons de rachat, numéro d’ordre, dépôt-vente, consultations et présentation du livre, registre des métaux précieux.',
      paths=chemins(['LivreDePolice', 'Occasion'], ['Rachat', 'LivreDePolice', 'Deposant', 'DepotVente', 'Occasion'],
                    ['livres_police', 'rachats', 'objets_rachetes', 'mentions_rachat', 'pieces_rachat', 'declarations_prealables', 'pieces_declaration_prealable', 'presentations_livre']),
      communs=communs('commun/demandes-repetees', 'commun/tva-sur-la-marge', 'commun/calcul-des-ventes', 'commun/calculs'), lots=['L42', 'L43', 'L44', 'L106']),
 dict(id=E+'equipe-de-l-etablissement', titre='Équipe de l’établissement',
      boutons=[b('Équipe de l’établissement', 'propriétaire, responsable et administrateur selon sa portée et ses autorisations (`comptes-et-equipe.md`).')],
      description='Comptes de l’établissement (route `equipe`) : vendeurs et observateurs, leurs autorisations, accès redonné, identifiant montré selon les règles.',
      paths=chemins(['Authorization'], ['Equipe', 'Affectation', 'Autorisation'], ['affectations', 'autorisations_affectations']),
      communs=communs('commun/demandes-repetees'), lots=['L04', 'L12']),
 dict(id=E+'postes-reconnus', titre='Postes reconnus',
      boutons=[b('Postes reconnus', 'propriétaire, responsable de l’établissement et administrateur autorisé à nommer et retirer les responsables (`connexion-et-securite.md`).')],
      description='Postes reconnus de l’établissement (route `postes-reconnus`) : reconnaître ce navigateur, retirer un poste et fermer ses sessions, retrait d’office après 13 mois.',
      paths=chemins(['Tenancy'], ['Poste'], ['postes_reconnus']),
      communs=communs(), lots=['L07']),
 dict(id=E+'factures-et-devis', titre='Réglages · Factures et devis',
      boutons=[b('Factures et devis', AUT + ' ; les autres le lisent (vue d’un observateur dans la maquette).')],
      description='Réglages des documents de l’établissement (route `reglages/factures-et-devis`) : délai de paiement et « Fin de mois », validité et conditions des devis, logo et aperçu du PDF, réglages d’un établissement « Chantiers ».',
      paths=chemins(['Facturation'], ['ReglagesFactures', 'Logo'], []),
      communs=communs('commun/documents-de-vente'), lots=['L21']),
 dict(id=E+'prix-de-vente', titre='Réglages · Prix de vente',
      boutons=[b('Prix de vente', AUT + '.')],
      description='Réglage des prix de vente de l’établissement (route `reglages/prix-de-vente`) : formules d’arrondi et essai, appliqués aux produits suivis en stock.',
      paths=chemins(['Catalogue'], ['PrixDeVente'], []),
      communs=communs('commun/calcul-des-ventes', 'commun/calculs'), lots=['L19']),
 dict(id=E+'relances', titre='Réglages · Relances',
      boutons=[b('Relances', AUT + '.')],
      description='Relances des factures impayées (route `reglages/relances`) : réglage des relances et envois.',
      paths=chemins(['Facturation'], ['Relance'], ['envois_documents']),
      communs=communs('commun/documents-de-vente'), lots=['L27', 'L22']),
 dict(id=E+'paiement-en-ligne', titre='Paiement en ligne',
      boutons=[b('Paiement en ligne', 'propriétaire (connecter, reconnecter ou couper le compte Stripe) et responsable en lecture (vue du responsable dans la maquette) (`integrations-et-paiement-en-ligne.md`).'),
               {'libelle': 'Lien de paiement', 'sorte': 'page publique',
                'comptes': 'Le client qui reçoit le lien de paiement d’une facture, sans compte ; puis la page de Stripe et le retour de Stripe (`integrations-et-paiement-en-ligne.md`).'}],
      description='Paiement d’une facture par un lien Stripe : compte Stripe de l’établissement ou de la société connecté par Stripe Connect, page publique du lien et ses traceurs, passage chez Stripe et retour, notifications, contestations, remboursements signalés, versements.',
      paths=['app/Integrations/PaiementEnLigne/**', 'app/Domain/PaiementEnLigne/**', 'app/Http/Controllers/PaiementEnLigne/**',
             'app/Filament/App/**/*PaiementEnLigne*', 'tests/**/*PaiementEnLigne*', 'tests/**/*LienDePaiement*']
            + mig('comptes_paiement_en_ligne', 'liens_paiement', 'paiements_en_ligne', 'versements_prestataire', 'remboursements_signales'),
      communs=communs('commun/demandes-repetees', 'commun/documents-de-vente'), lots=['L82', 'L22']),
]
IDS = [p['id'] for p in PARTIES]

COMMUNS = [
 dict(id='commun/calcul-des-ventes', sujet='Calcul des ventes : prix TTC et arrondis, TVA ligne par ligne, taux, remises, barème et seuil de revente à perte, éco-contribution et copie privée, débours, acomptes, autoliquidation ; suit chaque ticket, facture, avoir et devis de toutes les parties qui vendent.',
      paths=['app/Domain/Facturation/**', 'app/Domain/CaisseSecurisee/**', 'tests/Feature/Facturation/**',
             '**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Acompte}*', '**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Acompte}*/**']),
 dict(id='commun/ventes-hors-de-france', sujet='Ventes hors de France et territoires : natures des ventes hors de France, exportation et détaxe, livraisons intracommunautaires, ventes à distance, prestations à l’étranger, territoires (DOM, Guyane, Mayotte, Saint-Martin et sa TGCA, Saint-Barthélemy, Saint-Pierre-et-Miquelon) ; suit la caisse, les factures, les avoirs, les devis et l’e-reporting.',
      paths=['app/Domain/Facturation/**', 'app/Domain/CaisseSecurisee/**', 'tests/Feature/Facturation/**',
             '**/*{Territoire,Tgca,Export,Vies,Nature,Detaxe,VenteADistance,Collectivite}*', '**/*{Territoire,Tgca,Export,Vies,Nature,Detaxe,VenteADistance,Collectivite}*/**']),
 dict(id='commun/tva-sur-la-marge', sujet='TVA sur la marge des biens d’occasion : base et calcul objet par objet, dépôt-vente, option pour le régime général, globalisation et relevé de la marge globale ; suit la caisse, les factures, les avoirs, les devis et le livre de police.',
      paths=['app/Domain/Facturation/**', 'app/Domain/Occasion/**', 'tests/Feature/Facturation/**',
             '**/*{Marge,Occasion,DepotVente,Globalisation}*', '**/*{Marge,Occasion,DepotVente,Globalisation}*/**']),
 dict(id='commun/documents-de-vente', sujet='Documents de vente communs au ticket, à la facture, à l’avoir et au devis : client figé, numérotation et séries, date de la livraison ou de la prestation, identité imprimée, PDF et modèles, mentions de TVA, ligne sur la marge, Saint-Martin, émission et règlements imprimés, acomptes, autres lignes et notes, une ligne par produit, documents de la caisse sécurisée et remise du ticket.',
      paths=['app/Domain/Facturation/**', 'tests/Feature/Facturation/**', 'database/migrations/*_create_sequences_documents_table.php',
             'resources/views/**/*{pdf,facture,devis,avoir,ticket,recu}*', 'resources/views/**/*{pdf,facture,devis,avoir,ticket,recu}*/**',
             '**/*{Facture,Devis,Avoir,Ticket,Pdf,Mention,Document,Acompte,Sequence,Numerotation}*']),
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

R = {}  # ligne -> destination
def mettre(dest, ids):
    for i in ids:
        R[i] = dest

CC = 'caisse-et-clotures.md'
# caisse : réglages de la caisse, comptage, S075
mettre(E + 'reglages-de-la-caisse', plage(CC, 23, 26) + ['lois-a-relire.md:80'])
mettre(E + 'les-caisses', [f'{CC}:28'])
# caisses-et-clotures : relevés et menus vers « Les caisses », le reste aux clôtures
mettre(E + 'les-caisses', plage(CC, 83, 85) + ['tableau-de-bord.md:15'])
# caisse sécurisée : documents vers le commun des documents, fermeture vers les clôtures
mettre('commun/documents-de-vente', plage(CC, 97, 106))
mettre(E + 'clotures-de-caisse', plage(CC, 107, 110))
# paiements : S074 (titres-restaurant) va avec les règles de la caisse qu'elle cite
mettre(E + 'caisse', ['lois-a-relire.md:76'])
# chantiers
HCL = 'hebergement-chantiers-location.md'
mettre(E + 'attestations-d-assurance', plage(HCL, 91, 95) + ['lois-a-relire.md:106'])
mettre(E + 'retenues-a-encaisser', plage('paiements-et-avoirs.md', 77, 80))
# hébergement
mettre(E + 'sejours-en-cours', plage(HCL, 53, 59))
mettre(E + 'factures', plage(HCL, 60, 64))
# livre de police
mettre('commun/tva-sur-la-marge', plage('tva-sur-la-marge.md', 17, 45))
mettre('commun/calcul-des-ventes', ['prix-et-tva.md:143'])
# factures : blocs communs à plusieurs sortes de documents
DV = 'documents-de-vente.md'
mettre('commun/documents-de-vente', [f'{DV}:16'] + plage(DV, 17, 21) + plage(DV, 27, 43) + plage(DV, 74, 77) + plage(DV, 97, 114)
       + plage(DV, 131, 144) + ['comptes-et-equipe.md:92', 'lois-a-relire.md:68', 'lois-a-relire.md:69'])
mettre('commun/documents-de-vente', plage(DV, 22, 24))
# réglages des factures et devis : identité imprimée, PDF, mentions de TVA
mettre('commun/documents-de-vente', plage(DV, 52, 73) + plage(DV, 78, 96) + ['outillage.md:77'])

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
ec(E + 'paiement-en-ligne', [r'/N23\.3-page-publique-', r'/N23\.3-page-du-prestataire', r'/N23\.3-notice-savoir-plus', r'/E23\.6-menu-etablissement'],
   E + 'factures')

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
dests = collections.defaultdict(set)   # ancienne -> nouvelles
for i, d in dest_r.items():
    dests[part_r[i]].add(d)
for c, d in dest_e.items():
    dests[part_e[c]].add(d)
vient = collections.defaultdict(set)
for a, ds in dests.items():
    for d in ds:
        vient[d].add(a)
coupees = sorted(a for a, ds in dests.items() if len(ds) > 1)

regles = [{'id': l['id'], 'partie': dest_r[l['id']]} for l in lignes if l['partie_etude'] in coupees]
ecr = [{'chemin': e['chemin'], 'partie': dest_e[e['chemin']]} for e in ecrans if e['partie proposée'] in coupees]

for p in PARTIES:
    p['espace'] = 'etablissement'
    p['vient_de'] = sorted(vient.get(p['id'], []))
for c in COMMUNS:
    c['vient_de'] = sorted(vient.get(c['id'], []))
    c['taille_estimee'] = sum(len(l['texte']) + 1 for l in lignes if dest_r.get(l['id']) == c['id'])

json.dump({'dest_r': dest_r, 'dest_e': dest_e, 'coupees': coupees}, open(f'{P}/travail-correction-etablissement/calcul-origine.json', 'w', encoding='utf-8'), ensure_ascii=False)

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
]

REMARQUES = [
 'Méthode : chaque ancienne partie de l’établissement a une destination par défaut ; les écrans et les lignes qui en sortent sont nommés un à un ; `vient_de` est tiré de ces destinations, et toute ancienne partie qui a plus d’une destination a tous ses écrans et toutes ses lignes dans `ecrans` et `regles`, même ceux qui restent dans la partie par défaut.',
 '« Ma caisse » et « Les caisses » (panneau et espace de la société) ouvrent les mêmes données, les relevés des caisses personnelles (`caisse-et-clotures.md`, « Menus ») : une seule partie, `etablissement/les-caisses`, qui décrit les trois vues. La page « Les caisses » de l’espace de la société y est rangée : le groupe de la société la nomme comme un bouton qui l’ouvre.',
 'Le bloc « Clôture du jour » (`caisse-et-clotures.md:37` à `:48`) reste entier dans `etablissement/clotures-de-caisse`, ses sous-points avec lui ; les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter », sur les pages de `etablissement/les-caisses`, suivent ce bloc : la partie « Les caisses » le cite comme règle d’une autre partie, et seuls « Comptage de la caisse » (`:28`), « Menus » (`:83` à `:85`) et le relevé de caisse de chaque vendeur (`tableau-de-bord.md:15`) y sont rangés.',
 'Lignes titres d’un fichier entier (mère de tout le fichier, sans règle propre aux sous-points) : `caisse-et-clotures.md:16`, `documents-de-vente.md:16`, `paiements-et-avoirs.md:14`, `catalogue.md:18`, `tableau-de-bord.md:13`, `comptes-et-equipe.md:16`, `prix-et-tva.md:22`, et, dans ce fichier-là, `hebergement-chantiers-location.md:23` (« Hébergement ») et `:65` (« Chantiers ») : leurs sous-points vont dans plusieurs parties, ce que le contrôle « sous-puce dans une autre partie que sa ligne mère » signale : 116 paires pour les parties de ce fichier, dont 107 déjà séparées dans l’étude précédente et 9 nouvelles (sous `caisse-et-clotures.md:16`, `documents-de-vente.md:16`, `hebergement-chantiers-location.md:23` et `:65`), toutes sous une ligne de niveau 0. Ce n’est pas une ligne coupée de son bloc : chaque bloc (ligne de niveau 2 et ses sous-points) reste entier. Le script `appliquer_decoupage.py` a besoin d’une exception pour ces lignes de niveau 0.',
 'Fichiers communs proposés : `commun/calcul-des-ventes` et `commun/ventes-hors-de-france` (sans entrée de menu, suivis par la caisse, les factures, les avoirs, les devis, l’e-reporting) ; `commun/tva-sur-la-marge` (`tva-sur-la-marge.md:17` à `:45`, sorti du livre de police : la vente sur la marge se fait à la caisse, en facture, en avoir et en devis) ; `commun/documents-de-vente` (les blocs de `documents-de-vente.md` qui valent pour plusieurs sortes de documents, l’identité imprimée, le PDF et les mentions de TVA sortis de « Factures et devis », et le bloc « Documents » de `caisse-et-clotures.md:97` à `:106`, sorti de « Caisse sécurisée »). Les quatre restent sous 40 000 caractères (voir `taille_estimee`).',
 'Restent dans `etablissement/factures` les blocs propres à la facture : brouillon (`documents-de-vente.md:25` et `:26`), facture à un professionnel et à une entité publique (`:44` à `:51`), factures répétées (`:116` à `:121`), ticket transformé en facture (`:122` à `:128`), bon de livraison (`:130`), S030, et la réservation non honorée (`hebergement-chantiers-location.md:60` à `:64`, écran E8.3 de « Créer Facture », lot L99). L’échéance et son délai réglable (`documents-de-vente.md:22` à `:24`) vont dans `commun/documents-de-vente`, que lisent `etablissement/factures` (calcul à l’émission) et `etablissement/factures-et-devis` (réglage du délai, écrans F7.9) : la partie « Factures et devis » n’a ainsi que des écrans, ses règles étant toutes dans ce commun.',
 'Les règles des paiements et des avoirs (`paiements-et-avoirs.md`) restent dans `etablissement/paiements` et `etablissement/avoirs`, propriétaires de leurs tables : la caisse et les factures encaissent par leurs actions. Seule S074 (`lois-a-relire.md:76`, titres-restaurant) passe dans `etablissement/caisse`, avec les règles qu’elle cite (`caisse-et-clotures.md:19` à `:22`).',
 'Écrans déplacés hors de « Factures » vers `etablissement/paiement-en-ligne` : la page publique du lien de paiement (N23.3, dix états), la page de Stripe, la notice des traceurs et le menu « Paiement en ligne » (E23.6) ; les états de la fiche d’une facture (E23.1, N23.1, N23.13) restent dans `etablissement/factures`.',
 'Pages publiques gardées dans leur partie : la réponse du client à un devis (`/devis/{jeton}`) dans `etablissement/devis`, le lien de paiement dans `etablissement/paiement-en-ligne`. Le groupe du site public ne les reprend pas.',
 'Les écrans de dépôt des attestations d’assurance dans l’identité de la société (E8.7-identite-attestations, N8.10-attestations-d-assurance*, N8.10-deposer-une-attestation*, N8.10-etablissements-couverts, N8.10-apercu-pdf-attestation-assurance-deposee) montrent les mêmes données que `etablissement/attestations-d-assurance` : à ranger avec elle, comme sa vue de la société, par le groupe de la société, ou à y renvoyer.',
 'Les lignes `territoires-et-ventes-hors-de-france.md:70`, `:71` et `:114` à `:118` touchent aussi les écrans de la TVA de la société (N7.8, N7.9) : `societe/tva` liste `commun/ventes-hors-de-france` dans ses communs.',
 'Les tables des chantiers, des retenues, de la taxe de séjour et des contrats de location ne sont pas encore dans `cahier/2` : leurs noms viennent des lots L31, L32 et L33 (`cahier/5`) ; la table des contrats de location n’y est pas nommée, et l’attestation d’assurance n’a pas de table nommée (dépôt dans l’identité de la société).',
 'Les identifiants `societe/charges`, `societe/fournisseurs`, `societe/etablissements` et `societe/donnees-personnelles` de `parties_d_autres_espaces` sont ceux de l’étude précédente : à suivre si le groupe de la société les renomme.',
 'Restent dans `etablissement/caisse-securisee` : « Tout établissement a la caisse sécurisée » (`:17`), le journal des événements (`:86` à `:89`), l’attestation (`:113` à `:118`), le registre signé (`:120`) et S073.',
]

DOUTES_FICHIER = []

def fr(n):
    return f'{n:,}'.replace(',', '\u202f')
taille_p = collections.Counter()
for l in lignes:
    if l['id'] in dest_r:
        taille_p[dest_r[l['id']]] += len(l['texte']) + 1
nb_e = collections.Counter(dest_e.values())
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
json.dump(sortie, open(f'{P}/travail-correction-etablissement/sortie-origine.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('parties', len(PARTIES), 'communs', len(COMMUNS), 'coupées', coupees)
print('écrans', len(ecr), 'règles', len(regles))
for c in COMMUNS:
    print(c['id'], c['taille_estimee'], c['vient_de'])
