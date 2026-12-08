# `versions_des_regles`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S106

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S106
- Rôle : La version des règles fiscales affichée en bas du menu.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `version` | varchar(20) | non | — |  |
| `publiee_le` | date | non | — |  |
| `resume` | text | non | — |  |

- Unicités : 
  - clé primaire (version)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
