# `variables_paie`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-04 ; S84 ; étude de la partie 18 : uuid, établissement employeur au lieu du salarié du cabinet, natures fermées, absence par nature et dates, sans motif ni pièce (D1, Q18.1, option recommandée ; N18.4 ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : VariablePaie · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M19-04 ; S84 ; étude de la partie 18 (D1, Q18.1, N18.4, C18.6) ; `missions-du-cabinet.md`, « Paie »
- Rôle : Une variable du mois pour un salarié d'un établissement employeur, envoyée par la société au cabinet lié dans un échange « Paie » : prime, heures supplémentaires, absence, entrée ou sortie ; une absence ne porte que sa nature utile à la paie et ses dates, jamais un motif médical ni un certificat.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `etablissement_id` | bigint | non | — | établissement employeur, ouvert au lien |
| `mois` | char(7) | non | — | AAAA-MM |
| `salarie_nom` | varchar(255) | non | — | nom et prénoms du salarié |
| `nature` | varchar(25) | non | — | prime, heures_supplementaires, absence, entree ou sortie |
| `absence_nature` | varchar(20) | oui | — | pour une absence : conges_payes, maladie, accident_travail ou autre |
| `du` | date | oui | — | début d'une absence, ou date d'une entrée ou d'une sortie |
| `au` | date | oui | — | fin d'une absence |
| `montant` | bigint | oui | — | centimes : pour une prime |
| `heures` | integer | oui | — | centièmes d'heure : pour des heures supplémentaires |
| `piece_deposee_id` | bigint | oui | — | pièce d'une prime, d'une entrée ou d'une sortie ; jamais pour une absence |
| `saisie_par` | bigint | non | — | compte du client : le propriétaire, ou un compte qui a l'autorisation « Paie » et l'établissement dans sa portée |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `variables_paie_mois_lisible` : `mois ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `variables_paie_nature_connue` : `nature IN ('prime', 'heures_supplementaires', 'absence', 'entree', 'sortie')`
  - `variables_paie_absence_sans_motif` : `(nature = 'absence') = (absence_nature IS NOT NULL) AND (absence_nature IS NULL OR absence_nature IN ('conges_payes', 'maladie', 'accident_travail', 'autre')) AND (nature <> 'absence' OR (du IS NOT NULL AND au IS NOT NULL AND au >= du AND piece_deposee_id IS NULL))`
  - `variables_paie_valeur_entiere` : `(nature = 'prime') = (montant IS NOT NULL) AND (nature = 'heures_supplementaires') = (heures IS NOT NULL) AND (nature NOT IN ('entree', 'sortie') OR du IS NOT NULL) AND (montant IS NULL OR montant > 0) AND (heures IS NULL OR heures > 0)`
- Déclencheurs : 
  - `variables_paie_ajout_seul_delete`
  - `variables_paie_ajout_seul_truncate`
  - `variables_paie_ajout_seul_update`
  - `variables_paie_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `variables_paie_d_un_lien_actif` : refuse une variable quand le lien n'est pas actif, quand le partage « paie » n'est pas accordé ou quand le lien n'ouvre pas l'établissement employeur.
- Index : (societe_id, lien_id, etablissement_id, mois).
- L'envoi des variables du mois porte son jeton (`paiements-et-avoirs.md`) ; aucun champ libre n'y dit un motif (`missions-du-cabinet.md`, « Paie »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'variables_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'variables_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from variables_paie t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from variables_paie t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from variables_paie t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
