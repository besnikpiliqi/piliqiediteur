# `operateurs_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : le compte de chaque personne qui agit pour l'éditeur, à part des comptes des sociétés, son identifiant unique parmi les opérateurs seulement ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D1, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : OperateurEditeur, sans scope : table de l'éditeur, d'aucune société ; un opérateur n'appartient à aucune société et n'en ouvre aucune, garde `editeur`
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Opérateurs » ; `cahier/4`, R420 ; étude de la partie 25 (D1, Q25.1, Q25.3, M25.41)
- Rôle : Le compte d'une personne qui agit pour l'éditeur : son identifiant, son rôle, son mot de passe, sa double authentification, son invitation, sa revue et son état.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'opérateur dans l'espace de l'éditeur et au journal de l'éditeur ; jamais montré à une société |
| `identifiant` | varchar(60) | non | — | identifiant de connexion de l'opérateur ; unique parmi les opérateurs seulement, hors des unicités voulues dans tout le logiciel (RG-BD-06) |
| `nom` | varchar(255) | non | — | nom de la personne, gardé au journal de l'éditeur après son départ |
| `email` | varchar(255) | non | — | adresse de la personne, pour son invitation et ses alertes ; jamais une adresse de connexion |
| `role` | varchar(20) | non | operateur | operateur, administrateur (administrateur de l'éditeur) ou approbation (compte limité à l'approbation d'un geste à deux) |
| `password` | varchar(255) | oui | — | secret : empreinte Argon2id du mot de passe ; vide tant que l'invitation n'est pas acceptée |
| `secret_double_authentification` | text | oui | — | secret : secret de l'application d'authentification, chiffré ; vide tant que l'invitation n'est pas acceptée |
| `invitation_hachee` | char(64) | oui | — | secret : SHA-256 du secret du lien d'invitation, comparée en temps constant ; sans unicité (C23.2) |
| `invitation_expire_le` | timestamptz | oui | — | 24 heures après l'envoi de l'invitation |
| `engagement_accepte_le` | timestamptz | oui | — | instant où la personne a accepté l'engagement de confidentialité et l'avis de journalisation |
| `mot_de_passe_change_le` | timestamptz | oui | — | dernier changement du mot de passe, un an au plus avant le jour |
| `derniere_connexion_le` | timestamptz | oui | — | dernière connexion réussie ; 90 jours sans connexion désactivent le compte |
| `revu_le` | timestamptz | oui | — | dernière revue trimestrielle par l'administrateur de l'éditeur |
| `statut` | varchar(20) | non | invite | invite, actif, suspendu ou desactive |
| `desactive_le` | timestamptz | oui | — | instant de la désactivation |
| `desactive_par` | bigint | oui | — | administrateur de l'éditeur qui l'a désactivé ; vide pour une désactivation d'office |
| `created_at` | timestamptz | non | — | instant de l'invitation |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (identifiant)
- Clés étrangères : 
  - desactive_par → operateurs_editeur (id)
- Contraintes : 
  - `operateurs_editeur_role_connu` : `role IN ('operateur', 'administrateur', 'approbation')`
  - `operateurs_editeur_statut_connu` : `statut IN ('invite', 'actif', 'suspendu', 'desactive') AND (statut = 'desactive') = (desactive_le IS NOT NULL) AND (statut IN ('invite', 'desactive') OR (password IS NOT NULL AND secret_double_authentification IS NOT NULL AND engagement_accepte_le IS NOT NULL))`
  - `operateurs_editeur_invitation_complete` : `(invitation_hachee IS NULL) = (invitation_expire_le IS NULL) AND (invitation_expire_le IS NULL OR statut = 'invite')`
- Déclencheurs : 
  - `operateurs_editeur_sans_suppression_delete`
  - `operateurs_editeur_sans_suppression_truncate`
  - `operateurs_editeur_dernier_administrateur`
  - `operateurs_editeur_identite_figee`
- Ce que font ses déclencheurs : 
  - `operateurs_editeur_dernier_administrateur` : refuse tout changement qui laisserait la base sans administrateur de l'éditeur actif (rôle ou statut changé, d'office comme par un geste) ; la tâche de la revue et celle des 90 jours alertent à la place.
  - `operateurs_editeur_identite_figee` : refuse tout changement de `uuid`, de `identifiant` et de `created_at` ; un compte désactivé ne revient jamais à un autre statut : une personne qui revient reçoit un compte nouveau.
- Ses lignes ne s'écrivent que dans l'espace de l'éditeur, par un geste à deux (invitation, changement de rôle, désactivation), ou par la commande du serveur qui invite les deux premiers opérateurs tant que moins de deux sont actifs, et qui, en secours, invite un compte nouveau au même rôle pour un opérateur qui a perdu son second facteur quand c'est le dernier administrateur actif ou que, sans lui, moins de deux opérateurs restent actifs, l'ancien compte se désactivant à l'acceptation du nouveau, ce que `operateurs_editeur_dernier_administrateur` laisse passer ; aucun semis n'en crée.
- Un compte d'une société ou d'un cabinet n'est jamais un opérateur : `users` et `operateurs_editeur` n'ont aucune clé l'une vers l'autre, et chaque garde refuse l'autre table (« Page introuvable. »).
- L'unicité de `identifiant` ne vaut que parmi les opérateurs : elle n'entre pas dans la liste fermée de RG-BD-06, ne se compare jamais aux identifiants des sociétés, et aucun écran ni aucun message d'une société ne la révèle.
- Un opérateur qui perd son second facteur n'a aucun code de secours : son compte se désactive et une nouvelle invitation, geste à deux, en crée un autre, sinon la commande de secours du serveur.
