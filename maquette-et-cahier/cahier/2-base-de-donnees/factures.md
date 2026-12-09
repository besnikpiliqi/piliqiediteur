# `factures`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `factures`
- Migration existante : `database/migrations/2026_10_03_100003_create_factures_table.php`
- État : à changer
- Ce qui change : totaux en centimes ; la facture née d'un ticket transformé désigne ce ticket (G1)

## Description

- Ancien nom : `factures`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Facture · BelongsToEtablissement
- État : à changer : totaux en centimes ; la facture née d'un ticket transformé désigne ce ticket (G1)
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `devis_id` | bigint | oui | — |  |
| `devis_numero` | varchar(40) | oui | — |  |
| `devis_accepte_le` | date | oui | — |  |
| `facture_rectifiee_id` | bigint | oui | — |  |
| `ticket_transforme_id` | bigint | oui | — | pour la facture née de « Transformer en facture » : le ticket de cet établissement dont elle reprend les lignes, prix, taux et totaux (G1) ; elle est payée en entier par le crédit de l'avoir d'annulation de ce ticket et ne fait aucun mouvement de stock |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `livraison_adresse` | varchar(255) | oui | — |  |
| `livraison_complement` | varchar(255) | oui | — |  |
| `livraison_code_postal` | varchar(10) | oui | — |  |
| `livraison_ville` | varchar(100) | oui | — |  |
| `livraison_pays` | varchar(2) | oui | — |  |
| `transport_par` | varchar(20) | oui | — |  |
| `date_operation_debut` | date | oui | — |  |
| `date_operation_fin` | date | oui | — |  |
| `consultation_vies_id` | bigint | oui | — |  |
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
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(30) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `date_echeance` | date | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `conditions_paiement` | text | oui | — |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
  - (facture_rectifiee_id)
  - factures_une_par_ticket_transforme : (etablissement_id, ticket_transforme_id) où ticket_transforme_id IS NOT NULL
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, facture_rectifiee_id) → factures (etablissement_id, id)
  - (etablissement_id, ticket_transforme_id) → factures (etablissement_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, consultation_vies_id) → consultations_vies (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
- Contraintes : 
  - `factures_devis_d_origine` : `(devis_id IS NULL AND devis_numero IS NULL AND devis_accepte_le IS NULL) OR (devis_id IS NOT NULL AND devis_numero IS NOT NULL AND devis_accepte_le IS NOT NULL)`
  - `factures_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)`
  - `factures_ticket_transforme_autre` : `ticket_transforme_id IS NULL OR ticket_transforme_id <> id`
- Déclencheurs : 
  - `factures_cloture_caisse_id_figee`
  - `garde_documents_emis_factures`
  - `garde_vente_factures`
- garde_vente_factures refuse une vente au nom du propriétaire, d'un compte d'un cabinet ou d'un expert-comptable déclaré ; le propriétaire qui vend est à revoir après l'étude des types d'activité.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'factures' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from factures t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from factures t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join factures r on r.id = t.facture_rectifiee_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join factures r on r.id = t.ticket_transforme_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join consultations_vies r on r.id = t.consultation_vies_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from factures t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from factures t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Ventes et encaissements
-- factures émises (ticket ou facture)
select t.id from factures t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.numero is not null and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
```
