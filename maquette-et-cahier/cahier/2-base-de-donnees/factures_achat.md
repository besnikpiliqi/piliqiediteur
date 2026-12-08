# `factures_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `factures_achat`
- Migration existante : `database/migrations/2026_10_07_100001_create_factures_achat_table.php`
- État : à changer
- Ce qui change : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FactureAchat · BelongsToEtablissement
- État : à changer : totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur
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
| `devise` | varchar(3) | non | EUR |  |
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
- Contraintes : 
  - `factures_achat_identite_du_fournisseur` : `(statut <> 'validee' AND fournisseur_nom IS NULL AND fournisseur_siret IS NULL AND fournisseur_numero_tva IS NULL AND fournisseur_adresse IS NULL AND fournisseur_complement_adresse IS NULL AND fournisseur_code_postal IS NULL AND fournisseur_ville IS NULL AND fournisseur_pays IS NULL) OR (statut = 'validee' AND fournisseur_nom IS NOT NULL AND fournisseur_pays IS NOT NULL)`
  - `factures_achat_source_connue` : `source IN ('manuelle', 'api', 'livre_de_police')`
  - `factures_achat_nee_du_livre` : `(source = 'livre_de_police') = (rachat_id IS NOT NULL) AND (source = 'livre_de_police') = (fournisseur_id IS NULL) AND (vendeur_nom IS NULL OR source = 'livre_de_police')`
- Déclencheurs : 
  - `factures_achat_fournisseur_fige`
  - `factures_achat_repere_grand_livre_figee`
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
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
```
