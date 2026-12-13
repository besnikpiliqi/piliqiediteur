# `equipes_dossier`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : `clients_confies`
- Migration existante : `database/migrations/2026_10_02_100025_create_clients_confies_table.php`
- État : à changer
- Ce qui change : devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien

## Description

- Ancien nom : `clients_confies`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : EquipeDossier · BelongsToSociete
- État : à changer : devient l'équipe du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce dossier, au lieu du lien
- Étude : revue par l'étude de la partie 13 (C13.5, M13.36, M13.37)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la ligne de l'équipe dans les écrans |
| `societe_id` | bigint | non | — |  |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `role` | varchar(30) | non | — | signataire, chef_de_mission, collaborateur_comptable, assistant ou consultation |
| `gestionnaire_paie` | boolean | non | false | s'ajoute au rôle |
| `juriste` | boolean | non | false | s'ajoute au rôle |
| `user_id` | bigint | non | — |  |
| `confie_par` | bigint | non | — |  |
| `confie_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, dossier_id, user_id)
  - (societe_id, id)
  - equipes_dossier_un_signataire : (societe_id, dossier_id) où role = 'signataire'
  - equipes_dossier_un_chef_de_mission : (societe_id, dossier_id) où role = 'chef_de_mission'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, confie_par) → users (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : 
  - `equipes_dossier_role_connu` : `role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')`
- Déclencheurs : 
  - `equipes_dossier_d_un_compte_du_cabinet`
  - `equipes_dossier_signataire_verifie`
- Un rôle par personne et par dossier, chacun avec les droits de ceux qui le suivent ; gestionnaire de paie et juriste s'y ajoutent ; un signataire et un chef de mission au plus par dossier (`equipe-du-cabinet.md`, « Rôles d'un dossier », décision du 07/12/2026).
- equipes_dossier_signataire_verifie : refuse le rôle `signataire` à un compte sans qualité d'expert-comptable inscrit ou de salarié autorisé vérifiée et en cours ; la radiation ou la suspension d'une qualité retire, dans la même transaction, chaque rôle de signataire du compte, et le retrait d'un membre retire ses lignes, leur historique restant au journal d'audit du cabinet.
- Le client lié lit les seules personnes de l'équipe de son dossier et leur rôle (S128).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'equipes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'equipes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from equipes_dossier t join users u on u.id = t.confie_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from equipes_dossier t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from equipes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
