# `formules_abonnement`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : les formules de l'abonnement, une ou plusieurs, chacune avec son prix mensuel HT par établissement compté, datée ; un nouveau prix est une nouvelle ligne, jamais une ligne modifiée ; ne se crée qu'avec l'accord de l'éditeur sur la formule et son prix (Q24.1, ouverte) (D1, D6, Q24.10 a, M24.41, M24.42 ; `plans_abonnement` du plan)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : FormuleAbonnement, sans scope : référentiel de l'éditeur, lu par la page publique des abonnements, la page « Abonnement » et la tâche du 1er du mois ; aucune donnée d'une société n'y entre, aucune société n'y écrit
- État : nouvelle
- Source : `abonnements.md`, « Abonnement », « Résiliation, réactivation et prix », « Lectures permises hors portée » ; `cahier/4`, R400 et R405 ; étude de la partie 24 (D1, D6, Q24.1, Q24.10 a, M24.41, M24.42)
- Rôle : Chaque version datée de chaque formule de l'abonnement : son prix mensuel HT par établissement compté, ses limites et ses fonctionnalités ; l'éditeur l'écrit, une société la lit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la version sur la page publique |
| `code` | varchar(30) | non | — | la formule, commune à ses versions (une seule sous Q24.1, option a) |
| `nom` | varchar(100) | non | — | nom montré sur la page publique, la page « Abonnement » et la facture |
| `type_de_societe` | varchar(20) | oui | — | entreprise ou cabinet quand la formule n'est ouverte qu'à l'un ; nulle pour toutes |
| `prix_mensuel_ht` | bigint | non | — | centimes : prix HT d'un établissement compté pour un mois entier, et de la ligne « Espace du cabinet » |
| `limites` | jsonb | non | '{}' | limites de la formule, vides tant que l'éditeur n'en a pas décidé (Q24.1) ; aucune ne bloque ce que `abonnements.md` (« Impayé ») protège |
| `fonctionnalites` | jsonb | non | '[]' | fonctionnalités de la formule, pour la page publique |
| `annoncee_le` | date | non | — | jour où la version est annoncée aux sociétés |
| `valable_du` | date | non | — | premier jour où la version s'applique |
| `valable_au` | date | oui | — | dernier jour où elle s'applique ; nul tant qu'aucune version suivante n'est annoncée |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (code, valable_du)
- Clés étrangères : aucune
- Contraintes : 
  - `formules_abonnement_prix_positif` : `prix_mensuel_ht > 0`
  - `formules_abonnement_type_connu` : `type_de_societe IS NULL OR type_de_societe IN ('entreprise', 'cabinet')`
  - `formules_abonnement_dates_dans_l_ordre` : `annoncee_le <= valable_du AND (valable_au IS NULL OR valable_au >= valable_du)`
  - `formules_abonnement_limites_objet` : `jsonb_typeof(limites) = 'object' AND jsonb_typeof(fonctionnalites) = 'array'`
- Déclencheurs : 
  - `formules_abonnement_sans_suppression_delete`
  - `formules_abonnement_sans_suppression_truncate`
  - `formules_abonnement_figee`
  - `formules_abonnement_sans_chevauchement`
- Ce que font ses déclencheurs : 
  - `formules_abonnement_sans_suppression_delete` et `formules_abonnement_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; une facture de PILIQI cite sa version pour dix ans.
  - `formules_abonnement_figee` : refuse toute modification, sauf la pose unique de `valable_au` sur la dernière version d'une formule, à la veille de la version suivante.
  - `formules_abonnement_sans_chevauchement` : refuse deux versions d'une même formule valables un même jour, et une version qui change le prix d'une formule existante annoncée moins de trois mois avant `valable_du` (Q24.10 a).
- Ses lignes s'écrivent par l'éditeur, jamais par une société ; aucune ne s'écrit avant son accord écrit sur la formule et son prix (Q24.1, ouverte).
- Aucune hausse du prix ne s'applique à une société dans les douze mois qui suivent sa validation : la tâche du 1er du mois garde, pour elle, la version en vigueur à sa validation jusque-là (`abonnements.md`, « Changement de prix »).
- La page publique et la page « Abonnement » lisent la version en vigueur et celle qui vient, une ligne par formule (`developpement.md`, « Abonnements »).
