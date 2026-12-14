# `maintenances`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 26 : chaque maintenance que l'éditeur annonce, ou chaque intervention urgente, avec son début, sa fin et son texte ; table de l'éditeur, sans donnée d'une société (Q26.3 a, M26.27)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : Maintenance, sans scope : table de l'éditeur, d'aucune société ; écrite par l'éditeur seul, dans son espace ; lue de tout espace et de chaque page de connexion pour le bandeau et la page de maintenance, sans être une lecture hors portée, car elle ne porte aucune donnée d'une société
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Maintenance » ; `isolation-et-lectures.md`, « Produit » (table du site qui n'est pas un référentiel) ; `ecrans.md`, pages du serveur ; `cahier/1`, ENF-02 ; `cahier/4`, R446 ; étude de la partie 26 (Q26.3 a, M26.27, N26.2, N26.8)
- Rôle : Une maintenance planifiée, annoncée au moins 48 heures avant, la nuit ou le week-end, jamais du 1er avril au 20 mai, ou une intervention urgente, annoncée à son début ; l'opérateur qui l'a annoncée se lit au journal de l'éditeur, jamais dans cette table.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la maintenance dans l'espace de l'éditeur et dans son journal |
| `nature` | varchar(20) | non | — | planifiee ou urgente |
| `debut` | timestamptz | non | — | instant du début, en UTC |
| `fin` | timestamptz | non | — | instant de la fin annoncée, en UTC |
| `texte` | varchar(500) | non | — | texte du bandeau, en français, sans donnée d'une société ni donnée personnelle |
| `annoncee_le` | timestamptz | non | — | instant de l'annonce |
| `annulee_le` | timestamptz | oui | — | instant de l'annulation, avant le début |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | non | — | dernière écriture |

- Unicités : 
  - (uuid)
- Clés étrangères : aucune
- Contraintes : 
  - `maintenances_nature_connue` : `nature IN ('planifiee', 'urgente')`
  - `maintenances_fin_apres_debut` : `fin > debut`
  - `maintenances_annoncee_avant` : `nature = 'urgente' OR debut >= annoncee_le + interval '48 hours'`
  - `maintenances_annulee_avant_le_debut` : `annulee_le IS NULL OR annulee_le < debut`
  - `maintenances_texte_non_vide` : `texte ~ '\S'`
- Déclencheurs : 
  - `maintenances_sans_suppression_delete`
  - `maintenances_sans_suppression_truncate`
  - `maintenances_figee_une_fois_commencee`
- Ce que font ses déclencheurs : 
  - `maintenances_sans_suppression_delete` et `maintenances_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; une annonce s'annule par `annulee_le`, et ses lignes restent.
  - `maintenances_figee_une_fois_commencee` : refuse toute modification, hors la pose unique de `annulee_le` avant le début et l'avance de `fin` d'une maintenance en cours ; un décalage est une annulation suivie d'une nouvelle annonce, à 48 heures au moins.
- Index : 
  - `maintenances_prochaines` : (debut) où annulee_le is null : chaque page lit la prochaine maintenance, ou celle en cours, sans lire les autres
- La plage permise d'une maintenance planifiée (jamais du lundi au vendredi de 7 h à 22 h, heure de Paris, ni du 1er avril au 20 mai) se contrôle dans l'action, qui refuse avec son message (`administration-de-l-editeur.md`, « Maintenance ») ; la base ne connaît pas l'heure de Paris.
- Les états « Annoncée », « En cours » et « Terminée » se lisent de `debut`, `fin` et de l'instant présent, sans colonne.
- Chaque annonce ou annulation porte son jeton unique et s'inscrit au journal de l'éditeur (`administration-de-l-editeur.md`, « Journal de l'éditeur »).
- Aucune table d'une société ou d'un établissement n'y pointe par une clé, et elle n'a ni `societe_id` ni `etablissement_id`, comme les autres tables de l'éditeur ; ce n'est pas un référentiel (aucun texte publié ne la remplit), et les règles des référentiels du site (`outillage.md`) ne la visent pas.
