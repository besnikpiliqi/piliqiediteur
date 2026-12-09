# `journaux_systeme`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 13 (L84) ; module 25 de la maquette : journaux du système lus par l'éditeur (vérifications de la nuit, planificateur, files d'attente)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : JournalSysteme · aucun scope (table de l'éditeur, lue seulement dans son espace)
- État : nouvelle
- Source : Étape 13 (L84) ; module 25 de la maquette : journaux du système lus par l'éditeur (vérifications de la nuit, planificateur, files d'attente)
- Rôle : Les comptes rendus du système que lit l'éditeur : vérification de l'isolation et de l'intégrité de chaque nuit, caisse:verifier, planificateur, files d'attente ; sans donnée personnelle, effacés au bout d'un an.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `source` | varchar(60) | non | — | verifier_isolation, verifier_integrite, caisse_verifier, planificateur ou file_d_attente |
| `gravite` | varchar(20) | non | — | info, alerte ou anomalie |
| `resume` | text | non | — | sans donnée personnelle |
| `anomalies` | integer | non | 0 |  |
| `details` | jsonb | oui | — | table et règle en défaut, sans contenu des lignes |
| `survenu_le` | timestamptz | non | — |  |
| `vu_par_operateur_id` | bigint | oui | — | opérateur qui l'a lu |
| `vu_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — | un an après survenu_le |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - vu_par_operateur_id → operateurs_editeur (id)
- Contraintes : 
  - `journaux_systeme_gravite_connue` : `gravite IN ('info', 'alerte', 'anomalie')`
  - `journaux_systeme_anomalies_positives` : `anomalies >= 0`
  - `journaux_systeme_lecture_complete` : `(vu_le IS NULL) = (vu_par_operateur_id IS NULL)`
- Déclencheurs : 
  - `journaux_systeme_effacement_apres_expiration_delete`
  - `journaux_systeme_effacement_apres_expiration_truncate`
  - `journaux_systeme_seule_la_lecture`
- Ce que font ses déclencheurs : 
  - `journaux_systeme_seule_la_lecture` : refuse toute modification hors la pose unique de vu_le et vu_par_operateur_id.
