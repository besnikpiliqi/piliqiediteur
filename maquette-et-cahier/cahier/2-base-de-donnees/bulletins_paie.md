# `bulletins_paie`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-02 ; EF-M19-05 ; EF-M19-10 ; EF-M19-12 ; étude de la partie 18 : ne se crée pas : PILIQI ne calcule aucun bulletin ; les pièces et les montants de chaque salarié sont dans `pieces_paie` et `lignes_paie_mois` de la société (Q18.1, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BulletinPaie · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-02 ; EF-M19-05 ; EF-M19-10 ; EF-M19-12
- Rôle : Un bulletin de paie.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `salarie_id` | bigint | non | — |  |
| `mois` | char(7) | non | — |  |
| `brut` | bigint | non | — | centimes |
| `net_imposable` | bigint | non | — | centimes |
| `net_a_payer` | bigint | non | — | centimes |
| `cotisations_salariales` | bigint | non | — | centimes |
| `cotisations_patronales` | bigint | non | — | centimes |
| `prelevement_a_la_source` | bigint | non | — | centimes |
| `statut` | varchar(15) | non | calcule | calcule, valide, remis |
| `empreinte_pdf` | char(64) | oui | — |  |
| `remis_le` | timestamptz | oui | — |  |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (salarie_id, mois)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `bulletins_paie_valide_fige`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'bulletins_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'bulletins_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from bulletins_paie t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from bulletins_paie t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```
