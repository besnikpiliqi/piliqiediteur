---
paths:
  - "app/Domain/Facturation/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Policies/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
  - "database/migrations/*_create_annulations_bordereau_detaxe_table.php"
  - "database/migrations/*_create_annulations_preuve_operation_table.php"
  - "database/migrations/*_create_bordereaux_detaxe_table.php"
  - "database/migrations/*_create_factures_table.php"
  - "database/migrations/*_create_lignes_facture_table.php"
  - "database/migrations/*_create_preuves_operation_table.php"
  - "database/migrations/*_create_sequences_documents_table.php"
  - "database/migrations/*_create_visas_detaxe_table.php"
  - "database/migrations/*_create_totaux_ventes_jour_table.php"
  - "database/migrations/*_create_totaux_ventes_taux_jour_table.php"
  - "database/migrations/*_create_totaux_produits_jour_table.php"
  - "database/migrations/*_create_totaux_clients_jour_table.php"
---
# Données de la partie etablissement/factures (suite)

Suite de `factures.donnees.md`, dont les règles communes valent ici. Colonnes communes à chaque table (`id`, `uuid`, `societe_id`, `etablissement_id`, `created_at`, `updated_at`), clés communes et requêtes communes de `app:verifier-isolation` : voir ce fichier.

## Tables de la partie (suite)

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
- RLS : lecture et ajout. Droits : `SELECT, INSERT`. Lecture permise hors de l'établissement actif : avec la facture qu'elle prouve, dans « Ventes et achats » (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`). Tout se fige à l'ajout ; une erreur s'annule par `annulations_preuve_operation`. Conservation dix ans.
- Pièce : la colonne « Pièce » de N7.4 (fichier déposé) n'a pas de colonne ici : le lien vers `fichiers_recus` (commun/emails-audit-et-fichiers) est un point ouvert.
- État de preuve (« À fournir », « Incomplète », « Prouvée », « Régularisée ») : jamais sur la facture, dans une ligne à part changée dans la transaction de chaque preuve et de chaque annulation (`territoires-et-ventes-hors-de-france.md:97`) ; sa table n'est dans aucune partie : point ouvert (proposition : `etats_preuve_facture`, une ligne par facture exonérée, `(etablissement_id, facture_id)` unique, écrite par l'action `NoterUnePreuve` de cette partie, index partiel `(etablissement_id, etat, echeance)` pour l'« À faire »).
- Modèle : `PreuveOperation`, `BelongsToEtablissement`, `$fillable = ['type', 'reference', 'date_document', 'emetteur']`.
- `app:verifier-isolation` : communes ; `SELECT p.id FROM preuves_operation p JOIN factures f ON f.id = p.facture_id WHERE f.etablissement_id <> p.etablissement_id;` ; `SELECT p.id FROM preuves_operation p JOIN users u ON u.id = p.note_par WHERE u.societe_id <> p.societe_id OR u.role_societe = 'expert_comptable';`.
- Tests : sans émetteur, datée de demain, type hors liste, modifiée (essayés) ; sur un brouillon ; dans un autre établissement ; société suspendue : permise (`societe-et-etablissements.md`) ; concurrence : deux preuves notées en même temps font un seul état « Prouvée ».

### annulations_preuve_operation

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (cahier/2). Rang 50.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| preuve_operation_id | bigint | non | FK `(etablissement_id, preuve_operation_id) → preuves_operation` ; unique `(etablissement_id, preuve_operation_id)` | preuve annulée, une fois | action seule |
| motif | text | non | `annulations_preuve_operation_motif_requis` (non vide, ≤ 500) | motif obligatoire | formulaire |
| annulee_par, annulee_par_nom | bigint, text | non | FK `(societe_id, annulee_par) → users` ; `annulations_preuve_operation_nom_longueur` | auteur | action seule |

- Déclencheurs : auteur, ajout seul, sans vidage. Index : l'unique sert la fiche (« Annulée le … ») ; `(societe_id, annulee_par)`, `(societe_id, etablissement_id)` : clés. RLS : lecture, ajout. Droits : `SELECT, INSERT`. Modèle : `AnnulationPreuveOperation`, `$fillable = ['motif']`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_preuve_operation a JOIN preuves_operation p ON p.id = a.preuve_operation_id WHERE p.etablissement_id <> a.etablissement_id;` ; `SELECT a.id FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable';`.
- Tests : deuxième annulation, sans motif (essayés), d'une preuve d'un autre établissement ; concurrence : deux annulations simultanées, une seule passe (unique).

### bordereaux_detaxe

- Niveau : établissement. Partie : etablissement/factures. Migration existante `2026_10_03_100008_create_bordereaux_detaxe_table.php` (cahier/2), à changer : sa colonne `facture_id` cède la place à `tickets_bordereau_detaxe` (un bordereau couvre plusieurs tickets de trois jours au plus, N7.6). Rang 47.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| numero | text | non | `bordereaux_detaxe_numero_forme` ; unique `(etablissement_id, numero)` | n° PABLO | formulaire |
| total_ttc | bigint | non | `bordereaux_detaxe_total_positif` | « Total TTC (figé) » des tickets | calculé |
| premier_ticket_le, dernier_ticket_le | date | non | `bordereaux_detaxe_trois_jours` (≤ 2 jours d'écart) | jours des tickets | calculé |
| visa_au_plus_tard_le | date | non | `bordereaux_detaxe_delai_du_visa` (fin du 3ᵉ mois après le mois du premier ticket) | « Visa à obtenir au plus tard le » | calculé |
| note_par, note_par_nom | bigint, text | non | FK auteur ; longueur | « Noté par » | action seule |

- Déclencheurs : auteur, ajout seul, sans vidage. Index : `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` : « À faire » des visas qui approchent ; l'unique du numéro : bordereau déjà noté ; clés. RLS : lecture, ajout. Droits : `SELECT, INSERT`.
- Modèle : `BordereauDetaxe`, `$fillable = ['numero']`.
- `app:verifier-isolation` (essayée) : communes ; `SELECT b.id FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable';`.
- Tests : plus de trois jours, numéro en double, délai faux, auteur expert-comptable, modification et suppression (essayés) ; société suspendue : permise ; concurrence : deux « Noter le bordereau » du même ticket, un seul passe (verrou des tickets).

### tickets_bordereau_detaxe (proposée)

- Absente de parties.json : point ouvert. Niveau : établissement ; partie : etablissement/factures ; rang : après 47.
- Colonnes : `bordereau_detaxe_id bigint NOT NULL` (FK `(etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)`), `facture_id bigint NOT NULL` (FK `(etablissement_id, facture_id) → factures (etablissement_id, id)`) ; unique `(etablissement_id, bordereau_detaxe_id, facture_id)` ; index `(etablissement_id, facture_id)` (fiche du ticket N7.6) et `(societe_id, etablissement_id)`.
- Déclencheur `tickets_bordereau_detaxe_garde` : verrouille la ligne du ticket (`FOR UPDATE`) ; refuse une facture qui n'est pas un ticket émis entièrement payé, et un ticket déjà dans un bordereau non annulé. Ajout seul. Droits `SELECT, INSERT`. Action seule. Modèle `TicketBordereauDetaxe`, `$fillable = []`.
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

- Déclencheurs : `annulations_bordereau_detaxe_garde` (verrouille les tickets par `verrouiller_tickets_du_bordereau`, contrôle la date), auteur, ajout seul, sans vidage. RLS : lecture, ajout. Droits `SELECT, INSERT`. Modèle `AnnulationBordereauDetaxe`, `$fillable = ['date_annulation', 'numero_nouveau_bordereau']`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.id = a.bordereau_detaxe_id WHERE b.etablissement_id <> a.etablissement_id;` ; même requête d'auteur par `annulee_par`.
- Tests : deuxième annulation ; date avant le premier ticket ou future ; concurrence : visa et annulation du même bordereau en même temps (un seul ordre, sous le verrou des tickets).

### visas_detaxe

- Niveau : établissement. Partie : etablissement/factures. Migration existante `2026_10_03_100009_create_visas_detaxe_table.php`, à changer (cahier/2). Rang 271.

| Colonne | Type | Null | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| bordereau_detaxe_id | bigint | non | FK composée ; unique `(etablissement_id, bordereau_detaxe_id)` | un visa par bordereau | action seule |
| date_visa | date | non | déclencheur (dans [dernier ticket ; min(au plus tard, jour de l'établissement)]) | « Visa noté le » | formulaire |
| note_par, note_par_nom | bigint, text | non | FK auteur ; `visas_detaxe_nom_longueur` | « par » | action seule |

- Déclencheurs : `visas_detaxe_garde` (verrou des tickets, refus d'un bordereau annulé et d'une date hors délai), auteur, ajout seul, sans vidage. RLS lecture, ajout ; droits `SELECT, INSERT`. Modèle `VisaDetaxe`, `$fillable = ['date_visa']`. La régularisation de la TVA d'un ticket sans visa dans le délai et le remboursement de la détaxe passent par l'action de l'avoir (etablissement/avoirs) ; la trace du remboursement est un point ouvert du fichier principal.
- `app:verifier-isolation` (essayées) : communes ; `SELECT v.id FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.id = v.bordereau_detaxe_id WHERE b.etablissement_id <> v.etablissement_id;` ; même requête d'auteur par `note_par`.
- Tests : visa futur, deuxième visa, visa d'un bordereau annulé (essayés), hors délai ; concurrence : deux visas simultanés, un seul.

### Tables de totaux de la partie : tenue et contrôle

- Écrites seulement par `RegistreDesTotaux` de cette partie, dans la transaction du geste qui les change (émission d'un ticket, d'une facture ou d'un avoir ; événement de la répartition des encaissements pour `totaux_ventes_taux_jour`), depuis les montants enregistrés des lignes, jamais recalculés : `INSERT … ON CONFLICT (clé) DO UPDATE SET x = t.x + EXCLUDED.x` (addition, essayée). Un avoir (etablissement/avoirs) et un paiement (etablissement/paiements) appellent cette action ; aucune autre partie n'écrit ces tables.
- Aucun droit `DELETE` (essayé). `UPDATE` sert à l'addition et à la reprise de la nuit.
- Contrôle de chaque nuit : `app:verifier-totaux` (lot L91) recompose, une portée à la fois (établissement, jour), chaque total depuis `factures`, `lignes_facture` et les avoirs enregistrés, sous verrou de la ligne, et réécrit un total en écart sans recalculer aucune TVA, puis le revérifie ; le message de 30 jours et « Contrôle échoué » : `vitesse-et-tables-de-totaux.md:19`. La trace d'une reprise (pour le message) est un point ouvert.
- Les écrans et les graphiques ne lisent que ces tables, pour la seule période affichée (`vitesse-et-tables-de-totaux.md:94`).

### totaux_ventes_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:22`, `tableau-de-bord.md:79`, `administration-de-l-editeur.md:69`). Rang : après `lignes_facture` (167).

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
- Modèle `TotalVentesJour`, `BelongsToEtablissement`, `$fillable = []`.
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
- Les valeurs de `nature` sont une proposition, à confirmer avec declaration-de-tva et facture-electronique : point ouvert.
- RLS, droits, modèle (`TotalVentesTauxJour`, `$fillable = []`) : comme ci-dessus. Lectures permises hors de l'établissement actif, par qui voit la TVA de la société : TVA sur la marge de chaque mois et de chaque taux (`isolation-espace-de-la-societe.md:44`), journées d'e-reporting réunies par période du SIREN (`:47`), sans client ni document. `app:verifier-isolation` : communes.
- Tests : OSS sans pays, montants de marge hors nature marge (essayés) ; avoir d'un trimestre suivant ; encaissement d'un service.

### totaux_produits_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `achats-et-stock.md:113`). Rang : après 167.
- Colonnes : `jour date`, `produit_id bigint` (FK `(etablissement_id, produit_id) → produits`), `quantite bigint` (0), `ht bigint` (0), `cout_sortie bigint` (0). Unique `(etablissement_id, jour, produit_id)` ; index `totaux_produits_jour_produit_idx (etablissement_id, produit_id, jour)` (ventes d'un produit, « Meilleurs produits » d'une période) ; clés.
- RLS, droits, modèle `TotalProduitsJour` : comme ci-dessus. `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id;`.
- Tests : addition de deux ventes du même produit, produit de B refusé, suppression refusée (essayés) ; retour d'un article par un avoir (quantité et HT retranchés) ; vérification de la nuit ; concurrence : deux ventes du même produit le même jour, somme exacte.

### totaux_clients_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `catalogue.md:83`). Rang : après 167.
- Colonnes : `jour date`, `client_id bigint` (FK `(etablissement_id, client_id) → clients`), `ht_net bigint` (0). Unique `(etablissement_id, jour, client_id)` ; index `totaux_clients_jour_client_idx (etablissement_id, client_id, jour)` (chiffre d'une fiche client, « Meilleurs clients ») ; clés.
- RLS, droits, modèle `TotalClientsJour` : comme ci-dessus. `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id;`.
- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés) ; avoir qui retranche ; concurrence : deux factures du même client le même jour, somme exacte.

### totaux_factures_jour (proposée) : le compte des factures

- Nom aligné sur la recommandation du fichier principal (point ouvert 1) ; partie propriétaire : societe/fonctions-et-options (a) ou cette partie (b). Niveau : établissement, ou société pour une facture reçue « À attribuer » (`vitesse-et-tables-de-totaux.md:18`, `abonnements-formules.md:40`).
- Colonnes : `societe_id` (FK → `societes`), `etablissement_id` (nul pour « À attribuer » ; FK `(societe_id, etablissement_id) → etablissements`), `jour date` (jour de l'émission au calendrier de l'établissement, ou de la réception au calendrier du siège), `nombre integer` (≥ 0, `totaux_factures_jour_nombre_positif`). Unique `NULLS NOT DISTINCT (societe_id, etablissement_id, jour)` ; index `(societe_id, jour)` (somme du mois par la tâche de facturation).
- Écriture : déclencheur `factures_compter_emission` (`SECURITY DEFINER`), dans la transaction de l'émission, sous le verrou de la série ; seules les `nature_document = 'facture'` (ni acompte, ni ticket, ni reçu) ; la réception par la plateforme l'écrit de même (societe/facture-electronique). Déclencheurs `totaux_factures_jour_croissant` (le nombre ne baisse jamais) et `totaux_factures_jour_sans_suppression`.
- Droits : aucun pour `piliqi_app` (lecture et écriture directe refusées, essayé) ; politiques `TO piliqi_migrations` ; `SELECT` pour `piliqi_controle`.
- `app:verifier-isolation` (essayées) : communes ; `SELECT 1 WHERE has_table_privilege('piliqi_app', 'totaux_factures_jour', 'SELECT') OR has_table_privilege('piliqi_app', 'totaux_factures_jour', 'INSERT');` ; et, pour la version (a), la même requête de société que les tables de la société.
- Tests : une facture comptée, un ticket non compté, lecture et écriture directes refusées à PILIQI (essayés) ; facture d'acompte et reçu non comptés ; nombre qui baisse et suppression refusés ; facture reçue « À attribuer » comptée sur la ligne sans établissement ; brouillon supprimé non compté ; concurrence : deux émissions le même jour dans deux établissements, nombre exact par établissement.
- Ne se comptent pas encore : la facture qui remplace une facture annulée par un avoir (« Annuler et refaire ») et les jours où la société est suspendue, résiliée ou ne compte pas (`abonnements-formules.md:39`) : il faut le lien « facture remplacée » sur `factures` (absent de cahier/2, point ouvert) pour l'exclure au déclencheur ; les jours non comptés s'excluent à la lecture par la tâche de facturation (`abonnements.md:92`).

### Ce que voit l'établissement du compte des factures

- Le forfait comprend 20 factures par mois ; l'option « factures en plus » en ajoute par dizaines, de 30 à 480 (0,20 € HT chacune), et chaque facture au-delà coûte 0,30 € HT, comptée à la fin du mois ; au-delà de 480 en plus (plus de 500 par mois), sur devis (`abonnements-formules.md:33`, `:34`).
- L'établissement ne voit rien de ce compte : ni nombre, ni seuil, ni prix (`vitesse-et-tables-de-totaux.md:89` ; `abonnements-formules.md:35` : rien ne s'arrête au-delà) ; aucune émission ne se bloque. Les alertes (80 %, le nombre, la première au-delà) vont au propriétaire et à l'administrateur de tous les établissements, dans l'espace de la société (`abonnements-formules.md:41`).
- Les fonctions prises (« Paiement par lien » pour « Payer en ligne », « Devis en ligne » pour l'envoi du devis d'origine) se lisent dans l'établissement par la garde commune, qui ne rend que oui ou non pour ce jour (`abonnements-formules.md:31`, `:55`) ; `fonctions_societe` est une donnée de la société (`isolation-et-lectures.md:42`) lue dans la société de l'établissement actif, mais aucune ligne des lectures permises ne nomme cette lecture depuis un panneau d'établissement, et `vitesse-et-tables-de-totaux.md:89` dit qu'aucun écran d'un établissement ne lit l'abonnement : point ouvert (proposé : écrire que la garde commune lit, filtrée par la société, le seul oui ou non d'une fonction ce jour-là).
