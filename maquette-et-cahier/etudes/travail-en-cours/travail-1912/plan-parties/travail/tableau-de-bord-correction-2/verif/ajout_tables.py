# Ajoute aux tables proposées les sources de l'« À faire » sans table (point ouvert 14) ; vérifie chaque extrait mot pour mot.
import json, sys
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
R = '/home/user/piliqiediteur/.claude/rules/'
F = B + 'sortie/etablissement/tableau-de-bord.tables-proposees.json'
d = json.load(open(F))
nouvelles = [
 {"table": "periodes_taxe_sejour", "partie_proprietaire": "etablissement/taxe-de-sejour", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:44",
  "extrait": "Les périodes de perception et les dates de reversement sont celles de la délibération (L. 2333-34, I), saisies dans les réglages de la taxe de séjour.",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL, clé composée (societe_id, etablissement_id) vers etablissements (societe_id, id) ON DELETE RESTRICT",
               "debut date NOT NULL", "fin date NOT NULL, CHECK (fin >= debut)", "date_reversement date NOT NULL (délibération)",
               "etat_etabli_le timestamptz (état établi : il ne change plus, hebergement-chantiers-location.md:46)", "reversement_note_le timestamptz (écrit par « Noter le reversement », dans la transaction de reversements_taxe_sejour)",
               "unique (etablissement_id, debut) ; unique (etablissement_id, id)", "index partiel periodes_taxe_sejour_a_suivre_idx (etablissement_id, fin) WHERE reversement_note_le IS NULL"],
  "raison": "Entrées « État de la taxe de séjour à établir avant le JJ/MM. » et « Reversement en retard depuis le JJ/MM » (tableau-de-bord.md:38) : aucune table ne garde les périodes, leur état établi ni le reversement noté ; la partie etablissement/taxe-de-sejour n'a aucune table dans le découpage. Essai T1 : 2 périodes lues sur l'index partiel, 2 tampons ; refus d'un établissement d'une autre société par la clé composée."},
 {"table": "reversements_taxe_sejour", "partie_proprietaire": "etablissement/taxe-de-sejour", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:47",
  "extrait": "« Noter le reversement » : montant, date, référence et bénéficiaire (commune ou intercommunalité)",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL, clé composée vers etablissements",
               "periode_taxe_sejour_id bigint NOT NULL, clé composée (etablissement_id, periode_taxe_sejour_id) vers periodes_taxe_sejour (etablissement_id, id), unique",
               "montant bigint NOT NULL CHECK (montant > 0), en centimes", "reverse_le date NOT NULL", "reference varchar(100) NOT NULL", "beneficiaire varchar(150) NOT NULL (commune ou intercommunalité)",
               "interet_retard bigint NOT NULL DEFAULT 0 CHECK (interet_retard >= 0), saisi à part (L. 2333-38)", "created_at timestamptz NOT NULL ; ajout seul"],
  "raison": "Le reversement noté arrête l'entrée « Reversement en retard » (tableau-de-bord.md:38) ; la lecture de l'« À faire » ne lit que periodes_taxe_sejour (T1), le reversement y étant marqué dans la même transaction."},
 {"table": "attestations_assurance", "partie_proprietaire": "etablissement/attestations-d-assurance", "niveau": "Société",
  "regle": "hebergement-chantiers-location.md:92",
  "extrait": "La société dépose ses attestations d'assurance (assureur, numéro du contrat, période de validité, activités couvertes, couverture géographique, PDF)",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL, clé vers societes ON DELETE RESTRICT", "assureur varchar(150) NOT NULL", "numero_contrat varchar(100) NOT NULL",
               "debut_validite date NOT NULL", "fin_validite date NOT NULL, CHECK (fin_validite >= debut_validite)", "activites_couvertes text NOT NULL", "couverture_geographique text NOT NULL",
               "fichier (chemin du PDF dans le stockage objet) NOT NULL", "unique (societe_id, id)"],
  "raison": "Entrée « L'attestation d'assurance de l'établissement finit le JJ/MM. » (tableau-de-bord.md:40) ; la partie etablissement/attestations-d-assurance n'a aucune table dans le découpage. Essai T2 : attestation lue par sa clé (societe_id, id) ; refus d'une fin avant le début."},
 {"table": "attestations_assurance_etablissements", "partie_proprietaire": "etablissement/attestations-d-assurance", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:92",
  "extrait": "chaque établissement « Chantiers » désigne celles qui le couvrent, et son panneau ne montre que l'attestation qui le couvre",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL, clé composée (societe_id, etablissement_id) vers etablissements",
               "attestation_assurance_id bigint NOT NULL, clé composée (societe_id, attestation_assurance_id) vers attestations_assurance (societe_id, id)",
               "unique (etablissement_id, attestation_assurance_id)"],
  "raison": "L'entrée ne parle que de l'attestation qui couvre l'établissement, « sans rien dire des autres établissements » (tableau-de-bord.md:40). Essai T2 : 8 désignations lues par l'unicité, puis chaque attestation par sa clé (27 tampons, 48 000 désignations dans la base) ; refus d'une attestation d'une autre société par la clé composée."},
 {"table": "contrats_location", "partie_proprietaire": "etablissement/contrats-de-location", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:113",
  "extrait": "Le contrat porte l'objet loué, la durée, le prix, la périodicité des loyers, le dépôt et les conditions de restitution",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL, clé composée vers etablissements",
               "numero varchar(30) NOT NULL (série « CTR »), unique (etablissement_id, numero)", "client_id bigint NOT NULL, clé composée (etablissement_id, client_id) vers clients",
               "signe_le date NOT NULL", "clos_le date, CHECK (clos_le IS NULL OR clos_le >= signe_le)", "objet, durée, prix, périodicité, conditions de restitution : colonnes que fixe la partie", "unique (etablissement_id, id)"],
  "raison": "Entrée « Dépôt de garantie à rendre : contrat clos le JJ/MM. » (tableau-de-bord.md:41) ; la partie etablissement/contrats-de-location n'a aucune table dans le découpage. Essai T3b : le contrat de chaque dépôt à rendre lu par sa clé."},
 {"table": "depots_garantie", "partie_proprietaire": "etablissement/contrats-de-location", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:102",
  "extrait": "Dépôts de garantie (établissement « Location ») : reçus et rendus, ni vente ni paiement d'une facture",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL",
               "contrat_location_id bigint NOT NULL, clé composée (etablissement_id, contrat_location_id) vers contrats_location (etablissement_id, id)",
               "montant_recu bigint NOT NULL, montant_rendu bigint NOT NULL DEFAULT 0, montant_garde bigint NOT NULL DEFAULT 0 : CHECK (montant_recu > 0 AND montant_rendu >= 0 AND montant_garde >= 0 AND montant_rendu + montant_garde <= montant_recu), en centimes",
               "solde_le timestamptz : CHECK ((solde_le IS NULL) = (montant_rendu + montant_garde < montant_recu))",
               "contrat_clos_le date, copiée par la clôture du contrat dans sa transaction",
               "index partiel depots_garantie_a_rendre_idx (etablissement_id, contrat_clos_le) WHERE solde_le IS NULL AND contrat_clos_le IS NOT NULL"],
  "raison": "Même entrée (tableau-de-bord.md:41), « jusqu'à ce que le dépôt soit rendu ou gardé en entier » ; le dépôt désigne son contrat (paiements-et-avoirs.md:83). Essai T3b : 19 dépôts lus sur l'index partiel, chaque contrat par sa clé, 77 tampons ; lus par les dépôts ouverts puis joints aux contrats, la base relit les 19 499 contrats de l'établissement (T3, à éviter). Refus : rendu et gardé au-delà du reçu, soldé sans date, contrat d'un autre établissement."},
 {"table": "preparations_modele_repete", "partie_proprietaire": "etablissement/factures", "niveau": "Établissement",
  "regle": "tableau-de-bord.md:22",
  "extrait": "chaque modèle répété qui n'a pas pu préparer son brouillon, « Modèle répété à revoir », avec sa raison",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL", "modele_repete_id bigint NOT NULL, clé composée (etablissement_id, modele_repete_id) vers modeles_repetes",
               "date_prevue date NOT NULL", "issue varchar(10) NOT NULL CHECK IN ('preparee', 'a_revoir')", "raison text : CHECK ((issue = 'a_revoir') = (raison IS NOT NULL))",
               "revue_le timestamptz (modèle modifié après l'échec)", "unique (etablissement_id, modele_repete_id, date_prevue)",
               "index partiel preparations_modele_repete_a_revoir_idx (etablissement_id, date_prevue) WHERE issue = 'a_revoir' AND revue_le IS NULL"],
  "raison": "Entrée « Modèle répété à revoir » ; etablissement/factures propose déjà modeles_repetes, lignes_modele_repete et preparations_modele_repete (son point ouvert 1, documents-de-vente.md:116–120) : ici, les colonnes et l'index que lit l'« À faire ». Essai T4 : 50 lignes lues sur l'index partiel, 51 tampons, sur 72 000 préparations ; refus d'un modèle à revoir sans raison."},
 {"table": "contrats_depot", "partie_proprietaire": "etablissement/livre-de-police", "niveau": "Établissement",
  "regle": "livre-de-police-et-occasion.md:82",
  "extrait": "somme nette due au déposant, en montant ou en pourcentage du prix de vente",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL",
               "rachat_id bigint NOT NULL, clé composée (etablissement_id, rachat_id) vers rachats, unique (inscription de nature « Dépôt »)", "numero_ordre bigint NOT NULL (numéro d'ordre du livre)",
               "prix_vente_convenu_ttc bigint NOT NULL, prix_minimum_ttc bigint : CHECK (prix_vente_convenu_ttc > 0 AND (prix_minimum_ttc IS NULL OR prix_minimum_ttc BETWEEN 0 AND prix_vente_convenu_ttc))",
               "somme_due_montant bigint, somme_due_pourcentage numeric(5,2) : CHECK ((somme_due_montant IS NULL) <> (somme_due_pourcentage IS NULL))",
               "date_fin date NOT NULL", "a_la_fin varchar(10) NOT NULL DEFAULT 'rendre' CHECK IN ('rendre', 'baisser', 'revient')", "clos_le timestamptz (vendu, rendu ou revenu à l'établissement)",
               "index partiel contrats_depot_a_echeance_idx (etablissement_id, date_fin) WHERE clos_le IS NULL"],
  "raison": "Entrée « Dépôt n° [numéro d'ordre] arrivé à échéance » à la date de fin (livre-de-police-et-occasion.md:87) : rachats (cahier/2) n'a ni la nature « Dépôt » ni le contrat de dépôt ; la somme due au déposant se lit sur la facture d'achat « Créée par le dépôt-vente » (:84). Essai T5 : 50 lignes lues sur l'index partiel, 43 tampons, sur 20 000 contrats ; refus d'un montant et d'un pourcentage dus ensemble."},
 {"table": "rachats", "partie_proprietaire": "etablissement/livre-de-police", "niveau": "Établissement", "colonne_seule": True,
  "regle": "livre-de-police-et-occasion.md:82",
  "extrait": "Le dépôt se reçoit par une inscription de nature « Dépôt »",
  "colonnes": ["nature varchar(10) NOT NULL DEFAULT 'rachat' CHECK IN ('rachat', 'depot')"],
  "raison": "rachats (cahier/2) n'a pas de nature : un dépôt ne s'y distingue pas d'un rachat, et contrats_depot ne peut viser que les inscriptions « Dépôt »."},
 {"table": "oppositions_retenue", "partie_proprietaire": "etablissement/chantiers", "niveau": "Établissement",
  "regle": "hebergement-chantiers-location.md:99",
  "extrait": "« Noter une opposition » : date de sa notification, avant l'échéance, motif (inexécution des obligations de l'entreprise), lettre en fichier",
  "colonnes": ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL",
               "facture_id bigint NOT NULL, clé composée (etablissement_id, facture_id) vers factures (facture de situation qui porte la retenue)",
               "notifiee_le date NOT NULL (avant l'échéance de la retenue : contrôlé par l'action, l'échéance étant sur le chantier)", "motif text NOT NULL", "fichier (chemin de la lettre) NOT NULL",
               "levee_le timestamptz", "index partiel (etablissement_id, facture_id) WHERE levee_le IS NULL"],
  "raison": "Entrée « Retenue de garantie échue : à encaisser. », « jamais […] sous une opposition notée » (tableau-de-bord.md:39) : la partie etablissement/chantiers n'a aucune table dans le découpage. L'« À faire » lit totaux_a_encaisser, nature retenue (B14) : noter ou lever une opposition retire ou remet la retenue dans ce total, dans la transaction du geste ; la table n'est donc pas lue ici (non essayée)."},
]
noms = {x['table'] + ('.' + x['colonnes'][0].split()[0] if x.get('colonne_seule') else '') for x in d}
for n in nouvelles:
    cle = n['table'] + ('.' + n['colonnes'][0].split()[0] if n.get('colonne_seule') else '')
    if cle not in noms:
        d.append(n)
# vérification de toutes les entrées
p = json.load(open(B + 'donnees/parties.json'))
ps = p['parties'] if isinstance(p, dict) and 'parties' in p else p
ids = {x['id'] for x in (ps if isinstance(ps, list) else ps.values()) if isinstance(x, dict) and 'id' in x}
ok = True
for x in d:
    f, l = x['regle'].rsplit(':', 1)
    ligne = open(R + f).read().split('\n')[int(l) - 1]
    if x['extrait'] not in ligne:
        print('EXTRAIT ABSENT', x['table'], x['regle']); ok = False
    if x['partie_proprietaire'] not in ids:
        print('PARTIE INCONNUE', x['table'], x['partie_proprietaire']); ok = False
    for k in ('table', 'partie_proprietaire', 'niveau', 'regle', 'extrait', 'colonnes', 'raison'):
        if k not in x: print('CLE MANQUANTE', x['table'], k); ok = False
print(len(d), 'entrées ;', 'toutes vérifiées' if ok else 'ERREURS')
if ok and '--ecrire' in sys.argv:
    json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
    print('écrit')
