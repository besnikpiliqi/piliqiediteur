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
| Suspendre | N13.1, N13.3 | Suspend le compte du membre, qui garde ses rôles sans accès. | `users`, `telechargements_documents` | EQC16, EQC56 |
| Redonner l’accès | N13.1, N13.3 | Le membre choisit un nouveau mot de passe en présence du propriétaire. | `users` | EQC16 |
| Retirer du cabinet | N13.1, N13.3 | Retire le membre et ses rôles, avec ses remplaçants nommés dans le même geste. | `users`, `equipes_dossier`, `qualites_membres_cabinet`, `telechargements_documents` | EQC56, EQC57, ISC72 |
| Désigner | R13.4 | Désigne le responsable du dispositif anti-blanchiment. | `cabinets` | EQC24 |
| Déclarer | N13.1 | Déclare la qualité du membre, avec son n° d’inscription et son conseil régional. | `qualites_membres_cabinet` | EQC18, EQC23 |
| Réintégrer, sans rôle | N13.1 | Réintègre le membre retiré, sans aucun rôle. | `users` | EQC16, EQC56 |
| Réactiver | N13.1 | Réactive le compte suspendu. | `users` | EQC16 |
| Enregistrer l’équipe | N13.2 | Donne et retire les rôles du dossier, sur les dossiers d’un cabinet lié, ou sur les comptes de ses membres pour l’expert-comptable déclaré. | `equipes_dossier`, `users` | EQC16, EQC25, EQC80 |
| Créer le membre | R13.4 | Crée le compte du membre, qui choisit son mot de passe en présence du propriétaire, ou du comptable déclaré, dans la limite des comptes ouverts par son client, avec son rôle. | `users` | EQC16, EQC80, EQC82 |
| Demander un compte | R13.4 | Note la demande du comptable déclaré, une seule en attente à la fois, que le propriétaire de la société lit dans son « À faire ». | `liens_cabinet` | EQC82 |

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
| R13.4 | `images-module-26b/F26.22-R13.4-equipes-des-dossiers`, `images-module-26b/F26.22-R13.4-membres`, `images-module-13/R13.4-designer-responsable`, `images-module-13/R13.4-membres`, `images-module-13/R13.4-membres-avis-quinze-fois`, `images-module-13/R13.4-membres-vue-membre`, `images-module-13/R13.4-nouveau-membre`, `images-module-1d/images-module-13-R13.4-membres-du-comptable-declare`, `images-module-1d/images-module-13-R13.4-demande-d-un-compte-envoyee`, `images-module-1d/images-module-13-R13.4-nouveau-membre-du-comptable-declare` | Membres et équipes ; Affectation des dossiers ; Responsable du dispositif anti-blanchiment ; Membres du comptable déclaré |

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

## Règles

### Équipe et dossiers du cabinet

- [EQC78] Équipe de l'expert-comptable déclaré (décision de l'éditeur, précisée par Claude, option recommandée) :
  - [EQC79] Le propriétaire de la société déclare un cabinet par son SIREN et une personne, le comptable. Le comptable crée et gère lui-même, dans « Membres et équipes » de l'espace comptable, les comptes des membres de son cabinet, comme le fait le propriétaire d'un cabinet inscrit, avec les mêmes écrans : le membre choisit son mot de passe en sa présence, puis met en service la double authentification.
  - [EQC80] Rôles : le comptable fait tous les gestes de la déclaration ; il donne à chaque membre un rôle du dossier (chef de mission, collaborateur comptable, assistant ou consultation) et, en plus ou seuls, gestionnaire de paie et juriste, avec les droits de ces rôles dans un cabinet, dans les limites des huit cases et des partages. Le rôle de signataire n'y existe pas.
  - [EQC81] Rien ne bloque son travail : aucun geste n'attend une lettre de mission, des honoraires, une qualité vérifiée ni un signataire ; il valide, fige, arrête les comptes, clôture et produit le FEC sans eux, et note la CA3 qu'il dépose. Sa lettre de mission et ses honoraires se font hors de PILIQI ; s'il les fait, il peut déposer la lettre dans « Échanges », et sa facture d'honoraires est une charge de la société comme une autre.
  - [EQC82] Nombre de membres : le propriétaire de la société le fixe dans « Changer vos fonctions et vos options », ligne « Membres de votre cabinet comptable », 0 au départ. Le comptable n'en crée et n'en réintègre pas au-delà : « Votre client a ouvert [n] comptes pour les membres de votre cabinet : demandez-lui d'en ajouter. », avec « Demander un compte », sans aucun prix ; la demande, une seule en attente à la fois, va dans l'« À faire » du propriétaire : « [Cabinet] demande un compte pour un membre de son équipe. », avec « Ajouter un compte » et « Refuser ». Le nombre ne descend pas sous celui des membres non retirés : « Retirez d'abord un membre : votre cabinet comptable en a [n]. ».
  - [EQC83] Prix : chaque membre compte comme un compte de la société, du jour de sa création à celui de son retrait (voir « Abonnements, forfait et fonctions », « Comptes du forfait ») ; un compte ouvert sans membre ne se paie pas. Le comptable ne compte pas. Les membres d'un cabinet lié sont des comptes de ce cabinet, sans prix pour la société ni pour lui.
  - [EQC84] « Mon expert-comptable » montre au propriétaire le comptable, chaque membre, son rôle et sa dernière connexion ; il suspend ou retire qui il veut, et réintègre seul un compte qu'il a retiré.
  - [EQC85] À la fin de la déclaration, ou quand elle devient le lien d'un cabinet inscrit, tous ces comptes sont retirés dans la même transaction, le nombre de membres revient à 0 et ils ne comptent plus dès le lendemain ; le travail de chacun reste à la société, avec son auteur.
  - [EQC86] Base : ces comptes sont de la société, avec leur rôle du dossier ; le nombre de membres est sur la ligne de la déclaration. Créer, suspendre, réactiver, retirer, réintégrer, redonner l'accès et changer un rôle sont les seules écritures du comptable sur des comptes, faites dans le contexte de sa société, sous le verrou de la déclaration, qui relit le nombre ; chacune porte son jeton unique et s'inscrit au journal d'audit de la société.
  - [EQC87] Tests : chaque geste permis au comptable et refusé à chaque membre ; chaque rôle, ses droits et ses refus ; le nombre de membres égal, un de moins et un de plus ; la demande d'un compte acceptée, refusée et en double ; le compte facturé au jour, à la création, au retrait, à la suspension et à la fin de la déclaration ; validation, clôture et FEC sans lettre de mission, sans honoraires et sans signataire ; un membre d'une autre société jamais lu ni changé ; en concurrence (groupe `concurrence`), deux créations pour un seul compte ouvert, une création et la baisse du nombre, une création et la fin de la déclaration ; chaque geste en navigateur (`tests/Browser`).

### Lois à relire avant leur lot · [LOI144] L47 · Équipe du cabinet

- [LOI146] **S228** (source non officielle) · Code monétaire et financier, L. 561-12 (Légifrance), et règlement (UE) 2024/1624, art. 77 (EUR-Lex), applicable au 10/07/2027 : conservation de cinq ans des pièces de la vigilance, prolongation demandée par l'autorité de contrôle (cinq ans au plus) et procédure pendante, que la règle ne dit pas. Règle : « Équipe et dossiers du cabinet », « se garde cinq ans après la fin ». Aussi **S309** (source non officielle) · Code monétaire et financier, L. 561-9, L. 561-10 (modifié par la loi n° 2025-1249 du 22/12/2025), L. 561-10-1, L. 561-10-2 et R. 561-12 (Légifrance), NPLAB (référentiel normatif de l'Ordre) et règlement (UE) 2024/1624, art. 26, § 2, et 90 : niveaux de risque, vigilance renforcée en cas de risque élevé (L. 561-10-1 ou L. 561-10-2 : lequel ?), mesures complémentaires (personne politiquement exposée, pays listé), revue au plus tous les ans ou tous les cinq ans à partir du 10/07/2027 ; la désignation du responsable du dispositif vaut-elle l'habilitation de la NPLAB, § 35 ? Règles : « Équipe et dossiers du cabinet », « Le niveau de risque se choisit » et « Un dossier en « Vigilance renforcée » ».
