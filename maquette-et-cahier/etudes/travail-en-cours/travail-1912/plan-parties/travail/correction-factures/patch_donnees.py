"""Corrections de la relecture dans factures.donnees.md (F02, F03, F04, F05, F06, F10, F12, F17).
Chaque remplacement porte sur un texte exact présent une seule fois. Lancé par : python3 -I patch_donnees.py <fichier>
"""
import sys

chemin = sys.argv[1]
texte = open(chemin, encoding='utf-8').read()


def remplacer(avant, apres):
    global texte
    n = texte.count(avant)
    assert n == 1, f'{n} occurrence(s) de : {avant[:90]!r}'
    texte = texte.replace(avant, apres)


# En-tête : annexes et résultat de l'essai rejoué
remplacer(
    "`factures.donnees-2.md` (preuves, détaxe, tables de totaux, compte des factures)",
    "`factures.donnees-2.md` (preuves, détaxe, tables de totaux, fonctions de lecture hors portée)",
)
remplacer(
    "(toutes les instructions passent, 67 refus attendus, 29 égalités vérifiées, dont les huit requêtes d'`app:verifier-isolation`, plans relevés sous la sécurité des lignes)",
    "(toutes les instructions passent, 73 refus attendus, 74 égalités vérifiées, dont les requêtes d'`app:verifier-isolation`, plans relevés sous la sécurité des lignes, ceux des fonctions par `auto_explain`)",
)

# Niveau (F04)
remplacer(
    "- Niveau : toutes sont des tables d'un établissement (`BelongsToEtablissement`), hors `totaux_factures_jour` (proposée, ci-dessous dans `factures.donnees-2.md`), table de l'établissement ou de la société.",
    "- Niveau : toutes sont des tables d'un établissement (`BelongsToEtablissement`). Le compte des factures est une table de societe/fonctions-et-options (section 9, point 1).",
)

# uuid des tables de totaux (F10) et routage par l'uuid (F17)
remplacer(
    "les unicités `(etablissement_id, id)` et `(etablissement_id, uuid)` ;",
    "les unicités `(etablissement_id, id)` et `(etablissement_id, uuid)`, sauf les tables de totaux, sans `uuid` : aucun écran, adresse, geste, fichier ni message ne désigne une de leurs lignes (`tables-de-la-base.md:60`) ;",
)
remplacer(
    "seule désignation d'une ligne hors de la base. `created_at`",
    "seule désignation d'une ligne hors de la base : `getRouteKeyName()` rend `uuid`, `id` et chaque `*_id` sont dans `$hidden` (`tables-de-la-base.md:64`). `created_at`",
)

# Lectures hors de l'établissement actif (F02)
remplacer(
    "- Lectures hors de l'établissement actif : elles passent par la même politique de lecture, l'application ne mettant dans `piliqi.etablissements_lisibles` que les établissements que la lecture permise ouvre, et seulement les colonnes qu'elle nomme ; chaque fiche dit celles qui la concernent. Aucune ne s'ouvre depuis le panneau d'un établissement.",
    "- Lectures hors de l'établissement actif : celles de l'espace de la société, limitées aux établissements lisibles du compte, sont des requêtes ordinaires, filtrées par la société, sous la même politique de lecture, colonnes nommées seulement ; celles d'un cabinet lié (`isolation-cabinets.md:23`, `:31`, `:40`) passent par les fonctions de la base de `factures.donnees-2.md`, `SECURITY DEFINER`, qui filtrent elles-mêmes lignes et colonnes (`tables-de-la-base.md:137` à `:141`), jamais par une politique de plus pour `piliqi_app`. Chaque fiche dit celles qui la concernent. Aucune ne s'ouvre depuis le panneau d'un établissement.",
)

# factures : rang, nature, colonnes (F03, F06)
remplacer(
    "Rang 26 (après `clients`, `clotures_caisse`, `consultations_vies`, `devis`, `etablissements`, `users`).",
    "Rang 26 (après `clients`, `clotures_caisse`, `consultations_vies`, `devis`, `etablissements`, `users`) ; `lettres_mission` (rang 56) doit passer avant : rang à refaire (section 9, point 15).",
)
remplacer(
    "`factures_acompte_selon_client` ; `factures_acompte_d_un_devis` | nature du document ; un acompte naît d'un devis |",
    "`factures_acompte_selon_client` ; `factures_acompte_d_un_devis_ou_d_une_lettre` | nature du document ; un acompte naît d'un devis, ou d'une lettre de mission dans un cabinet |",
)
remplacer(
    "| facture_rectifiee_id | bigint | nul | `factures_rectifiee_autre` ; unique `(etablissement_id, facture_rectifiee_id)` | facture que celle-ci rectifie (procédure de régularisation) | action seule |\n",
    "| lettre_mission_id | bigint | nul | `factures_acompte_d_un_devis_ou_d_une_lettre` (un seul document d'origine) ; `factures_lettre_sur_un_acompte` | provision sur honoraires d'un établissement de cabinet : version signée de la lettre du dossier (`documents-de-vente.md:109`, `cabinets.md:101`), contrôlée par l'action (`paiements-et-avoirs.md:48`) ; FK `factures_lettre_mission_fk (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)` | action seule |\n"
    "| facture_rectifiee_id | bigint | nul | `factures_rectifiee_autre` ; unique `(etablissement_id, facture_rectifiee_id)` | facture que celle-ci rectifie (procédure de régularisation) | action seule |\n"
    "| facture_remplacee_id | bigint | nul | `factures_remplacee_autre` ; unique `factures_remplacee_unique (etablissement_id, facture_remplacee_id)` | facture annulée par un avoir que celle-ci remplace (E4 « Annuler et refaire », Y2), jamais comptée (`abonnements-formules.md:39`) ; FK `factures_remplacee_fk` | action seule |\n",
)
remplacer(
    "`(etablissement_id, numero)`, `(etablissement_id, facture_rectifiee_id)` ; FK établissement, client, devis, facture rectifiée, ticket transformé, consultation VIES, clôture (toutes `(etablissement_id, x)`), auteur `(societe_id, cree_par)`.",
    "`(etablissement_id, numero)`, `(etablissement_id, facture_rectifiee_id)`, `(etablissement_id, facture_remplacee_id)` ; FK établissement, client, devis, facture rectifiée, facture remplacée, ticket transformé, consultation VIES, clôture (toutes `(etablissement_id, x)`), auteur `(societe_id, cree_par)`, lettre de mission `(societe_id, lettre_mission_id)`.",
)

# Déclencheur du compte (F04)
remplacer(
    "  - `factures_compter_emission` (AFTER INSERT OR UPDATE OF numero, `SECURITY DEFINER`) : ajoute 1 au compte des factures du jour pour une `nature_document = 'facture'` (voir `totaux_factures_jour`).",
    "  - aucun déclencheur n'écrit le compte des factures : l'émission appelle `CompterFacture` de societe/fonctions-et-options (`factures.donnees-2.md`).",
)

# Index (F05, F06, F12)
remplacer(
    "- Index (chacun avec ce qui le justifie ; plans relevés sur 60 000 documents sous RLS) :",
    "- Index (chacun avec ce qui le justifie ; plans relevés sous RLS sur 60 000 brouillons, puis 100 000 documents émis) :",
)
remplacer(
    ": filtres Statut (hors « En retard »), Nature, Vendeur, et nombre des brouillons (tuile « À émettre ») ; les nombres",
    ": filtres Statut (hors « En retard » et « Brouillon »), Nature, Vendeur ; les nombres",
)
remplacer(
    "  - `factures_client_idx (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC)` : factures d'une fiche client et onglet « Mission » d'un dossier (`isolation-cabinets.md`) ;\n",
    "  - `factures_brouillons_idx (etablissement_id, created_at DESC, id DESC)` et `factures_brouillons_vendeur_idx (etablissement_id, cree_par, created_at DESC, id DESC)`, partiels `WHERE statut = 'brouillon'` (`tables-de-la-base.md:102`) : liste « À émettre » (N6.15), filtre « Brouillon », tuile « À émettre », de l'établissement ou du vendeur ;\n"
    "  - `factures_client_idx (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC)` : factures d'une fiche client et onglet « Mission » d'un dossier, par sa fonction (`isolation-cabinets.md:40`) ;\n",
)
remplacer(
    "  - `factures_recherche_trgm_idx` GIN `(etablissement_id, client_nom_recherche gin_trgm_ops)` : recherche « / » par nom ; le numéro se cherche sur l'unique `(etablissement_id, numero)` ;",
    "  - `factures_recherche_trgm_idx` GIN `(etablissement_id, client_nom_recherche gin_trgm_ops)` (`btree_gin`) : recherche « / » par nom « contient », lue seulement par `factures_chercher_par_nom` (`factures.donnees-2.md`), à partir de 3 caractères ; en deçà, début du nom par bornes sur `factures_tri_client_idx` ; le numéro se cherche sur l'unique `(etablissement_id, numero)` ;",
)
remplacer(
    "`factures_devis_idx`, `factures_consultation_vies_idx` (partiels) : clés ;",
    "`factures_devis_idx`, `factures_consultation_vies_idx`, `factures_lettre_mission_idx (etablissement_id, lettre_mission_id)` (acomptes d'une lettre), `factures_lettre_mission_fk_idx (societe_id, lettre_mission_id)` (partiels) : clés ;",
)

# RLS et lectures du cabinet (F02, F05)
remplacer(
    "; pour un cabinet lié, « Ventes et achats » et « Tenue par mon cabinet » (`isolation-cabinets.md:23`, `:31`), et ses factures d'honoraires dans l'onglet « Mission » sur `factures_client_idx` (`:40`).",
    "; pour un cabinet lié, par `factures_ventes_et_achats_du_cabinet`, `factures_tenue_par_mon_cabinet` (`isolation-cabinets.md:23`, `:31`) et `factures_honoraires_de_la_mission` (`:40`), politiques `TO piliqi_migrations` `factures_lecture_cabinet_lie`, `factures_lecture_honoraires_mission` et `factures_recherche_par_nom` (`factures.donnees-2.md`).",
)

# app:verifier-isolation (F03, F06)
remplacer(
    "(de même pour `devis_id`, `ticket_transforme_id`, `facture_rectifiee_id`, `consultation_vies_id`, `cloture_caisse_id`)",
    "(de même pour `devis_id`, `ticket_transforme_id`, `facture_rectifiee_id`, `facture_remplacee_id`, `consultation_vies_id`, `cloture_caisse_id`) ; `SELECT f.id FROM factures f JOIN lettres_mission m ON m.id = f.lettre_mission_id WHERE m.societe_id <> f.societe_id;`",
)

# Tests (F03, F06)
remplacer(
    "deuxième transformation d'un ticket ; suppression d'un émis",
    "deuxième transformation d'un ticket ; facture remplacée deux fois, d'un autre établissement ou elle-même ; acompte d'une lettre d'une autre société, d'un devis et d'une lettre, sans l'un ni l'autre, lettre sur une facture (refusés), d'une lettre du cabinet (permis) ; suppression d'un émis",
)

# lignes_facture (F02)
remplacer(
    "Lectures permises hors de l'établissement actif : celles de `factures` qui montrent les pièces (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`, `:31`) ;",
    "Lectures permises hors de l'établissement actif : celles de `factures` qui montrent les pièces, requête ordinaire dans l'espace de la société (`isolation-espace-de-la-societe.md:41`), fonction `lignes_facture_ventes_et_achats_du_cabinet` et politique `lignes_facture_lecture_cabinet_lie` pour un cabinet lié (`isolation-cabinets.md:23`, `:31`) ;",
)

open(chemin, 'w', encoding='utf-8').write(texte)
print(chemin, len(texte))
