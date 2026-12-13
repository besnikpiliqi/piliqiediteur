# `estimations_is`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : l'estimation de l'impôt sur les sociétés et de ses acomptes, travail du cabinet, remise en copie (D5, Q18.6, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : EstimationIs · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D5, Q18.6, C18.6) ; `missions-du-cabinet.md`, « Impôt sur les sociétés » ; BOI-IS-DECLA-20-10, § 400 à 450
- Rôle : Une estimation de l'impôt sur les sociétés d'un exercice d'un dossier et de ses acomptes, préparée par le collaborateur comptable ou le chef de mission ; une estimation remise ne change plus, une nouvelle la remplace.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice` | date | non | — | date de clôture de l'exercice estimé |
| `resultat` | bigint | non | — | centimes : résultat comptable, lu dans les soldes ou saisi |
| `resultat_saisi` | boolean | non | false | résultat saisi, la comptabilité n'étant pas tenue dans PILIQI |
| `reintegrations` | bigint | non | 0 | centimes |
| `deductions` | bigint | non | 0 | centimes |
| `taux_reduit_ca` | boolean | non | false | case cochée : chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros |
| `taux_reduit_capital_libere` | boolean | non | false | case cochée : capital entièrement libéré |
| `taux_reduit_detention` | boolean | non | false | case cochée : capital détenu de manière continue pour 75 % au moins par des personnes physiques ou une société qui remplit les mêmes conditions |
| `ca_250_millions_au_moins` | boolean | non | false | chiffre d'affaires d'au moins 250 millions d'euros : aucune proposition sur les acomptes |
| `impot` | bigint | non | — | centimes : impôt estimé, aux taux de la table datée de l'exercice |
| `acomptes_verses` | bigint | non | 0 | centimes : lus dans la comptabilité ou notés |
| `solde` | bigint | non | — | centimes : impôt estimé moins acomptes versés |
| `solde_le` | date | non | — | date du solde |
| `proposition` | varchar(12) | non | 'aucune' | aucune, dispense ou limitation |
| `dernier_acompte_limite` | bigint | oui | — | centimes : pour une limitation, impôt estimé moins acomptes versés, la case « minoration » du relevé d'acompte cochée |
| `etat` | varchar(12) | non | brouillon | brouillon, enregistree ou remise |
| `remplace_id` | bigint | oui | — | estimation remise que celle-ci remplace, qui reste lisible |
| `chemin` | varchar(255) | oui | — | PDF remis |
| `empreinte` | char(64) | oui | — |  |
| `prepare_par` | bigint | non | — | collaborateur comptable ou chef de mission |
| `prepare_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `remis_par` | bigint | oui | — | chef de mission ou signataire |
| `remis_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `remise_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, remplace_id) → estimations_is (societe_id, id)
  - (societe_id, prepare_par) → users (societe_id, id)
  - (societe_id, remis_par) → users (societe_id, id)
- Contraintes : 
  - `estimations_is_proposition_connue` : `proposition IN ('aucune', 'dispense', 'limitation') AND (proposition = 'limitation') = (dernier_acompte_limite IS NOT NULL)`
  - `estimations_is_jamais_au_dela_de_250_millions` : `proposition = 'aucune' OR NOT ca_250_millions_au_moins`
  - `estimations_is_etat_connu` : `etat IN ('brouillon', 'enregistree', 'remise')`
  - `estimations_is_remise_entiere` : `(etat = 'remise') = (remis_par IS NOT NULL AND remis_par_nom IS NOT NULL AND remise_le IS NOT NULL AND chemin IS NOT NULL AND empreinte IS NOT NULL)`
- Déclencheurs : 
  - `estimations_is_figee_a_la_remise`
  - `estimations_is_sans_suppression_delete`
  - `estimations_is_sans_suppression_truncate`
- Ce que font ses déclencheurs :
  - `estimations_is_figee_a_la_remise` : une estimation remise ne change plus ; une estimation qui en remplace une autre la cite, et celle-ci doit être remise.
- Index : (societe_id, dossier_id, exercice) (`developpement.md`, « Paie et vie sociale de la société »).
- « Remettre au client » copie l'estimation dans `estimations_is_societe` et son PDF dans `documents_remis`, depuis le contexte de la société cliente, par une tâche de PILIQI (`isolation-cabinets.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'estimations_is' where not exists (select 1 from pg_constraint c where c.conrelid = 'estimations_is'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from estimations_is t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from estimations_is t join estimations_is r on r.id = t.remplace_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Compte cité
select t.id from estimations_is t join users r on r.id = t.prepare_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from estimations_is t join users r on r.id = t.remis_par where r.societe_id <> t.societe_id;
```
