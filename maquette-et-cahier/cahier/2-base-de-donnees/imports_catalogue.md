# `imports_catalogue`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 7 (stock avancé, L78) ; module 19 de la maquette : import d'un catalogue ou d'un inventaire d'ouverture par un fichier (reprise d'un établissement par une autre société)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ImportCatalogue · BelongsToEtablissement
- État : nouvelle
- Source : Étape 7 (stock avancé, L78) ; module 19 de la maquette : import d'un catalogue ou d'un inventaire d'ouverture par un fichier (reprise d'un établissement par une autre société)
- Rôle : L'import d'un fichier de catalogue ou d'inventaire d'ouverture dans un établissement : le fichier se lit, jamais les données d'une autre société ; un même fichier ne s'applique qu'une fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nature` | varchar(30) | non | — | catalogue ou inventaire_ouverture |
| `fichier_nom` | varchar(255) | non | — | nom d'origine du fichier, nettoyé |
| `type_lu` | varchar(100) | non | — | type lu dans le contenu du fichier, jamais celui qu'annonce le navigateur |
| `taille_octets` | bigint | non | — | taille du fichier |
| `empreinte_sha256` | char(64) | non | — | empreinte SHA-256 de l'original |
| `chemin_original` | varchar(255) | non | — | original gardé octet pour octet (S26) |
| `antivirus_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé |
| `lignes_lues` | integer | non | 0 | lignes lues dans le fichier |
| `lignes_acceptees` | integer | non | 0 | lignes qui passent le contrôle |
| `lignes_refusees` | integer | non | 0 | lignes refusées |
| `rapport` | jsonb | oui | — | chaque ligne refusée, son rang et sa raison, sans recopier le fichier |
| `statut` | varchar(20) | non | 'controle' | controle, applique ou abandonne |
| `inventaire_ouverture_id` | bigint | oui | — | inventaire d'ouverture créé par l'import |
| `cree_par` | bigint | non | — | compte qui importe |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `applique_le` | timestamptz | oui | — | instant de l'application |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - imports_catalogue_un_fichier_applique : (etablissement_id, nature, empreinte_sha256) où statut = 'applique'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, inventaire_ouverture_id) → inventaires_ouverture (etablissement_id, id)
- Contraintes : 
  - `imports_catalogue_nature_connue` : `nature IN ('catalogue', 'inventaire_ouverture')`
  - `imports_catalogue_statut_connu` : `statut IN ('controle', 'applique', 'abandonne')`
  - `imports_catalogue_comptes_justes` : `lignes_acceptees >= 0 AND lignes_refusees >= 0 AND lignes_lues = lignes_acceptees + lignes_refusees`
  - `imports_catalogue_inventaire_d_un_inventaire` : `inventaire_ouverture_id IS NULL OR nature = 'inventaire_ouverture'`
  - `imports_catalogue_applique_date` : `(statut = 'applique') = (applique_le IS NOT NULL)`
  - `imports_catalogue_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `imports_catalogue_sans_suppression_delete`
  - `imports_catalogue_sans_suppression_truncate`
  - `imports_catalogue_fini_intouchable`
  - `imports_catalogue_auteur_de_l_etablissement`
  - `imports_catalogue_inventaire_d_un_etablissement_qui_revend`
- Ce que font ses déclencheurs : 
  - `imports_catalogue_fini_intouchable` : refuse toute modification d'un import appliqué ou abandonné (statut applique ou abandonne avant l'écriture).
  - `imports_catalogue_auteur_de_l_etablissement` : refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré ; seuls le propriétaire et un compte qui a l'autorisation de créer les produits importent.
  - `imports_catalogue_inventaire_d_un_etablissement_qui_revend` : refuse un import d'inventaire d'ouverture dans un établissement qui n'a pas coché « Revente d'articles ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'imports_catalogue' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_catalogue'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from imports_catalogue t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from imports_catalogue t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from imports_catalogue t join inventaires_ouverture r on r.id = t.inventaire_ouverture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from imports_catalogue t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
