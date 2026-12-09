# `avoirs`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `avoirs`
- Migration existante : `database/migrations/2026_10_05_100001_create_avoirs_table.php`
- État : à changer
- Ce qui change : totaux en centimes ; l'avoir d'annulation d'un ticket transformé en facture désigne ce ticket (G1)

## Description

- Ancien nom : `avoirs`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Avoir · BelongsToEtablissement
- État : à changer : totaux en centimes ; l'avoir d'annulation d'un ticket transformé en facture désigne ce ticket (G1)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `motif_regularisation` | varchar(30) | oui | — |  |
| `client_nom` | varchar(150) | oui | — |  |
| `client_adresse` | varchar(255) | oui | — |  |
| `client_complement_adresse` | varchar(255) | oui | — |  |
| `client_code_postal` | varchar(10) | oui | — |  |
| `client_ville` | varchar(100) | oui | — |  |
| `client_pays` | varchar(2) | oui | — |  |
| `client_siren` | varchar(9) | oui | — |  |
| `client_siret` | varchar(14) | oui | — |  |
| `client_numero_tva` | varchar(20) | oui | — |  |
| `client_identifiant_etranger` | varchar(50) | oui | — |  |
| `client_etabli_en_france` | boolean | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `ticket_annule_id` | bigint | oui | — | pour l'avoir d'annulation d'un ticket transformé en facture : ce ticket, de cet établissement, annulé en entier (G1) ; cet avoir n'est jamais remis au client, son crédit ne s'impute que sur la facture née de la transformation, et il ne fait aucun mouvement de stock |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `motif` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
  - avoirs_une_annulation_par_ticket : (etablissement_id, ticket_annule_id) où ticket_annule_id IS NOT NULL
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
  - (etablissement_id, ticket_annule_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoirs_cloture_caisse_id_figee`
  - `garde_documents_emis_avoirs`
- Transformer un ticket en facture (G1, `documents-de-vente.md`) : un seul avoir d'annulation par ticket (`avoirs_une_annulation_par_ticket`) ; le geste verrouille le ticket et refuse un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe (module 6).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'avoirs' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs t join factures r on r.id = t.ticket_annule_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
