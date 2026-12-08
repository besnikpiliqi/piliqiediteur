# `autorisations_societe`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `autorisations_societe`
- Migration existante : `database/migrations/2026_10_02_100007_create_autorisations_societe_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `autorisations_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : aucun : lue par User, société explicite
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités :
  - clé primaire (user_id, autorisation)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
  - autorisation → referentiel_autorisations_societe (cle)
- Contraintes : aucune
- Déclencheurs :
  - `autorisations_societe_administrateur_seul`
  - `autorisations_societe_parametres_avec_tous`
- Ce que font ses déclencheurs :
  - `autorisations_societe_administrateur_seul` : refuse une autorisation de société pour un compte qui n'est pas administrateur.
  - `autorisations_societe_parametres_avec_tous` : refuse societe.parametres.gerer pour un compte qui n'a pas d'affectation à tous les établissements (affectation sans établissement) ; affectations_portee_de_l_administrateur refuse de retirer cette affectation à qui la garde.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'autorisations_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.user_id, t.autorisation from autorisations_societe t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
