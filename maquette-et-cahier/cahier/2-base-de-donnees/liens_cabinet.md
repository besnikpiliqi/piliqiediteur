# `liens_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `liens_cabinet`
- Migration existante : `database/migrations/2026_10_02_100023_create_liens_cabinet_table.php`
- État : à changer
- Ce qui change : étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel

## Description

- Ancien nom : `liens_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : LienCabinet · BelongsToSociete (la société cliente)
- État : à changer : uuid public du lien, empreinte sans unicité (C23.2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien de la demande de rattachement (`<uuid>.<secret>`) ; désigne la ligne |
| `societe_id` | bigint | non | — |  |
| `cabinet_id` | bigint | oui | — |  |
| `siren_cabinet` | char(9) | oui | — |  |
| `denomination_cabinet` | varchar(255) | oui | — |  |
| `origine` | varchar(30) | non | — |  |
| `etat` | varchar(30) | non | — |  |
| `demande_par` | bigint | oui | — |  |
| `demande_par_nom` | varchar(255) | oui | — |  |
| `demande_le` | timestamptz | non | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `jeton_hache` | char(64) | oui | — | secret : SHA-256 du secret du lien, en hexadécimal, comparée en temps constant ; sans unicité (C23.2) |
| `repondu_par` | bigint | oui | — |  |
| `repondu_par_nom` | varchar(255) | oui | — |  |
| `repondu_le` | timestamptz | oui | — |  |
| `actif_depuis` | timestamptz | oui | — |  |
| `tous_les_etablissements` | boolean | non | true |  |
| `termine_par` | bigint | oui | — |  |
| `termine_par_nom` | varchar(255) | oui | — |  |
| `termine_le` | timestamptz | oui | — |  |
| `motif_fin` | varchar(30) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (cabinet_id, id)
  - liens_cabinet_un_cabinet_par_client : (societe_id) où etat IN ('actif', 'declare')
  - liens_cabinet_une_demande_par_paire : (societe_id, cabinet_id) où etat IN ('demande_par_le_cabinet', 'demande_par_le_client')
- Clés étrangères : 
  - societe_id → societes (id)
  - cabinet_id → societes (id)
  - demande_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
  - repondu_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
  - termine_par → users (id) ; clé simple : le compte de la société cliente ou du cabinet, selon le côté qui agit ; gardée par `liens_cabinet_comptes_des_deux_societes`
- Contraintes : aucune
- Déclencheurs : 
  - `liens_cabinet_declaration_sans_compte_ouvert`
  - `liens_cabinet_sans_suppression_delete`
  - `liens_cabinet_sans_suppression_truncate`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_liens`
  - `liens_entre_un_cabinet_et_un_client`
  - `liens_cabinet_comptes_des_deux_societes`
- liens_cabinet_comptes_des_deux_societes : refuse un compte (demande_par, repondu_par, termine_par) qui n'est ni de la société cliente (societe_id) ni du cabinet (cabinet_id) du lien.
- cabinet_id vise la société du cabinet (SOCIETES_VISEES) ; unique (cabinet_id, id) rend possibles les clés (cabinet_id, lien_id) des tables du cabinet.
- Un lien actif ou une déclaration n'ouvre aucun écran d'établissement : il ouvre la lecture des pièces que cochent les huit cases, dans les établissements ouverts (tous_les_etablissements ou etablissements_cabinet).

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'liens_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Société visée
select t.id from liens_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.demande_par where u.societe_id is distinct from t.societe_id and u.societe_id is distinct from t.cabinet_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.repondu_par where u.societe_id is distinct from t.societe_id and u.societe_id is distinct from t.cabinet_id;
-- Compte cité
select t.id from liens_cabinet t join users u on u.id = t.termine_par where u.societe_id is distinct from t.societe_id and u.societe_id is distinct from t.cabinet_id;
```
