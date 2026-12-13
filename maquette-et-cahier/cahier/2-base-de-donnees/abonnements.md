# `abonnements`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : l'abonnement de la société, une seule ligne en cours, de sa validation à sa résiliation, à sa résolution ou à sa révocation ; la résiliation au jour choisi, annulable jusqu'à sa date ; la réception des factures après la résiliation ; ne se crée qu'avec l'accord de l'éditeur sur la formule, le prestataire d'encaissement et la plateforme de ses factures (Q24.1, Q24.4, Q24.5, ouvertes) (D3, D5, D6, Q24.2 a, Q24.8 a, Q24.12 a, M24.41, M24.42 ; `periodes_abonnement` du plan)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Abonnement · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Abonnement », « Résiliation, réactivation et prix » ; `cahier/4`, R402, R404 et R405 ; étude de la partie 24 (D3, D5, D6, Q24.2 a, Q24.8 a, Q24.12 a, M24.42)
- Rôle : L'abonnement d'une société à PILIQI : sa formule, son début à la validation, sa fin et la réception de ses factures qui la suit ; une réactivation ouvre une nouvelle ligne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'abonnement dans la page « Abonnement » et chaque geste |
| `societe_id` | bigint | non | — | société de l'abonnement |
| `formule_code` | varchar(30) | non | — | la formule de `formules_abonnement` que suit l'abonnement, à la version en vigueur chaque jour |
| `version_conditions` | varchar(20) | non | — | version des conditions générales acceptées, dont la partie « Abonnement » |
| `debut_le` | timestamptz | non | — | instant de la validation de la société, ou de la réactivation |
| `statut` | varchar(20) | non | 'en_cours' | en_cours, resilie, resolu, revoque ou fin_du_service |
| `resiliation_au` | date | oui | — | dernier jour compté, choisi par le propriétaire : aujourd'hui ou plus tard |
| `resiliation_demandee_le` | timestamptz | oui | — | instant de la demande |
| `resiliation_demandee_par` | bigint | oui | — | propriétaire qui résilie |
| `resiliation_demandee_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `fin_le` | timestamptz | oui | — | instant où l'abonnement prend fin : la fin du jour de `resiliation_au` dans chaque territoire de ses établissements, une résolution, une révocation ou la fin du service |
| `reception_jusqu_au` | timestamptz | oui | — | un an après une fin par résiliation ou résolution : PILIQI reçoit jusque-là, en lecture seule, les factures adressées à la société |
| `autre_plateforme_le` | timestamptz | oui | — | instant où l'annuaire montre que la société a désigné une autre plateforme agréée : la réception s'arrête |
| `conservee_jusqu_au` | date | oui | — | dix ans après la fin de l'exercice de l'éditeur où l'abonnement a pris fin |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - abonnements_un_en_cours : (societe_id) où fin_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, resiliation_demandee_par) → users (societe_id, id)
- Contraintes : 
  - `abonnements_statut_connu` : `statut IN ('en_cours', 'resilie', 'resolu', 'revoque', 'fin_du_service')`
  - `abonnements_fin_complete` : `(statut = 'en_cours') = (fin_le IS NULL) AND (fin_le IS NULL OR fin_le >= debut_le)`
  - `abonnements_resiliation_complete` : `(resiliation_au IS NULL) = (resiliation_demandee_le IS NULL) AND (resiliation_au IS NULL) = (resiliation_demandee_par IS NULL) AND (resiliation_demandee_par IS NULL) = (resiliation_demandee_par_nom IS NULL) AND (statut <> 'resilie' OR resiliation_au IS NOT NULL)`
  - `abonnements_conservation_apres_la_fin` : `(conservee_jusqu_au IS NULL) = (fin_le IS NULL)`
  - `abonnements_reception_un_an` : `(reception_jusqu_au IS NOT NULL) = (statut IN ('resilie', 'resolu')) AND (reception_jusqu_au IS NULL OR reception_jusqu_au = fin_le + interval '1 year') AND (autre_plateforme_le IS NULL OR reception_jusqu_au IS NOT NULL)`
- Déclencheurs : 
  - `abonnements_effacement_apres_expiration_delete`
  - `abonnements_effacement_apres_expiration_truncate`
  - `abonnements_champs_figes`
  - `abonnements_formule_connue`
  - `abonnements_par_le_proprietaire`
  - `abonnements_societe_validee`
- Ce que font ses déclencheurs : 
  - `abonnements_effacement_apres_expiration_delete` : laisse effacer un abonnement fini dont `conservee_jusqu_au` est passée, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression, même après « Effacer maintenant » : un abonnement finit, il ne disparaît qu'avec les pièces de l'éditeur.
  - `abonnements_effacement_apres_expiration_truncate` : refuse tout `TRUNCATE`.
  - `abonnements_champs_figes` : refuse toute modification de `uuid`, `societe_id`, `version_conditions`, `debut_le` et `created_at` ; une fin posée ne change plus et l'abonnement ne revit jamais ; une résiliation à venir s'annule (les quatre colonnes de la résiliation remises à vide) seulement avant la fin du jour de `resiliation_au` ; `autre_plateforme_le` se pose une fois.
  - `abonnements_formule_connue` : refuse un `formule_code` qu'aucune ligne de `formules_abonnement` ne porte, ou dont le type n'est pas celui de la société.
  - `abonnements_par_le_proprietaire` : refuse un `resiliation_demandee_par` qui n'est pas, à cet instant, le propriétaire actif de la société.
  - `abonnements_societe_validee` : refuse un abonnement d'une société non validée (`validee_le` vide), révoquée ou effacée.
- Index : partiel (statut) des seuls abonnements en cours, pour la tâche du 1er du mois ; l'unicité abonnements_un_en_cours sert la page « Abonnement » (`developpement.md`, « Abonnements »).
- La fin du jour de `resiliation_au` se lit au calendrier du territoire de chaque établissement : chacun compte ses jours jusqu'à cette date comprise ; la tâche pose `fin_le` quand ce jour est fini partout.
- Résilier, annuler une résiliation à venir et réactiver portent leur jeton de demande et s'inscrivent au journal d'audit de la société (`paiements-et-avoirs.md`, « Demandes répétées »).
- Une résolution pour impayé ou la fin du service par l'éditeur s'écrivent par l'éditeur, sans compte de la société.
- « Effacer maintenant » attend que `autre_plateforme_le` soit posé ou que `reception_jusqu_au` soit passé (`societes`, `societes_effacement_apres_reception`).
- La table ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'abonnements' where not exists (select 1 from pg_constraint c where c.conrelid = 'abonnements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from abonnements t join users u on u.id = t.resiliation_demandee_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet', 'membre');
-- Abonnement d'une société jamais validée
select t.id from abonnements t join societes s on s.id = t.societe_id where s.validee_le is null or t.debut_le < s.validee_le;
```
