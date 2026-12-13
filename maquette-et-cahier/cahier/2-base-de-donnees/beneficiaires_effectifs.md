# `beneficiaires_effectifs`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-10 ; EF-M20-05 ; étude de la partie 18 : uuid ; la déclaration se fait sur le guichet unique, hors de PILIQI, et se note avec son récépissé (D3, C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BeneficiaireEffectif · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-10 ; EF-M20-05
- Rôle : Un bénéficiaire effectif de la société cliente, tenu à jour.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `date_naissance` | date | oui | — |  |
| `nationalite` | char(2) | oui | — |  |
| `pourcentage_capital` | integer | oui | — | millionièmes (250000 = 25 %) |
| `modalite_controle` | varchar(255) | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Partie de la vigilance du dossier : s'efface avec elle, par la même fonction, cinq ans après `dossiers_cabinet.fin_relation_le` (CMF, L. 561-12 ; `caisse-et-clotures.md`, « Seules s'effacent »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'beneficiaires_effectifs' where not exists (select 1 from pg_constraint c where c.conrelid = 'beneficiaires_effectifs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from beneficiaires_effectifs t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
