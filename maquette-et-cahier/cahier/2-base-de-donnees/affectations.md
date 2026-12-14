# `affectations`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `affectations`
- Migration existante : `database/migrations/2026_10_02_100005_create_affectations_table.php`
- État : à changer
- Ce qui change : nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet ; étude de la partie 1 (M1.16) : index (societe_id, etablissement_id)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `affectations`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Affectation, sans scope (lue par les droits du compte, société explicite)
- État : à changer : nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet ; étude de la partie 1 (M1.16) : index (societe_id, etablissement_id)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — | vide : tous les établissements, présents et futurs (administrateur seulement) ; ne change jamais |
| `role` | varchar(20) | oui | — | responsable, vendeur ou observateur pour un compte de membre ; vide pour un administrateur ou un membre du cabinet |
| `nomme_par` | bigint | oui | — | compte qui a nommé le responsable (le propriétaire, ou un administrateur autorisé) |
| `avant_la_nomination` | json | oui | — | références json : `nomme_par` → `users` ; rôle, cases et auteur de la nomination (l'uuid de son compte) d'un membre qu'un administrateur nomme responsable, tant que le propriétaire peut l'annuler |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (user_id, etablissement_id)
  - affectations_une_globale : (user_id) où etablissement_id IS NULL
  - affectations_un_etablissement_par_membre : (user_id) où role IS NOT NULL
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, nomme_par) → users (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs :
  - `affectations_coherentes_avec_le_role`
  - `affectations_etablissement_jamais_change`
  - `affectations_dans_un_etablissement_ouvert`
  - `affectations_portee_de_l_administrateur`
- Ce que font ses déclencheurs :
  - `affectations_etablissement_jamais_change` : refuse toute modification de etablissement_id, de vide à un établissement, d'un établissement à un autre ou d'un établissement à vide : un compte de membre ne quitte jamais son établissement, et un changement de portée d'un administrateur supprime puis insère ses affectations (les gardes des cases d'articles ne lisent ainsi que des affectations posées une fois).
  - `affectations_coherentes_avec_le_role` : refuse un rôle autre que vide, responsable, vendeur ou observateur ; une affectation du propriétaire ou d'un expert_comptable ; une affectation sans rôle hors d'un administrateur ou d'un membre_cabinet, ou avec un rôle pour l'un d'eux ; une affectation à tous les établissements hors d'un administrateur ; un administrateur affecté à la fois à tous les établissements et à une sélection ; une affectation de membre hors de l'établissement de son identifiant ; une affectation qui devient celle d'un responsable avec d'autres cases que documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, celle d'un vendeur ou d'un observateur avec tableau_de_bord.graphiques ou charges.ajouter, ou celle d'un observateur avec charges.notes_de_frais.
  - `affectations_dans_un_etablissement_ouvert` : dans un établissement qui n'est pas actif (fermé ou suspendu), refuse l'insertion et la suppression d'une affectation avec un rôle (responsable, vendeur ou observateur), et tout changement du rôle ou du compte d'une affectation qui en a un : l'équipe d'un établissement fermé ne change plus. Les affectations sans rôle d'un administrateur ou d'un membre du cabinet n'en sont pas.
  - `affectations_portee_de_l_administrateur` : différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) : pour le compte de chaque affectation supprimée, ou dont le compte change, refuse qu'un compte encore administrateur à la fin de la transaction reste sans affectation, ou garde societe.parametres.gerer sans son affectation à tous les établissements ; un changement de portée supprime puis insère les affectations, et retire les paramètres de la société, dans la même transaction.
- Un membre du cabinet n'est affecté qu'à un établissement de son cabinet, ce que garantit la clé composée (societe_id, etablissement_id).
- Toute action qui supprime une affectation (un établissement retiré de la sélection d'un administrateur, un changement de rôle) supprime d'abord ses autorisations, puis l'affectation, dans la même transaction (écart 4, RG-BD-07) ; un compte retiré de la société garde son rôle et son établissement.
- Index : (societe_id, etablissement_id), pour l'équipe d'un établissement (« Équipe de l'établissement », 023 et 061), que ses unicités, qui commencent par user_id, ne servent pas (étude de la partie 1, M1.16 ; `developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'affectations' where not exists (select 1 from pg_constraint c where c.conrelid = 'affectations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from affectations t join users u on u.id = t.nomme_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from affectations t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from affectations t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
