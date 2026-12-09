# `recuperations_propriete`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 13 (L84) ; module 25 de la maquette : récupération du compte d'un propriétaire et transfert de propriété forcé (justificatif, code par courrier recommandé, opposition de 7 jours)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RecuperationPropriete · BelongsToSociete
- État : nouvelle
- Source : Étape 13 (L84) ; module 25 de la maquette : récupération du compte d'un propriétaire et transfert de propriété forcé (justificatif, code par courrier recommandé, opposition de 7 jours)
- Rôle : La procédure de l'éditeur qui rend le compte du propriétaire à son titulaire ou transfère la propriété de force : justificatif, code reçu par courrier recommandé à l'adresse officielle du siège lue au registre national des entreprises (à défaut, pour une association, au répertoire Sirene), comme à l'inscription, délai d'opposition de 7 jours, deux opérateurs.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `nature` | varchar(30) | non | — | recuperation_du_compte ou transfert_force |
| `demandeur_nom` | varchar(150) | non | — | personne qui demande |
| `demandeur_email` | varchar(255) | non | — | adresse où elle reçoit les avis |
| `nouveau_proprietaire_id` | bigint | oui | — | compte qui reçoit la propriété, pour un transfert forcé |
| `justificatif_empreinte` | char(64) | non | — | empreinte SHA-256 de la pièce qui prouve le pouvoir de représenter la société |
| `empreinte_du_code_recommande` | char(64) | oui | — | secret : SHA-256 du code envoyé par courrier recommandé |
| `recommande_envoye_le` | timestamptz | oui | — |  |
| `code_saisi_le` | timestamptz | oui | — |  |
| `opposition_jusqu_au` | timestamptz | oui | — | fin du délai d'opposition : 7 jours après la saisie du code |
| `opposee_le` | timestamptz | oui | — |  |
| `opposee_par` | bigint | oui | — | compte de la société qui s'oppose |
| `faite_le` | timestamptz | oui | — |  |
| `statut` | varchar(20) | non | 'ouverte' | ouverte, code_envoye, en_opposition, faite, opposee ou abandonnee |
| `operateur_editeur_id` | bigint | non | — | premier opérateur |
| `second_operateur_editeur_id` | bigint | non | — | second opérateur, distinct |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - recuperations_propriete_une_en_cours : (societe_id) où statut IN ('ouverte', 'code_envoye', 'en_opposition')
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, nouveau_proprietaire_id) → users (societe_id, id)
  - (societe_id, opposee_par) → users (societe_id, id)
  - operateur_editeur_id → operateurs_editeur (id)
  - second_operateur_editeur_id → operateurs_editeur (id)
- Contraintes : 
  - `recuperations_propriete_nature_connue` : `nature IN ('recuperation_du_compte', 'transfert_force')`
  - `recuperations_propriete_statut_connu` : `statut IN ('ouverte', 'code_envoye', 'en_opposition', 'faite', 'opposee', 'abandonnee')`
  - `recuperations_propriete_deux_operateurs` : `second_operateur_editeur_id <> operateur_editeur_id`
  - `recuperations_propriete_faite_avec_son_code` : `statut <> 'faite' OR (code_saisi_le IS NOT NULL AND faite_le IS NOT NULL)`
  - `recuperations_propriete_opposition_datee` : `statut <> 'opposee' OR opposee_le IS NOT NULL`
  - `recuperations_propriete_transfert_vers_un_compte` : `nature <> 'transfert_force' OR statut <> 'faite' OR nouveau_proprietaire_id IS NOT NULL`
- Déclencheurs : 
  - `recuperations_propriete_sans_suppression_delete`
  - `recuperations_propriete_sans_suppression_truncate`
  - `recuperations_propriete_code_saisi_le_figee`
  - `recuperations_propriete_apres_le_delai_d_opposition`
- Ce que font ses déclencheurs : 
  - `recuperations_propriete_apres_le_delai_d_opposition` : refuse de poser faite_le avant opposition_jusqu_au, ou si une opposition est notée, et refuse une opposition après opposition_jusqu_au.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'recuperations_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'recuperations_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from recuperations_propriete t join users u on u.id = t.nouveau_proprietaire_id where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from recuperations_propriete t join users u on u.id = t.opposee_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
```
