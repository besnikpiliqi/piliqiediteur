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

- « Équipe de l’établissement » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : propriétaire, responsable et administrateur selon sa portée et ses autorisations (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Redonner l’accès | B, C12, N1, N1.3 | Confirmé, renouvelle le mot de passe du compte et ferme ses sessions. | `users`, `sessions` | connexion-et-securite.md:80, connexion-et-securite.md:81, connexion-et-securite.md:82 |
| Suspendre | B, C12, N1, N1.3 | Confirmé, suspend le compte et ferme ses sessions. | `users`, `sessions` | comptes-et-equipe.md:74, comptes-et-equipe.md:86 |
| Retirer de la société | B, N1, N1.3 | Confirmé, retire le compte de la société et ferme ses sessions. | `users`, `sessions` | comptes-et-equipe.md:75, comptes-et-equipe.md:86 |
| Nommer responsable | B, C12, N1, N1.3 | Confirmé, donne au compte le rôle de responsable de l’établissement. | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:49 |
| Enregistrer | B, WC2 | Enregistre le rôle et les cases cochées du compte. | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:54, comptes-et-equipe.md:55 |
| Réactiver | B, N1 | Confirmé, réactive le compte suspendu. | `users` | comptes-et-equipe.md:74, comptes-et-equipe.md:86 |
| Retirer de l’établissement | C12 | Confirmé, retire le compte de son établissement, donc de la société, et ferme ses sessions. | `users`, `sessions` | comptes-et-equipe.md:75, comptes-et-equipe.md:86 |
| Créer le compte | N1 | Crée le compte de l’établissement, avec son identifiant, son rôle et ses cases. | `users`, `affectations`, `autorisations_affectations` | comptes-et-equipe.md:53, comptes-et-equipe.md:72, comptes-et-equipe.md:73 |

### Sans effet

- Créer un compte N
- Revenir au modèle

## Tâches

- `referentiel_autorisations_etablissement` : liste fermée des cases qui se cochent, en lecture seule, posée avec la base (`tables-de-la-base.md:30`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| B | `images-module-1/B-autorisations-observateur`, `images-module-1/B-autorisations-vendeur`, `images-module-1/B-autorisations-vendeur-occasion`, `images-module-1/B-equipe` | Équipe de l’établissement ; M. Joseph ; D. Roux ; A. Vidal ; T. Girard ; E. Caron |
| C12 | `images-module-1d/images-module-24-C12-autorisations-hors-abonnement` | Ãquipe de lâÃ©tablissement |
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

## Mène à


## Tables

- `affectations` : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
- `autorisations_affectations` : une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne.
- `referentiel_autorisations_etablissement` : la liste fermée des cases qui se cochent : à un compte dans un établissement, à un administrateur pour la société, à un comptable pour son client, et les partages d'un dossier.

## Lot

- L04, L12

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
comptes-et-equipe.md:49
comptes-et-equipe.md:50
comptes-et-equipe.md:51
comptes-et-equipe.md:52
comptes-et-equipe.md:53
comptes-et-equipe.md:54
comptes-et-equipe.md:55
comptes-et-equipe.md:72
comptes-et-equipe.md:73
comptes-et-equipe.md:74
comptes-et-equipe.md:75
