# `pcg_comptes`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-01 ; EF-M02-02

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M02-01 ; EF-M02-02
- Rôle : Le plan comptable général en vigueur, par millésime.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `numero` | varchar(10) | non | — |  |
| `intitule` | varchar(255) | non | — | intitulé officiel |
| `supprime_depuis` | date | oui | — | règlement ANC 2022-06 |

- Unicités : 
  - clé primaire (millesime, numero)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
