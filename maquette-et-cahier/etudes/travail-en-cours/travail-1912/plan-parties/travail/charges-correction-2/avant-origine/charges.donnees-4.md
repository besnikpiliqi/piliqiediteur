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

# Données de la partie societe/charges (suite 3)

Annexe de la section 4 de `charges.md`, de mêmes `paths` que `charges.donnees.md` : tables des indemnités kilométriques (`charges-et-tva.md:50-54`), fonction de verrou du lien du cabinet et paires de concurrence. Le SQL a passé sur une base PostgreSQL 18 jetable avec toutes les autres fiches de la partie (`plan-parties/travail/correction-charges/essai-charges-corrige.sql`, sortie `essai-charges-corrige.sortie.txt` : 100 essais réussis, 0 ligne au contrôle de l'isolation, code de sortie 0) ; les noms ci-dessous sont ceux de cet essai.

## Règles communes aux trois tables

- Niveau : données de la société (`BelongsToSociete`), sans établissement : le véhicule et ses kilomètres sont ceux du compte dans la société (`charges-et-tva.md:51`) ; le trajet suit sa charge d'origine `trajet` : la note de frais du compte, toujours dans un établissement (`charges_note_de_frais_d_un_compte`, point D17), ou la charge nouvelle de « Corriger », qui garde l'établissement de la charge corrigée ; la sécurité des trajets n'admet donc jamais « Toute la société ».
- Clés, types, rôles, `REVOKE ALL … FROM PUBLIC`, `search_path` des fonctions : ceux des règles communes de `charges.donnees.md`. Les clés vers le compte sont composées `(societe_id, user_id) → users (societe_id, id)` : un compte d'un cabinet n'a de véhicule que dans la société de son cabinet, jamais chez un client (`charges-et-tva.md:51`).
- Lecture : `societe_id` du contexte, dans le panneau comme dans l'espace de la société (le cumul de l'année se lit sur tous les trajets du compte, quel que soit l'établissement de leur charge). Le filtre par compte (« Mes véhicules », trajets du vendeur, `charges-et-tva.md:52`) est posé par l'action, `user_id` = compte connecté, comme pour le vendeur (point D6 de `charges.donnees-3.md`). Écriture d'un trajet : sa charge dans `piliqi.etablissements_ecriture`.
- Jamais d'auteur du cabinet ni de l'expert-comptable déclaré : la base refuse un véhicule à un compte de `comptes_expert_comptable` (essai T2) ; le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même : refus de l'action, la forme juridique n'étant pas dans ces tables.
- Rangs de création : `vehicules_personnels` et `kilometres_hors_piliqi` après `societes` et `users` ; `trajets` après `charges` (18) et `vehicules_personnels` (à reporter dans `donnees/tables-ordre.txt`). Les trois naissent en L100. La même migration change ce que L34 a créé : à `fichiers_en_controle_societe`, `vehicule_id`, `jointe_au_vehicule`, le rôle `carte_grise`, les contraintes `fichiers_en_controle_societe_un_seul_document` et `fichiers_en_controle_societe_jointe_si_acceptee`, `fichiers_en_controle_societe_vehicule_fk`, `fichiers_en_controle_societe_vehicule_idx`, le prédicat de `fichiers_en_controle_societe_place_idx`, ses politiques et ses déclencheurs `fichiers_en_controle_societe_ajout` et `fichiers_en_controle_societe_etat_une_fois` ; `supprimer_charge_non_validee` (trajet effacé), `effacer_envois_de_charges_echus` (`jointe_au_vehicule`) et la branche du trajet de `charges_verifier_coherence` (`CREATE OR REPLACE`). `pieces_de_charge.etat_du_trajet` et sa contrainte naissent en L34.

| Table | `piliqi_app` | `piliqi_controle` | Suppression |
|---|---|---|---|
| `vehicules_personnels` | SELECT, INSERT, UPDATE | SELECT | jamais |
| `kilometres_hors_piliqi` | SELECT, INSERT, UPDATE (verrou seul : toute modification refusée) | SELECT | jamais |
| `trajets` | SELECT, INSERT, UPDATE | SELECT | trajet non validé, seulement par `supprimer_charge_non_validee` (essai T14b) |

- `app:verifier-isolation` : les trois tables entrent dans les trois listes des règles communes de `charges.donnees.md` (sécurité `ENABLE` et `FORCE`, aucun `TRUNCATE` pour `piliqi_app` ni écriture pour `piliqi_controle`, aucun `DELETE` pour `piliqi_app`).

### vehicules_personnels

- Niveau : société. Partie : societe/charges, lot L100. Nouvelle table (aucune migration existante).
- Rôle : « Mes véhicules » du compte (`charges-et-tva.md:51`).

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| user_id | bigint | non nul | `vehicules_personnels_compte_fk` | compte du véhicule, fixe | action seule (compte connecté) |
| type | text | non nul | `vehicules_personnels_type_connu` (`automobile`, `deux_roues`, `cyclomoteur`) | deux-roues de plus de 50 cm³ ou cyclomoteur | formulaire « Mes véhicules », Type |
| puissance_fiscale | smallint | nul | `vehicules_personnels_puissance` : nulle pour un cyclomoteur seul, sinon 1 à 99 | ligne du barème | formulaire, Puissance administrative |
| electrique | boolean | false | — | « 100 % électrique » : B majoré de 20 % (`charges-et-tva.md:53`) | formulaire, case |
| immatriculation | text | non nul | `vehicules_personnels_immatriculation_lisible` 2 à 20, forme compacte 2 à 20 | telle que saisie | formulaire |
| immatriculation_cle | text C, générée `forme_compacte(immatriculation)` | — | unique partiel `vehicules_personnels_immatriculation_active_unique (societe_id, user_id, immatriculation_cle) WHERE remplace_le IS NULL` | unique parmi les véhicules actifs du compte (essai T1), clé du cumul | calculé |
| carte_grise_nom, carte_grise_type_mime, carte_grise_taille, carte_grise_empreinte, carte_grise_chemin, carte_grise_recue_le | text, text, bigint, char(64), text, timestamptz(0) | nul | `vehicules_personnels_carte_grise_complete` (0 ou 6), `vehicules_personnels_carte_grise_type` (PDF, JPEG, PNG, HEIC), `vehicules_personnels_carte_grise_taille` ≥ 0, `vehicules_personnels_empreintes_lisibles`, `vehicules_personnels_textes_bornes` 1 à 255 | carte grise exigée pour valider un trajet, reçue et contrôlée comme tout fichier (`emails-audit-fichiers.md:89`), posée une fois depuis son envoi accepté ; jamais comptée dans la place (`place-des-documents.md:14`), son envoi non plus (essai T8d) | action seule (envoi `carte_grise` de `fichiers_en_controle_societe`) |
| carte_grise_chemin_affichage, carte_grise_empreinte_affichage | text, char(64) | nul | `vehicules_personnels_carte_grise_copie` : présentes pour une photo seule | copie nettoyée de la photo (`emails-audit-fichiers.md:97`), jamais comptée (`place-des-documents.md:14`) | action seule |
| remplace_le | timestamptz(0) | nul | — | remplacé : ne porte plus de trajet, se lit toujours | action seule (« Remplacer ») |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clés : `vehicules_personnels_pkey`, `vehicules_personnels_uuid_unique`, `vehicules_personnels_societe_id_unique`, `vehicules_personnels_compte_unique (societe_id, id, user_id)` (cible de la clé des trajets : le véhicule du même compte) ; `vehicules_personnels_societe_fk`, `vehicules_personnels_compte_fk`.
- Déclencheur `garde_vehicules_personnels` (BEFORE INSERT OR UPDATE) : refuse l'expert-comptable déclaré (essai T2) ; un véhicule naît actif, sans carte grise ; compte et création fixes ; carte grise posée une fois (essai T8c) ; remplacé, il ne change plus ; qui porte un trajet validé ne reçoit plus que `remplace_le` (essai T11b).
- Index : l'unique partiel ci-dessus ; `vehicules_personnels_compte_idx (societe_id, user_id, remplace_le, id)` (« Mes véhicules », actifs d'abord) ; aucun index de la place, la carte grise n'y comptant pas.
- Sécurité au niveau des lignes : `vehicules_personnels_lecture`, `vehicules_personnels_ajout`, `vehicules_personnels_modification` (`societe_id` du contexte) ; société B ne lit ni n'écrit (essai T16).
- Ce qui se fige : tout, sauf la carte grise (une fois) et `remplace_le` (une fois). Conservation : dix ans, jamais effacé.
- Modèle : `VehiculePersonnel`, `BelongsToSociete`, `$fillable = ['type', 'puissance_fiscale', 'electrique', 'immatriculation']`.
- `app:verifier-isolation` : `SELECT v.id FROM vehicules_personnels v JOIN users u ON u.id = v.user_id WHERE u.societe_id <> v.societe_id;`.
- Tests : immatriculation en double parmi les actifs du compte refusée, permise pour un autre compte et après un remplacement ; 1 et 21 caractères refusés, 2 et 20 permis ; puissance 0 et 100 refusées, 1 et 99 permises, nulle refusée hors cyclomoteur ; expert-comptable déclaré refusé ; seconde carte grise refusée ; changement après un trajet validé refusé, remplacement permis ; un compte ne lit pas les véhicules d'un autre (action) ; société B ne voit rien.

### kilometres_hors_piliqi

- Niveau : société. Partie : societe/charges, lot L100. Nouvelle table.
- Rôle : kilomètres de l'année déjà indemnisés hors de PILIQI pour une immatriculation du compte, saisis avant son premier trajet de l'année, figés ensuite (`charges-et-tva.md:52`) ; sa ligne est celle que verrouille le cumul.

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| user_id | bigint | non nul | `kilometres_hors_piliqi_compte_fk` | compte | action seule |
| immatriculation, immatriculation_cle | text ; text C générée `forme_compacte` | non nul | `kilometres_hors_piliqi_bornes` 2 à 20 | immatriculation d'un véhicule du compte | action (véhicule du trajet) |
| annee | smallint | non nul | `kilometres_hors_piliqi_bornes` 2000 à 2200 | année civile du trajet | action seule |
| kilometres | integer | non nul | `kilometres_hors_piliqi_bornes` 0 à 1 000 000 | 0 si aucun | formulaire, avant le premier trajet de l'année |
| saisis_le, created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clés : `kilometres_hors_piliqi_pkey`, `kilometres_hors_piliqi_uuid_unique`, `kilometres_hors_piliqi_societe_id_unique`, `kilometres_hors_piliqi_annee_unique (societe_id, user_id, immatriculation_cle, annee)` (une saisie, essai T4 ; index du verrou) ; `kilometres_hors_piliqi_societe_fk`, `kilometres_hors_piliqi_compte_fk`.
- Déclencheur `garde_kilometres_hors_piliqi` (BEFORE INSERT OR UPDATE) : aucune modification (essai T4b) ; l'immatriculation d'un véhicule du compte (essai T4c).
- Sécurité au niveau des lignes : `kilometres_hors_piliqi_lecture`, `kilometres_hors_piliqi_ajout` (`societe_id` du contexte) ; `kilometres_hors_piliqi_verrou` (FOR UPDATE, `WITH CHECK (false)`) n'existe que pour le verrou `FOR NO KEY UPDATE` de la validation.
- Modèle : `KilometresHorsPiliqi`, `BelongsToSociete`, `$fillable = ['immatriculation', 'annee', 'kilometres']`.
- `app:verifier-isolation` : `SELECT k.id FROM kilometres_hors_piliqi k JOIN users u ON u.id = k.user_id WHERE u.societe_id <> k.societe_id;`.
- Tests : seconde saisie de l'année refusée, autre année permise ; modification refusée ; immatriculation hors des véhicules du compte refusée ; −1 et 1 000 001 refusés, 0 et 1 000 000 permis ; trajet sans la saisie de son année refusé (essai T5).

### trajets

- Niveau : société (sa charge porte l'établissement). Partie : societe/charges, lot L100. Nouvelle table.
- Rôle : le trajet d'une charge d'indemnités kilométriques et son calcul, posé une fois à la validation (`charges-et-tva.md:52`, `:53`).

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| user_id | bigint | non nul | `trajets_compte_fk` | compte qui se déplace, celui de la charge | action seule |
| vehicule_id | bigint | non nul | `trajets_vehicule_fk (societe_id, vehicule_id, user_id) → vehicules_personnels (societe_id, id, user_id)` | véhicule actif du même compte (essai T14), ou, pour le trajet nouveau de « Corriger », celui du trajet corrigé, même remplacé (essai T17) | formulaire, Véhicule |
| charge_id | bigint | non nul | `trajets_charge_fk (societe_id, charge_id) → charges (societe_id, id)` ; unique `trajets_charge_unique` | sa charge : origine `trajet`, nature `charge`, note de frais déposée par le compte, ou charge nouvelle de « Corriger » écrite par qui corrige, quand le trajet corrigé, extourné, est du même compte (essais T17, T17b) | action seule |
| date_trajet, annee | date ; smallint générée | non nul | — | année civile du cumul | formulaire, Date |
| depart, arrivee, motif | text | non nul | `trajets_textes_bornes` 1 à 160, 1 à 160, 1 à 255 | — | formulaire |
| aller_retour | boolean | false | — | — | formulaire, case |
| kilometres | integer | non nul | `trajets_kilometres_entiers` 1 à 100 000 | kilomètres entiers du trajet | formulaire |
| immatriculation_cle | text C | non nul | — | copiée du véhicule par le déclencheur | calculé |
| valide_le, bareme_annee, bareme, electrique, kilometres_avant, montant_avant, montant_apres, montant | timestamptz(0), smallint, jsonb, boolean, integer, bigint ×3 | nul | `trajets_calcul_complet` (0 ou 8), `trajets_calcul_coherent` (montant = après − avant ≥ 0, barème objet, année du barème ≤ année du trajet) | calcul à la validation : barème copié avec son année, cumul d'avant, B avant et après en centimes, montant | action seule (validation) |
| extourne_le | timestamptz(0) | nul | `trajets_extourne_apres_validation` | trajet extourné par « Corriger », hors du cumul | action seule |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clés : `trajets_pkey`, `trajets_uuid_unique`, `trajets_societe_id_unique`, `trajets_charge_unique` ; `trajets_societe_fk`, `trajets_compte_fk`, `trajets_vehicule_fk`, `trajets_charge_fk`.
- Déclencheurs : `garde_trajets` (BEFORE INSERT OR UPDATE) : véhicule actif du compte ; aucun calcul à l'ajout ; charge d'origine `trajet`, nature `charge`, non validée : la note de frais déposée par le compte, ou la charge nouvelle de « Corriger » dont le trajet corrigé, déjà extourné, est du même compte, avec son véhicule même remplacé (essais T17, T17b) ; trajet validé figé (essai T11) ; `extourne_le` une fois, avec la charge d'extourne (essais T13b, T13c) ; à la validation, carte grise du véhicule exigée (essai T7), `electrique` celui du véhicule, ligne de l'année de `kilometres_hors_piliqi` exigée (essai T5) et verrouillée `FOR NO KEY UPDATE`, `kilometres_avant` = kilomètres hors de PILIQI + trajets validés non extournés de l'année du compte pour cette immatriculation (essai T9). `garde_trajets_effaces` (BEFORE DELETE) : `piliqi_migrations` seul, trajet non validé. `trajets_charge_coherente` (contrainte différée) : par `charges_verifier_coherence`, une charge d'origine `trajet` a son trajet, validé avec elle, et prend son montant, sans TVA (essai T11c).
- Index : `trajets_cumul_idx (societe_id, user_id, immatriculation_cle, annee) INCLUDE (kilometres) WHERE valide_le IS NOT NULL AND extourne_le IS NULL` (cumul) ; `trajets_compte_idx (societe_id, user_id, date_trajet DESC, id DESC)` (trajets du compte, état annuel) ; `trajets_vehicule_idx (societe_id, vehicule_id, user_id)` (clé vers le véhicule, gel).
- Sécurité au niveau des lignes : `trajets_lecture` (`societe_id` du contexte) ; `trajets_ajout`, `trajets_modification` (charge dans `piliqi.etablissements_ecriture`) ; `trajets_suppression_fn_lecture`, `trajets_suppression_fn` (TO `piliqi_migrations`, trajet non validé, pour `supprimer_charge_non_validee`).
- Ce qui se fige : tout, une fois validé, sauf `extourne_le` (une fois). Conservation : dix ans ; seul un trajet non validé s'efface avec sa charge (`conservation-et-effacements.md:46`).
- Modèle : `Trajet`, `BelongsToSociete`, `$fillable = ['date_trajet', 'depart', 'arrivee', 'motif', 'aller_retour', 'kilometres']`.
- `app:verifier-isolation` : `SELECT t.id FROM trajets t JOIN vehicules_personnels v ON v.id = t.vehicule_id WHERE v.societe_id <> t.societe_id OR v.user_id <> t.user_id;` ; `… JOIN charges c ON c.id = t.charge_id LEFT JOIN trajets o ON o.charge_id = c.charge_d_origine_id WHERE c.societe_id <> t.societe_id OR (c.charge_d_origine_id IS NULL AND c.deposee_par_id IS DISTINCT FROM t.user_id) OR (c.charge_d_origine_id IS NOT NULL AND o.user_id IS DISTINCT FROM t.user_id);` ; `… JOIN users u ON u.id = t.user_id WHERE u.societe_id <> t.societe_id;`.
- Tests : 0 km refusé, 1 permis, 100 001 refusé ; exemple de la règle, 5 CV, 4 800 km, 320 km : 170,04 € (essai T10) ; second trajet au cumul de 5 120 km : 35,70 € (essai T12) ; trajet extourné hors du cumul (essai T13) ; électrique + 20 % avant l'arrondi ; demi-centime exact au centime supérieur ; barème de l'année d'avant tant que celui de l'année n'est pas publié ; véhicule remplacé refusé ; vendeur limité à ses trajets (action) ; « Corriger » d'un trajet validé par qui valide : extourne, trajet nouveau du même compte, cumul sans le trajet extourné, sans recalcul des suivants (essai T17 : 76,32 €) ; trajet d'un autre compte sur la charge nouvelle refusé (essai T17b).

## Validation d'un trajet

Dans la transaction de la validation de sa charge (E2), après la ligne de tête du journal d'audit :

1. Verrou `SELECT … FROM kilometres_hors_piliqi WHERE (societe_id, user_id, immatriculation_cle, annee) = (…) FOR NO KEY UPDATE` ; sans ligne, refus : la saisie des kilomètres hors de PILIQI se fait avant le premier trajet de l'année.
2. Cumul d'avant = kilomètres de cette ligne + somme des trajets validés non extournés (index `trajets_cumul_idx`), lu après le verrou.
3. Barème : le dernier publié à la date du trajet, lu dans la table du barème (point D14 de `charges.donnees-3.md`), copié dans `bareme` avec `bareme_annee` ; B(cumul) par la tranche de la puissance, majoré de 20 % si électrique, arrondi au centime le plus proche, un demi-centime exact au centime supérieur (`charges-et-tva.md:53`) ; `montant` = B(avant + km) − B(avant).
4. `UPDATE trajets` des huit colonnes du calcul ; la pièce est l'état du trajet, PDF établi par PILIQI, ligne de `pieces_de_charge` à `etat_du_trajet`, jamais comptée (`place-des-documents.md:14`), avec la carte grise lue par le véhicule, figé ; une ligne `sans_tva` du montant ; la charge validée, ses totaux = le montant (contrainte différée).

## Verrou du lien du cabinet

- Fonction `verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)`, créée par `societe/cabinet-comptable` (`liens_cabinet` est à elle), plpgsql `VOLATILE SECURITY DEFINER` (`FOR SHARE` est refusé dans une fonction `STABLE`), propriétaire `piliqi_migrations`, `EXECUTE` à `piliqi_app` seul (`tables-de-la-base.md:167`, `isolation-et-lectures.md:51`). Elle rend `(lien_id, societe_id, tous_les_etablissements, etablissements)`.
- Étapes : 1. `PERFORM … FROM liens_cabinet WHERE uuid = p_lien AND (cabinet_id = contexte OR (cabinet_id IS NULL AND societe_id = contexte)) FOR SHARE`, seul dans sa requête ; 2. puis, par des requêtes qui suivent le verrou et voient ce qui s'est validé pendant l'attente : lien `actif` (déclaration `declare` pour l'expert-comptable déclaré), cabinet vérifié (`validee_le`) et `active`, case accordée (`autorisations_cabinet`), établissement visé ouvert au lien (`tous_les_etablissements` ou `etablissements_cabinet`), fermé ou cédé compris (`charges-et-tva.md:49`), rôle du compte : `lire` pour toute l'équipe du dossier et le propriétaire du cabinet, `saisir` pour signataire, chef de mission, collaborateur comptable et assistant, `valider` pour les trois premiers (`isolation-espace-de-la-societe.md:64`) ; expert-comptable déclaré : le compte de `comptes_expert_comptable` de la déclaration (`:65`).
- Refus, sans rien écrire : « lien introuvable », « lien fini », « cabinet non vérifié ou non actif », « case non accordée », « établissement non ouvert », « compte non autorisé », « geste inconnu » (essais V1 à V20), rendus à l'écran par l'alerte commune du lien, sans rien révéler.
- Politiques de `liens_cabinet` pour elle seule, TO `piliqi_migrations` : `liens_cabinet_verrou_fn_lecture` (FOR SELECT) et `liens_cabinet_verrou_fn` (FOR UPDATE, `WITH CHECK (false)`), limitées au lien du contexte ; lectures `*_fn_lecture` sur `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `equipes_dossier`, `comptes_expert_comptable`.
- Usage : appelée en tête de la transaction de chaque geste du cabinet lié et de l'expert-comptable déclaré, lecture comprise ; pour écrire, l'action pose ensuite, par `set_config(…, true)`, `piliqi.societe_id` du client, `piliqi.etablissement_id` vide et les deux listes rendues (`tables-de-la-base.md:133`) ; le contexte revient de lui-même au `COMMIT` (essais E5, E9). `charges_a_valider_des_liens_du_cabinet` verrouille de même, en partage, les liens du compte par ordre d'`id`.
- En face, la fin du lien, le retrait d'une case ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture (`isolation-et-lectures.md:51`), à coder par `societe/cabinet-comptable`.

## Paires de concurrence (groupe `concurrence`)

- P1 : un geste tient le verrou du lien, la fin du lien attend (essai P1) ; de même le retrait de la case « Charges », d'un établissement ouvert, et le changement de rôle dans l'équipe.
- P2 : la fin du lien est en cours, le geste attend, puis voit le lien fini et refuse (essai P2) ; de même pour chaque retrait de l'alinéa précédent.
- P3 : deux validations de trajets du même compte et de la même immatriculation : la seconde attend la ligne de l'année et calcule sur le cumul de la première (essai P3).
- Et : validation contre suppression d'une même charge ; deux validations ; deux corrections ; deux envois qui dépassent la place (verrou de la ligne de la société par `societe/abonnement`) ; même jeton rejoué, une seule écriture ; dépôt de la carte grise contre « Remplacer » le véhicule.
