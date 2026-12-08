# `cases_formulaires`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M14-01 ; EF-M14-09

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-01 ; EF-M14-09
- Rôle : Les cases de chaque formulaire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `nature` | varchar(10) | non | — | montant, nombre, texte |

- Unicités : 
  - clé primaire (millesime, formulaire, case_code)
- Clés étrangères : 
  - (millesime, formulaire) → formulaires_fiscaux (millesime, code)
- Contraintes : aucune
- Déclencheurs : aucun
