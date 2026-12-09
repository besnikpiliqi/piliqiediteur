# `lettrages_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LettrageSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Un lettrage manuel de la société : des lignes d'un même compte et d'un même auxiliaire, à somme nulle.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `code` | varchar(10) | non | — | `EcritureLet` : lettres données dans l'ordre, par compte |
| `compte_num` | varchar(20) | non | — |  |
| `compte_aux_num` | varchar(40) | oui | — |  |
| `lettre_le` | date | non | — | `DateLet` |
| `lettre_par` | bigint | non | — | compte auteur |
| `lettre_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `defait_le` | timestamptz | oui | — | lettrage défait ; ses lignes restent, hors de tout lettrage actif |
| `defait_par` | bigint | oui | — |  |
| `defait_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - lettrages_societe_code_par_compte : (societe_id, compte_num, code)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lettre_par) → users (societe_id, id)
  - (societe_id, defait_par) → users (societe_id, id)
- Contraintes : 
  - `lettrages_societe_code_lisible` : `code ~ '^[A-Z]{1,10}$'`
  - `lettrages_societe_defait_avec_son_auteur` : `(defait_le IS NULL) = (defait_par IS NULL) AND (defait_par IS NULL) = (defait_par_nom IS NULL)`
- Déclencheurs : 
  - `lettrages_societe_sans_suppression_delete`
  - `lettrages_societe_sans_suppression_truncate`
  - `lettrages_societe_defait_le_figee`
  - `lettrages_societe_a_somme_nulle`
  - `lettrages_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `lettrages_societe_a_somme_nulle` : refuse, à la fin de la transaction, un lettrage actif dont les lignes n'ont pas une somme nulle au centime, qui en a moins de deux, ou dont une ligne n'est pas de son compte et de son auxiliaire ; refuse tout changement du compte, de l'auxiliaire ou du code.
  - `lettrages_societe_compte_qui_tient_la_comptabilite` : refuse `lettre_par` et `defait_par` qui ne sont pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- Le lettrage des clients par facture se calcule depuis les allocations des paiements et des avoirs (module 6), et celui des fournisseurs depuis les affectations des opérations bancaires (L57) : ils ne s'écrivent pas ici.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lettrages_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettrages_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from lettrages_societe t join users u on u.id = t.lettre_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages_societe t join users u on u.id = t.defait_par where u.societe_id <> t.societe_id;
```
