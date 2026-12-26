---
paths:
  - "app/Domain/Charges/**/Charge*"
  - "app/Domain/Charges/**/LigneDeCharge*"
  - "app/Domain/Charges/**/PieceDeCharge*"
  - "app/Domain/Charges/**/TypeDeCharge*"
  - "app/Domain/Charges/**/NoteDeFrais*"
  - "app/Domain/Charges/**/IndemniteKilometrique*"
  - "app/Domain/Charges/**/Vehicule*"
  - "app/Domain/Charges/**/Trajet*"
  - "app/Domain/Charges/**/KilometresHorsPiliqi*"
  - "app/Domain/Charges/**/PropositionDeCharge*"
  - "app/Domain/Charges/**/EtatDesCharges*"
  - "app/Filament/Societe/**/Charges*"
  - "app/Filament/Societe/**/NotesDeFrais*"
  - "app/Filament/Societe/**/MesVehicules*"
  - "tests/**/Charges*"
  - "tests/**/NotesDeFrais*"
  - "tests/**/MesVehicules*"
  - "database/migrations/*_create_charges_table.php"
  - "database/migrations/*_create_fichiers_en_controle_societe_table.php"
  - "database/migrations/*_create_lignes_de_charge_table.php"
  - "database/migrations/*_create_pieces_de_charge_table.php"
  - "database/migrations/*_create_types_de_charge_de_la_societe_table.php"
  - "database/migrations/*_create_vehicules_personnels_table.php"
  - "database/migrations/*_create_kilometres_hors_piliqi_table.php"
  - "database/migrations/*_create_trajets_table.php"
---

# Données de la partie societe/charges

Annexe de la section 4 de `charges.md`, en quatre fichiers de mêmes `paths` : celui-ci (règles communes, `types_de_charge_de_la_societe`, `charges`), `charges.donnees-2.md` (`pieces_de_charge`, `fichiers_en_controle_societe`, `lignes_de_charge`, fonctions de la base, circuit d'une pièce, tables d'autres parties), `charges.donnees-3.md` (champs des écrans, points ouverts) et `charges.donnees-4.md` (tables des indemnités kilométriques, verrou du lien, paires de concurrence). Tout le SQL de création qui suit a passé, instruction par instruction, sur une base PostgreSQL 18 jetable, avec des squelettes des tables visées (`plan-parties/travail/correction-charges/essai-charges-corrige.sql`, sortie `essai-charges-corrige.sortie.txt` : 100 essais réussis, 0 ligne au contrôle de l'isolation, 0 nom de plus de 63 octets, code de sortie 0). Les noms ci-dessous sont ceux de cet essai.

## Tables de la partie

### Règles communes aux cinq tables

- Niveau : données de la société (`BelongsToSociete`, `charges-et-tva.md:14`). `charges` est de niveau « Société et établissement » : `etablissement_id` nul pour « Toute la société », sinon clé composée vers l'établissement, fermé ou cédé compris (`charges-et-tva.md:15`). `lignes_de_charge` et `pieces_de_charge` suivent leur charge ; `fichiers_en_controle_societe` sert la zone de contrôle des fichiers de la société (charge ou fournisseur) ; `types_de_charge_de_la_societe` est de la société seule.
- Clés : `id bigint GENERATED ALWAYS AS IDENTITY` (clé primaire `<table>_pkey`) ; `uuid uuid NOT NULL DEFAULT uuidv7()`, seule désignation d'une ligne hors de la base, unique par `(societe_id, uuid)` (`<table>_uuid_unique`) ; unicité `(societe_id, id)` (`<table>_societe_id_unique`), cible de toutes les clés composées ; `societe_id → societes (id)` ; toutes les clés étrangères `ON DELETE RESTRICT`, composées `(societe_id, x_id) → x (societe_id, id)` : une ligne ne vise jamais une ligne d'une autre société.
- Types : montants en centimes `bigint` ; taux en centièmes de point `smallint` (2000 = 20 %) ; textes `text` bornés par une contrainte nommée ; états en `text` avec leur liste nommée ; instants `timestamptz(0)` en UTC ; `mois_tva` en `date` au premier du mois.
- Colonnes de recherche, générées et stockées en `COLLATE "C"` : `*_cle = sans_casse_ni_accents(…)` (fonction commune IMMUTABLE), `numero_piece_cle = forme_compacte(numero_piece)` (lettres et chiffres seuls, sans casse, comme la forme compacte de `charges-et-tva.md:42`).
- Contexte posé par l'application au début de chaque transaction (`SET LOCAL`) : `piliqi.societe_id`, `piliqi.etablissement_id` (vide dans l'espace de la société), `piliqi.etablissements_lisibles` et `piliqi.etablissements_ecriture` (listes d'identifiants séparées par des virgules). Lus par `NULLIF(current_setting('…', true), '')` : sans contexte, aucune ligne ne se lit ni ne s'écrit (essai C1).
  - Espace de la société : `etablissement_id` vide ; listes = établissements de la portée de la personne où son autorisation « Charges » vaut, fermés et cédés compris (`charges-et-tva.md:15`, `:18`), tous pour le propriétaire.
  - Panneau d'un établissement : `etablissement_id` et les deux listes = cet établissement seul ; « Toute la société » ne s'y lit pas.
  - Cabinet lié et expert-comptable déclaré : aucun établissement où écrire (`tables-de-la-base.md:127`). Chaque geste, lecture comprise, appelle d'abord `verrouiller_lien_du_cabinet` (`charges.donnees-4.md`) ; pour écrire (ajouter, saisir, valider, renvoyer, corriger), l'action pose ensuite, pour sa seule transaction, par `set_config(…, true)` (`tables-de-la-base.md:133`), le contexte de la société cliente, `etablissement_id` vide, listes = établissements que rend le verrou (ouverts au lien ou à la déclaration) ; le cabinet lit par les fonctions de lecture du lien (fichier 2) ; l'expert-comptable déclaré lit dans l'espace de la société, `piliqi.etablissements_lisibles` = établissements de sa déclaration, `piliqi.etablissements_ecriture` vide (essai R29). Écriture chez le client que `isolation-cabinets.md` ne nomme pas : point D13 (`charges.donnees-3.md`).
- Portée de lecture (P-L) : `societe_id = piliqi.societe_id AND ((etablissement_id IS NULL AND piliqi.etablissement_id vide) OR etablissement_id = ANY(piliqi.etablissements_lisibles))`. Portée d'écriture (P-E) : la même avec `piliqi.etablissements_ecriture`. Les tables filles (`lignes_de_charge`, `pieces_de_charge`) prennent celle de leur charge par `EXISTS` sur `charges`, dont la politique s'applique aussi dans la sous-requête.
- Deux auteurs (tout geste d'écriture : dépôt, validation, renvoi, ajout et retrait d'un fichier, création d'un type) : `X_par_id` (compte de la société, propriétaire, administrateur, responsable, vendeur, expert-comptable déclaré), ou `X_par_cabinet_id` + `X_cabinet_id` (compte du cabinet lié et sa société), `X_lien_id` (lien du cabinet, ou déclaration de l'expert-comptable, dont la ligne de `liens_cabinet` a `cabinet_id` nul), `X_par_nom` (nom figé au geste). Clés : `(societe_id, X_par_id) → users (societe_id, id)` ; `(X_cabinet_id, X_par_cabinet_id) → users (societe_id, id)` (le compte est bien du cabinet) ; `(societe_id, X_lien_id) → liens_cabinet (societe_id, id)` et `(societe_id, X_lien_id, X_cabinet_id) → liens_cabinet (societe_id, id, cabinet_id)` (le lien est celui de cette société et de ce cabinet). Contraintes : un seul auteur (`num_nonnulls(X_par_id, X_par_cabinet_id) = 1`), compte du cabinet seulement avec son cabinet et son lien. Garde commune `charges_garde_lien_actif(societe, lien)` (STABLE) : un auteur qui porte un lien n'écrit que si ce lien est `actif` (cabinet) ou `declare` (expert-comptable déclaré) ; un lien terminé refuse (essai R15) ; elle double, dans la base, le verrou du lien que l'action prend d'abord. Ainsi le cabinet écrit chez son client sans jamais être compte de la société (`charges.md`, point ouvert 5).
- Rôles : `piliqi_migrations` (propriétaire des tables et des fonctions `SECURITY DEFINER`, `NOBYPASSRLS`), `piliqi_app` (`NOINHERIT`), `piliqi_controle` (`BYPASSRLS`, `SELECT` seulement). Sécurité au niveau des lignes `ENABLE` et `FORCE` sur les cinq tables (les trois de `charges.donnees-4.md` de même) ; politiques par commande, `TO` un rôle ; `REVOKE ALL … FROM PUBLIC`.

| Table | `piliqi_app` | `piliqi_controle` | Suppression |
|---|---|---|---|
| `types_de_charge_de_la_societe` | SELECT, INSERT, UPDATE, DELETE | SELECT | type qu'aucune charge ne porte (la clé `RESTRICT` refuse sinon, essai R13) |
| `charges` | SELECT, INSERT, UPDATE | SELECT | seulement par `supprimer_charge_non_validee` |
| `lignes_de_charge` | SELECT, INSERT, UPDATE, DELETE | SELECT | ligne d'une charge non validée (nouvelle version des chiffres) |
| `pieces_de_charge` | SELECT, INSERT, UPDATE | SELECT | seulement par `supprimer_charge_non_validee` |
| `fichiers_en_controle_societe` | SELECT, INSERT, UPDATE | SELECT | seulement par les deux fonctions d'effacement |

- Aucune table n'a `TRUNCATE` pour `piliqi_app` (essais R6 à R6d). Chaque fonction de déclencheur a `SET search_path = pg_catalog, public, pg_temp` et `REVOKE EXECUTE … FROM PUBLIC` ; elles laissent passer `piliqi_migrations` seul (reprise du code existant, corrections de l'éditeur).
- Conservation : dix ans sans purge (`conservation-et-effacements.md`) ; seules effacées, dans la liste fermée : la charge supprimée avant sa validation, avec ses lignes, ses fichiers et ses envois, la trace restant au journal (`conservation-et-effacements.md:46`) ; le fichier refusé aussitôt, la ligne d'un envoi après 30 jours avec le fichier accepté jamais joint (`conservation-et-effacements.md:41`). Une charge validée, ses lignes et sa pièce ne changent ni ne s'effacent jamais (`charges-et-tva.md:46`, « la base le garantit »).
- `app:verifier-isolation` : chaque table entre dans la liste de la commande ; requêtes communes, 0 ligne attendue :
  - `SELECT c.relname FROM pg_class c WHERE c.relname IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') AND NOT (c.relrowsecurity AND c.relforcerowsecurity);`
  - `SELECT t FROM unnest(ARRAY['charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets']) t WHERE has_table_privilege('piliqi_app', t, 'TRUNCATE') OR has_table_privilege('piliqi_controle', t, 'INSERT');`
  - `SELECT t FROM unnest(ARRAY['charges','pieces_de_charge','fichiers_en_controle_societe','vehicules_personnels','kilometres_hors_piliqi','trajets']) t WHERE has_table_privilege('piliqi_app', t, 'DELETE');`
  - les requêtes propres à chaque table suivent sa fiche (toutes passées en `piliqi_controle`, 0 ligne).
- Tests communs (`tests/Feature/Base/<Table>Test.php`, groupe `base`) : sans contexte, 0 ligne et écriture refusée ; société B ne lit ni n'écrit une ligne de A ; établissement 2 ne lit ni n'écrit une charge de l'établissement 1, ni « Toute la société » depuis le panneau ; chaque clé composée refuse une ligne qui vise une autre société ; chaque contrainte et chaque déclencheur refusent leur cas, le cas permis juste à la limite passant ; `piliqi_controle` lit tout et n'écrit rien ; `app:verifier-isolation` rend 0 sur une base propre et trouve chaque défaut glissé par `piliqi_migrations` ; groupe `concurrence` : voir « Circuit d'une pièce » (fichier 2).

### types_de_charge_de_la_societe

- Niveau : société. Partie : societe/charges. Migration existante `database/migrations/2026_10_15_100001_create_types_de_charge_de_la_societe_table.php` et `cahier/2-base-de-donnees/types_de_charge_de_la_societe.md`, à refaire (`magasin_id`, `bigserial`, instants sans fuseau). Rang de création 17 (`donnees/tables-ordre.txt`), après `societes`, `users` ; ses clés vers `liens_cabinet` (rang 13) passent.
- Rôle : les types de la société, chacun précisant un type de la liste de PILIQI (`charges-et-tva.md:31`), créés par le propriétaire, l'administrateur coché ou le comptable qui valide.

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| nom | text | non nul | `types_de_charge_de_la_societe_nom_borne` 1 à 80, sans espace autour | nom du type | formulaire (« Ajouter un type », Nom) |
| nom_cle | text C, générée | — | unique `types_de_charge_de_la_societe_nom_unique (societe_id, nom_cle)` | nom unique sans casse ni accents (essai R1) | calculé |
| type_piliqi | text | non nul | `types_de_charge_de_la_societe_type_connu` (27 codes de la liste de PILIQI, sans `indemnites_kilometriques`) | type de PILIQI précisé, fixe | formulaire (« Type de PILIQI ») |
| archive_le | timestamptz(0) | nul | — | archivé : ne se choisit plus, se lit toujours | action seule (E9) |
| cree_par_id, cree_par_cabinet_id, cree_cabinet_id, cree_lien_id, cree_par_nom | bigint ×4, text | nul ; nom non nul | `types_de_charge_de_la_societe_un_auteur`, `types_de_charge_de_la_societe_cabinet_exige`, `types_de_charge_de_la_societe_nom_par_borne` 1 à 120 | deux auteurs (règles communes) | action seule |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clés étrangères : `types_de_charge_de_la_societe_societe_fk`, `types_de_charge_de_la_societe_cree_par_fk`, `types_de_charge_de_la_societe_lien_fk`, `types_de_charge_de_la_societe_lien_cabinet_fk`, `types_de_charge_de_la_societe_cree_par_cabinet_fk` (préfixe `types_de_charge_de_la_societe`). Clé primaire `types_de_charge_de_la_societe_pkey` ; unicités `types_de_charge_de_la_societe_uuid_unique`, `types_de_charge_de_la_societe_societe_id_unique`, `types_de_charge_de_la_societe_nom_unique`.
- Déclencheurs : `types_de_charge_auteur_lien_actif` (BEFORE INSERT OR UPDATE) refuse un comptable sans lien actif ; `types_de_charge_fige` (BEFORE UPDATE) refuse tout changement du type de PILIQI, de l'auteur et de la création, et le désarchivage (« un type archivé le reste »). Supprimer un type qu'une charge porte est refusé par `charges_type_de_la_societe_fk` (essai R13) : l'action l'archive alors (`charges.ecrans.md`, E9 ; essai R14b pour la suppression permise).
- Index : `types_de_charge_de_la_societe_nom_unique` (liste des types de la fenêtre « Types de charge », triée par nom ; recherche du doublon de nom) ; `types_de_charge_de_la_societe_cree_par_idx`, `types_de_charge_de_la_societe_lien_idx`, `types_de_charge_de_la_societe_cabinet_idx` (clés vers les comptes et le lien).
- Sécurité au niveau des lignes : `types_de_charge_de_la_societe_lecture` (SELECT, `societe_id` du contexte : les types se lisent partout où la société a des charges, panneau compris) ; `types_de_charge_de_la_societe_ajout`, `types_de_charge_de_la_societe_modification`, `types_de_charge_de_la_societe_suppression` seulement dans l'espace de la société (`piliqi.etablissement_id` vide, essai R23). Lecture du cabinet : `types_de_charge_lecture_par_le_lien_fn` (TO `piliqi_migrations`, pour les fonctions du lien).
- Ce qui se fige : tout sauf `nom` et `archive_le` (une fois). Conservation : dix ans ; un type servi ne s'efface jamais.
- Modèle : `TypeDeChargeDeLaSociete`, `BelongsToSociete`, `$fillable = ['nom', 'type_piliqi']`.
- `app:verifier-isolation` : `SELECT t.id FROM types_de_charge_de_la_societe t JOIN users u ON u.id = t.cree_par_id WHERE u.societe_id <> t.societe_id;` ; `… JOIN users u ON u.id = t.cree_par_cabinet_id AND u.societe_id IS DISTINCT FROM t.cree_cabinet_id;` ; `… JOIN liens_cabinet l ON l.id = t.cree_lien_id WHERE l.societe_id <> t.societe_id OR l.cabinet_id IS DISTINCT FROM t.cree_cabinet_id AND t.cree_cabinet_id IS NOT NULL;`.
- Tests : nom en double (casse, accents) refusé ; 0 et 81 caractères refusés, 1 et 80 permis ; type de PILIQI inconnu refusé ; ajout depuis un panneau refusé ; changement du type de PILIQI et désarchivage refusés ; suppression d'un type servi refusée, archivage permis ; comptable sans lien actif refusé ; société B ne voit pas les types de A.

### charges

- Niveau : société et établissement. Partie : societe/charges. Migration existante `database/migrations/2026_10_15_100002_create_charges_table.php` et `cahier/2-base-de-donnees/charges.md`, à refaire (`magasin_id`, `bigserial`, compteur de corrections en place, unicité fournisseur et numéro). Rang 18 dans `donnees/tables-ordre.txt`, à porter après `fournisseurs` (28) : `charges_fournisseur_fk` la vise (point ouvert D2).

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| etablissement_id | bigint | nul = « Toute la société » | `charges_etablissement_fk` | établissement, fermé ou cédé compris (`charges-et-tva.md:15`) | formulaire (Établissement) |
| nature | text | `'charge'` | `charges_nature_connue` : charge, extourne, avoir, extourne_avoir | extourne d'une charge de « Corriger », avoir d'un fournisseur (`charges-et-tva.md:46`, `:47`), extourne d'un avoir validé que l'on corrige | action seule |
| charge_d_origine_id | bigint | nul | `charges_origine_selon_nature` ; `charges_charge_d_origine_fk` | charge validée corrigée ou visée par l'avoir | action seule |
| motif_correction | text | nul | 1 à 500 ; obligatoire pour l'extourne, l'extourne d'un avoir et la charge nouvelle | motif de « Corriger » | formulaire (Motif) |
| etat | text | non nul | `charges_etat_connu` : piece_sans_chiffres, a_valider, renvoyee, validee | circuit (`charges-et-tva.md:44`-`:46`) | action seule |
| origine | text | non nul | `charges_origine_connue` : client, comptable, plateforme, facture_piliqi, trajet | qui l'a fait naître ; plateforme = « Importer en charge » | action seule |
| note_de_frais | boolean | false | `charges_note_de_frais_d_un_compte` | note de frais d'un compte, dans un établissement | action seule |
| facture_de_piliqi | boolean | false | — | pièce lisible seulement par qui voit tous les établissements (`charges-et-tva.md:21`) | action seule |
| type | text | nul seulement en pièce sans chiffres | `charges_type_connu` (28 codes) ; `charges_type_sauf_piece_sans_chiffres` ; `charges_trajet_en_indemnites` | type de PILIQI ; une note de frais déposée n'en a pas encore (essai E7) | formulaire (Type) |
| type_de_la_societe_id | bigint | nul | `charges_type_societe_avec_type` ; `charges_type_de_la_societe_fk` | type de la société, qui précise `type` | formulaire (Type) |
| fournisseur | text | nul | 1 à 120 | texte libre, ou nom de la fiche (`charges-et-tva.md:33`) | formulaire (Fournisseur) |
| fournisseur_cle | text C, générée | — | — | recherche et doublons | calculé |
| fournisseur_id | bigint | nul | `charges_fournisseur_fk` | fiche du fournisseur de la société | formulaire (choix d'une fiche) |
| numero_piece | text | nul | 1 à 60 | n° de la pièce | formulaire (N°) |
| numero_piece_cle | text C, générée | — | — | forme compacte, doublons (`:41`, `:42`) | calculé |
| date_piece | date | non nul | — | date de la pièce | formulaire |
| date_paiement | date | nul | — | date de paiement | formulaire |
| date_livraison | date | nul | `charges_livraison_du_bien_union` (exigée pour bien_union seulement) | livraison d'un bien de l'Union (`:35`) | formulaire |
| mois_tva | date | non nul | `charges_mois_tva_premier_jour` | mois de TVA proposé, suivi en direct (`:36`, `:75`-`:77`) | formulaire (qui valide) ; calculé sinon |
| mois_tva_fixe | boolean | false | — | fixé par qui valide | action seule |
| autoliquidation | text | nul | `charges_autoliquidation_connue` : service_hors_france, bien_union, fournisseur_non_etabli, sous_traitance_travaux | quatre cas (`:35`) | formulaire (Autoliquidation) |
| fournisseur_opte_debits | boolean | false | — | « Fournisseur qui a opté pour les débits » (`:77`) | formulaire |
| note | text | nul | ≤ 1 000 | note, objet d'une note de frais | formulaire (Note, Objet) |
| ttc_annonce | bigint | nul | ≥ 0 | montant TTC tapé au dépôt d'une note de frais ou d'une pièce sans chiffres, avant ses lignes | formulaire (Montant TTC) |
| total_ht, total_tva, total_ttc, total_tva_deductible | bigint | 0 | `charges_montants_positifs` (≥ 0, TTC = HT + TVA, déductible ≤ TVA) | somme des lignes, gardée ; extourne et avoir comptent en moins, extourne d'un avoir en plus (essai K15 : l'avoir et son extourne s'annulent) | calculé |
| tva_a_verifier | boolean | false | — | une ligne au moins à vérifier (`:37`) | calculé |
| deposee_par_id, deposee_par_cabinet_id, deposee_cabinet_id, deposee_lien_id, deposee_par_nom | deux auteurs | nom non nul | `charges_un_deposant`, `charges_deposant_cabinet_lien` | qui l'a déposée | action seule |
| validee_par | text | nul | `charges_validation_connue` : cabinet, expert_comptable, proprietaire ; `charges_validation_selon_auteur` | qui valide (`:17`, `:19`) | action seule |
| validee_par_id, validee_par_cabinet_id, validee_cabinet_id, validee_lien_id, validee_par_nom, validee_le | deux auteurs, timestamptz(0) | nul | `charges_validee_avec_sa_validation` | validation | action seule |
| motif_renvoi | text | nul | 1 à 1 000 ; `charges_renvoyee_avec_son_mot` | mot obligatoire du renvoi (`:45`) | formulaire (Un mot pour le client) |
| renvoyee_par_id, renvoyee_par_cabinet_id, renvoyee_cabinet_id, renvoyee_lien_id, renvoyee_par_nom, renvoyee_le | deux auteurs | nul | `charges_renvoi_cabinet_lien`, `charges_renvoi_par_un_comptable` | renvoi par un comptable seul | action seule |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Autres contraintes : `charges_textes_bornes` (fournisseur, n°, note, motifs, noms d'auteur 1 à 120) ; `charges_origine_selon_nature` (charge : origine et motif ensemble ou aucun ; extourne et extourne d'un avoir : origine et motif ; avoir : origine, sans motif).
- Clés étrangères (toutes composées, `RESTRICT`) : `charges_societe_fk`, `charges_etablissement_fk`, `charges_type_de_la_societe_fk`, `charges_fournisseur_fk`, `charges_charge_d_origine_fk` (vers elle-même) ; pour les trois gestes : `charges_deposee_par_fk`, `charges_deposee_lien_fk`, `charges_deposee_lien_cabinet_fk`, `charges_deposee_par_cabinet_fk`, `charges_validee_par_fk`, `charges_validee_lien_fk`, `charges_validee_lien_cabinet_fk`, `charges_validee_par_cabinet_fk`, `charges_renvoyee_par_fk`, `charges_renvoyee_lien_fk`, `charges_renvoyee_lien_cabinet_fk`, `charges_renvoyee_par_cabinet_fk`.
- Clé primaire `charges_pkey`. Unicités : `charges_uuid_unique`, `charges_societe_id_unique` ; uniques partielles `charges_une_extourne_unique (societe_id, charge_d_origine_id) WHERE nature IN ('extourne', 'extourne_avoir')` et `charges_un_remplacement_unique (…) WHERE nature = 'charge' AND charge_d_origine_id IS NOT NULL` (une seule correction d'une charge, essai R10 ; deux « Corriger » simultanés : l'un attend puis échoue). Aucune unicité fournisseur et numéro : un doublon d'une charge que la personne ne voit pas s'enregistre (`charges-et-tva.md:41`), le refus est fait par l'action sur sa portée.
- Déclencheurs :
  - `charges_validee_figee` (BEFORE UPDATE) : une charge validée ne change plus (essai R2) ; nature, origine, note de frais, facture de PILIQI, dépôt et création ne changent jamais.
  - `charges_validee_jamais_effacee` (BEFORE DELETE) : une charge validée ne s'efface jamais, même par la fonction de suppression.
  - `charges_auteurs_lien_actif` (BEFORE INSERT OR UPDATE) : dépôt, validation, renvoi par un comptable seulement par un lien actif ou une déclaration (essai R15).
  - `charges_type_et_origine` (BEFORE INSERT OR UPDATE) : le type de la société doit préciser `type` et ne pas être archivé au choix (essais R12, R14) ; extourne, charge nouvelle et avoir ne visent qu'une charge validée de nature `charge` (essai R11) ; un avoir validé se corrige comme une charge (`charges-et-tva.md:47`) par une `extourne_avoir`, qui ne vise qu'un avoir validé (essais E10, R27b), et un avoir nouveau rattaché à la même charge ; une extourne ne se corrige jamais (essai R27).
  - `charges_coherente` (CONSTRAINT TRIGGER AFTER INSERT OR UPDATE, `DEFERRABLE INITIALLY DEFERRED`), avec `charges_coherente_lignes` et `charges_coherente_pieces` sur les tables filles, appellent `charges_verifier_coherence(societe, charge, doit_exister)` à la validation de la transaction ; refusent : une charge sans ligne hors pièce sans chiffres, une pièce sans chiffres avec des lignes, une charge validée (hors extourne et extourne d'un avoir) sans fichier non retiré (`charges-et-tva.md:29`, essais R7 à R9), une extourne ou une extourne d'un avoir non validée, des totaux ou `tva_a_verifier` autres que ceux des lignes, une charge validée dont un fichier est encore en contrôle (`emails-audit-fichiers.md:102`, essai R26), une charge hors du contexte de la transaction.
- Index (chacun justifié) :

| Index | Colonnes, sorte | Ce qui le lit |
|---|---|---|
| `charges_du_mois_idx` | (societe_id, mois_tva, type, date_piece, id) INCLUDE (etablissement_id, etat, nature, type_de_la_societe_id, total_ttc, total_tva, total_tva_deductible, total_ht) | espace de la société : en-tête de l'année, tableau type × mois (lecture sur l'index seul), liste du mois type par type, 50 par page par curseur (`charges-et-tva.md:24`-`:27`, `vitesse-et-tables-de-totaux.md:50`) ; TVA déductible des charges de `societe/tva` |
| `charges_etablissement_mois_idx` | (societe_id, etablissement_id, mois_tva, type, date_piece, id) INCLUDE (etat, nature, type_de_la_societe_id, totaux) | même page dans le panneau, vue d'un établissement ou de « Toute la société », TVA déductible des charges à valider de l'établissement ; « La TVA du mois » d'un établissement |
| `charges_a_valider_idx` | (societe_id, etablissement_id, mois_tva, id) WHERE etat IN (a_valider, piece_sans_chiffres) | vue « À valider », compteur « N charges à valider, dont M pièces sans chiffres » (`charges-et-tva.md:56`, `:58`, `isolation-cabinets.md:35`) |
| `charges_renvoyees_idx` | (societe_id, etablissement_id, renvoyee_le, id) WHERE etat = renvoyee | « N charges renvoyées par votre comptable » (`:57`), filtre « Renvoyées » |
| `charges_fournisseur_numero_idx` | (societe_id, fournisseur_cle, numero_piece_cle) WHERE n° non nul AND nature = charge | doublon refusé (`:41`), paire « Achats à vérifier » (`:42`) |
| `charges_fournisseur_mois_ttc_idx` | (societe_id, fournisseur_cle, mois_tva, total_ttc) WHERE sans n° AND nature = charge | doublon sans numéro à confirmer (`:41`) |
| `charges_fournisseur_cle_idx` | (societe_id, fournisseur_cle) WHERE fournisseur_cle non nul | « noms déjà écrits » proposés au champ Fournisseur (E4.12, `isolation-espace-de-la-societe.md:66`) |
| `charges_deposant_idx` | (societe_id, deposee_par_id, date_piece, id) WHERE deposee_par_id non nul | « Mes notes de frais » du compte (N10.4), « Déposé par » ; clé vers le compte |
| `charges_origine_idx` | (societe_id, charge_d_origine_id) WHERE non nul | « Corrigée », avoirs d'une charge, clé vers elle-même |
| `charges_une_extourne_unique`, `charges_un_remplacement_unique` | uniques partielles | une seule correction |
| `charges_type_de_la_societe_idx`, `charges_fournisseur_fiche_idx`, `charges_deposee_lien_idx`, `charges_deposee_par_cabinet_idx`, `charges_validee_par_idx`, `charges_validee_lien_idx`, `charges_validee_par_cabinet_idx`, `charges_renvoyee_par_idx`, `charges_renvoyee_lien_idx`, `charges_renvoyee_par_cabinet_idx` | partiels, colonnes de la clé | clés étrangères (suppression d'un type, archivage d'une fiche, fin d'un lien) ; « charges d'un fournisseur » de sa fiche |

- Sécurité au niveau des lignes : `charges_lecture` (SELECT, P-L), `charges_ajout` (INSERT, P-E en WITH CHECK, essais R19, R20, I4), `charges_modification` (UPDATE, P-E en USING et WITH CHECK ; hors portée, 0 ligne, essai R22), toutes `TO piliqi_app`. Pour les fonctions `SECURITY DEFINER` (`TO piliqi_migrations`) : `charges_suppression_fn_lecture`, `charges_suppression_fn_verrou` (FOR UPDATE d'une charge non validée de P-E, WITH CHECK false), `charges_suppression_fn` (DELETE d'une charge non validée de P-E), `charges_lecture_par_le_lien_fn` (lien actif du cabinet du contexte, case « Charges » accordée, charge de « Toute la société » ou d'un établissement ouvert au lien). Le vendeur ne lit que ses notes : la politique de l'application et la requête par `deposee_par_id` (`charges_deposant_idx`) le font, la base ne connaissant pas les rôles (point ouvert D6).
- Ce qui se fige : tout, à la validation ; avant elle, seuls `nature`, `origine`, le dépôt et la création. `mois_tva` cesse de suivre la pièce quand `mois_tva_fixe`.
- Conservation : dix ans ; effacée seulement non validée, par `supprimer_charge_non_validee` (fichier 2).
- Modèle : `Charge`, `BelongsToSociete` ; `$fillable = ['etablissement_id', 'type', 'type_de_la_societe_id', 'fournisseur', 'fournisseur_id', 'numero_piece', 'date_piece', 'date_paiement', 'date_livraison', 'mois_tva', 'autoliquidation', 'fournisseur_opte_debits', 'note', 'ttc_annonce', 'motif_correction', 'motif_renvoi']` ; l'action relit l'établissement, le type et la fiche du fournisseur dans le contexte avant d'écrire (CLAUDE.md, 2) ; jamais remplissables : état, origine, nature, auteurs, totaux.
- `app:verifier-isolation` (0 ligne) : `SELECT c.id FROM charges c JOIN etablissements e ON e.id = c.etablissement_id WHERE e.societe_id <> c.societe_id;` ; `… JOIN types_de_charge_de_la_societe t ON t.id = c.type_de_la_societe_id WHERE t.societe_id <> c.societe_id OR t.type_piliqi <> c.type;` ; `… JOIN fournisseurs f ON f.id = c.fournisseur_id WHERE f.societe_id <> c.societe_id;` ; `… JOIN charges o ON o.id = c.charge_d_origine_id WHERE o.societe_id <> c.societe_id;` ; `… JOIN users u ON u.id IN (c.deposee_par_id, c.validee_par_id, c.renvoyee_par_id) WHERE u.societe_id <> c.societe_id;` ; pour chaque geste X, `… JOIN users u ON u.id = c.X_par_cabinet_id AND u.societe_id IS DISTINCT FROM c.X_cabinet_id;` ; `… JOIN liens_cabinet l ON l.id IN (c.deposee_lien_id, c.validee_lien_id, c.renvoyee_lien_id) WHERE l.societe_id <> c.societe_id;`.
- Tests : chaque état et chaque passage du circuit, permis et refusés ; née validée par le cabinet (essai E5), par le propriétaire sans comptable ; dépôt par l'expert-comptable déclaré (E9) ; « Corriger » (E6) et seconde correction refusée ; avoir sur une charge validée, refusé sur une charge non validée (R11) ; « Corriger » un avoir validé (E10 ; l'avoir et son extourne s'annulent, K15), une extourne refusé (R27), une extourne d'avoir sur une charge refusée (R27b) ; charge autoliquidée, TTC = HT + TVA (E11) ; note de frais sans type (E7), charge à valider sans type refusée ; trajet sans `indemnites_kilometriques` refusé ; bien de l'Union sans date de livraison refusé (R28) ; mois de TVA au 2 refusé ; déductible > TVA refusé ; comptable par un lien fini refusé ; compte d'une autre société (I3), fiche d'un fournisseur de B (I2) refusés ; établissement hors liste d'écriture refusé (R19, R20) ; validation pendant le contrôle d'un fichier refusée (R26).
