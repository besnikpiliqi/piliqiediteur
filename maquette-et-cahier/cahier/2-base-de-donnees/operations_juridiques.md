# `operations_juridiques`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M16 ; EF-M20-01 à EF-M20-11 ; étude de la partie 18 : uuid ; un projet d'acte reste la production du cabinet, remis en copie dans `documents_remis` (nature decision_associes) ; la décision signée se dépose dans `decisions_associes` de la société ; ni signature ni registre dans PILIQI (D3, C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : OperationJuridique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M16 ; EF-M20-01 à EF-M20-11
- Rôle : Un acte de la vie de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | creation, approbation_comptes, transfert_siege, changement_dirigeant, changement_objet, changement_denomination, augmentation_capital, reduction_capital, cession_titres, dissolution, liquidation |
| `statut` | varchar(20) | non | en_preparation | en_preparation, a_signer, signee, formalite_deposee, terminee |
| `decidee_le` | date | oui | — |  |
| `organe` | varchar(40) | oui | — |  |
| `annonce_legale` | varchar(255) | oui | — |  |
| `preparee_par` | bigint | non | — | compte auteur |
| `preparee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, preparee_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'operations_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from operations_juridiques t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
```
