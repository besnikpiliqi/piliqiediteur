# `demandes_donnees_personnelles`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 9 (L80) ; module 21 de la maquette : demande d'export ou d'anonymisation d'un client (DP1)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : DemandeDonneesPersonnelles · BelongsToEtablissement
- État : nouvelle
- Source : Étape 9 (L80) ; module 21 de la maquette : demande d'export ou d'anonymisation d'un client (DP1)
- Rôle : La demande d'une personne sur ses données de client d'un établissement : export (accès, portabilité) ou anonymisation (effacement), reçue par la société, responsable du traitement, et faite ou refusée avec son motif dans le délai d'un mois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — | client concerné |
| `nature` | varchar(20) | non | — | export ou anonymisation |
| `recue_le` | date | non | — | jour de réception de la demande, au calendrier de l'établissement |
| `echeance_le` | date | non | — | un mois après la réception (RGPD, art. 12.3) |
| `statut` | varchar(20) | non | 'recue' | recue, faite ou refusee |
| `motif_refus` | text | oui | — | motif d'un refus, dit à la personne |
| `export_empreinte` | char(64) | oui | — | empreinte SHA-256 du fichier d'export remis |
| `export_chemin` | varchar(255) | oui | — | fichier d'export, effacé 7 jours après sa production, comme un téléchargement |
| `export_expire_le` | timestamptz | oui | — | fin de la conservation du fichier d'export |
| `traitee_le` | timestamptz | oui | — | instant où la demande est faite ou refusée |
| `traitee_par` | bigint | oui | — | compte qui fait ou refuse la demande |
| `traitee_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `cree_par` | bigint | non | — | compte qui note la demande |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (societe_id, traitee_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `demandes_donnees_personnelles_nature_connue` : `nature IN ('export', 'anonymisation')`
  - `demandes_donnees_personnelles_statut_connu` : `statut IN ('recue', 'faite', 'refusee')`
  - `demandes_donnees_personnelles_echeance_apres` : `echeance_le >= recue_le`
  - `demandes_donnees_personnelles_refus_motive` : `statut <> 'refusee' OR motif_refus ~ '\S'`
  - `demandes_donnees_personnelles_traitement_complet` : `(statut = 'recue' AND traitee_le IS NULL AND traitee_par IS NULL) OR (statut <> 'recue' AND traitee_le IS NOT NULL AND traitee_par IS NOT NULL)`
  - `demandes_donnees_personnelles_export_d_un_export` : `export_empreinte IS NULL OR nature = 'export'`
- Déclencheurs : 
  - `demandes_donnees_personnelles_sans_suppression_delete`
  - `demandes_donnees_personnelles_sans_suppression_truncate`
  - `demandes_donnees_personnelles_traitee_le_figee`
  - `demandes_donnees_personnelles_auteur_de_l_etablissement`
  - `demandes_donnees_personnelles_anonymisation_permise`
- Ce que font ses déclencheurs : 
  - `demandes_donnees_personnelles_auteur_de_l_etablissement` : refuse un auteur qui n'est ni le propriétaire ni un responsable de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré.
  - `demandes_donnees_personnelles_anonymisation_permise` : refuse de faire une anonymisation tant que le client a une facture qui reste due, un devis en cours ou un document en brouillon (DP1) ; la demande se refuse alors avec son motif, ou attend.
- L'anonymisation vide sur la fiche client son nom (« Client anonymisé »), son adresse, son e-mail, son téléphone et ses notes, efface ses contacts et le fichier des pièces jointes de sa fiche ; les documents émis gardent leurs mentions, conservés à part comme documents légaux (DP1). clients reçoit anonymise_le au nettoyage du module 21.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'demandes_donnees_personnelles' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_donnees_personnelles'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from demandes_donnees_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.traitee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from demandes_donnees_personnelles t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from demandes_donnees_personnelles t join affectations a on a.user_id = t.traitee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from demandes_donnees_personnelles t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from demandes_donnees_personnelles t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from demandes_donnees_personnelles t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
