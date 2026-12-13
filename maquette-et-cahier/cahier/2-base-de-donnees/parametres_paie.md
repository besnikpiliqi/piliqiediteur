# `parametres_paie`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-03 ; étude de la partie 18 : ne se crée pas : PILIQI ne calcule aucun bulletin (Q18.1, option recommandée)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M19-03
- Rôle : Les taux, plafonds et barèmes de la paie, datés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `code` | varchar(40) | non | — |  |
| `valeur` | bigint | non | — | centimes ou millionièmes, selon unite |
| `unite` | varchar(20) | non | — |  |
| `date_effet` | date | non | — |  |

- Unicités : 
  - clé primaire (code, date_effet)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
