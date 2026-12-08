# `regles_affectation`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-05 ; EF-M05-03, EF-M05-04, EF-M05-05

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RegleAffectation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-05 ; EF-M05-03, EF-M05-04, EF-M05-05
- Rôle : Une règle d'affectation, du dossier ou du cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | oui | — | vide : règle commune du cabinet |
| `conditions` | jsonb | non | — | libellé, montant, tiers, récurrence |
| `actions` | jsonb | non | — | compte, tiers, TVA, libellé |
| `active` | boolean | non | false |  |
| `testee_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | non | — | compte auteur |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
