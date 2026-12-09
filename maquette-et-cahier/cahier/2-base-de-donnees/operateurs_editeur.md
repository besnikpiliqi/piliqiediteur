# `operateurs_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 13 (L84) ; module 25 de la maquette : comptes des opérateurs de l'éditeur, distincts de ceux des sociétés (remplacent EDITEUR_OPERATEURS)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : OperateurEditeur · aucun scope (table de l'éditeur, lue seulement dans son espace)
- État : nouvelle
- Source : Étape 13 (L84) ; module 25 de la maquette : comptes des opérateurs de l'éditeur, distincts de ceux des sociétés (remplacent EDITEUR_OPERATEURS)
- Rôle : Les opérateurs de l'éditeur : des comptes distincts de ceux des sociétés, chacun avec son secret personnel et sa double authentification ; ils seuls ouvrent l'espace de l'éditeur.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `nom` | varchar(100) | non | — |  |
| `identifiant_operateur` | varchar(60) | non | — | identifiant de connexion de l'opérateur |
| `empreinte_secret_operateur` | varchar(255) | non | — | secret : empreinte Argon2id du secret personnel |
| `secret_totp_operateur` | varchar(255) | non | — | secret : clé de la double authentification, chiffrée |
| `est_administrateur` | boolean | non | false | seul un administrateur de l'éditeur crée ou désactive un opérateur |
| `actif` | boolean | non | true |  |
| `desactive_le` | timestamptz | oui | — |  |
| `cree_par_operateur_id` | bigint | oui | — | opérateur qui l'a créé ; vide pour le premier |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (identifiant_operateur)
- Clés étrangères : 
  - cree_par_operateur_id → operateurs_editeur (id)
- Contraintes : 
  - `operateurs_editeur_desactivation` : `(actif = TRUE) = (desactive_le IS NULL)`
- Déclencheurs : 
  - `operateurs_editeur_sans_suppression_delete`
  - `operateurs_editeur_sans_suppression_truncate`
  - `operateurs_editeur_desactive_le_figee`
  - `operateurs_editeur_un_administrateur_actif`
- Ce que font ses déclencheurs : 
  - `operateurs_editeur_un_administrateur_actif` : refuse de désactiver le dernier administrateur actif, et refuse qu'un opérateur qui n'est pas administrateur crée ou désactive un opérateur.
