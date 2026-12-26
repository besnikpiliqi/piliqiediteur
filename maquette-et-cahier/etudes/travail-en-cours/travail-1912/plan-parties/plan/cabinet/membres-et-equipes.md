---
paths:
  - "app/Filament/Cabinet/Pages/MembresEtEquipes*"
  - "app/Filament/Cabinet/Resources/Membre*"
  - "app/Domain/Cabinets/**/Membre*"
  - "app/Domain/Cabinets/**/Qualite*"
  - "app/Domain/Cabinets/**/Equipe*"
  - "app/Policies/EquipeDossierPolicy.php"
  - "tests/Feature/Cabinets/Equipe*"
  - "tests/Browser/Cabinet/MembresEtEquipes*"
  - "database/migrations/*_create_equipes_dossier_table.php"
  - "database/migrations/*_create_qualites_membres_cabinet_table.php"
---

# Membres et équipes

Membres du cabinet, leurs comptes, qualités et leur vérification, responsable du dispositif anti-blanchiment, équipes de chaque dossier, suspension, retrait et réintégration. « Composer l’équipe », depuis l’accueil ou la page d’un dossier, ouvre l’équipe du dossier ; « Valider cette équipe » l’enregistre et mène à la fiche du dossier (cabinet/fiche).

## Boutons qui l’ouvrent

- « Membres et équipes » (entrée de menu) : Propriétaire du cabinet (gestes) ; chaque membre en lecture, sans aucun geste ; chez l’expert-comptable déclaré, le comptable (gestes) et ses membres
- « Composer l’équipe (accueil et page d’un dossier sans équipe) » (page hors menu) : Propriétaire du cabinet seul

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Suspendre | N13.1, N13.3 | Suspend le compte du membre, qui garde ses rôles sans accès. | `users`, `telechargements_documents` | equipe-du-cabinet.md:16, equipe-du-cabinet.md:56 |
| Redonner l’accès | N13.1, N13.3 | Le membre choisit un nouveau mot de passe en présence du propriétaire. | `users` | equipe-du-cabinet.md:16 |
| Retirer du cabinet | N13.1, N13.3 | Retire le membre et ses rôles, avec ses remplaçants nommés dans le même geste. | `users`, `equipes_dossier`, `qualites_membres_cabinet`, `telechargements_documents` | equipe-du-cabinet.md:56, equipe-du-cabinet.md:57, isolation-cabinets.md:72 |
| Désigner | R13.4 | Désigne le responsable du dispositif anti-blanchiment. | `cabinets` | equipe-du-cabinet.md:24 |
| Déclarer | N13.1 | Déclare la qualité du membre, avec son n° d’inscription et son conseil régional. | `qualites_membres_cabinet` | equipe-du-cabinet.md:18, equipe-du-cabinet.md:23 |
| Réintégrer, sans rôle | N13.1 | Réintègre le membre retiré, sans aucun rôle. | `users` | equipe-du-cabinet.md:16, equipe-du-cabinet.md:56 |
| Réactiver | N13.1 | Réactive le compte suspendu. | `users` | equipe-du-cabinet.md:16 |
| Enregistrer l’équipe | N13.2 | Donne et retire les rôles du dossier, sur les dossiers d’un cabinet lié, ou sur les comptes de ses membres pour l’expert-comptable déclaré. | `equipes_dossier`, `users` | equipe-du-cabinet.md:16, equipe-du-cabinet.md:25, equipe-du-cabinet.md:80 |
| Créer le membre | R13.4 | Crée le compte du membre, qui choisit son mot de passe en présence du propriétaire. | `users` | equipe-du-cabinet.md:16 |

### Sans effet

- Déclarer la qualité
- Changer la qualité
- Composer des équipes
- Reprendre l’équipe de Atelier Morel

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N13.1 | `images-module-1d/images-module-26b-F26.22-N13.1-fiche-d-un-membre`, `images-module-13/N13.1-declarer-la-qualite`, `images-module-13/N13.1-fenetre-redonner-acces-membre-presence-membre`, `images-module-13/N13.1-fenetre-redonner-acces-membre-presence-membre-apres`, `images-module-1d/images-module-13-N13.1-fiche-d-un-membre`, `images-module-1d/images-module-13-N13.1-fiche-membre-qualite-radiee`, `images-module-13/N13.1-fiche-membre-retire`, `images-module-1d/images-module-13-N13.1-fiche-membre-sans-role`, `images-module-13/N13.1-fiche-membre-suspendu` | Paul R. ; Qualité ; Historique ; Rôles dans les dossiers ; Dans les établissements du cabinet ; Gestes sur le compte ; Sarah V. ; R. Blanc |
| N13.2 | `images-module-26b/F26.22-N13.2-equipe-du-dossier`, `images-module-13/N13.2-equipe-du-dossier-deja-un-signataire`, `images-module-13/N13.2-equipe-du-dossier-qualite-perdue`, `images-module-13/N13.2-page-membres-equipes-vue-lg-garnier`, `images-module-13/N13.2-page-membres-equipes-vue-pr-paul-r`, `images-module-13/N13.2-page-membres-equipes-vue-sv-sarah-v` | Membres et équipes ; Affectation des dossiers |
| N13.3 | `images-module-1d/images-module-26b-F26.22-N13.3-retirer-un-membre`, `images-module-1d/images-module-13-N13.3-retirer-un-membre` | Paul R. ; Qualité ; Historique ; Rôles dans les dossiers ; Dans les établissements du cabinet ; Gestes sur le compte |
| R13.4 | `images-module-26b/F26.22-R13.4-equipes-des-dossiers`, `images-module-26b/F26.22-R13.4-membres`, `images-module-13/R13.4-designer-responsable`, `images-module-13/R13.4-membres`, `images-module-13/R13.4-membres-avis-quinze-fois`, `images-module-13/R13.4-membres-vue-membre`, `images-module-13/R13.4-nouveau-membre` | Membres et équipes ; Affectation des dossiers ; Responsable du dispositif anti-blanchiment |

## Boutons qui ouvrent

- « Retour aux membres » (N13.1) : R13.4 · Membres et équipes · membres
- « Équipe du dossier » (N13.1) : N13.2 · Équipe du dossier
- « Nouveau membre » (N13.2) : R13.4 · Nouveau membre
- « Membres 7 » (N13.2) : R13.4 · Membres et équipes · membres
- « Équipes des dossiers 8 » (N13.2)
- « Me désigner signataire » (N13.2)
- « Membres 0 » (N13.2)
- « Équipes des dossiers 9 » (R13.4) : R13.4 · Membres et équipes · équipes des dossiers
- « Tous 7 » (R13.4)
- « Actifs 6 » (R13.4)
- « Retirés 1 » (R13.4)
- « Fiche » (R13.4) : N13.1 · Fiche d’un membre

## Mène à

- `cabinet/identification-du-client` : « Membres 7 »
- `societe/comptes` : « l’administration de la société, page « Comptes » »
- `societe/credit-de-tva-et-prorata` : « l’administration de la société, page « Comptes » »

## Tables

- `equipes_dossier` : les rôles d'un compte du cabinet dans un dossier, une ligne par période ; un changement clôt la ligne et en ouvre une autre. Le comptable déclaré et ses membres n'y sont pas : ce sont des comptes de la société.
- `qualites_membres_cabinet` : la qualité professionnelle d'un membre ou du propriétaire du cabinet, déclarée puis vérifiée ; chaque changement est une ligne nouvelle.

## Lot

- L47

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/double-authentification`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Points ouverts

- cabinet/membres-et-equipes : `equipe-du-cabinet.md:82` demande « Demander un compte » au comptable déclaré, et « Ajouter un compte » ou « Refuser » au propriétaire de la société ; aucun écran n’a ces boutons.

## Règles

<!-- RÈGLES -->
cabinets.md:98
equipe-du-cabinet.md:78
equipe-du-cabinet.md:79
equipe-du-cabinet.md:80
equipe-du-cabinet.md:81
equipe-du-cabinet.md:82
equipe-du-cabinet.md:83
equipe-du-cabinet.md:84
equipe-du-cabinet.md:85
equipe-du-cabinet.md:86
equipe-du-cabinet.md:87
lois-a-relire.md:144
lois-a-relire.md:146
