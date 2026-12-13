# `periodes_activite`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Établissement
- Nom dans le code existant : `periodes_activite`
- Migration existante : `database/migrations/2026_10_02_100004_create_periodes_activite_table.php`
- État : à changer
- Ce qui change : societe_id s'ajoute ; ouverte_par et fermee_par deviennent des clés composées vers un compte de la même société ; étude de la partie 19 : la cession, unique par établissement, porte la fin de la sortie du stock et la valeur HT sortie (D6, M19.47) ; étude de la partie 24 : index (societe_id, etablissement_id, debut) et (societe_id, fin) pour la page « Abonnement » et la tâche du 1er du mois (M24.41)

## Description

- Ancien nom : `periodes_activite`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PeriodeActivite, sans scope (lue par les clôtures, établissement explicite)
- État : à changer : societe_id s'ajoute ; ouverte_par et fermee_par deviennent des clés composées vers un compte de la même société ; étude de la partie 19 : la cession, unique par établissement, porte la fin de la sortie du stock et la valeur HT sortie (D6, M19.47) ; étude de la partie 24 : index (societe_id, etablissement_id, debut) et (societe_id, fin) pour la page « Abonnement » et la tâche du 1er du mois (M24.41)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de l'établissement |
| `etablissement_id` | bigint | non | — |  |
| `debut` | timestamptz | non | — |  |
| `fin` | timestamptz | oui | — |  |
| `motif_fin` | varchar(30) | oui | — |  |
| `ouverte_par` | bigint | oui | — |  |
| `ouverte_par_nom` | varchar(255) | oui | — |  |
| `fermee_par` | bigint | oui | — |  |
| `fermee_par_nom` | varchar(255) | oui | — |  |
| `cession_terminee_le` | timestamptz | oui | — | pour une période close pour cession : fin de la sortie du stock par la tâche ; vide pendant « Cession en cours » |
| `valeur_stock_cede_ht` | bigint | oui | — | centimes : valeur HT au coût moyen du stock sorti à la cession, posée une fois par la tâche ; ne se montre qu'au propriétaire (`achats-et-stock.md`, « Isolation du stock avancé ») |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - periodes_activite_une_ouverte : (etablissement_id) où fin IS NULL
  - periodes_activite_une_cession : (etablissement_id) où motif_fin = 'cession'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ouverte_par) → users (societe_id, id)
  - (societe_id, fermee_par) → users (societe_id, id)
- Contraintes : 
  - `periodes_activite_cession_terminee` : `(cession_terminee_le IS NULL AND valeur_stock_cede_ht IS NULL) OR (motif_fin = 'cession' AND fin IS NOT NULL AND cession_terminee_le IS NOT NULL AND valeur_stock_cede_ht IS NOT NULL AND valeur_stock_cede_ht >= 0)`
- Déclencheurs : 
  - `periodes_activite_sans_suppression_delete`
  - `periodes_activite_sans_suppression_truncate`
  - `periodes_activite_cession_terminee_le_figee`
- Index : (societe_id, etablissement_id, debut) pour les établissements comptés du mois affiché sur la page « Abonnement » ; (societe_id, fin) pour la tâche du 1er du mois, qui lit, une société à la fois, les périodes qui touchent le mois écoulé ; aucune autre lecture de l'abonnement ne parcourt les périodes (étude de la partie 24, M24.41 ; `developpement.md`, « Abonnements »).
- ouverte_par et fermee_par sont des clés composées vers un compte de la société de l'établissement : la ligne porte societe_id, celle de son établissement, que tient la clé (societe_id, etablissement_id) ; la base refuse ainsi le compte d'une autre société. Seuls le propriétaire et les administrateurs de la société ouvrent et ferment une période ; « Comptes cités » vérifie chaque nuit que le compte n'est pas un expert-comptable et qu'un compte de membre l'est de cet établissement.
- Une cession pose motif_fin cession sur la dernière période de l'établissement, fermée par elle ou déjà fermée ; periodes_activite_une_cession la rend unique, ce qui protège la cession d'un second envoi ; la tâche qui sort le stock, filtrée explicitement par l'établissement, écrit ses mouvements (source periode_activite), puis cession_terminee_le et valeur_stock_cede_ht dans la même transaction ; une erreur annule toute la sortie, que la tâche reprend du début (étude de la partie 19, D6, M19.47).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'periodes_activite' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_activite'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.ouverte_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.ouverte_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from periodes_activite t join users u on u.id = t.fermee_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from periodes_activite t join affectations a on a.user_id = t.fermee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from periodes_activite t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
