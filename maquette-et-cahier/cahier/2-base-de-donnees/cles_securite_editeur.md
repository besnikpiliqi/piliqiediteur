# `cles_securite_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : les clés de sécurité (FIDO2) de chaque opérateur, exigées à la mise en production ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D8, Q25.2, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : CleSecuriteEditeur, sans scope : table de l'éditeur, d'aucune société, lue par la connexion de son opérateur
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Opérateurs » ; `cahier/4`, R420 et R427 ; étude de la partie 25 (D8, Q25.2)
- Rôle : Une clé de sécurité d'un opérateur : son identifiant chez la clé, sa clé publique et son compteur ; l'application d'authentification reste en secours.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la clé dans le profil de l'opérateur |
| `operateur_id` | bigint | non | — | opérateur à qui appartient la clé |
| `nom` | varchar(60) | non | — | nom que l'opérateur lui donne |
| `identifiant_cle` | text | non | — | identifiant de la clé (credential ID), en base64url |
| `cle_publique` | text | non | — | clé publique COSE de la clé, en base64url |
| `compteur` | bigint | non | 0 | compteur de signatures, qui ne fait que croître |
| `derniere_utilisation_le` | timestamptz | oui | — | dernière connexion avec cette clé |
| `retiree_le` | timestamptz | oui | — | instant du retrait |
| `created_at` | timestamptz | non | — | instant de l'enregistrement |

- Unicités : 
  - (uuid)
  - (operateur_id, identifiant_cle)
- Clés étrangères : 
  - operateur_id → operateurs_editeur (id)
- Contraintes : 
  - `cles_securite_editeur_compteur_positif` : `compteur >= 0`
- Déclencheurs : aucun
- Une clé se retire, jamais ne s'efface ; un compteur qui recule refuse la connexion et alerte chaque administrateur de l'éditeur.
- L'éditeur achète deux clés par opérateur : la seconde s'enregistre aussi, pour le jour où la première se perd.
