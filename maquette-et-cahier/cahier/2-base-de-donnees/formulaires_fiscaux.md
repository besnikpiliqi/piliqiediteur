# `formulaires_fiscaux`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M14-09 ; EF-M08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-09 ; EF-M08
- Rôle : Les formulaires de chaque millésime.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `code` | varchar(20) | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `cahier_edi` | varchar(60) | oui | — |  |

- Unicités : 
  - clé primaire (millesime, code)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
