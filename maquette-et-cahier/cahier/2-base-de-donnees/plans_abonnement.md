# `plans_abonnement`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : plans, limites, fonctionnalités et prix, décidés par l'éditeur

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : PlanAbonnement · aucun scope (table de l'éditeur, lue seulement dans son espace)
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : plans, limites, fonctionnalités et prix, décidés par l'éditeur
- Rôle : Les plans d'abonnement de l'éditeur, datés : un nouveau prix ou une nouvelle limite est une nouvelle ligne ; une société ne lit que le plan de son abonnement et ceux qu'elle peut choisir.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `code` | varchar(40) | non | — | code du plan |
| `nom` | varchar(100) | non | — |  |
| `pour_un_cabinet` | boolean | non | false | plan d'un cabinet d'expertise comptable |
| `prix_mensuel_ht` | bigint | non | — | centimes, par établissement actif et par mois (Q-AB1) |
| `limite_comptes` | integer | oui | — | comptes actifs au plus ; vide : sans limite |
| `limite_etablissements` | integer | oui | — | établissements actifs au plus ; vide : sans limite |
| `fonctionnalites` | jsonb | non | — | liste des fonctionnalités ouvertes par le plan |
| `valable_du` | date | non | — |  |
| `valable_au` | date | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (code, valable_du)
- Clés étrangères : aucune
- Contraintes : 
  - `plans_abonnement_prix_positif` : `prix_mensuel_ht >= 0`
  - `plans_abonnement_limites_positives` : `(limite_comptes IS NULL OR limite_comptes > 0) AND (limite_etablissements IS NULL OR limite_etablissements > 0)`
  - `plans_abonnement_fonctionnalites_liste` : `jsonb_typeof(fonctionnalites) = 'array'`
  - `plans_abonnement_periode` : `valable_au IS NULL OR valable_au > valable_du`
- Déclencheurs : 
  - `plans_abonnement_sans_suppression_delete`
  - `plans_abonnement_sans_suppression_truncate`
  - `plans_abonnement_valable_au_figee`
  - `plans_abonnement_prix_jamais_modifie`
- Ce que font ses déclencheurs : 
  - `plans_abonnement_prix_jamais_modifie` : refuse toute modification hors la pose unique de valable_au.
