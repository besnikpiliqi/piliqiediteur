---
paths:
  - "app/Domain/Authorization/**"
  - "app/Filament/App/**/*{Equipe,Affectation,Autorisation}*"
  - "app/Policies/*{Equipe,Affectation,Autorisation}*"
  - "tests/**/*{Equipe,Affectation,Autorisation}*"
  - "database/migrations/*_create_affectations_table.php"
  - "database/migrations/*_create_autorisations_affectations_table.php"
  - "database/migrations/*_create_referentiel_autorisations_etablissement_table.php"
---

# Équipe de l’établissement

Comptes de l’établissement (route `equipe`) : vendeurs et observateurs, leurs autorisations, accès redonné, identifiant montré selon les règles.

## Boutons qui l’ouvrent

- « Équipe de l’établissement » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : propriétaire, responsable et administrateur selon sa portée et ses autorisations (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Redonner l’accès | B, C12, N1, N1.3 | Confirmé, renouvelle le mot de passe du compte et ferme ses sessions. | `users`, `sessions` | CNX80, CNX81, CNX82 |
| Suspendre | B, C12, N1, N1.3 | Confirmé, suspend le compte et ferme ses sessions. | `users`, `sessions` | CEQ74, CEQ86 |
| Retirer de la société | B, N1, N1.3 | Confirmé, retire le compte de la société et ferme ses sessions. | `users`, `sessions` | CEQ75, CEQ86 |
| Nommer responsable | B, C12, N1, N1.3 | Confirmé, donne au compte le rôle de responsable de l’établissement. | `affectations`, `autorisations_affectations` | CEQ49 |
| Enregistrer | B, WC2 | Enregistre le rôle et les cases cochées du compte. | `affectations`, `autorisations_affectations` | CEQ54, CEQ55 |
| Réactiver | B, N1 | Confirmé, réactive le compte suspendu. | `users` | CEQ74, CEQ86 |
| Retirer de l’établissement | C12 | Confirmé, retire le compte de son établissement, donc de la société, et ferme ses sessions. | `users`, `sessions` | CEQ75, CEQ86 |
| Créer le compte | N1 | Crée le compte de l’établissement, avec son identifiant, son rôle et ses cases. | `users`, `affectations`, `autorisations_affectations` | CEQ53, CEQ72, CEQ73 |

### Sans effet

- Créer un compte N
- Revenir au modèle

## Tâches

- `referentiel_autorisations_etablissement` : liste fermée des cases qui se cochent, en lecture seule, posée avec la base (`TAB30`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| B | `images-module-1/B-autorisations-observateur`, `images-module-1/B-autorisations-vendeur`, `images-module-1/B-autorisations-vendeur-occasion`, `images-module-1/B-equipe` | Équipe de l’établissement ; M. Joseph ; D. Roux ; A. Vidal ; T. Girard ; E. Caron |
| C12 | `images-module-1d/images-module-24-C12-autorisations-hors-abonnement` | Équipe de l’établissement |
| N1 | `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant`, `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant-apres`, `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir`, `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir-apres`, `images-module-1/N1-reactiver-compte-suspendu-confirmation`, `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres`, `images-module-1/N1-retirer-compte-societe-confirmation`, `images-module-1/N1-retirer-compte-societe-confirmation-apres`, `images-module-1/N1-suspendre-compte-etablissement-confirmation`, `images-module-1/N1-suspendre-compte-etablissement-confirmation-apres` | Équipe de l’établissement ; M. Joseph ; D. Roux ; A. Vidal ; L. Marchand ; T. Girard ; E. Caron |
| N1.3 | `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal`, `images-module-1b/N1.3-equipe-redonner-l-acces` | Équipe de l’établissement ; M. Joseph ; D. Roux ; A. Vidal |
| WC2 | `images-module-1d/images-module-26-WC2-equipe-de-l-etablissement-du-cabinet` | Équipe de l’établissement |

## Boutons qui ouvrent

- « i » (B)
- « Tout 3 » (B)
- « Responsables 1 » (B)
- « Vendeurs 1 » (B)
- « Observateurs 1 » (B)
- « À surveiller 1 » (B)
- « Autres gestes : M. Joseph » (B)
- « Rôle et autorisations » (B) : B · Rôle et autorisations : vendeur
- « Autres gestes : D. Roux » (B)
- « Autres gestes : A. Vidal » (B)
- « Autres gestes : T. Girard » (B)
- « Autres gestes : E. Caron » (B)
- « Rôle et autorisations · D. Roux Rôle * Vendeur Vend et encaisse avec sa caisse personnell… » (C12)
- « Autres gestes : L. Marchand » (N1)
- « Nom » (WC2)
- « Identifiant » (WC2)
- « Autorisations » (WC2)

## Tables

- `affectations` : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
- `autorisations_affectations` : une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne.
- `referentiel_autorisations_etablissement` : la liste fermée des cases qui se cochent : à un compte dans un établissement, à un administrateur pour la société, à un comptable pour son client, et les partages d'un dossier.

## Lot

- L04, L12

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptes et équipe

- Comptes et équipe (CEQ16) :
  - [CEQ49] Responsables : un établissement peut en avoir plusieurs, et une même personne peut être responsable de plusieurs établissements, avec un compte et un identifiant dans chacun ; c'est le propriétaire qui les nomme, ou un administrateur ainsi autorisé dans un établissement de sa portée.
    - [CEQ50] Un responsable a tous les droits dans son établissement, sans case (ventes, remises et prix, avoirs, achats, stock, caisse et clôtures, paramètres de l'établissement, équipe de l'établissement), sauf le téléchargement des documents par période, les graphiques du tableau de bord et l'ajout des charges, que seul le propriétaire lui coche.
    - [CEQ51] Il n'a jamais les droits de la société (identité et réglages fiscaux, création, fermeture, réouverture et cession d'établissements, plateforme agréée, journal d'audit, administrateurs, responsables, cabinet lié et expert-comptable de la société).
    - [CEQ52] Il ne crée, ne nomme ni ne retire jamais un responsable et ne touche jamais au compte d'un responsable, d'un administrateur ni du propriétaire.
  - [CEQ53] Vendeurs et observateurs : seuls le propriétaire et un responsable de l'établissement les créent pour cet établissement et leur cochent des autorisations valables pour cet établissement.
    - [CEQ54] Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il a lui-même d'office, hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse) ; un responsable ne coche jamais au-delà des siennes (décision de l'éditeur).
    - [CEQ55] Pour eux, le rôle n'est qu'un modèle qui précoche des autorisations.
  - [CEQ72] Compte de membre : un compte de responsable, de vendeur ou d'observateur ne vaut que pour un établissement, qu'il ne quitte jamais ; un cabinet d'expertise comptable n'en a pas, et un membre du cabinet n'est jamais un compte de membre (voir « Cabinets d'expertise comptable »).
    - [CEQ73] Une personne qui travaille dans plusieurs établissements de la société a un compte et un identifiant dans chacun, créés par qui peut y créer ce rôle ; chaque compte ne voit que son établissement, jamais ce que la personne fait dans un autre. Une personne qui change d'établissement y reçoit un nouveau compte.
    - [CEQ74] Un responsable gère (crée, coche, modifie, suspend, réactive, retire, redonne l'accès) les comptes de vendeur et d'observateur de son établissement, et ne voit ni ne touche jamais les comptes d'un autre établissement ; tout autre compte se gère par le propriétaire seul, sauf ce que ces règles permettent à un administrateur (responsable limité à son établissement : décision de l'éditeur).
    - [CEQ75] Retirer un compte de son établissement le retire de la société.
