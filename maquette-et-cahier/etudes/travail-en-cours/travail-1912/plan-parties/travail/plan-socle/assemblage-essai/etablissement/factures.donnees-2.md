---
paths:
  - "database/migrations/*_create_lignes_facture_table.php"
  - "app/Domain/Facturation/Models/LigneFacture.php"
  - "tests/Feature/**/LigneFacture*"
  - "tests/Unit/**/LigneFacture*"
  - "database/migrations/*_create_preuves_operation_table.php"
  - "app/Domain/Facturation/Models/PreuveOperation.php"
  - "tests/Feature/**/PreuveOperation*"
  - "tests/Unit/**/PreuveOperation*"
  - "database/migrations/*_create_annulations_preuve_operation_table.php"
  - "app/Domain/Facturation/Models/AnnulationPreuveOperation.php"
  - "tests/Feature/**/AnnulationPreuveOperation*"
  - "tests/Unit/**/AnnulationPreuveOperation*"
  - "database/migrations/*_create_bordereaux_detaxe_table.php"
  - "app/Domain/Facturation/Models/BordereauDetaxe.php"
  - "tests/Feature/**/BordereauDetaxe*"
  - "tests/Unit/**/BordereauDetaxe*"
  - "database/migrations/*_create_tickets_bordereau_detaxe_table.php"
  - "app/Domain/Facturation/Models/TicketBordereauDetaxe.php"
  - "tests/Feature/**/TicketBordereauDetaxe*"
  - "tests/Unit/**/TicketBordereauDetaxe*"
  - "database/migrations/*_create_annulations_bordereau_detaxe_table.php"
  - "app/Domain/Facturation/Models/AnnulationBordereauDetaxe.php"
  - "tests/Feature/**/AnnulationBordereauDetaxe*"
  - "tests/Unit/**/AnnulationBordereauDetaxe*"
  - "database/migrations/*_create_visas_detaxe_table.php"
  - "app/Domain/Facturation/Models/VisaDetaxe.php"
  - "tests/Feature/**/VisaDetaxe*"
  - "tests/Unit/**/VisaDetaxe*"
  - "database/migrations/*_create_totaux_ventes_jour_table.php"
  - "app/Domain/Facturation/Models/TotalVentesJour.php"
  - "tests/Feature/**/TotalVentesJour*"
  - "tests/Unit/**/TotalVentesJour*"
  - "database/migrations/*_create_totaux_ventes_taux_jour_table.php"
  - "app/Domain/Facturation/Models/TotalVentesTauxJour.php"
  - "tests/Feature/**/TotalVentesTauxJour*"
  - "tests/Unit/**/TotalVentesTauxJour*"
  - "database/migrations/*_create_totaux_produits_jour_table.php"
  - "app/Domain/Facturation/Models/TotalProduitsJour.php"
  - "tests/Feature/**/TotalProduitsJour*"
  - "tests/Unit/**/TotalProduitsJour*"
  - "database/migrations/*_create_totaux_clients_jour_table.php"
  - "app/Domain/Facturation/Models/TotalClientsJour.php"
  - "tests/Feature/**/TotalClientsJour*"
  - "tests/Unit/**/TotalClientsJour*"
---

# Données de la partie etablissement/factures (suite)

Suite de `factures.donnees.md`, dont les règles communes valent ici. Colonnes communes à chaque table (`id`, `uuid`, `societe_id`, `etablissement_id`, `created_at`, `updated_at` ; ni `uuid` ni `created_at` aux tables de totaux), clés communes et requêtes communes de `app:verifier-isolation` : voir ce fichier.

## Tables de la partie (suite)

### lignes_facture

- Niveau : établissement. Partie propriétaire : etablissement/factures. Migration existante `2026_10_03_100004_create_lignes_facture_table.php`, à changer (cahier/2). Rang 167 (après `factures`, `produits`, `services`).
- Rôle : les lignes d'un document, chacune calculée une seule fois, à l'émission de son document (section 2, « Factures répétées et « À émettre » », `prix-et-tva.md`, `tva-sur-la-marge.md`), et figée alors ; dans un brouillon, elle ne garde que la saisie.

| Colonnes | Type | Null / défaut | Contrôle nommé | Sens et règle | Saisie |
|---|---|---|---|---|---|
| facture_id | bigint | non nul | FK `(etablissement_id, facture_id) → factures` | document | action seule |
| ordre | integer | non nul | `lignes_facture_ordre_positif` ; unique `(etablissement_id, facture_id, ordre)` | ordre du document (cumuls, centime d'ajustement) | action seule |
| nature | text | non nul | `lignes_facture_nature_connue` (bien, service, debours, taxe_sejour), `lignes_facture_origine`, `lignes_facture_service_est_un_service` | — | calculé (bouton « Ajouter un produit / un service », débours) |
| produit_id, service_id | bigint | nul | FK composées | fiche vendue | formulaire (relu) |
| reference, description | text | — | `lignes_facture_textes_longueur` (≤ 60, 1..255) | copiées de la fiche | calculé |
| quantite | integer | non nul | `lignes_facture_quantite_au_moins_1` | entière (`activites-et-limites.md`) | formulaire |
| unite_nom, unite_code | text | nul | `lignes_facture_unite_code_lisible` (liste UN/ECE) | unité de la fiche | calculé |
| prix_unitaire_ttc | bigint | 0 | `lignes_facture_montants_positifs` | PU TTC (fiche, ou saisi avec l'autorisation) | formulaire |
| prix_unitaire_ht_millioniemes | bigint | 0 | idem | PU HT enregistré à six décimales | calculé |
| taux_tva, taux_tva_du_prix | smallint | 0 | `lignes_facture_taux_bornes` | taux de la ligne ; taux compris dans le prix | formulaire (liste datée) |
| territoire_tva, pays_tva | text | non nul / nul | `lignes_facture_territoire_connu` (+ union_europeenne), `lignes_facture_pays_forme`, `lignes_facture_pays_de_l_union` | où l'opération est située | calculé |
| motif_exoneration (≤ 40), mention_exoneration (≤ 255) | text | nul | `lignes_facture_exoneration_motivee` (TVA nulle) | motif déclaré et sa mention figée ; `soins_therapeutiques` pour les soins (proposé) | formulaire (motif) |
| regime_tva | text | 'normal' | `lignes_facture_regime_connu` (normal, marge), `lignes_facture_marge_d_un_objet` (quantité 1, prix d'achat, base) | — | calculé |
| remise_pourcentage, remise, part_remise_totale, remise_fidelite | smallint, bigint, bigint, boolean | nul, 0, 0, false | `lignes_facture_remise_pourcentage_bornes` | remise de la ligne, part de la remise sur le total | formulaire (%) / calculé |
| eco_contribution, copie_privee | bigint | 0 | `lignes_facture_ttc_sous_les_contributions` | copiées de la fiche × quantité | calculé |
| montant_ttc, montant_tva, montant_ht | bigint | vides dans un brouillon | `lignes_facture_ttc_de_la_ligne` (= ht + tva + hors marge), `lignes_facture_montants_ensemble` (ces trois montants et `chiffre_affaires_ht` tous vides ou tous remplis, essayé) | montants écrits par `CalculerVente` à l'émission | calculé |
| prix_achat_objet, base_marge, part_hors_marge | bigint | nul, nul, 0 | `lignes_facture_marge_d_un_objet` (base vide permise dans un brouillon) | ligne sur la marge | calculé |
| chiffre_affaires_ht | bigint | vide dans un brouillon | `lignes_facture_chiffre_affaires` (= ht + hors marge) ; `lignes_facture_hors_vente` (0 pour débours et taxe de séjour) | totaux et marge brute | calculé |
| cout_sortie | bigint | nul | positif | coût de sortie d'un article suivi (stock) | calculé |
| mode_restauration | text | nul | `lignes_facture_mode_restauration_connu` | mode de la ligne | calculé |
| travaux_logement, travaux_decennale, operation_metier | boolean | false | — | copiées de la fiche | calculé |
| reparation_entretien, cession_bien_investissement, tva_sur_prix_total | boolean | false | — | cases de la ligne | formulaire |
| reference_piece_debours | text | nul | `lignes_facture_debours_avec_piece` | pièce du débours | formulaire |

- Clés : PK ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `(etablissement_id, facture_id, ordre)` ; FK établissement, facture, produit, service (composées).
- Déclencheur : `lignes_facture_document_emis` (BEFORE INSERT OR UPDATE OR DELETE) : aucune ligne ajoutée, changée ni supprimée sur un document émis (essayé) ; `factures_garde_emission` refuse l'émission d'un document dont une ligne n'est pas calculée (essayé).
- Colonne proposée pour les factures de situation (section 9, point 6) : `avancement_cumule`.
- Index : `lignes_facture_produit_idx (etablissement_id, produit_id)` et `lignes_facture_service_idx` (partiels) : clés et garde « une fiche vendue ne se supprime pas » ; `lignes_facture_societe_etablissement_idx` ; les lignes d'un document se lisent par l'unique `(etablissement_id, facture_id, ordre)` (fiche, PDF, bon de livraison).
- RLS : lecture, ajout, modification, suppression (celle d'un brouillon, le déclencheur refusant le reste). Droits : `SELECT, INSERT, UPDATE, DELETE`. Lectures permises hors de l'établissement actif : celles de `factures` qui montrent les pièces, requête ordinaire dans l'espace de la société (`isolation-espace-de-la-societe.md:41`), fonction `lignes_facture_ventes_et_achats_du_cabinet` et politique `lignes_facture_lecture_cabinet_lie` pour un cabinet lié (`isolation-cabinets.md:23`, `:31`) ; la TVA sur la marge et l'e-reporting de l'espace de la société se lisent dans `totaux_ventes_taux_jour`, jamais ici (`isolation-espace-de-la-societe.md:44`, `:47`).
- Ce qui se fige : tout, à l'émission de son document. Conservation : dix ans.
- Modèle : `LigneFacture`, `BelongsToEtablissement`, `$fillable` : `produit_id`, `service_id`, `quantite`, `prix_unitaire_ttc`, `taux_tva`, `remise_pourcentage`, `motif_exoneration`, `reparation_entretien`, `cession_bien_investissement`, `tva_sur_prix_total`, `reference_piece_debours` ; chaque montant vient de l'action `CalculerVente`, jamais du formulaire ; `prix_unitaire_ttc` et `remise_pourcentage` ne s'acceptent qu'avec l'autorisation « accorder des remises et fixer le prix d'un service ».
- `app:verifier-isolation` (essayées) : requêtes communes, et `SELECT l.id FROM lignes_facture l JOIN factures f ON f.id = l.facture_id WHERE f.etablissement_id <> l.etablissement_id OR f.societe_id <> l.societe_id;` (de même par `produit_id` et `service_id`).
- Tests : ligne d'un brouillon sans montants acceptée, avec une partie de ses montants refusée, émission d'une ligne non calculée refusée, calcul dans la transaction de l'émission accepté (essayés) ; débours sans pièce ; service d'un autre établissement ; TTC ≠ HT + TVA ; ligne sur la marge à quantité 2 (essayés) ; remise sous l'éco-contribution ; exonération sans motif ; TVA non nulle avec motif ; ligne changée, ajoutée ou supprimée après émission (essayés) ; calcul : chaque exemple chiffré de `prix-et-tva.md` et `tva-sur-la-marge.md` en test de l'action ; concurrence : deux ajouts de ligne au même brouillon (ordres distincts, l'unique refusant un doublon).

### preuves_operation

- Niveau : établissement. Partie : etablissement/factures. Migration existante `2026_10_03_100007_create_preuves_operation_table.php`, à changer (cahier/2). Rang 49.
- Rôle : preuves d'export, de livraison vers un autre territoire, de livraison intracommunautaire et de Saint-Martin, notées sur une facture émise exonérée (`territoires-et-ventes-hors-de-france.md`), en ajout seul.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| facture_id | bigint | non | FK `(etablissement_id, facture_id) → factures` | facture prouvée | action seule (fiche ouverte) |
| type | text | non | `preuves_operation_type_connu` (18 types : mrn, dau_vise, cn23, transport_destination, declaration_importation, document_surveillance, document_accise, cmr, connaissement, lta, facture_transporteur, assurance_transport, paiement_transport, document_officiel, recepisse_entreposage, declaration_acquereur, document_transport, document_debarquement) | « Type » | formulaire |
| reference | text | non | `preuves_operation_reference_requise` (non vide, ≤ 100) | « Référence » | formulaire |
| date_document | date | non | déclencheur (≤ jour de l'établissement) | « Date » | formulaire |
| emetteur | text | non | `preuves_operation_emetteur_requis` (non vide, ≤ 150) | « Établie par » | formulaire |
| note_par, note_par_nom | bigint, text | non | FK `(societe_id, note_par) → users` ; `preuves_operation_note_par_nom_longueur` | « Notée par » | action seule |

- Déclencheurs : `preuves_operation_garde` (la facture est émise ; la date au plus tard le jour de l'établissement, `jour_de_l_etablissement`) ; `preuves_operation_auteur` ; `preuves_operation_ajout_seul` et `_sans_vidage`.
- Index : `preuves_operation_facture_idx (etablissement_id, facture_id, created_at, id)` : tableau « Preuves » de la fiche (N7.4) ; `preuves_operation_note_par_idx (societe_id, note_par)`, `…_societe_etablissement_idx` : clés.
- RLS : lecture et ajout. Droits : `SELECT, INSERT`. Lecture hors de l'établissement actif : aucune, ni `isolation-espace-de-la-societe.md:41` ni `isolation-cabinets.md:23` ne nommant les preuves (section 9, point 14, option a). Tout se fige à l'ajout ; une erreur s'annule par `annulations_preuve_operation`. Conservation dix ans.
- Pièce : la colonne « Pièce » de N7.4 (fichier déposé, `territoires-et-ventes-hors-de-france.md:96`) va dans la table proposée `pieces_preuve_operation` (section 9, point 3), contrôlée comme tout fichier reçu et comptée par `compte_dans_la_place`.
- État de preuve (« À fournir », « Incomplète », « Prouvée », « Régularisée ») : jamais sur la facture, dans une ligne à part changée dans la transaction de chaque preuve et de chaque annulation (`territoires-et-ventes-hors-de-france.md:97`) ; sa table est proposée : section 9, point 2 ( `etats_preuve_facture`, une ligne par facture exonérée, `(etablissement_id, facture_id)` unique, écrite par l'action `AjouterPreuveOperationAction` de cette partie et par l'annulation d'une preuve, index partiel `(etablissement_id, etat, echeance)` pour l'« À faire »).
- Modèle : `PreuveOperation`, `BelongsToEtablissement`, `$fillable = ['type', 'reference', 'date_document', 'emetteur']`.
- `app:verifier-isolation` : communes ; `SELECT p.id FROM preuves_operation p JOIN factures f ON f.id = p.facture_id WHERE f.etablissement_id <> p.etablissement_id;` ; `SELECT p.id FROM preuves_operation p JOIN users u ON u.id = p.note_par WHERE u.societe_id <> p.societe_id OR u.role_societe = 'expert_comptable';` ; requête datée commune de l'auteur par `note_par` (« Compte cité : un membre l'est de cet établissement », essayée).
- Tests : sans émetteur, datée de demain, type hors liste, modifiée (essayés) ; sur un brouillon ; dans un autre établissement ; notée par un vendeur d'un autre établissement (refusée) ou par le propriétaire sans « Je vends moi-même ici » (permise : noter une preuve ne vend pas), essayés ; société suspendue : permise (`societe-et-etablissements.md`) ; concurrence : deux preuves notées en même temps font un seul état « Prouvée ».

### annulations_preuve_operation

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (cahier/2). Rang 50.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| preuve_operation_id | bigint | non | FK `(etablissement_id, preuve_operation_id) → preuves_operation` ; unique `(etablissement_id, preuve_operation_id)` | preuve annulée, une fois | action seule |
| motif | text | non | `annulations_preuve_operation_motif_requis` (non vide, ≤ 500) | motif obligatoire | formulaire |
| annulee_par, annulee_par_nom | bigint, text | non | FK `(societe_id, annulee_par) → users` ; `annulations_preuve_operation_nom_longueur` | auteur | action seule |

- Déclencheurs : auteur, ajout seul, sans vidage. Index : l'unique sert la fiche (« Annulée le … ») ; `(societe_id, annulee_par)`, `(societe_id, etablissement_id)` : clés. RLS : lecture, ajout. Droits : `SELECT, INSERT`.
- Modèle : `AnnulationPreuveOperation`, `BelongsToEtablissement`, `$fillable = ['motif']`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_preuve_operation a JOIN preuves_operation p ON p.id = a.preuve_operation_id WHERE p.etablissement_id <> a.etablissement_id;` ; `SELECT a.id FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable';` ; requête datée commune de l'auteur par `annulee_par` (« Compte cité : un membre l'est de cet établissement », essayée).
- Tests : deuxième annulation, sans motif (essayés), d'une preuve d'un autre établissement ; par un vendeur d'un autre établissement (essayé) ; concurrence : deux annulations simultanées, une seule passe (unique).

### bordereaux_detaxe

- Niveau : établissement. Partie : etablissement/factures. Migration existante `2026_10_03_100008_create_bordereaux_detaxe_table.php` (cahier/2), à changer : sa colonne `facture_id` cède la place à `tickets_bordereau_detaxe` (un bordereau couvre plusieurs tickets de trois jours au plus, N7.6). Rang 47.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| numero | text | non | `bordereaux_detaxe_numero_forme` ; unique `(etablissement_id, numero)` | n° PABLO | formulaire |
| total_ttc | bigint | non | `bordereaux_detaxe_total_positif` | « Total TTC (figé) » des tickets | calculé |
| premier_ticket_le, dernier_ticket_le | date | non | `bordereaux_detaxe_trois_jours` (≤ 2 jours d'écart) | jours des tickets | calculé |
| visa_au_plus_tard_le | date | non | `bordereaux_detaxe_delai_du_visa` (fin du 3ᵉ mois après le mois du premier ticket) | « Visa à obtenir au plus tard le » | calculé |
| note_par, note_par_nom | bigint, text | non | FK auteur ; longueur | « Noté par » | action seule |

- Déclencheurs : auteur, ajout seul, sans vidage. Index : `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` : « À faire » des visas qui approchent, lu par `PreuvesEtVisasASuivre` (essayé sur 2 000 bordereaux, dont 1 500 visés et 100 annulés : plan sur cet index et sur les uniques `visas_detaxe_un_par_bordereau` et `annulations_bordereau_detaxe_une_par_bordereau`, qui écartent visa et annulation, sans tri ni parcours de table ; aucun bordereau visé ou annulé rendu) ; l'unique du numéro : bordereau déjà noté ; clés. RLS : lecture, ajout. Droits : `SELECT, INSERT`.
- Modèle : `BordereauDetaxe`, `BelongsToEtablissement`, `$fillable = ['numero']`.
- Pièce : table proposée `pieces_bordereau_detaxe` (section 9, point 3).
- `app:verifier-isolation` (essayée) : communes ; `SELECT b.id FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable';` ; requête datée commune de l'auteur par `note_par` (« Compte cité : un membre l'est de cet établissement », essayée).
- Tests : plus de trois jours, numéro en double, délai faux, auteur expert-comptable ou vendeur d'un autre établissement, modification et suppression (essayés) ; société suspendue : permise ; concurrence : deux « Noter le bordereau » du même ticket, un seul passe (verrou des tickets).

### tickets_bordereau_detaxe

- Niveau : établissement. Partie : etablissement/factures (découpage, d'après `territoires-et-ventes-hors-de-france.md:103`). Nouvelle. Rang : après 47.
- Colonnes : `bordereau_detaxe_id bigint NOT NULL` (FK `(etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)`), `facture_id bigint NOT NULL` (FK `(etablissement_id, facture_id) → factures (etablissement_id, id)`) ; unique `(etablissement_id, bordereau_detaxe_id, facture_id)` ; index `(etablissement_id, facture_id)` (fiche du ticket N7.6) et `(societe_id, etablissement_id)`.
- Déclencheur `tickets_bordereau_detaxe_garde` : verrouille la ligne du ticket (`FOR UPDATE`) ; refuse une facture qui n'est pas un ticket émis entièrement payé, et un ticket déjà dans un bordereau non annulé. Ajout seul. Droits `SELECT, INSERT`. Action seule.
- Modèle : `TicketBordereauDetaxe`, `BelongsToEtablissement`, `$fillable = []`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT t.id FROM tickets_bordereau_detaxe t JOIN bordereaux_detaxe b ON b.id = t.bordereau_detaxe_id WHERE b.etablissement_id <> t.etablissement_id;` ; `SELECT t.id FROM tickets_bordereau_detaxe t JOIN factures f ON f.id = t.facture_id WHERE f.etablissement_id <> t.etablissement_id OR f.nature_document <> 'ticket';`.
- Tests : une facture au lieu d'un ticket, un ticket dans deux bordereaux non annulés (essayés) ; un ticket non entièrement payé ; un ticket repris dans un nouveau bordereau après l'annulation du premier (permis) ; concurrence : deux bordereaux du même ticket en même temps, un seul passe (verrou du ticket).

### annulations_bordereau_detaxe

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (cahier/2). Rang 48.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| bordereau_detaxe_id | bigint | non | FK composée ; unique `(etablissement_id, bordereau_detaxe_id)` | une annulation par bordereau | action seule |
| date_annulation | date | non | déclencheur (entre le premier ticket et le jour de l'établissement) | « Annulation notée le » | formulaire |
| numero_nouveau_bordereau | text | oui | `annulations_bordereau_detaxe_nouveau_forme` | « Nouveau bordereau » | formulaire |
| annulee_par, annulee_par_nom | bigint, text | non | FK auteur ; longueur | auteur | action seule |

- Déclencheurs : `annulations_bordereau_detaxe_garde` (verrouille les tickets par `verrouiller_tickets_du_bordereau`, puis prend `created_at = clock_timestamp()` : un visa validé pendant l'attente du verrou reste daté d'avant l'annulation, que « Visa d'un bordereau annulé » ne signale donc pas, course essayée ; contrôle la date), auteur, ajout seul, sans vidage. RLS : lecture, ajout. Droits `SELECT, INSERT`.
- Modèle : `AnnulationBordereauDetaxe`, `BelongsToEtablissement`, `$fillable = ['date_annulation', 'numero_nouveau_bordereau']`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.id = a.bordereau_detaxe_id WHERE b.etablissement_id <> a.etablissement_id;` ; même requête d'auteur par `annulee_par`, et requête datée commune de l'auteur ; « Visa d'un bordereau annulé par l'établissement » (cahier/2) : `SELECT v.id FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at;` (essayée : un visa glissé après l'annulation est trouvé).
- Tests : deuxième annulation ; date avant le premier ticket ou future ; par un vendeur d'un autre établissement (essayé) ; concurrence : visa et annulation du même bordereau en même temps (un seul ordre, sous le verrou des tickets).

### visas_detaxe

- Niveau : établissement. Partie : etablissement/factures. Migration existante `2026_10_03_100009_create_visas_detaxe_table.php`, à changer (cahier/2). Rang 271.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| bordereau_detaxe_id | bigint | non | FK composée ; unique `(etablissement_id, bordereau_detaxe_id)` | un visa par bordereau | action seule |
| date_visa | date | non | déclencheur (dans [dernier ticket ; min(au plus tard, jour de l'établissement)]) | « Visa noté le » | formulaire |
| note_par, note_par_nom | bigint, text | non | FK auteur ; `visas_detaxe_nom_longueur` | « par » | action seule |

- Déclencheurs : `visas_detaxe_garde` (verrou des tickets, refus d'un bordereau annulé et d'une date hors délai), auteur, ajout seul, sans vidage. RLS lecture, ajout ; droits `SELECT, INSERT`.
- Modèle : `VisaDetaxe`, `BelongsToEtablissement`, `$fillable = ['date_visa']`.
- Au visa noté, la régularisation de la TVA (`territoires-et-ventes-hors-de-france.md:106`) s'écrit dans la même transaction, dans la table proposée `regularisations_detaxe` (section 9, point 4) ; sans visa dans le délai, la vente reste à la TVA française et rien ne s'écrit. Le remboursement au voyageur est une opération de caisse à part (`paiements-et-avoirs.md:66`), par `RembourserLaDetaxe` d'etablissement/paiements (table proposée `remboursements_detaxe`, section 9, point 5).
- `app:verifier-isolation` (essayées) : communes ; `SELECT v.id FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.id = v.bordereau_detaxe_id WHERE b.etablissement_id <> v.etablissement_id;` ; même requête d'auteur par `note_par`, et requête datée commune de l'auteur.
- Tests : visa futur, deuxième visa, visa d'un bordereau annulé, visa noté par un vendeur d'un autre établissement (essayés), hors délai ; concurrence : deux visas simultanés, un seul.

### Tables de totaux de la partie : tenue et contrôle

- Écrites seulement par `AjouterAuxTotauxDesVentes` de cette partie (écriture du contrat `TableDeTotaux` de L91, inscrite au `RegistreDesTotaux` d'etablissement/tableau-de-bord ; lecture d'une période par `LireLesTotauxDesVentes`), dans la transaction du geste qui les change (émission d'un ticket, d'une facture ou d'un avoir ; événement de la répartition des encaissements pour `totaux_ventes_taux_jour`), depuis les montants enregistrés des lignes, jamais recalculés : `INSERT … ON CONFLICT (clé) DO UPDATE SET x = t.x + EXCLUDED.x` (addition, essayée). Un avoir (etablissement/avoirs) et un paiement (etablissement/paiements) appellent cette action ; aucune autre partie n'écrit ces tables.
- Aucun droit `DELETE` (essayé). `UPDATE` sert à l'addition et à la reprise de la nuit.
- Contrôle de chaque nuit : `app:verifier-totaux` (lot L91), hors de 2 h à 3 h heure de Paris, recompose, un établissement à la fois, chaque jour, chaque total depuis `factures`, `lignes_facture` et les avoirs enregistrés, sous verrou de la ligne, et réécrit un total en écart sans recalculer aucune TVA, puis le revérifie ; le message de 30 jours et « Contrôle échoué » : `vitesse-et-tables-de-totaux.md:19` ; un échec va aux journaux du système de l'éditeur. La trace d'une reprise (pour le message) : table proposée `reprises_totaux` d'etablissement/tableau-de-bord (section 9, point 9).
- Les écrans et les graphiques ne lisent que ces tables, pour la seule période affichée (`vitesse-et-tables-de-totaux.md:94`).

### totaux_ventes_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:22`, `etablissement/tableau-de-bord.md`, « Graphiques et chiffres clés du tableau de bord », `administration-de-l-editeur.md:69`). Rang : après `lignes_facture` (167).

| Colonne | Type | Défaut | Sens |
|---|---|---|---|
| jour | date | — | jour de l'émission au calendrier du territoire |
| vendeur_id | bigint | — | FK `(societe_id, vendeur_id) → users` |
| ht_net, ttc_net | bigint | 0 | HT et TTC nets des avoirs (HT d'une ligne sur la marge : son chiffre d'affaires) |
| nombre_tickets, nombre_factures, nombre_avoirs | integer | 0 | nombres du jour |
| ht_avoirs, ttc_avoirs | bigint | 0 | avoirs |
| ht_particuliers, ht_professionnels, ht_articles, ht_services | bigint | 0 | parts du HT |
| ht_articles_suivis, cout_sortie_articles_suivis | bigint | 0 | marge brute (coût de sortie, prix d'achat de l'objet sur la marge) |

- Unique `totaux_ventes_jour_cle_unique (etablissement_id, jour, vendeur_id)` (clé de l'addition, lecture par période) ; contrôles `totaux_ventes_jour_nombres_positifs`, `totaux_ventes_jour_parts_du_ht` (particuliers + professionnels = articles + services = HT net). Débours, taxe de séjour et dépôts n'y entrent jamais.
- Index : unique (graphiques, chiffres clés, tuile « Ventes » de la liste : nombre de factures et de tickets de la période) ; `totaux_ventes_jour_vendeur_idx (etablissement_id, vendeur_id, jour)` (« Vendeurs », filtre « Vendeur » des chiffres) ; `totaux_ventes_jour_statistiques_idx (jour) INCLUDE (nombre_tickets, nombre_factures, nombre_avoirs)` (statistiques de l'éditeur) ; clés.
- RLS : lecture, ajout, modification `TO piliqi_app` ; lecture hors portée de l'éditeur par la fonction `statistiques_documents_par_jour(date, date)` (`SECURITY DEFINER`, propriétaire `piliqi_migrations`, politique `totaux_ventes_jour_statistiques_editeur TO piliqi_migrations`, période ≤ 366 jours, nombres seulement, `vitesse-et-tables-de-totaux.md:96`) ; `EXECUTE` au seul rôle de l'espace de l'éditeur (à créer au fichier commun ; refusé à `piliqi_app`, essayé).
- Modèle : `TotalVentesJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).
- `app:verifier-isolation` (essayée) : communes ; `SELECT t.id FROM totaux_ventes_jour t JOIN users u ON u.id = t.vendeur_id WHERE u.societe_id <> t.societe_id;`.
- Tests : addition de deux émissions (essayée) ; avoir qui retranche ; B qui prend le vendeur de A (essayé) ; vérification de la nuit : écart glissé exprès, repris, message ; concurrence : deux émissions du même vendeur le même jour, somme exacte.

### totaux_ventes_taux_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:24`, `:50`, `:95`). Rang : après 167.

| Colonne | Type | Null / défaut | Contrôle nommé | Sens |
|---|---|---|---|---|
| jour | date | non | — | jour où la TVA devient exigible |
| territoire | text | non | `totaux_ventes_taux_jour_territoire_connu` (+ union_europeenne) | territoire de la ligne |
| taux_tva | smallint | non | `totaux_ventes_taux_jour_taux_bornes` | taux |
| nature | text | non | `totaux_ventes_taux_jour_nature_connue` (biens, services, marge, oss, exonere, autoliquide, hors_champ) | catégorie de la TVA et de l'e-reporting |
| pays, type_oss, trimestre_corrige | text | nul | `totaux_ventes_taux_jour_oss`, `totaux_ventes_taux_jour_pays_forme`, `totaux_ventes_taux_jour_type_oss_connu`, `totaux_ventes_taux_jour_trimestre_forme` (`AAAA-T1..4`) | ligne du guichet unique |
| base_ht, tva | bigint | 0 | — | base et TVA nettes |
| encaissements_services_base, encaissements_services_tva | bigint | 0 | — | encaissements de services (exigibilité) |
| ttc_marge, base_marge, ht_marge, hors_marge, nombre_objets | bigint, integer | 0 | `totaux_ventes_taux_jour_marge` (nuls hors nature marge) | TVA sur la marge |

- Unique `totaux_ventes_taux_jour_cle_unique NULLS NOT DISTINCT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige)` (une seule ligne OSS malgré les vides, essayé) ; index `totaux_ventes_taux_jour_nature_idx (etablissement_id, nature, jour)` (TVA sur la marge, OSS, e-reporting par période) ; clés.
- Les valeurs de `nature` sont une proposition, à confirmer avec declaration-de-tva et facture-electronique : section 9, point 15.
- RLS : `totaux_ventes_taux_jour_lecture`, `totaux_ventes_taux_jour_ajout`, `totaux_ventes_taux_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`.
- Modèle : `TotalVentesTauxJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).
- Lectures permises hors de l'établissement actif, par qui voit la TVA de la société : TVA sur la marge de chaque mois et de chaque taux (`isolation-espace-de-la-societe.md:44`), journées d'e-reporting réunies par période du SIREN (`:47`), sans client ni document. `app:verifier-isolation` : communes.
- Tests : OSS sans pays, montants de marge hors nature marge (essayés) ; avoir d'un trimestre suivant ; encaissement d'un service.

### totaux_produits_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `achats-et-stock.md:113`). Rang : après 167.

| Colonne | Type | Null / défaut | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| id | bigint | `GENERATED ALWAYS AS IDENTITY` | `totaux_produits_jour_pkey` | clé | base |
| societe_id, etablissement_id | bigint | non nul | `totaux_produits_jour_etablissement_fk (societe_id, etablissement_id) → etablissements` | portée | action seule |
| jour | date | non nul | — | jour de l'émission au calendrier du territoire | action seule |
| produit_id | bigint | non nul | `totaux_produits_jour_produit_fk (etablissement_id, produit_id) → produits` | produit vendu | action seule |
| quantite, ht, cout_sortie | bigint | 0 | — | quantité, HT et coût de sortie, nets des retours | action seule |
| updated_at | timestamptz | `now()` | — | dernière addition | action seule |

- Uniques `totaux_produits_jour_etablissement_id_unique (etablissement_id, id)`, `totaux_produits_jour_cle_unique (etablissement_id, jour, produit_id)` (clé de l'addition) ; sans `uuid`. Index `totaux_produits_jour_produit_idx (etablissement_id, produit_id, jour)` (ventes d'un produit, « Meilleurs produits » d'une période), `totaux_produits_jour_societe_etablissement_idx (societe_id, etablissement_id)` (clé).
- RLS : `totaux_produits_jour_lecture`, `totaux_produits_jour_ajout`, `totaux_produits_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`.
- Modèle : `TotalProduitsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).
- `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id;`.
- Tests : addition de deux ventes du même produit, produit de B refusé, suppression refusée (essayés) ; retour d'un article par un avoir (quantité et HT retranchés) ; vérification de la nuit ; concurrence : deux ventes du même produit le même jour, somme exacte.

### totaux_clients_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `catalogue.md:83`). Rang : après 167.

| Colonne | Type | Null / défaut | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| id | bigint | `GENERATED ALWAYS AS IDENTITY` | `totaux_clients_jour_pkey` | clé | base |
| societe_id, etablissement_id | bigint | non nul | `totaux_clients_jour_etablissement_fk (societe_id, etablissement_id) → etablissements` | portée | action seule |
| jour | date | non nul | — | jour de l'émission au calendrier du territoire | action seule |
| client_id | bigint | non nul | `totaux_clients_jour_client_fk (etablissement_id, client_id) → clients` | client | action seule |
| ht_net | bigint | 0 | — | HT net des avoirs | action seule |
| updated_at | timestamptz | `now()` | — | dernière addition ou remise à zéro de la nuit | action seule |

- Uniques `totaux_clients_jour_etablissement_id_unique (etablissement_id, id)`, `totaux_clients_jour_cle_unique (etablissement_id, jour, client_id)` ; sans `uuid`. Index `totaux_clients_jour_client_idx (etablissement_id, client_id, jour)` (chiffre d'une fiche client, « Meilleurs clients »), `totaux_clients_jour_societe_etablissement_idx (societe_id, etablissement_id)` (clé).
- RLS : `totaux_clients_jour_lecture`, `totaux_clients_jour_ajout`, `totaux_clients_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`.
- Le client comptoir n'y entre jamais : `AjouterAuxTotauxDesVentes` saute sa fiche (`clients.est_comptoir`), et le contrôle de la nuit (`app:verifier-totaux`) la saute aussi, sans quoi il signalerait un faux écart ; ses ventes comptent dans les trois autres tables de totaux (section 9, point 23 ; `catalogue.md`:83 ne cumule que pour un client identifié). Aucune contrainte de la base ne refuse sa ligne : l'essai remplit la table sans lui et vérifie qu'elle n'en a aucune ; le test Pest le vérifie sur `AjouterAuxTotauxDesVentes` et sur le contrôle de la nuit.
- Modèle : `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).
- `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id;`.
- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés) ; ticket du client comptoir émis : aucune ligne ajoutée, et le contrôle de la nuit ne signale aucun écart (section 9, point 23, en Pest) ; avoir qui retranche ; concurrence : deux factures du même client le même jour, somme exacte.
