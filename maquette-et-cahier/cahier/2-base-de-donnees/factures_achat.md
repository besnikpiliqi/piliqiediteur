# `factures_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `factures_achat`
- Migration existante : `database/migrations/2026_10_07_100001_create_factures_achat_table.php`
- État : à changer
- Ce qui change : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur ; achats hors de France : nature de l'achat, devise et taux de change, déclaration en douane, TVA étrangère (`achats-et-stock.md`)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FactureAchat · BelongsToEtablissement
- État : à changer : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur ; achats hors de France : nature de l'achat, devise et taux de change, déclaration en douane, TVA étrangère (`achats-et-stock.md`)
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — |  |
| `fournisseur_id` | bigint | oui | — | fournisseur de la société ; vide seulement pour une facture née du livre de police |
| `fournisseur_nom` | varchar(150) | oui | — |  |
| `fournisseur_siret` | varchar(14) | oui | — |  |
| `fournisseur_numero_tva` | varchar(20) | oui | — |  |
| `fournisseur_adresse` | varchar(255) | oui | — |  |
| `fournisseur_complement_adresse` | varchar(255) | oui | — |  |
| `fournisseur_code_postal` | varchar(10) | oui | — |  |
| `fournisseur_ville` | varchar(100) | oui | — |  |
| `fournisseur_pays` | varchar(2) | oui | — |  |
| `vendeur_nom` | varchar(150) | oui | — | pour une facture née du livre : le nom du vendeur particulier, écrit sur la pièce |
| `rachat_id` | bigint | oui | — | rachat d'un particulier dont la facture est née |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `source` | varchar(20) | non | manuelle |  |
| `numero` | varchar(40) | oui | — |  |
| `numero_fournisseur` | varchar(60) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_facture` | date | oui | — |  |
| `date_validation` | timestamptz | oui | — |  |
| `rang_validation` | bigint | oui | — |  |
| `repere_grand_livre` | bigint | oui | — |  |
| `devise` | varchar(3) | non | EUR | monnaie de la facture (code ISO 4217) ; ses montants se convertissent une fois en centimes d'euro à la validation et se gardent (`achats-et-stock.md`, « Achats hors de France ») |
| `nature_achat` | varchar(30) | non | france | france, acquisition_intracommunautaire (fournisseur d'un autre État membre de l'Union, biens transportés vers la France), importation (déclaration en douane) ou frais_d_approche (facture d'un transporteur ou d'un transitaire rattachée à une facture de marchandises) |
| `rattachee_a_id` | bigint | oui | — | facture de marchandises du même établissement dont cette facture de frais d'approche corrige le coût ; son HT va au coût du stock de ses lignes, selon leur valeur |
| `taux_change` | bigint | oui | — | euros pour une unité de la devise, × 10^8 (huit décimales), jamais libre ; vide pour une facture en euros |
| `taux_change_source` | varchar(20) | oui | — | bce (dernier taux publié par la Banque centrale européenne au jour où la TVA devient exigible, jusqu'au 31/12/2026), arrete_cibs (taux de l'arrêté prévu par l'art. L. 213-77 du CIBS, dès le 01/01/2027) ou douane (taux de la déclaration en douane d'une importation) |
| `total_ttc_devise` | bigint | oui | — | total TTC de la facture en centièmes de sa devise (FEC : `Montantdevise` de la ligne du fournisseur, `Idevise` la devise) ; vide en euros |
| `douane_numero` | varchar(40) | oui | — | numéro de la déclaration en douane d'une importation, recopié |
| `douane_date` | date | oui | — | date de la déclaration en douane : mois où la TVA d'importation est due et déductible |
| `douane_droits` | bigint | oui | — | centimes : droits de douane de la déclaration, recopiés, jamais recalculés ; ils entrent dans le coût du stock |
| `douane_tva` | bigint | oui | — | centimes : TVA d'importation de la déclaration, recopiée, autoliquidée ; sa répartition par taux est `taux_factures_achat.tva_autoliquidee` |
| `tva_etrangere` | bigint | non | 0 | centimes : TVA d'un autre État membre que porte la facture d'une acquisition, recopiée, ni déductible ni dans le coût du stock ; la facture reste dans la liste « TVA étrangère à régulariser » jusqu'à sa régularisation notée |
| `tva_etrangere_regularisation` | varchar(30) | oui | — | facture_rectificative, remboursement ou autre |
| `tva_etrangere_motif` | text | oui | — | motif, exigé pour autre |
| `tva_etrangere_regularisee_par` | bigint | oui | — | compte qui a noté la régularisation |
| `tva_etrangere_regularisee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `tva_etrangere_regularisee_le` | timestamptz | oui | — |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `tva_a_verifier` | boolean | non | false |  |
| `piece_manquante` | boolean | non | false |  |
| `escompte_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, rang_validation)
  - (etablissement_id, id)
  - (rachat_id)
- Clés étrangères : 
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, rattachee_a_id) → factures_achat (etablissement_id, id)
  - (societe_id, tva_etrangere_regularisee_par) → users (societe_id, id)
- Contraintes : 
  - `factures_achat_identite_du_fournisseur` : `(statut <> 'validee' AND fournisseur_nom IS NULL AND fournisseur_siret IS NULL AND fournisseur_numero_tva IS NULL AND fournisseur_adresse IS NULL AND fournisseur_complement_adresse IS NULL AND fournisseur_code_postal IS NULL AND fournisseur_ville IS NULL AND fournisseur_pays IS NULL) OR (statut = 'validee' AND fournisseur_nom IS NOT NULL AND fournisseur_pays IS NOT NULL)`
  - `factures_achat_source_connue` : `source IN ('manuelle', 'api', 'livre_de_police')`
  - `factures_achat_nee_du_livre` : `(source = 'livre_de_police') = (rachat_id IS NOT NULL) AND (source = 'livre_de_police') = (fournisseur_id IS NULL) AND (vendeur_nom IS NULL OR source = 'livre_de_police')`
  - `factures_achat_nature_connue` : `nature_achat IN ('france', 'acquisition_intracommunautaire', 'importation', 'frais_d_approche') AND (nature_achat = 'frais_d_approche') = (rattachee_a_id IS NOT NULL) AND (nature_achat = 'france' OR source <> 'livre_de_police')`
  - `factures_achat_devise_et_son_taux` : `((devise = 'EUR' AND taux_change IS NULL AND total_ttc_devise IS NULL) OR (devise <> 'EUR' AND (statut <> 'validee' OR (taux_change IS NOT NULL AND total_ttc_devise IS NOT NULL)))) AND (taux_change IS NULL) = (taux_change_source IS NULL) AND (taux_change IS NULL OR taux_change > 0) AND (taux_change_source IS NULL OR taux_change_source IN ('bce', 'arrete_cibs', 'douane')) AND (taux_change_source IS NULL OR taux_change_source <> 'douane' OR nature_achat = 'importation') AND (total_ttc_devise IS NULL OR total_ttc_devise >= 0)`
  - `factures_achat_douane_entiere` : `(douane_numero IS NULL) = (douane_date IS NULL) AND (douane_date IS NULL) = (douane_droits IS NULL) AND (douane_droits IS NULL) = (douane_tva IS NULL) AND (douane_numero IS NULL OR (nature_achat = 'importation' AND douane_numero ~ '\S' AND douane_droits >= 0 AND douane_tva >= 0))`
  - `factures_achat_tva_etrangere` : `tva_etrangere >= 0 AND (tva_etrangere = 0 OR nature_achat = 'acquisition_intracommunautaire') AND (tva_etrangere_regularisation IS NULL OR (tva_etrangere > 0 AND tva_etrangere_regularisation IN ('facture_rectificative', 'remboursement', 'autre'))) AND (tva_etrangere_regularisation IS NULL) = (tva_etrangere_regularisee_le IS NULL) AND (tva_etrangere_regularisee_le IS NULL) = (tva_etrangere_regularisee_par IS NULL) AND (tva_etrangere_regularisee_par IS NULL) = (tva_etrangere_regularisee_par_nom IS NULL) AND (tva_etrangere_regularisation IS NOT DISTINCT FROM 'autre') = (tva_etrangere_motif IS NOT NULL) AND (tva_etrangere_motif IS NULL OR tva_etrangere_motif ~ '\S')`
- Déclencheurs : 
  - `factures_achat_fournisseur_fige`
  - `factures_achat_repere_grand_livre_figee`
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
  - `factures_achat_achat_hors_de_france`
- factures_achat_achat_hors_de_france : refuse une acquisition intracommunautaire ou une importation d'une société en franchise en base de TVA à la date de la facture (à traiter hors de PILIQI) ; une acquisition dont le fournisseur n'est pas établi dans un autre État membre de l'Union ; une facture de frais d'approche rattachée à une facture qui n'est pas validée, qui est elle-même de frais d'approche, ou dont l'établissement ne coche pas « Revente d'articles » ; la validation d'une facture en devise sans taux, ou dont la source du taux n'est pas celle de sa nature et de sa date (douane pour une importation ; pour une autre facture, bce jusqu'au 31/12/2026 et arrete_cibs dès le 01/01/2027, à la date où sa TVA devient exigible) ; tout changement de `taux_change`, `taux_change_source`, `total_ttc_devise`, `tva_etrangere` et des colonnes de la douane une fois posées sur une facture validée, sauf la première saisie de la déclaration en douane d'une importation validée avec un coût provisoire, refusée après un avoir fournisseur sur cet achat ; tout changement de la régularisation de la TVA étrangère une fois notée.
- Décision du 7 décembre 2026 : factures_achat_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- Une facture visée par un rachat ne se modifie plus ; une correction au livre crée une mention de correction qui corrige le coût et justifie le mouvement de stock (S47).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures_achat t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from factures_achat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures_achat t join factures_achat r on r.id = t.rattachee_a_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from factures_achat t join users u on u.id = t.tva_etrangere_regularisee_par where u.societe_id <> t.societe_id;
```
