# `taux_tva_territoires`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S13

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S13
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : La liste complète et datée des taux de TVA de chaque territoire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `territoire` | varchar(20) | non | — | metropole, corse, guadeloupe, martinique, reunion |
| `taux` | smallint | non | — | centièmes de point |
| `nature` | varchar(15) | non | — | normal, intermediaire, reduit, particulier, zero |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `texte` | varchar(100) | non | — | article de loi |

- Unicités : 
  - clé primaire (territoire, taux, debut)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
