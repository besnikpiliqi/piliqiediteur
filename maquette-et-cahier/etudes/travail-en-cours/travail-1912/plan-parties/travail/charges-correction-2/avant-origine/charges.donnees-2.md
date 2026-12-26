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

# Données de la partie societe/charges (suite)

Suite de `charges.donnees.md` : ses règles communes (portées P-L et P-E, deux auteurs, rôles, conservation, tests communs) valent ici.

## Tables de la partie (suite)

### pieces_de_charge

- Niveau : société, suit sa charge. Partie : societe/charges. Migration existante `database/migrations/2026_10_15_100004_create_pieces_de_charge_table.php` et `cahier/2-base-de-donnees/pieces_de_charge.md`, à refaire (`charge_id` unique, un seul fichier ; `taille` en `unsignedInteger`). Rang 137.
- Rôle : les fichiers de la pièce d'une charge, jusqu'à dix dans leur ordre (`charges-et-tva.md:29`, `:30`), chacun entré par un envoi accepté (`fichiers_en_controle_societe`) ; aucun fichier ne s'y écrit sans être passé par la zone de contrôle.

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | — | action seule |
| charge_id | bigint | non nul | `pieces_de_charge_charge_fk` | charge de la pièce | action seule |
| ordre | smallint | non nul | `pieces_de_charge_ordre_borne` 1 à 10 ; unique parmi les fichiers non retirés | rang dans la pièce | formulaire (ordre de la zone de dépôt) |
| envoi | uuid | non nul | — | envoi d'où vient le fichier | action seule |
| facture_papier | boolean | false | — | photo ou PDF d'une facture papier (`emails-audit-fichiers.md:98`) | formulaire (case de l'envoi) |
| etat_du_trajet | boolean | false | `pieces_de_charge_etat_du_trajet` : PDF, jamais compté, jamais papier | état du trajet établi par PILIQI à la validation (`charges.donnees-4.md`) | action seule |
| nom | text | non nul | `pieces_de_charge_textes_bornes` 1 à 255 | nom réécrit par le serveur | action seule |
| type_mime | text | non nul | `pieces_de_charge_type_connu` : PDF, JPEG, PNG, HEIC | type lu dans le fichier | action seule |
| taille | bigint | non nul | `pieces_de_charge_taille_positive` ≥ 0 | octets mesurés par le serveur | action seule |
| compte_dans_la_place | boolean | non nul | — | compte dans « Stockage » (fichier 3, « Place des documents ») | action seule |
| empreinte | char(64) | non nul | `pieces_de_charge_empreintes_lisibles` (SHA-256 hexadécimal) | même fichier (`vitesse-et-tables-de-totaux.md:66`) | action seule |
| chemin_original | text | non nul | 1 à 255 | objet du stockage | action seule |
| chemin_affichage, empreinte_affichage | text, char(64) | nul | `pieces_de_charge_copie_d_une_photo` (exigés pour toute photo, seulement elle) | copie nettoyée de la photo, sans métadonnées, JPEG pour un HEIC (`emails-audit-fichiers.md:97`), jamais comptée (`place-des-documents.md:14`) | action seule |
| chemin_pdf_papier, empreinte_pdf_papier, horodatage_pdf_papier | text, char(64), timestamptz(0) | nul | `pieces_de_charge_pdf_d_une_photo_papier` (les trois pour une photo de facture papier, seulement elle) | PDF de la photo, avec son empreinte et son horodatage (`emails-audit-fichiers.md:98`), jamais compté (`place-des-documents.md:14`) | action seule |
| verrouillee_le | timestamptz(0) | nul | une fois posé, ne change plus | entrée au compartiment verrouillé, à la validation (`securite-du-code.md:38`) | action seule |
| analysee_le | timestamptz(0) | non nul | ne recule pas | dernier contrôle antivirus sans menace | action seule |
| bloquee_le, menace | timestamptz(0), text | nul | `pieces_de_charge_blocage_complet` | blocage au téléchargement, définitif | action seule |
| recu_le | timestamptz(0) | non nul | — | réception (UTC) | action seule |
| ajoutee_par_id, ajoutee_par_cabinet_id, ajoutee_cabinet_id, ajoutee_lien_id, ajoutee_par_nom | deux auteurs | nom non nul | `pieces_de_charge_un_auteur`, `pieces_de_charge_auteur_cabinet_lien` | qui a joint le fichier | action seule |
| retiree_le, retiree_par_id, retiree_par_cabinet_id, retiree_cabinet_id, retiree_lien_id, retiree_par_nom | deux auteurs | nul | `pieces_de_charge_retrait_complet`, `pieces_de_charge_retrait_cabinet_lien` | retiré avant la validation, gardé (« remplacer garde l'ancienne pièce ») | action seule |
| remplacee_par_id | bigint | nul | `pieces_de_charge_remplacee_si_retiree` ; `pieces_de_charge_remplacee_par_fk` | fichier qui le remplace | action seule |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clés étrangères : `pieces_de_charge_societe_fk`, `pieces_de_charge_charge_fk`, `pieces_de_charge_remplacee_par_fk`, `pieces_de_charge_ajoutee_par_fk`, `pieces_de_charge_ajoutee_lien_fk`, `pieces_de_charge_ajoutee_lien_cabinet_fk`, `pieces_de_charge_ajoutee_par_cabinet_fk`, `pieces_de_charge_retiree_par_fk`, `pieces_de_charge_retiree_lien_fk`, `pieces_de_charge_retiree_lien_cabinet_fk`, `pieces_de_charge_retiree_par_cabinet_fk`. Clé primaire `pieces_de_charge_pkey` ; unicités `pieces_de_charge_uuid_unique`, `pieces_de_charge_societe_id_unique`.
- Déclencheurs :
  - `pieces_de_charge_ajout` (BEFORE INSERT) : verrouille la charge (`SELECT etat … FOR NO KEY UPDATE`) et refuse un fichier joint à une charge validée ou disparue, par un comptable sans lien actif, ou déjà retiré, bloqué ou verrouillé.
  - `pieces_de_charge_jamais_modifiees` (BEFORE UPDATE) : rien ne change d'un fichier ; seuls avancent `analysee_le`, le blocage (une fois), `verrouillee_le` (une fois) et, avant la validation de sa charge, verrouillée de même, le retrait et le remplacement (essai R4).
  - `pieces_de_charge_jamais_supprimees` (BEFORE DELETE) : seule la fonction `supprimer_charge_non_validee` efface.
  - `charges_coherente_pieces` (contrainte différée) : la charge validée garde au moins un fichier non retiré.
- Index : `pieces_de_charge_charge_ordre_idx (societe_id, charge_id, ordre, id)` (fenêtre « Pièce de la charge », liste des fichiers dans l'ordre, nombre de fichiers des 50 lignes d'une page par `charge_id = ANY(…)`) ; uniques partielles `pieces_de_charge_ordre_unique (societe_id, charge_id, ordre) WHERE retiree_le IS NULL` et `pieces_de_charge_meme_fichier_unique (societe_id, charge_id, empreinte) WHERE retiree_le IS NULL` ; `pieces_de_charge_empreinte_idx (societe_id, empreinte)` (« pièce déjà déposée », F20.6, N10.4 ; `vitesse-et-tables-de-totaux.md:66`) ; `pieces_de_charge_place_idx (societe_id) INCLUDE (taille) WHERE compte_dans_la_place` (contrôle de la nuit de `place_documents`, `vitesse-et-tables-de-totaux.md:97`) ; `pieces_de_charge_remplacee_par_idx`, `pieces_de_charge_ajoutee_par_idx`, `pieces_de_charge_ajoutee_lien_idx`, `pieces_de_charge_ajoutee_par_cabinet_idx`, `pieces_de_charge_retiree_par_idx`, `pieces_de_charge_retiree_lien_idx`, `pieces_de_charge_retiree_par_cabinet_idx` (clés).
- Sécurité au niveau des lignes : `pieces_de_charge_lecture` (SELECT, `societe_id` du contexte et `EXISTS` de sa charge, donc P-L), `pieces_de_charge_ajout` et `pieces_de_charge_modification` (P-E par la charge) ; aucune politique DELETE pour `piliqi_app`. Pour les fonctions : `pieces_de_charge_suppression_fn_lecture`, `pieces_de_charge_suppression_fn`, `pieces_de_charge_lecture_par_le_lien_fn`. La pièce d'une charge `facture_de_piliqi` ne s'ouvre qu'à qui voit tous les établissements (garde de l'action, `charges-et-tva.md:21`).
- Ce qui se fige : tout le fichier dès son ajout ; il ne se retire plus quand sa charge est validée. Conservation : dix ans avec sa charge validée, au compartiment verrouillé ; effacé avec sa charge non validée.
- Modèle : `PieceDeCharge`, `BelongsToSociete`, `$fillable = []` (tout vient de l'envoi contrôlé).
- `app:verifier-isolation` : `SELECT p.id FROM pieces_de_charge p JOIN charges c ON c.id = p.charge_id WHERE c.societe_id <> p.societe_id;` ; `… JOIN pieces_de_charge r ON r.id = p.remplacee_par_id WHERE r.societe_id <> p.societe_id OR r.charge_id <> p.charge_id;` ; `… JOIN users u ON u.id IN (p.ajoutee_par_id, p.retiree_par_id) WHERE u.societe_id <> p.societe_id;` ; `… JOIN users u ON u.id = p.ajoutee_par_cabinet_id AND u.societe_id IS DISTINCT FROM p.ajoutee_cabinet_id;` (de même pour le retrait) ; `… JOIN liens_cabinet l ON l.id IN (p.ajoutee_lien_id, p.retiree_lien_id) WHERE l.societe_id <> p.societe_id;`.
- Tests : onze fichiers refusés, dix permis ; même empreinte deux fois dans une pièce refusée ; ordre en double refusé ; photo sans copie nettoyée refusée, PDF avec copie refusé (essai T15b) ; photo de facture papier sans son PDF refusée (essai T15) ; état du trajet compté refusé ; modification d'un fichier refusée ; retrait après validation refusé ; validation sans fichier refusée ; suppression directe refusée ; pièce d'une facture de PILIQI cachée à l'administrateur d'une sélection.

### fichiers_en_controle_societe

- Niveau : société (zone de contrôle), pour une charge ou une fiche de fournisseur. Partie : societe/charges. Nouvelle (aucune migration) : `cahier/2-base-de-donnees/fichiers_en_controle_societe.md`, complété. Rang 139 ; à créer avec L34, ses premiers écrivains (`charges.md`, point ouvert 13).
- Rôle : un fichier envoyé attend ses contrôles hors de toute pièce, lisible par personne ; accepté, il rejoint sa pièce dans la transaction qui relit son document ; refusé, il s'efface aussitôt (`emails-audit-fichiers.md:102`). Sert aussi les documents d'une fiche de fournisseur (`role = document_fournisseur`), que `societe/fournisseurs` envoie par l'action d'envoi de cette partie, jamais par une écriture directe, et la carte grise d'un véhicule (`role = carte_grise`, lot L100, `charges.donnees-4.md`).

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id | communes | non nul | — | l'écran relit ses envois par uuid (`vitesse-et-tables-de-totaux.md:67`) | action seule |
| envoi, ordre | uuid, smallint | non nul | unique `(societe_id, envoi, ordre)` ; `fichiers_en_controle_societe_ordre_borne` 1 à 10 | envoi d'une zone de dépôt, rang du fichier | action seule |
| role | text | non nul | `fichiers_en_controle_societe_role_connu`, `fichiers_en_controle_societe_un_seul_document` | pièce de charge, document de fournisseur ou carte grise (jamais comptée, essai T8d) | action seule |
| charge_id, fournisseur_id, vehicule_id | bigint | nul | `fichiers_en_controle_societe_un_seul_document` (un seul selon le rôle) ; `fichiers_en_controle_societe_vehicule_fk` | document visé, déjà enregistré ; véhicule du compte qui envoie | action seule |
| libelle | text | nul | 1 à 120 | libellé d'un document de fournisseur | formulaire (`societe/fournisseurs`) |
| facture_papier | boolean | false | — | comme la pièce | formulaire |
| nom, taille, compte_dans_la_place | text, bigint, boolean | non nul | `fichiers_en_controle_societe_textes_bornes` (nom, chemin, libellé, auteur) ; `fichiers_en_controle_societe_taille_positive` ≥ 0 | nom réécrit, taille mesurée, marque « compte » fixée à la réception | action seule |
| empreinte | char(64) | nul | `fichiers_en_controle_societe_empreinte_lisible` | posée à la fin du contrôle | action seule |
| chemin_zone | text | non nul | 1 à 255 | objet de la zone de contrôle | action seule |
| etat | text | `'en_controle'` | `fichiers_en_controle_societe_etat_connu` : en_controle, accepte, refuse ; `fichiers_en_controle_societe_fin_du_controle` | une seule fin (essai R24) | action seule |
| raison_refus | text | nul | `fichiers_en_controle_societe_refus_connu` : type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti, fichier_en_double | raison gardée aussi au journal | action seule |
| piece_de_charge_id, piece_jointe_fournisseur_id | bigint | nul | `fichiers_en_controle_societe_jointe_si_acceptee` ; clés `fichiers_en_controle_societe_piece_fk`, `fichiers_en_controle_societe_piece_jointe_fk` | ligne de la pièce rejointe, une fois | action seule |
| jointe_au_vehicule | boolean | false | `fichiers_en_controle_societe_jointe_si_acceptee` | carte grise posée sur son véhicule, une fois | action seule |
| ajoute_par_id, ajoute_par_cabinet_id, ajoute_cabinet_id, ajoute_lien_id, ajoute_par_nom | deux auteurs | nom non nul | `fichiers_en_controle_societe_un_auteur`, `fichiers_en_controle_societe_cabinet_lien` | qui envoie | action seule |
| envoye_le, termine_le | timestamptz(0) | envoi non nul | `fichiers_en_controle_societe_fin_du_controle` | début et fin du contrôle | action seule |

- Clé primaire `fichiers_en_controle_societe_pkey` ; unicités `fichiers_en_controle_societe_uuid_unique`, `fichiers_en_controle_societe_societe_id_unique`, `fichiers_en_controle_societe_envoi_ordre_unique`. Clés étrangères : `fichiers_en_controle_societe_societe_fk`, `fichiers_en_controle_societe_charge_fk`, `fichiers_en_controle_societe_fournisseur_fk`, `fichiers_en_controle_societe_piece_fk`, `fichiers_en_controle_societe_piece_jointe_fk`, `fichiers_en_controle_societe_ajoute_par_fk`, `fichiers_en_controle_societe_lien_fk`, `fichiers_en_controle_societe_lien_cabinet_fk`, `fichiers_en_controle_societe_par_cabinet_fk`.
- Écarts au `cahier/2` (sans changer de décision) : `taille` en `bigint` (comme la place) ; `chemin_zone` non nul, l'objet s'effaçant à part et la ligne restant 30 jours ; `role` `piece_de_charge` ou `document_fournisseur` (le `cahier/2` en avait deux pour le fournisseur, réunis par `libelle`) ; pas de colonne `jeton` (le jeton va à `actions_traitees_de_la_societe`, `commun/demandes-repetees`) ; auteur du cabinet permis (point ouvert D5).
- Déclencheurs : `fichiers_en_controle_societe_ajout` (BEFORE INSERT) : verrouille la charge (`FOR NO KEY UPDATE`) et refuse un envoi pour une charge validée ou disparue, un envoi déjà terminé ou joint, un comptable sans lien actif (essai R25), une carte grise envoyée par un autre compte que celui du véhicule, pour un véhicule remplacé ou qui a déjà la sienne (essais T8, T8b) ; `fichiers_en_controle_societe_etat_une_fois` (BEFORE UPDATE) : rien ne change que l'état, sa raison, sa fin et son empreinte, une fois, puis la pièce jointe, une fois (essai R24) ; `fichiers_en_controle_societe_effaces` (BEFORE DELETE) : seules les fonctions de la base effacent.
- Index : `fichiers_en_controle_societe_envoi_ordre_unique` (fichiers d'un envoi, suivi à l'écran) ; `fichiers_en_controle_societe_uuid_unique` (relecture d'un envoi par l'écran) ; `fichiers_en_controle_societe_attente_idx (societe_id, envoye_le) WHERE etat = 'en_controle'` (tâche de chaque envoi qui, au bout de deux minutes sans réponse de l'antivirus, refuse et efface, `emails-audit-fichiers.md:102` ; contrôle de la nuit) ; `fichiers_en_controle_societe_envoye_le_idx (societe_id, envoye_le, id)` (effacement des envois de plus de 30 jours) ; `fichiers_en_controle_societe_place_idx (societe_id) INCLUDE (taille) WHERE compte_dans_la_place AND etat <> 'refuse' AND non joint` (contrôle de la nuit de la place) ; `fichiers_en_controle_societe_charge_idx`, `fichiers_en_controle_societe_fournisseur_idx`, `fichiers_en_controle_societe_piece_idx`, `fichiers_en_controle_societe_piece_jointe_idx`, `fichiers_en_controle_societe_ajoute_par_idx`, `fichiers_en_controle_societe_lien_idx`, `fichiers_en_controle_societe_par_cabinet_idx` (clés ; « un fichier de cette charge est en contrôle »).
- Sécurité au niveau des lignes : `fichiers_en_controle_societe_lecture`, `fichiers_en_controle_societe_ajout`, `fichiers_en_controle_societe_modification` (`TO piliqi_app`) : envoi pour une charge, portée de sa charge (P-L, P-E) ; pour un fournisseur, espace de la société seulement (`etablissement_id` vide) ; pour une carte grise, la société du contexte. `fichiers_en_controle_societe_fn_lecture` et `fichiers_en_controle_societe_suppression_fn` (`TO piliqi_migrations`, société du contexte) pour les effacements.
- Ce qui se fige : tout sauf la fin du contrôle et la jointure, une fois chacune. Conservation : 30 jours (`conservation-et-effacements.md:41`) ; le fichier refusé s'efface de la zone aussitôt, sa ligne et l'audit gardant la trace.
- Modèle : `FichierEnControleSociete`, `BelongsToSociete`, `$fillable = []`.
- `app:verifier-isolation` : `SELECT f.id FROM fichiers_en_controle_societe f LEFT JOIN charges c ON c.id = f.charge_id LEFT JOIN fournisseurs o ON o.id = f.fournisseur_id WHERE c.societe_id <> f.societe_id OR o.societe_id <> f.societe_id;` ; `… JOIN pieces_de_charge p ON p.id = f.piece_de_charge_id WHERE p.societe_id <> f.societe_id OR p.charge_id IS DISTINCT FROM f.charge_id;` ; `… JOIN pieces_jointes_fournisseurs p ON p.id = f.piece_jointe_fournisseur_id WHERE p.societe_id <> f.societe_id OR p.fournisseur_id IS DISTINCT FROM f.fournisseur_id;` ; `… JOIN vehicules_personnels v ON v.id = f.vehicule_id WHERE v.societe_id <> f.societe_id OR v.user_id IS DISTINCT FROM f.ajoute_par_id;` ; auteurs et lien comme pour la pièce.
- Tests : chaque raison de refus ; carte grise d'un autre compte, d'un véhicule remplacé ou en double refusée ; antivirus muet deux minutes ; seconde fin refusée ; jointure à une autre pièce refusée ; envoi pour une charge validée refusé ; envoi sans charge ni fournisseur refusé ; suppression directe refusée ; effacement à 30 jours et 29 jours ; lecture d'un envoi d'une charge d'un autre établissement : 0 ligne.

### lignes_de_charge

- Niveau : société, suit sa charge. Partie : societe/charges. Migration existante `database/migrations/2026_10_15_100003_create_lignes_de_charge_table.php` et `cahier/2-base-de-donnees/lignes_de_charge.md`, à refaire (unicité (charge, version, taux) : deux natures au même taux ; colonnes manquantes). Rang 171.
- Rôle : une ligne par taux et par nature de la pièce (`charges-et-tva.md:37`, `:61`) ; la version des chiffres est remplacée en entier avant la validation (DELETE puis INSERT, aucune colonne `version`).

| Colonne | Type | Nul, défaut | Contrôle | Sens, règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id, charge_id | communes | non nul | `lignes_de_charge_charge_fk` | — | action seule |
| rang | smallint | non nul | `lignes_de_charge_rang_positif` ; unique `(societe_id, charge_id, rang)` | ordre des lignes | action seule |
| nature | text | non nul | `lignes_de_charge_nature_connue` (13 natures : toute_la_tva, véhicules, carburants, logement, transport, cadeau) | propose le pourcentage (`charges-et-tva.md:61`-`:69`) | formulaire (Nature de la ligne) |
| affectation | text | nul | `lignes_de_charge_affectation_connue` : taxees, exonerees, mixte ; `lignes_de_charge_mixte_avec_tva` | société mixte (`prorata-et-credit-de-tva.md`) | formulaire |
| taux | smallint | nul = sans TVA | `lignes_de_charge_taux_connu` (2000, 1300, 1000, 850, 550, 210, 175, 105, 90, 0) ; `lignes_de_charge_sans_tva_sans_taux` | taux de la liste datée à la date de la pièce | formulaire (Taux) |
| sans_tva | boolean | false | `lignes_de_charge_sans_tva_ni_taxe` | « sans TVA » | formulaire |
| ht | bigint | non nul | `lignes_de_charge_montants` ≥ 0 | HT, ou montant sans TVA | formulaire (HT) |
| taxe_de_la_piece | bigint | 0 | ≤ ht, seulement sans TVA | taxe (TGCA) d'une pièce de Saint-Martin, pour l'état de la TGCA seul (`territoires-et-ventes-hors-de-france.md:34`) | formulaire (Taxe de la pièce) |
| tva, ttc | bigint | non nul | TTC = HT + TVA ; TVA nulle à 0 % et sans TVA | TVA = HT × taux arrondie une fois, ou recopiée à un centime près (`:37`) ; ligne autoliquidée : TVA due en entier (`:78`), TTC = HT + TVA comme dans la fenêtre (F10.13, essai E11), « TTC de la pièce » affiché = HT (point ouvert D12) | formulaire (TVA) ; TTC calculé |
| pourcentage_nature | integer | non nul | `lignes_de_charge_pourcentages_bornes` 0 à 100 | pourcentage de la nature | calculé, corrigé par qui valide |
| prorata_applique | integer | nul | 0 à 100 ; `lignes_de_charge_prorata_des_mixtes` | prorata d'une ligne mixte | calculé (`societe/credit-de-tva-et-prorata`) |
| tva_deductible | bigint | non nul | 0 à TVA | TVA × pourcentage (× prorata), arrondie une fois (`:70`) | formulaire (qui valide) ; calculé sinon |
| tva_a_verifier | boolean | false | — | écart de plus d'un centime confirmé | calculé |
| immobilisation, immeuble | boolean | false | `lignes_de_charge_immeuble_immobilise` | ligne 19 de la CA3 (`:38`) | formulaire |
| beneficiaire, nature_article | text | nul | `lignes_de_charge_cadeau_beneficiaire` (exigés pour un cadeau, seulement lui) ; `lignes_de_charge_textes_bornes` 1 à 120, 1 à 80 | cumul des cadeaux (`:71`) | formulaire |
| beneficiaire_cle | text C, générée | — | — | cumul sans casse ni accents | calculé |
| created_at, updated_at | timestamptz(0) | non nul | — | UTC | action seule |

- Clé primaire `lignes_de_charge_pkey` ; unicités `lignes_de_charge_uuid_unique`, `lignes_de_charge_societe_id_unique`, `lignes_de_charge_rang_unique`. Clés étrangères : `lignes_de_charge_societe_fk`, `lignes_de_charge_charge_fk`.
- Déclencheurs : `lignes_de_charge_d_une_charge_validee` (BEFORE INSERT OR UPDATE OR DELETE) : verrouille la charge (`FOR NO KEY UPDATE`), refuse toute écriture si elle est validée ou disparue, et tout déplacement d'une ligne (essais R3, R21) ; `charges_coherente_lignes` (contrainte différée) : totaux de la charge égaux à ses lignes.
- Index : `lignes_de_charge_rang_unique` (lignes d'une charge dans l'ordre : fenêtre, « La pièce », état des charges) ; `lignes_de_charge_cadeaux_idx (societe_id, beneficiaire_cle, nature_article, charge_id) WHERE nature = 'cadeau'` (cumul par bénéficiaire, année et nature d'article, `:71`-`:73`) ; `lignes_de_charge_immobilisations_idx (societe_id, charge_id) WHERE immobilisation` (ligne 19 de la CA3, fiches d'immobilisation) ; `lignes_de_charge_mixtes_idx (societe_id, charge_id) WHERE affectation = 'mixte'` (régularisation du prorata, `isolation-espace-de-la-societe.md:31`).
- Sécurité au niveau des lignes : `lignes_de_charge_lecture`, `lignes_de_charge_ajout`, `lignes_de_charge_modification`, `lignes_de_charge_suppression` (par la charge, P-L et P-E) ; `lignes_de_charge_suppression_fn_lecture`, `lignes_de_charge_suppression_fn`, `lignes_de_charge_lecture_par_le_lien_fn` pour les fonctions.
- Ce qui se fige : tout à la validation de la charge. Conservation : dix ans avec elle.
- Modèle : `LigneDeCharge`, `BelongsToSociete`, `$fillable = ['nature', 'affectation', 'taux', 'sans_tva', 'ht', 'taxe_de_la_piece', 'tva', 'tva_deductible', 'immobilisation', 'immeuble', 'beneficiaire', 'nature_article']` (TTC, pourcentage, prorata et marque calculés par l'action).
- `app:verifier-isolation` : `SELECT x.id FROM lignes_de_charge x JOIN charges c ON c.id = x.charge_id WHERE c.societe_id <> x.societe_id;`.
- Tests : chaque nature avec son pourcentage ; taux hors liste refusé ; TTC faux refusé ; déductible > TVA refusé ; mixte sans prorata, ou sans TVA, refusée ; immeuble sans immobilisation refusé ; cadeau sans bénéficiaire refusé ; écriture sur une charge validée refusée ; totaux faux à la validation refusés.

### Fonctions de la base de la partie

Toutes `SECURITY DEFINER` (sauf `charges_verifier_coherence` et `charges_garde_lien_actif`), propriétaire `piliqi_migrations` (`NOBYPASSRLS`, donc limitées par leurs politiques `*_fn`), `SET search_path = pg_catalog, public, pg_temp`, `EXECUTE` à `piliqi_app` seul.

- `supprimer_charge_non_validee(uuid)` (E7) : verrouille la charge non validée de P-E (`FOR UPDATE`), rend les objets à effacer (`chemin`, `taille`, `compte_dans_la_place`) : fichiers de la pièce, retirés compris, copie nettoyée d'une photo et PDF d'une photo de facture papier (taille 0, jamais comptés), envois non refusés et non joints ; puis efface envois, trajet non validé, fichiers, lignes et charge (essai T14b). L'action, dans la même transaction : ligne d'audit, retrait de chaque fichier compté par la fonction de `societe/abonnement` qui retire un fichier effacé (point D16 de `charges.donnees-3.md`), effacement des objets après la validation de la transaction. Charge validée, d'un autre établissement ou d'une autre société : « introuvable » (essais R5, R18, S1).
- `effacer_envois_de_charges_echus()` : tâche de chaque nuit, une société à la fois (`piliqi.societe_id` posé ; sans lui, refus) ; efface les envois terminés de plus de 30 jours et rend `chemin`, `taille`, `compte_dans_la_place`, `a_effacer` (accepté jamais joint, ni à une pièce ni à un véhicule : la jonction n'a pas abouti ; une charge supprimée emporte aussitôt ses envois, `conservation-et-effacements.md:46`, `place-des-documents.md:17`). L'objet s'efface et la place se rend seulement quand `a_effacer` et `compte_dans_la_place` ; un refusé a déjà quitté la zone.
- Lectures du cabinet lié, depuis l'espace du cabinet (`piliqi.societe_id` = le cabinet ; charges et pièces : `isolation-espace-de-la-societe.md:64` ; compteur de l'accueil : `isolation-cabinets.md:35`), dans la transaction de la page, après `verrouiller_lien_du_cabinet(…, 'lire')` (`charges.donnees-4.md`) ; chacune prend le compte en paramètre (`tables-de-la-base.md:125`) et revérifie, sans verrou, lien actif, case, cabinet vérifié et actif, compte de l'équipe du dossier ou propriétaire du cabinet (essais K16 à K18) : `lien_actif_du_cabinet_pour_les_charges(lien, compte)` (point D3), `charges_du_lien_du_mois(lien, compte, mois, établissement, « Toute la société » seulement, curseur)` (liste du mois, 50 par page, curseur `(type, date_piece, id)`, `type` nul en dernier), `grille_des_charges_du_lien(lien, compte, année, …)` (tableau type × mois), `lignes_d_une_charge_du_lien`, `fichiers_d_une_charge_du_lien` (pièce d'une facture de PILIQI seulement si le lien ouvre tous les établissements), `charges_a_valider_des_liens_du_cabinet(compte)` (compteur de chaque dossier, `charges_a_valider_idx` ; plpgsql `VOLATILE`, il verrouille en partage les liens du compte par ordre d'`id`, rien pour un cabinet non vérifié). Charges de « Toute la société » toujours comprises, des autres établissements jamais ; aucun `id` rendu, seulement des uuid (essais K1 à K14 ; K13 : un lien ne se lit que depuis son cabinet). Elles ne lisent pas `fonctions_societe` : la garde commune le fait avant (fichier 3).
- `charges_verifier_coherence(societe, charge, doit_exister)` et `charges_garde_lien_actif(societe, lien)` : voir les déclencheurs ; fonctions ordinaires, sans `SECURITY DEFINER`, appelées par eux.
- Place : cette partie appelle, sans les créer, les fonctions de `societe/abonnement` (point D16 de `charges.donnees-3.md`).

### Circuit d'une pièce, validation et concurrence

1. Dépôt (E1, E2, E10, H1, H2) : l'action écrit la charge (`a_valider` ou `piece_sans_chiffres`, jamais `validee`) et ses lignes ; puis, pour chaque fichier, après la ligne de tête de l'audit et le contrôle de la place, une ligne `fichiers_en_controle_societe` (`en_controle`) et l'objet dans la zone ; la transaction se valide. Les contrôles tournent hors de toute transaction ouverte.
2. Fin du contrôle : dans une transaction qui relit la charge dans sa portée, l'envoi passe `accepte` (empreinte posée), le fichier s'écrit dans `pieces_de_charge` (même ordre, même envoi), l'envoi reçoit `piece_de_charge_id` ; ou `refuse`, objet effacé, place rendue.
3. « Née validée » (E2, E4) : quand qui valide a écrit la charge avec ses chiffres et sa pièce, la validation (`etat = 'validee'`, auteur, `mois_tva_fixe`) se fait dans la transaction qui joint le dernier fichier accepté, ou après, jamais avant (`charges_coherente`, essai R26). Essai E8 : envoi, validation refusée pendant le contrôle, acceptation, jonction, validation.
4. Concurrence (groupe `concurrence`, deux sessions ; verrou du lien et trajets : `charges.donnees-4.md`) : valider pendant l'ajout d'une ligne, d'un fichier ou d'un envoi, pendant le retrait d'un fichier : le second attend le verrou `FOR NO KEY UPDATE` de la charge puis échoue ou voit la charge validée ; deux « Corriger » : un seul passe (`charges_un_remplacement_unique` à l'écriture de la charge nouvelle, `charges_une_extourne_unique` à celle de l'extourne) ; deux validations : la seconde trouve la charge validée (`charges_validee_figee`) ; suppression pendant la fin d'un contrôle : l'une attend le verrou de la charge ; si la suppression passe d'abord, l'envoi est effacé avec elle, place rendue une fois, et le contrôle qui finit ne trouve plus l'envoi et n'efface que l'objet de la zone ; deux dépôts du même numéro par deux personnes : l'index de doublon et le jeton refusent le second dans la portée.
5. « Corriger » (O5, E6). Avec une pièce lisible nouvelle : l'action écrit la charge nouvelle (`nature = 'charge'`, `charge_d_origine_id`, `motif_correction`, `a_valider`), ses lignes et l'envoi de la pièce (non comptée dans la place) ; la transaction qui joint le dernier fichier accepté écrit l'extourne (validée, sans pièce) et valide la charge nouvelle, ensemble ; pièce refusée : la charge nouvelle reste à valider, sans extourne, jusqu'à une autre pièce ou sa suppression. Sans pièce nouvelle (chiffres mal lus) : une seule transaction écrit l'extourne validée et la charge nouvelle validée, dont les lignes de `pieces_de_charge` nomment les objets de la charge d'origine (même `empreinte`, même chemin, `compte_dans_la_place` faux) ; un objet ne s'efface qu'avec la dernière ligne qui le nomme. « Corriger » un avoir suit le même chemin avec une `extourne_avoir` et un avoir nouveau. L'essai E6 écrit d'un coup la pièce de la charge nouvelle : il éprouve les contraintes ; l'ordre des transactions se teste dans le lot (groupe `concurrence`).

## Tables d'autres parties

### Tables lues

| Table | Partie propriétaire | Colonnes lues | Lecture permise |
|---|---|---|---|
| `societes` | societe/identite | id, type, état (suspendue, résiliée, close), `validee_le`, `types_de_charge_habituels` (point D15) | société active seule (`SocieteScope`, `isolation-et-lectures.md:30`), sans lecture hors portée ; `charges-et-tva.md:49` ; le cabinet : sa propre ligne, par `verrouiller_lien_du_cabinet` |
| `etablissements` | societe/etablissements | id, uuid, nom, territoire, fermé ou cédé | ceux de la société active (`SocieteScope`, `isolation-et-lectures.md:30`), de la portée de la personne ; dans le panneau, le sien seul |
| `users` | societe/comptes | id, societe_id, nom ; autorisations « Charges » | comptes de la société active (`SocieteScope`, `isolation-et-lectures.md:30`), sans lecture hors portée ; comptes du cabinet et de l'expert-comptable déclaré : clés seules, le nom de l'auteur est copié sur la ligne (`deposee_par_nom` et les autres) |
| `fournisseurs` | societe/fournisseurs | id, uuid, nom, archivé | `isolation-espace-de-la-societe.md:66` ; `isolation-et-lectures.md:38` |
| `pieces_jointes_fournisseurs` | societe/fournisseurs | id, fournisseur_id (clé de l'envoi) | société active (`SocieteScope`, `isolation-et-lectures.md:30`), sans lecture hors portée |
| `liens_cabinet`, `etablissements_cabinet`, `autorisations_cabinet`, `dossiers_cabinet`, `equipes_dossier`, `comptes_expert_comptable` | societe/cabinet-comptable | id, uuid, cabinet_id, etat, tous_les_etablissements ; établissements ouverts ; case « Charges » ; équipe et rôle du compte ; compte de l'expert-comptable déclaré, par `verrouiller_lien_du_cabinet` et les fonctions de lecture | `isolation-espace-de-la-societe.md:64`, `:65` ; `isolation-cabinets.md:33`, `:35` ; `cabinet-hors-des-etablissements.md:16` |
| `fonctions_societe` | societe/fonctions-et-options | fonction, début, fin, le jour même | `abonnements-formules.md:31` ; cabinet par le lien actif : `isolation-cabinets.md:33` |
| `place_documents` | societe/abonnement | par sa fonction seulement | `vitesse-et-tables-de-totaux.md:97` |
| `factures_achat` | etablissement/factures-d-achat | numéro PILIQI, date, établissement, fournisseur, numéro du fournisseur en forme compacte, TTC, des seules paires avec une charge | `isolation-espace-de-la-societe.md:55` (« À faire » et carte « Achats à vérifier » de l'espace de la société, `charges-et-tva.md:42`), chaque paire seulement quand la personne voit ses deux pièces ; côté charges, `charges_fournisseur_numero_idx` |
| `factures_recues` | sans partie (point ouvert D4) | rien en direct : « Importer en charge » reçoit le fichier et les montants de l'action de sa partie | aucune lecture nommée (point ouvert D4) |
| TVA collectée et achats du mois (`TvaDeLaPeriode`) | societe/tva | totaux du mois | par la fonction de `societe/tva` (`tva-exigible-et-regimes.md:15`), pour ce que la page montre (`charges-et-tva.md:85` à `:87`) ; « Toute la société » : `isolation-espace-de-la-societe.md:27` |
| `credits_de_tva` | societe/credit-de-tva-et-prorata | crédit reporté de la période, prorata | `isolation-espace-de-la-societe.md:31`, `:68`, `:69` |
| barème kilométrique | référentiel du site, sans partie (point D14) | barème publié à la date du trajet, copié dans le trajet sans clé | `isolation-et-lectures.md:55` |

### Tables écrites, par l'action de leur partie

- `journal_audit` : `commun/emails-audit-et-fichiers` (chaque geste, anciennes et nouvelles valeurs, `charges-et-tva.md:48`).
- `actions_traitees_de_la_societe` : `commun/demandes-repetees` (jeton de chaque geste, `demandes-repetees.md`).
- `place_documents` : `societe/abonnement`, par ses trois fonctions (ajout d'un envoi, retrait d'un fichier effacé, seuils ; point D16).
- `societes.types_de_charge_habituels` : `societe/identite`, par son action (point D15).
- `notifications` : `commun/cloche` (renvoi, « À faire »).
- `ecritures` : `commun/ecritures-comptables` à la validation (`charges.ecrans.md`, E2, E4).
- `immobilisations` : `societe/immobilisations` (ligne `immobilisation` validée, exercice « Tenue dans PILIQI »).
- `pieces_jointes_fournisseurs` : `societe/fournisseurs`, qui écrit aussi ses envois dans `fichiers_en_controle_societe` par l'action de cette partie.
- `factures_recues` : « Importée en charge », par l'action de sa partie (point ouvert D4).
