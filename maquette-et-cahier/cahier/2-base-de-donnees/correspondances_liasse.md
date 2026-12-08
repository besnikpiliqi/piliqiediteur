# `correspondances_liasse`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M14-01

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : EF-M14-01
- Rôle : La correspondance compte vers case livrée par PILIQI.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `comptes` | varchar(255) | non | — | plages de comptes |
| `sens` | varchar(10) | non | — | debit, credit, solde |

- Unicités : 
  - clé primaire (millesime, formulaire, case_code)
- Clés étrangères : 
  - (millesime, formulaire, case_code) → cases_formulaires (millesime, formulaire, case_code)
- Contraintes : aucune
- Déclencheurs : aucun
