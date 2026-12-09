# `lignes_ecriture_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneEcritureSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Une ligne d'une écriture enregistrée de la société : un compte, un côté, un montant.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `ecriture_id` | bigint | non | — |  |
| `ordre` | smallint | non | — | rang de la ligne dans l'écriture |
| `compte_num` | varchar(20) | non | — | `CompteNum` : un compte du PCG du 1er janvier 2026 ou une subdivision de la liste écrite de PILIQI (CS1) |
| `compte_aux_num` | varchar(40) | oui | — | `CompAuxNum` : compte auxiliaire (client, fournisseur, salarié, associé) |
| `compte_aux_lib` | varchar(255) | oui | — | `CompAuxLib` : nom du tiers figé à la saisie |
| `libelle` | varchar(255) | oui | — | libellé de la ligne ; vide, celui de l'écriture |
| `debit` | bigint | non | 0 | centimes |
| `credit` | bigint | non | 0 | centimes |
| `echeance` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - lignes_ecriture_societe_ordre : (societe_id, ecriture_id, ordre)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ecriture_id) → ecritures_societe (societe_id, id)
- Contraintes : 
  - `lignes_ecriture_societe_un_seul_cote` : `debit >= 0 AND credit >= 0 AND (debit = 0) <> (credit = 0)`
  - `lignes_ecriture_societe_compte_lisible` : `compte_num ~ '^[1-8][0-9]{2,19}$'`
  - `lignes_ecriture_societe_auxiliaire_avec_son_nom` : `(compte_aux_num IS NULL) = (compte_aux_lib IS NULL)`
  - `lignes_ecriture_societe_ordre_positif` : `ordre >= 1`
- Déclencheurs : 
  - `lignes_ecriture_societe_d_un_brouillard`
  - `lignes_ecriture_societe_compte_connu`
- Ce que font ses déclencheurs : 
  - `lignes_ecriture_societe_d_un_brouillard` : refuse l'ajout, la modification et l'effacement d'une ligne dont l'écriture est validée.
  - `lignes_ecriture_societe_compte_connu` : refuse un `compte_num` dont le plus long préfixe n'est ni un compte de `pcg_comptes` du millésime en vigueur à la date de l'écriture, ni une subdivision de la liste écrite de PILIQI ; refuse un compte auxiliaire sur un compte qui n'en prend pas (seuls `401`, `404`, `408`, `409`, `411`, `418`, `419`, `421`, `425`, `455`, `467` et leurs subdivisions en prennent) ; refuse, dans une écriture d'origine saisie, inventaire ou extourne_ouverture, un compte de TVA de `4452` à `4458` et leurs subdivisions, sauf `44586` et `44587` dans une écriture d'inventaire ou une extourne d'ouverture (TVA des factures non parvenues et à établir, extournée à l'ouverture, que la CA3 ne lit pas) : la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA (CA3, acomptes et déclaration annuelle du régime simplifié agricole, dernière CA12 ou CA12E), dont les écritures sont générées ; seuls les à-nouveaux portent les soldes de ces comptes.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_ecriture_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_ecriture_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_ecriture_societe t join ecritures_societe r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```
