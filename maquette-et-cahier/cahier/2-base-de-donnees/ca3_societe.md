# `ca3_societe`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 17 : CA3 notées par la société et copiées à l'accusé de la CA3 que le cabinet lié a télétransmise, chaque version gardée (D1, D2, C17.9, M17.61)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Ca3Societe · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 17 (D1, D2, C17.9, M17.61) ; `declaration-de-tva.md`, « CA3 notée », « Rejet et correction », « Paiement »
- Rôle : Une CA3 de la société, notée par elle ou copiée à l'accusé de la CA3 que le cabinet lié a télétransmise pour elle ; chaque version d'une période se garde, la dernière en vigueur valant ; sa ligne 27 ancre la chaîne du crédit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle |
| `periode` | char(7) | non | — | période déclarée, AAAA-MM |
| `origine` | varchar(10) | non | — | notee ou copiee |
| `depot` | varchar(15) | oui | — | pour une copie : initial, substitution ou rectificatif ; vide pour une note |
| `etat` | varchar(12) | non | en_vigueur | en_vigueur ou remplacee |
| `remplace_id` | bigint | oui | — | version de la même période que celle-ci remplace ou corrige |
| `ligne_26` | bigint | non | 0 | centimes : remboursement demandé |
| `ligne_27` | bigint | non | 0 | centimes : crédit à reporter |
| `tva_nette_due` | bigint | non | 0 | centimes |
| `acomptes_imputes` | bigint | oui | — | centimes |
| `depose_le` | date | non | — | date de dépôt |
| `accuse_chemin` | varchar(255) | non | — | accusé de la DGFiP, fichier reçu ou copié dans la société |
| `accuse_empreinte` | char(64) | non | — |  |
| `telereglements` | jsonb | oui | — | pour une copie : au plus trois paiements joints, chacun avec son montant en centimes et les quatre derniers chiffres du compte, jamais l'IBAN |
| `motif` | text | oui | — | motif d'une nouvelle note de la même période |
| `saisi_par` | bigint | oui | — | compte de la société qui note ; vide pour une copie, écrite par une tâche de PILIQI |
| `saisi_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `saisi_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable |
| `cabinet_id` | bigint | oui | — | société du cabinet lié qui l'a télétransmise, pour une copie |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société, pour une copie |
| `source_declaration_id` | bigint | oui | — | déclaration du dossier copiée, pour mémoire : aucune clé vers la société du cabinet |
| `transmise_au_titre_de` | varchar(255) | oui | — | nom et qualité du signataire au titre duquel elle est partie, figés |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (lien_id, source_declaration_id)
  - ca3_societe_une_en_vigueur : (societe_id, cadence, periode) où etat = 'en_vigueur'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplace_id) → ca3_societe (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `ca3_societe_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `ca3_societe_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `ca3_societe_origine_connue` : `origine IN ('notee', 'copiee')`
  - `ca3_societe_etat_connu` : `etat IN ('en_vigueur', 'remplacee')`
  - `ca3_societe_depot_d_une_copie` : `(origine = 'copiee') = (depot IS NOT NULL) AND (depot IS NULL OR depot IN ('initial', 'substitution', 'rectificatif'))`
  - `ca3_societe_copie_entiere` : `(origine = 'copiee') = (cabinet_id IS NOT NULL AND lien_id IS NOT NULL AND source_declaration_id IS NOT NULL AND saisi_par IS NULL)`
  - `ca3_societe_note_entiere` : `(origine = 'notee') = (saisi_par IS NOT NULL AND saisi_par_nom IS NOT NULL AND saisi_comme IN ('proprietaire', 'expert_comptable'))`
  - `ca3_societe_copie_liee` : `origine <> 'copiee' OR (depot = 'initial') = (remplace_id IS NULL)`
  - `ca3_societe_note_motivee` : `origine <> 'notee' OR remplace_id IS NULL OR motif IS NOT NULL`
  - `ca3_societe_telereglements_trois_au_plus` : `telereglements IS NULL OR (origine = 'copiee' AND jsonb_typeof(telereglements) = 'array' AND jsonb_array_length(telereglements) BETWEEN 1 AND 3)`
  - `ca3_societe_montants_positifs` : `ligne_26 >= 0 AND ligne_27 >= 0 AND tva_nette_due >= 0`
- Déclencheurs : 
  - `ca3_societe_seul_l_etat_change`
  - `ca3_societe_sans_suppression_delete`
  - `ca3_societe_sans_suppression_truncate`
- ca3_societe_seul_l_etat_change : une ligne ne change plus, hors son état, qui passe une fois de en_vigueur à remplacee quand une version de la même période la remplace, dans la même transaction.
- La copie s'écrit depuis le contexte de la société, par une tâche de PILIQI, à l'accusé de la DGFiP (`isolation-cabinets.md`, « Liens entre cabinets et sociétés ») ; une transmission rejetée ne s'y copie jamais. Une note s'écrit par le propriétaire ou l'expert-comptable déclaré qui voit la TVA de la société, avec la double authentification ; une nouvelle note de la même période porte un motif.
- Une seule CA3 en vigueur par période (`ca3_societe_une_en_vigueur`) ; la page TVA lit la dernière en vigueur de chaque période, et l'historique sur (societe_id, cadence, periode).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ca3_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'ca3_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where r.societe_id <> t.societe_id or r.cadence <> t.cadence or r.periode <> t.periode;
-- Compte cité
select t.id from ca3_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ca3_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ca3_societe t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Société visée
select t.id from ca3_societe t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
