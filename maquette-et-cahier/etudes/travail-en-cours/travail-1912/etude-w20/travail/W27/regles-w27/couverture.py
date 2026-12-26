# Lignes du relevé laissées telles quelles, rangées par raison (W27).
EN_TETE = "chemins ou titre du fichier, sans règle"
CAISSE_ACTIVE = "règle du comptoir (caisse personnelle, panier, tables, ticket) : elle ne vaut que là où la caisse est active, ce que dit la règle nouvelle, sans la réécrire"
COUCHE_LEGALE = "couche légale (registre, clôtures, ticket Z, grands totaux, attestation, e-reporting), gardée dans tout établissement avec ou sans caisse"
TICKET_EXISTANT = "parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme"
FACTURE_AUSSI = "vaut aussi pour une facture : rien ne dépend de la caisse au comptoir"
ESPECES = "plafonds et règles des espèces, qui valent pour tout paiement, à la caisse ou « Hors des caisses »"
JE_VENDS = "« Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets"
TABLES_BASE = "parle des tables de la base, pas des tables d'un restaurant"
COMPTA = "comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout"
DEPOTS = "dépôt de garantie ou taxe de séjour, hors chiffre d'affaires : leur règle ne dépend pas de la caisse ; sans caisse, leurs espèces vont « Hors des caisses »"
DETAXE = "détaxe : elle ne porte que sur des tickets, donc demande la caisse ; après la désactivation, le visa et le remboursement restent possibles (règle nouvelle)"
TRAVAIL = "organisation du travail ou outillage, sans règle métier sur la caisse"

GROUPES = {
 "abonnements-formules.md": [([39, 40], "factures comptées : les tickets ne comptent pas, une facture compte ; sans caisse, chaque vente est une facture comptée, ce que dit la règle nouvelle (question Q10)")],
 "abonnements.md": [([74], "la clôture du jour et le ticket Z ne se bloquent jamais : vrai avec ou sans caisse au comptoir")],
 "achats-et-stock.md": [([65], TICKET_EXISTANT), ([68], JE_VENDS)],
 "activites-et-limites.md": [([23, 26, 30, 33, 54], "activités « Restauration » et « Location » (« Sur place », dépôts) et limites : elles se vendent aussi en facture ; les discothèques et la billetterie restent hors de PILIQI")],
 "administration-de-l-editeur.md": [([18, 21, 30, 43, 88], "espace de l'éditeur, sans règle sur la caisse au comptoir"), ([64, 67], COUCHE_LEGALE), ([69], "statistiques de l'éditeur : les tickets s'y comptent là où il y en a"), ([78, 79, 80], "annonce d'une maintenance : le message de la caisse ne se montre que là où elle est active")],
 "cabinet-hors-des-etablissements.md": [([16, 17, 20, 23, 26, 27], "« Journées de caisse » et « Clôtures de caisse » que lit le cabinet lié : les clôtures du jour, qui existent partout")],
 "cabinets.md": [([60, 61, 64], "cases du partage avec le cabinet : la case des clôtures lit les clôtures du jour, qui existent partout ; la vente n'est jamais ouverte au cabinet")],
 "caisse-et-clotures.md": [([7, 8, 10], EN_TETE), ([19, 23, 25, 26, 27, 28, 29, 30, 32, 33, 34, 40, 41, 42, 43, 44, 45, 46, 99, 100, 101, 102, 103, 104, 105], CAISSE_ACTIVE), ([36, 48, 56, 58, 59, 62, 65, 67, 72, 74, 75, 76, 78, 79, 81, 82, 87, 95, 117, 120], COUCHE_LEGALE), ([112], "pas de mode d'entraînement : inchangé")],
 "catalogue.md": [([35], "« Proposé à la caisse » retire aussi le service des factures : le nom de la case reste"), ([40, 43], "« Sur place » et « À emporter » se choisissent aussi sur une facture"), ([50, 52, 83], FACTURE_AUSSI), ([61, 64, 65], TICKET_EXISTANT)],
 "charges-et-tva.md": [([80], DEPOTS)],
 "comptabilite-cloture-banque-et-tresorerie.md": [([21, 28, 40, 43, 59], COMPTA), ([49, 50], "« les espèces des caisses » de la trésorerie se lit comme le solde du compte 530 de l'établissement, espèces « Hors des caisses » comprises (à vérifier au lot de la trésorerie)")],
 "comptabilite.md": [([17, 20, 39, 40, 43, 44, 45, 53, 56, 59, 60, 62, 64, 67], COMPTA)],
 "comptes-et-equipe.md": [([32, 54, 92], JE_VENDS), ([34, 35, 38, 39, 50], "autorisations de vente et caisse personnelle : la caisse personnelle n'existe que là où la caisse est active (règle nouvelle et l. 33 changée)"), ([103, 106], "transmission de la propriété : attendre la fermeture de caisses personnelles qui n'existent pas ne bloque rien")],
 "conservation-et-effacements.md": [([5, 6, 10, 14, 50], "conservation de dix ans et retrait d'un ticket Z : inchangés")],
 "declaration-de-tva.md": [([55, 58, 63, 70], COMPTA)],
 "demandes-repetees.md": [([15, 16, 22], "jetons de la détaxe, de la mise en attente et du comptage : gestes de la caisse active ; le jeton de l'activation est ajouté l. 14")],
 "demonstration.md": [([18, 26], "démonstration : la ligne ajoutée en fin de fichier dit l'établissement sans caisse")],
 "developpement.md": [([19, 22, 30], TABLES_BASE)],
 "documents-de-vente.md": [([5, 6, 7, 8], EN_TETE), ([31, 43, 67, 68, 75, 99, 122, 123, 124, 125, 127, 135, 136], TICKET_EXISTANT), ([33, 101, 109], COUCHE_LEGALE), ([40, 53, 60, 63, 95, 96, 133, 134, 137, 139], FACTURE_AUSSI), ([117], TABLES_BASE)],
 "donnees-personnelles.md": [([33], TICKET_EXISTANT)],
 "ecrans.md": [([30, 31], "perte de la connexion hors de la caisse et retour après un formulaire : inchangés")],
 "emails-audit-fichiers.md": [([24], TICKET_EXISTANT), ([52, 56], COUCHE_LEGALE), ([64, 65], "livres du micro-entrepreneur : les espèces s'y distinguent, caisse ou non")],
 "equipe-du-cabinet.md": [([44, 63], "le dossier ne donne jamais la caisse de l'établissement de facturation, qui n'en a pas (W28 peut alléger le texte)")],
 "facture-electronique.md": [([56, 87, 89, 92, 95, 96], "e-reporting : « Sur place » et dépôts de garantie y suivent leur règle, et la journée existe partout")],
 "guichet-unique-oss.md": [([46], FACTURE_AUSSI)],
 "hebergement-chantiers-location.md": [([8, 9, 12, 13], EN_TETE), ([31, 40, 46, 54, 56, 58, 61], "séjour et taxe de séjour : le séjour se facture aussi en facture, sa consommation se note depuis sa page (l. 55 changée)"), ([102, 104, 107], DEPOTS)],
 "inscription-et-verification.md": [([77], "code d'activité : inchangé")],
 "integrations-et-paiement-en-ligne.md": [([12, 16, 34, 39, 46], "paiement en ligne d'une facture : ne dépend pas de la caisse au comptoir")],
 "isolation-cabinets.md": [([23, 25], "clôtures du jour lues par le cabinet lié : elles existent partout"), ([29, 40, 49], TABLES_BASE)],
 "isolation-espace-de-la-societe.md": [([26, 51], "« espèces des caisses » : solde du compte 530, voir la trésorerie"), ([40, 53], COMPTA)],
 "isolation-et-lectures.md": [([21, 44, 56], TABLES_BASE), ([27], TICKET_EXISTANT), ([63], DETAXE), ([64, 67], "« Les caisses » et caisses ouvertes : seulement là où la caisse est ou a été active")],
 "livre-de-police-et-occasion.md": [([31, 37, 38, 42], "livre de police : l'inscription ne dépend pas de la caisse"), ([50, 51, 53, 54], ESPECES)],
 "lois-a-relire.md": [([46, 48, 64, 74, 76, 78, 80], "lois déjà listées (Corse, détaxe, caisse sécurisée) : W27-1 s'ajoute en fin de fichier")],
 "nouveau-piliqi.md": [([25, 31, 40], TRAVAIL)],
 "organisation-du-travail.md": [([20, 53, 54], TRAVAIL)],
 "outillage.md": [([35, 40, 43, 46, 49, 54, 63, 68, 76], "outillage, journée et horloge du registre : la couche légale existe partout")],
 "paiements-et-avoirs.md": [([16, 18, 21, 22, 23, 31, 33, 34, 43, 59, 60, 61, 67, 71], "modes, dates et imputation des paiements et des avoirs : ils valent à la caisse comme sur une facture ; bons d'avoir et tickets seulement là où il y en a"), ([25, 26, 27, 28], ESPECES), ([45], TICKET_EXISTANT), ([81, 86, 87], DEPOTS)],
 "prix-et-tva-des-achats.md": [([22], "paiement d'un achat, jamais en espèces : inchangé")],
 "prix-et-tva.md": [([41, 42, 66, 75, 99, 132, 136, 142, 146], FACTURE_AUSSI), ([50, 51, 53, 54, 55, 58, 59, 62, 125], "« Sur place » et « À emporter » se choisissent aussi sur une facture"), ([69, 70], JE_VENDS)],
 "production-comptable-du-cabinet.md": [([19], TABLES_BASE)],
 "prorata-et-credit-de-tva.md": [([15], DEPOTS)],
 "regime-micro-et-reel.md": [([14, 15, 31], COMPTA)],
 "societe-et-etablissements.md": [([19], "clôtures et détaxe survivent à la suspension : vrai avec ou sans caisse"), ([56, 78, 80], COMPTA), ([103], JE_VENDS)],
 "tableau-de-bord.md": [([13, 33], JE_VENDS), ([14, 41, 65, 76], "chiffres du tableau de bord : ils lisent ventes, dépôts et avoirs, avec ou sans caisse"), ([15, 47], "relevé de caisse et remboursements : seulement là où la caisse est active, ou valables pour toute vente")],
 "tables-de-la-base.md": [([15, 16, 40, 45, 46, 47, 53, 62, 65, 99, 101, 108, 147, 161, 163, 165, 169, 172, 173, 182, 188, 191, 192, 203, 206, 207, 208], TABLES_BASE + " ; la fiche de la table des périodes de caisse s'écrit dans le fichier de sa partie (l. 14 : « Chaque table est décrite en entier dans le fichier de sa partie »)")],
 "territoires-et-ventes-hors-de-france.md": [([46, 76], FACTURE_AUSSI), ([89, 96, 99, 100, 101, 102, 103, 104, 105, 106, 108, 109, 110, 113], DETAXE)],
 "tva-exigible-et-regimes.md": [([19, 20, 79], COMPTA)],
 "vitesse-et-tables-de-totaux.md": [([15, 17, 18, 22, 25, 37, 38, 43, 52, 61, 74, 77, 84, 85, 89, 94, 96], TABLES_BASE + " ; les totaux comptent tickets et factures là où il y en a")],
}
