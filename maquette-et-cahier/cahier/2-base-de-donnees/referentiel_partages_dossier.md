# `referentiel_partages_dossier`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S73

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : S73
- Rôle : Les cinq partages du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(40) | non | — | clé primaire |
| `libelle` | varchar(150) | non | — |  |

- Unicités : 
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Cinq lignes, écrites par sa migration de création : banque en lecture seule, justificatifs déposés, factures électroniques reçues, paie, juridique.
