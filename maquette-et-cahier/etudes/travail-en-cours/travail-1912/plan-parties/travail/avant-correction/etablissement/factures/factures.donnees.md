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
# Données de la partie etablissement/factures

Section 4 du plan de la partie. Elle se lit en trois fichiers : celui-ci (règles communes, `sequences_documents`, `factures`, `lignes_facture`), `factures.donnees-2.md` (preuves, détaxe, tables de totaux, compte des factures) et `factures.donnees-3.md` (tables d'autres parties, champs des écrans). Chaque fiche suit l'ordre de `tables-de-la-base.md`, « Le plan de chaque table ». Le SQL de ces fiches (tables, contraintes, déclencheurs, politiques, droits, index et requêtes d'`app:verifier-isolation`) a été essayé sur une base PostgreSQL 18 jetable : script `plan-parties/travail/essai-factures.sql`, sortie `plan-parties/travail/essai-factures.sortie.txt` (toutes les instructions passent, 67 refus attendus, 29 égalités vérifiées, dont les huit requêtes d'`app:verifier-isolation`, plans relevés sous la sécurité des lignes). Les tables des autres parties y sont des squelettes (colonnes que lisent les clés et les gardes).

## Tables de la partie

### Règles communes aux tables de la partie

- Niveau : toutes sont des tables d'un établissement (`BelongsToEtablissement`), hors `totaux_factures_jour` (proposée, ci-dessous dans `factures.donnees-2.md`), table de l'établissement ou de la société.
- Chaque table porte `societe_id bigint NOT NULL` et `etablissement_id bigint NOT NULL`, la clé `(societe_id, etablissement_id) → etablissements (societe_id, id)`, les unicités `(etablissement_id, id)` et `(etablissement_id, uuid)` ; toute référence vers une autre table d'un établissement est composée `(etablissement_id, x_id) → x (etablissement_id, id)`, et vers un compte `(societe_id, user_id) → users (societe_id, id)`, qui refuse un compte d'une autre société ou d'un cabinet. Toutes les clés sont `ON DELETE RESTRICT`.
- Clé primaire `id bigint GENERATED ALWAYS AS IDENTITY` ; `uuid uuid NOT NULL DEFAULT uuidv7()`, seule désignation d'une ligne hors de la base. `created_at` et `updated_at` `timestamptz NOT NULL DEFAULT now()` (UTC).
- Montants en centimes `bigint` ; taux en centièmes de point `smallint` (2000 = 20 %, 55 = 0,55 %) ; textes en `text` avec une contrainte de longueur nommée ; états en `text` avec une contrainte de liste nommée. Une contrainte de contrôle ne lit jamais l'horloge ni une autre ligne : un déclencheur le fait.
- Sécurité au niveau des lignes (RLS) : `ENABLE` et `FORCE` ; politiques à part `TO piliqi_app` : `<table>_lecture` (SELECT, `etablissement_id = ANY(piliqi.etablissements_lisibles)`), `<table>_ajout` (INSERT, `etablissement_id = ANY(piliqi.etablissements_ecriture) AND societe_id = piliqi.societe_id`), `<table>_modification` (UPDATE, même condition en USING et WITH CHECK) sur les seules tables qui changent ; `DELETE` seulement sur `factures` (politique `factures_suppression`, `numero IS NULL`) et `lignes_facture`. Les réglages sont des listes séparées par des virgules, lus par `string_to_array(NULLIF(current_setting('piliqi.x', true), ''), ',')::bigint[]` : sans contexte, aucune ligne ne se lit ni ne s'écrit (essayé).
- Lectures hors de l'établissement actif : elles passent par la même politique de lecture, l'application ne mettant dans `piliqi.etablissements_lisibles` que les établissements que la lecture permise ouvre, et seulement les colonnes qu'elle nomme ; chaque fiche dit celles qui la concernent. Aucune ne s'ouvre depuis le panneau d'un établissement.
- Rôles : `piliqi_migrations` (propriétaire des tables et des fonctions `SECURITY DEFINER`), `piliqi_app` (l'application), `piliqi_controle` (vérification de la nuit, `BYPASSRLS`, `SELECT` seulement). Noms et réglages provisoires, à aligner sur le fichier commun de la base (point ouvert).
- Ajout seul : `GRANT SELECT, INSERT` et le déclencheur commun `garde_ajout_seul` (BEFORE UPDATE OR DELETE, et BEFORE TRUNCATE par instruction), qui ne laisse passer que `piliqi_migrations`. Un verrou `FOR UPDATE` demande le droit `UPDATE` : le verrou d'un bordereau se prend donc sur les tickets de `factures` (`verrouiller_tickets_du_bordereau`), jamais sur une table en ajout seul.
- Toute lecture de l'application porte, en plus de la sécurité des lignes, l'égalité explicite `etablissement_id = <établissement actif>` (le `EtablissementScope`) : sans elle, les plans relevés prennent un tri et l'index `(societe_id, etablissement_id)` au lieu de l'index de l'écran.
- Fonctions communes utilisées (fichier commun de la base) : `garde_ajout_seul()`, `garde_auteur_de_l_etablissement(colonne)` (refuse un auteur `expert_comptable`, et un propriétaire sans « Je vends moi-même ici » quand le geste vend), `jour_de_l_etablissement(etablissement_id)` (jour au calendrier du territoire, `fuseau_du_territoire`), `sans_casse_ni_accents(text)` (IMMUTABLE, pour les colonnes de recherche).
- Noms des actions : ceux du code actuel quand il en a (`CreerFactureAction`, `EmettreFactureAction`, `AjouterPreuveOperationAction`, `NoterBordereauDetaxeAction`, `NoterLeVisaDuBordereauAction`, `RegulariserUneExonerationNonProuveeAction`, et pour les autres parties `EnregistrerPaiementAction`, `ContrePasserPaiementAction`, `EmettreAvoirAction`, `EnvoyerDocumentAction`, `RelancerLaTransmissionAction`) ; les autres noms de ces fichiers (`PrendreUnNumero`, `CalculerVente`, `ReporterReglement`, `NoterTransmission`, `NoterUnePreuve`, `RegistreDesTotaux` de cette partie ; ceux des autres parties) sont proposés, à fixer par la partie qui les code.
- Conservation : dix ans sans purge ; aucune ligne de ces tables n'entre dans la liste fermée des effacements (`conservation-et-effacements.md`) ; ni une société, ni un établissement, ni une fiche ne se suppriment, d'où `RESTRICT` partout.
- `app:verifier-isolation` : chaque table entre dans la liste de la commande avec les requêtes de sa fiche ; toutes doivent rendre zéro ligne. Communes à chaque table `t` :
  - `SELECT t.id FROM t JOIN etablissements e ON e.id = t.etablissement_id WHERE e.societe_id <> t.societe_id;`
  - `SELECT c.relname FROM pg_class c WHERE c.relname = 't' AND NOT (c.relrowsecurity AND c.relforcerowsecurity);`
  - pour une table en ajout seul : `SELECT 1 WHERE has_table_privilege('piliqi_app', 't', 'UPDATE') OR has_table_privilege('piliqi_app', 't', 'DELETE');`
- Tests communs à chaque table (`tests/Feature/Base/<Table>Test.php`, groupe `base`) : RLS sans contexte (0 ligne, écriture refusée) ; établissement B de la même société et société 2 ne lisent ni n'écrivent une ligne de A ; chaque clé composée refuse une ligne qui vise un autre établissement ; chaque contrainte et chaque déclencheur refusent leur cas, avec le cas permis juste à la limite ; `piliqi_controle` lit tout et n'écrit rien ; `app:verifier-isolation` rend 0 sur une base propre et trouve chaque défaut glissé exprès par `piliqi_migrations`.

### sequences_documents

- Niveau : établissement. Partie propriétaire : etablissement/factures. Migration existante `2026_10_02_100017_create_sequences_documents_table.php`, à changer (cahier/2). Rang de création 240 (après `etablissements`).
- Rôle : la suite des numéros de chaque série de l'établissement, par année ; elle sert aussi aux séries des autres parties (avoirs « AV », devis « DEV », reçus, contrats « CTR », relevés), chacune prise par l'action de sa partie.

| Colonne | Type | Null / défaut | Contrôle | Sens et règle | Saisie |
|---|---|---|---|---|---|
| id, uuid, societe_id, etablissement_id | voir règles communes | non nul | — | — | action seule |
| serie | text | non nul | `sequences_documents_serie_forme` `^[A-Z]{1,4}$` | TK, FAC, RAC (cette partie), AV, DEV, CTR… | action seule |
| annee | smallint | nul = série sans année | `sequences_documents_annee_bornes` 2026..9999 | année au calendrier du territoire de l'établissement | action seule |
| prochain_numero | bigint | 1 | `sequences_documents_prochain_numero_positif` ≥ 1 | numéro que prend le prochain document | action seule |
| rembourrage | smallint | 6 | `sequences_documents_rembourrage_bornes` 1..12 | chiffres du numéro (000001) | action seule |
| created_at, updated_at | timestamptz | now() | — | — | action seule |

- Clés : PK `id` ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `UNIQUE NULLS NOT DISTINCT (etablissement_id, serie, annee)` (une seule série sans année, essayé) ; FK établissement.
- Déclencheurs : `sequences_documents_garde` (BEFORE UPDATE) refuse tout changement hors `prochain_numero` et tout pas autre que +1 (« un numéro se prend un par un, sans trou ni retour ») ; `sequences_documents_sans_suppression` (`garde_ajout_seul` en BEFORE DELETE).
- Index : `sequences_documents_societe_etablissement_idx (societe_id, etablissement_id)` (clé vers l'établissement) ; la prise d'un numéro lit l'unique `(etablissement_id, serie, annee)`.
- RLS : lecture, ajout, modification ; aucune suppression. Droits : `SELECT, INSERT, UPDATE`.
- Prise d'un numéro (action `PrendreUnNumero`, dans la transaction de l'émission) : `INSERT … ON CONFLICT (etablissement_id, serie, annee) DO NOTHING`, puis `SELECT … FOR UPDATE` de la ligne, puis `UPDATE … SET prochain_numero = prochain_numero + 1` ; le verrou dure jusqu'à la fin de l'émission, ce qui rend la série continue et sans trou (`documents-de-vente.md`, « Numérotation »).
- Ce qui se fige : tout sauf `prochain_numero`, qui ne fait qu'avancer. Conservation : dix ans, jamais effacée.
- Modèle : `SequenceDocument`, `BelongsToEtablissement`, `$fillable = []` (rien ne vient d'un formulaire).
- `app:verifier-isolation` : requêtes communes ; et `SELECT s.id FROM sequences_documents s WHERE EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = s.etablissement_id AND f.numero IS NOT NULL AND split_part(f.numero,'-',1) = s.serie AND split_part(f.numero,'-',3)::int = s.annee AND split_part(f.numero,'-',4)::bigint >= s.prochain_numero);` (un numéro émis au-delà de la suite).
- Tests : saut, retour et suppression refusés ; deuxième série sans année refusée ; série d'un autre établissement ou hors de la liste d'écriture refusée ; forme refusée (essayés) ; concurrence : deux émissions simultanées de la même série prennent deux numéros consécutifs, aucun trou après l'échec de l'une (groupe `concurrence`).

### factures

- Niveau : établissement. Partie propriétaire : etablissement/factures. Migration existante `2026_10_03_100003_create_factures_table.php`, à changer (cahier/2). Rang 26 (après `clients`, `clotures_caisse`, `consultations_vies`, `devis`, `etablissements`, `users`).
- Rôle : tickets, factures, factures d'acompte et reçus d'acompte de l'établissement, du brouillon à l'émission ; un document émis ne change plus, hors les colonnes de règlement, de clôture et de transmission.

| Colonnes | Type | Null / défaut | Contrôle nommé | Sens et règle | Saisie |
|---|---|---|---|---|---|
| nature_document | text | non nul | `factures_nature_document_connue` (ticket, facture, facture_acompte, recu_acompte) ; `factures_acompte_selon_client` ; `factures_acompte_d_un_devis` | nature du document ; un acompte naît d'un devis | action seule (bouton qui crée) |
| type_client | text | non nul | `factures_type_client_connu` (particulier, professionnel) | lu sur la fiche client ou « Client comptoir » | action seule |
| sans_fiche_nominative | boolean | false | `factures_sans_fiche_nominative` (facture à un particulier, sans `client_id` ni `client_nom`) ; garde à l'émission | « Vente sans fiche nominative » (E21.4) : soins à finalité thérapeutique, dont PILIQI ne reçoit jamais l'identité du patient (`donnees-personnelles.md:46`) | formulaire |
| client_id | bigint | nul pour un ticket ou une vente sans fiche nominative | `factures_client_d_une_facture` (une facture émise a son client, sauf `sans_fiche_nominative`) | FK `(etablissement_id, client_id) → clients` | formulaire (relu) |
| devis_id, devis_numero, devis_accepte_le | bigint, text, date | nul | `factures_devis_d_origine` | devis d'origine, figé | action seule (transformation) |
| facture_rectifiee_id | bigint | nul | `factures_rectifiee_autre` ; unique `(etablissement_id, facture_rectifiee_id)` | facture que celle-ci rectifie (procédure de régularisation) | action seule |
| ticket_transforme_id | bigint | nul | `factures_ticket_transforme_autre` ; unique partiel `factures_une_par_ticket_transforme` | ticket payé transformé en facture, une fois | action seule (N6.1) |
| consultation_vies_id | bigint | nul | FK `(etablissement_id, consultation_vies_id) → consultations_vies (etablissement_id, id)` | preuve du numéro de TVA du client | action seule |
| cloture_caisse_id | bigint | nul | `factures_cloture_d_un_document_emis` ; déclencheur | clôture qui a compté le document, posée une fois | action seule (clôtures) |
| nature_operation | text | 'vente_france' | `factures_nature_operation_connue` (11 valeurs : vente_france, export_hors_ue, livraison_autre_territoire, livraison_intracommunautaire, vente_distance_ue, prestation_ue_autoliquidation, prestation_hors_ue, prestation_particulier_hors_ue, sous_traitance_autoliquidee, expedition_hors_saint_martin, reservation_non_honoree) | nature de l'opération | formulaire |
| categorie_operation | text | nul en brouillon | `factures_categorie_operation_connue` | livraison_de_biens, prestation_de_services, les_deux ; calculée des lignes | calculé |
| option_debits, franchise_en_base | boolean | false | — | réglages de la société à la date d'émission, figés | action seule |
| mode_restauration | text | nul | `factures_mode_restauration_connu` | sur_place, a_emporter | formulaire |
| livraison_en_corse, travaux_urgence, certification_sur_la_facture | boolean | false | — | cases de la vente | formulaire |
| immeuble_adresse, nature_travaux | text | nul | longueurs | réparation, travaux d'urgence | formulaire |
| date_operation_fin, date_operation_debut | date | nul | `factures_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut <= date_operation_fin)` | `date_operation_fin` : « Date de la livraison ou de la prestation », le plus souvent seule ; `date_operation_debut` : « Premier jour de la prestation », jamais sans elle (essayés) | formulaire |
| client_nom (≤ 255), client_adresse (≤ 255), client_complement_adresse (≤ 255), client_code_postal (≤ 20), client_ville (≤ 100), client_pays (`^[A-Z]{2}$`), client_siren (`^[0-9]{9}$`), client_siret (`^[0-9]{14}$`), client_numero_tva (≤ 20), client_numero_tgca (≤ 30), client_identifiant_etranger (≤ 50) | text | nul en brouillon | `factures_textes_longueur`, `factures_pays_forme`, `factures_identifiants_forme`, `factures_adresse_du_client` (adresse, ville et, en France, code postal d'une facture émise, sauf ticket et vente sans fiche nominative) | client copié de sa fiche et figé à l'émission | action seule |
| client_etabli_en_france | boolean | true | — | idem | action seule |
| client_nom_recherche | text COLLATE "C" | générée (`sans_casse_ni_accents(client_nom)`) | — | tri et recherche | calculé |
| facturation_adresse, facturation_complement, livraison_adresse, livraison_complement (≤ 255) ; facturation_code_postal, livraison_code_postal (≤ 20) ; facturation_ville, livraison_ville (≤ 100) ; facturation_pays, livraison_pays (`^[A-Z]{2}$`) | text | nul | `factures_textes_longueur`, `factures_pays_forme` | adresses de la vente | formulaire |
| transport_par | text | nul | `factures_transport_par_connu` (etablissement, acquereur) | « Expédié par… » / « Enlevé par le client… » | formulaire |
| votre_reference (≤ 100), numero_engagement (≤ 50), code_service (≤ 100) | text | nul | `factures_textes_longueur` | références de l'acheteur | formulaire |
| emetteur_denomination (≤ 255), emetteur_forme_juridique (≤ 100), emetteur_siren (`^[0-9]{9}$`), emetteur_immatriculation (≤ 255), emetteur_adresse_siege (≤ 500), emetteur_numero_tva (≤ 20), emetteur_numero_tgca (≤ 30), emetteur_liquidation (≤ 500), emetteur_assurance (≤ 1000) | text | nul en brouillon | `factures_textes_longueur`, `factures_identifiants_forme`, `factures_emise_complete` | identité de la société imprimée, copiée de `societes` et figée à l'émission | action seule |
| emetteur_capital ; emetteur_capital_variable | bigint ; boolean | nul ; false | `factures_emetteur_capital_positif` | capital en centimes, « à capital variable » | action seule |
| emetteur_exploitation | text | 'propre' | `factures_emetteur_exploitation_connue` (propre, location_gerance, gerance_mandat) | mode d'exploitation imprimé | action seule |
| etablissement_nom (≤ 150), etablissement_adresse (≤ 500), etablissement_siret (`^[0-9]{14}$`), etablissement_coordonnees (≤ 500), mention_penalites, mention_indemnite, mention_escompte (≤ 500 chacune) | text | nul en brouillon | `factures_textes_longueur`, `factures_identifiants_forme`, `factures_emise_complete` | établissement et mentions de paiement imprimés, figés | action seule |
| conditions_paiement (≤ 500), notes (≤ 2000), devis_numero (≤ 40), immeuble_adresse, nature_travaux (≤ 500) | text | nul | `factures_textes_longueur` | textes du formulaire | formulaire |
| cree_par, cree_par_nom | bigint, text | non nul | FK `(societe_id, cree_par) → users` ; déclencheurs | vendeur, nom figé | action seule |
| numero | text | nul en brouillon | `factures_numero_forme`, `factures_serie_selon_nature` ; unique `(etablissement_id, numero)` | TK/FAC/RAC-CODE-AAAA-000001 | action seule |
| statut | text | 'brouillon' | `factures_statut_connu` (brouillon, emise, envoyee, partiellement_payee, payee), `factures_statut_selon_restant` | « En retard » se calcule à la lecture | action seule |
| date_emission, jour_emission, date_echeance | timestamptz, date, date | nul en brouillon | `factures_emise_complete`, `factures_echeance_d_un_professionnel` (toute facture émise à un professionnel, jamais un ticket : `documents-de-vente.md:105`), `factures_echeance_apres_emission` | instant UTC, jour au calendrier du territoire, échéance | action seule (échéance calculée des réglages) |
| remise_sur_le_total | bigint | 0 | positif | en centimes, du % ou € saisi | calculé |
| total_ht, total_tva, total_ttc_marge, total_ttc | bigint | 0 | `factures_montants_positifs`, `factures_total_ttc_calcule` | somme des lignes enregistrées | calculé |
| total_debours, total_taxe_sejour, retenue_garantie, acomptes_deduits_ttc, acomptes_deduits_tva | bigint | 0 | `factures_debours_sur_une_facture` | hors vente et déductions | calculé |
| net_a_payer | bigint | 0 | `factures_net_a_payer_calcule` = ttc + débours + taxe de séjour − retenue − acomptes | — | calculé |
| total_paye, total_credite, restant_du | bigint | 0 | `factures_restant_du_calcule` = net − payé − crédité (négatif = trop-perçu) | écrits par l'action `ReporterReglement` de cette partie, appelée dans la transaction du paiement, de la contre-passation ou de l'imputation d'un avoir | action seule |
| retenue_payee | bigint | 0 | `factures_retenue_payee_bornee` (0 ≤ payée ≤ `retenue_garantie`) | part encaissée de la retenue de garantie, hors `total_paye` : son paiement, un an après la réception, ne fait pas de trop-perçu (essayé sur l'exemple de `hebergement-chantiers-location.md` : 12 000,00 €, retenue 600,00 €, net 11 400,00 €) ; écrite par `ReporterReglement` | action seule |
| etat_transmission | text | nul | `factures_etat_transmission_connu` (a_transmettre, deposee, transmise, rejetee, refusee, non_transmise) | copie pour le tri ; écrit par l'action de facture-electronique | action seule |
| created_at, updated_at | timestamptz | now() | — | — | action seule |

- Clés : PK `id` ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `(etablissement_id, numero)`, `(etablissement_id, facture_rectifiee_id)` ; FK établissement, client, devis, facture rectifiée, ticket transformé, consultation VIES, clôture (toutes `(etablissement_id, x)`), auteur `(societe_id, cree_par)`.
- Contrainte `factures_emise_complete` : un brouillon n'a ni numéro, ni date, ni jour ; un document émis a numéro, dates, `categorie_operation`, `emetteur_denomination`, `emetteur_siren` et `etablissement_siret`.
- Déclencheurs :
  - `factures_document_emis` (BEFORE UPDATE OR DELETE) : refuse la suppression d'un document émis (aussi hors RLS, essayé), le retrait ou le changement d'une clôture posée, et tout changement de `factures_colonnes_figees(NEW)` après l'émission ; cette fonction, générée à la migration depuis `pg_attribute`, prend toutes les colonnes sauf `statut`, `total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `cloture_caisse_id`, `etat_transmission`, `updated_at` et les colonnes générées ;
  - `factures_garde_emission` (BEFORE INSERT OR UPDATE OF numero) : refuse un auteur expert-comptable déclaré, un propriétaire sans « Je vends moi-même ici » dans cet établissement (case de son affectation, `affectations`, partie etablissement/equipe-de-l-etablissement, colonne à nommer par elle ; l'essai la pose sur le squelette `etablissements.proprietaire_vend`), un établissement sans territoire, un `jour_emission` autre que le jour de `date_emission` au fuseau du territoire, une vente sans fiche nominative qui n'a aucune ligne de soins exonérés (d'autres lignes, taxées, restent permises), une vente de soins exonérés à un particulier qui porte sa fiche (`donnees-personnelles.md:46` ; valeur du motif `soins_therapeutiques` proposée, la liste des motifs étant aux paramètres fiscaux), et une `date_emission` hors de [now() − 1 jour ; now() + 5 min] ;
  - `factures_auteur` (BEFORE INSERT, `garde_auteur_de_l_etablissement('cree_par')`) ;
  - `factures_compter_emission` (AFTER INSERT OR UPDATE OF numero, `SECURITY DEFINER`) : ajoute 1 au compte des factures du jour pour une `nature_document = 'facture'` (voir `totaux_factures_jour`).
- Index (chacun avec ce qui le justifie ; plans relevés sur 60 000 documents sous RLS) :
  - `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` : liste « Factures » (E6.2, F6.12, N26.20, E26.5, N7.5), tri par défaut, filtre « Période », pagination par curseur ; brouillons en tête ;
  - `factures_statut_idx (etablissement_id, statut, date_emission DESC NULLS FIRST, id DESC)`, `factures_nature_idx (etablissement_id, nature_document, date_emission DESC NULLS FIRST, id DESC)`, `factures_vendeur_idx (etablissement_id, cree_par, date_emission DESC NULLS FIRST, id DESC)` : filtres Statut (hors « En retard »), Nature, Vendeur, et nombre des brouillons (tuile « À émettre ») ; les nombres des documents émis des tuiles se lisent dans `totaux_ventes_jour` ;
  - `factures_client_idx (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC)` : factures d'une fiche client et onglet « Mission » d'un dossier (`isolation-cabinets.md`) ;
  - `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` : filtre Statut « En retard » (échéance avant le jour de l'établissement, jamais enregistré), « À faire », liste ouverte depuis la tuile « En retard » ;
  - tris des colonnes `factures_tri_ttc_idx`, `factures_tri_restant_du_idx`, `factures_tri_echeance_idx`, `factures_tri_client_idx (client_nom_recherche)`, `factures_tri_cree_par_idx (cree_par_nom)`, `factures_tri_transmission_idx` : `(etablissement_id, X, id)`, parcourus dans les deux sens ;
  - `factures_recherche_trgm_idx` GIN `(etablissement_id, client_nom_recherche gin_trgm_ops)` : recherche « / » par nom ; le numéro se cherche sur l'unique `(etablissement_id, numero)` ;
  - `factures_cloture_idx` (partiel), `factures_jour_idx (etablissement_id, jour_emission, id)` (partiel) : clôture et ticket Z ; `factures_devis_idx`, `factures_consultation_vies_idx` (partiels) : clés ; `factures_cree_par_fk_idx (societe_id, cree_par)`, `factures_societe_etablissement_idx` : clés.
- RLS : lecture, ajout, modification ; suppression d'un seul brouillon (`numero IS NULL`). Droits : `SELECT, INSERT, UPDATE, DELETE`. Lectures permises hors de l'établissement actif, colonnes nommées seulement : « Ventes » et « Recettes » de l'espace de la société (`isolation-espace-de-la-societe.md:39`, `:40`), « Ventes et achats » de l'expert-comptable déclaré (`:41`), nombre des factures rejetées, refusées ou non transmises (`:48`) ; pour un cabinet lié, « Ventes et achats » et « Tenue par mon cabinet » (`isolation-cabinets.md:23`, `:31`), et ses factures d'honoraires dans l'onglet « Mission » sur `factures_client_idx` (`:40`). Les nombres et restants dus des « Bonjour » et tableaux de bord se lisent dans `totaux_a_encaisser`, jamais ici (`isolation-espace-de-la-societe.md:42`, `isolation-cabinets.md:22`).
- Ce qui se fige : tout le document à l'émission, hors règlement (statut, payé, crédité, restant dû), clôture posée une fois et état de transmission. « Envoyée » s'écrit au premier envoi (action de relances) ; « En retard » ne s'enregistre jamais.
- Conservation : dix ans, jamais effacée ; un brouillon seul se supprime.
- Modèle : `Facture`, `BelongsToEtablissement`. `$fillable` : `client_id`, `sans_fiche_nominative`, `nature_operation`, `mode_restauration`, `livraison_en_corse`, `travaux_urgence`, `certification_sur_la_facture`, `immeuble_adresse`, `nature_travaux`, `date_operation_debut`, `date_operation_fin`, `facturation_adresse`, `facturation_complement`, `facturation_code_postal`, `facturation_ville`, `facturation_pays`, `livraison_adresse`, `livraison_complement`, `livraison_code_postal`, `livraison_ville`, `livraison_pays`, `transport_par`, `votre_reference`, `numero_engagement`, `code_service`, `conditions_paiement`, `notes` ; jamais `societe_id`, `etablissement_id`, `numero`, `statut`, une date, un total, `cree_par`, une colonne figée `client_*` ou `emetteur_*`.
- `app:verifier-isolation` (essayées) : requêtes communes, et :
  - `SELECT f.id FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable';`
  - `SELECT f.id FROM factures f JOIN clients c ON c.id = f.client_id WHERE c.etablissement_id <> f.etablissement_id;` (de même pour `devis_id`, `ticket_transforme_id`, `facture_rectifiee_id`, `consultation_vies_id`, `cloture_caisse_id`)
  - `SELECT f.id FROM factures f WHERE f.numero IS NOT NULL AND split_part(f.numero,'-',2) <> (SELECT e.code FROM etablissements e WHERE e.id = f.etablissement_id);`
- Tests (essayés en SQL, à écrire en Pest) : date de la prestation seule acceptée, premier jour seul ou après elle refusé ; retenue de garantie payée sans trop-perçu, payée au-delà ou changée après émission refusée ; ticket à un professionnel émis sans échéance ; vente sans fiche nominative avec une fiche ou sans aucune ligne de soins refusée, permise avec une séance et un produit taxé ; soins à un particulier avec sa fiche refusés ; net à payer faux ; propriétaire sans « Je vends moi-même ici » ; expert-comptable déclaré qui vend ; jour hors du calendrier ; professionnel sans échéance ; série TK sur une facture ; note, client et lignes changés après émission ; statut incohérent ; clôture retirée ou changée ; clôture d'un autre établissement ; deuxième transformation d'un ticket ; suppression d'un émis (0 ligne sous RLS, refus du déclencheur hors RLS) ; suppression d'un brouillon permise ; isolation A, A2, B ; concurrence : deux « Émettre » du même brouillon (un seul numéro, l'autre reçoit le même résultat par le jeton), deux transformations du même ticket, paiement et avoir imputés en même temps (restant dû exact, verrou de la facture).

### lignes_facture

- Niveau : établissement. Partie propriétaire : etablissement/factures. Migration existante `2026_10_03_100004_create_lignes_facture_table.php`, à changer (cahier/2). Rang 167 (après `factures`, `produits`, `services`).
- Rôle : les lignes d'un document, chacune calculée une seule fois à l'enregistrement (`prix-et-tva.md`, `tva-sur-la-marge.md`) ; figées à l'émission du document.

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
| montant_ttc, montant_tva, montant_ht | bigint | non nul | `lignes_facture_ttc_de_la_ligne` (= ht + tva + hors marge) | montants enregistrés | calculé |
| prix_achat_objet, base_marge, part_hors_marge | bigint | nul, nul, 0 | `lignes_facture_marge_d_un_objet` | ligne sur la marge | calculé |
| chiffre_affaires_ht | bigint | non nul | `lignes_facture_chiffre_affaires` (= ht + hors marge) ; `lignes_facture_hors_vente` (0 pour débours et taxe de séjour) | totaux et marge brute | calculé |
| cout_sortie | bigint | nul | positif | coût de sortie d'un article suivi (stock) | calculé |
| mode_restauration | text | nul | `lignes_facture_mode_restauration_connu` | mode de la ligne | calculé |
| travaux_logement, travaux_decennale, operation_metier | boolean | false | — | copiées de la fiche | calculé |
| reparation_entretien, cession_bien_investissement, tva_sur_prix_total | boolean | false | — | cases de la ligne | formulaire |
| reference_piece_debours | text | nul | `lignes_facture_debours_avec_piece` | pièce du débours | formulaire |

- Clés : PK ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `(etablissement_id, facture_id, ordre)` ; FK établissement, facture, produit, service (composées).
- Déclencheur : `lignes_facture_document_emis` (BEFORE INSERT OR UPDATE OR DELETE) : aucune ligne ajoutée, changée ni supprimée sur un document émis (essayé).
- Index : `lignes_facture_produit_idx (etablissement_id, produit_id)` et `lignes_facture_service_idx` (partiels) : clés et garde « une fiche vendue ne se supprime pas » ; `lignes_facture_societe_etablissement_idx` ; les lignes d'un document se lisent par l'unique `(etablissement_id, facture_id, ordre)` (fiche, PDF, bon de livraison).
- RLS : lecture, ajout, modification, suppression (celle d'un brouillon, le déclencheur refusant le reste). Droits : `SELECT, INSERT, UPDATE, DELETE`. Lectures permises hors de l'établissement actif : celles de `factures` qui montrent les pièces (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`, `:31`) ; la TVA sur la marge et l'e-reporting de l'espace de la société se lisent dans `totaux_ventes_taux_jour`, jamais ici (`isolation-espace-de-la-societe.md:44`, `:47`).
- Ce qui se fige : tout, à l'émission de son document. Conservation : dix ans.
- Modèle : `LigneFacture`, `BelongsToEtablissement`. `$fillable` : `produit_id`, `service_id`, `quantite`, `prix_unitaire_ttc`, `taux_tva`, `remise_pourcentage`, `motif_exoneration`, `reparation_entretien`, `cession_bien_investissement`, `tva_sur_prix_total`, `reference_piece_debours` ; chaque montant vient de l'action `CalculerVente`, jamais du formulaire ; `prix_unitaire_ttc` et `remise_pourcentage` ne s'acceptent qu'avec l'autorisation « accorder des remises et fixer le prix d'un service ».
- `app:verifier-isolation` (essayées) : requêtes communes, et `SELECT l.id FROM lignes_facture l JOIN factures f ON f.id = l.facture_id WHERE f.etablissement_id <> l.etablissement_id OR f.societe_id <> l.societe_id;` (de même par `produit_id` et `service_id`).
- Tests : débours sans pièce ; service d'un autre établissement ; TTC ≠ HT + TVA ; ligne sur la marge à quantité 2 (essayés) ; remise sous l'éco-contribution ; exonération sans motif ; TVA non nulle avec motif ; ligne changée, ajoutée ou supprimée après émission (essayés) ; calcul : chaque exemple chiffré de `prix-et-tva.md` et `tva-sur-la-marge.md` en test de l'action ; concurrence : deux ajouts de ligne au même brouillon (ordres distincts, l'unique refusant un doublon).
