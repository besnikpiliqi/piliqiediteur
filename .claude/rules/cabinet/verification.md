---
paths:
  - "app/Filament/Cabinet/Pages/Verification*"
  - "app/Domain/Cabinets/**/Verification*"
  - "app/Integrations/Ordre/**"
  - "app/Policies/CabinetPolicy.php"
  - "tests/Feature/Cabinets/Verification*"
  - "tests/Browser/Cabinet/Verification*"
  - "database/migrations/*_create_cabinets_table.php"
  - "tests/Feature/Integrations/AnnuaireDeLOrdre*"
---

# Vérification

Vérification du cabinet : « Demander le courrier », qui prend le SIREN et fait partir le courrier, sans prix ; code d’activité 69.20Y ou 69.20Z, inscription au tableau de l’Ordre déclarée, sa revérification et son attestation, suspension, révocation et radiation (données propres au cabinet, table cabinets) ; la page montre aussi les blocs du courrier recommandé de la société du cabinet (où en est le courrier, destinataire, saisir le code, le courrier n’arrive pas), dont les règles sont dans commun/verification-par-courrier et les règles de l’Ordre dans commun/cabinets-et-liens.

## Boutons qui l’ouvrent

- « Vérification » (entrée de menu) : Propriétaire du cabinet (gestes) ; chaque membre en lecture
- « Demander le courrier (accueil du cabinet pendant son essai et page « Votre essai gratuit est terminé ») » (page hors menu) : Propriétaire du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Demander le courrier | R13.1 | Dans sa fenêtre, au propriétaire seul : prend le SIREN, met fin à l’essai et fait partir le courrier et son code, sans prix ni moyen de paiement. | `societes`, `codes_confirmation`, `verifications_societe`, `echanges_interfaces` | INS25, INS84, CAB30 |
| Valider | VC3 | Valide la société par le code du courrier recommandé. | `codes_confirmation`, `societes`, `users`, `sessions`, `sirets_etablissements`, `abonnements` | INS37, INS43, ABO23 |
| Demander un nouveau courrier | VC3 | Demande le seul nouveau courrier, avec un nouveau code. | `codes_confirmation`, `echanges_interfaces` | INS33 |
| Déposer la pièce | VC3 | Dépose les pièces que l’éditeur examine. | `pieces_verification` | INS33, INS34 |
| Envoyer un nouveau courrier | VC3 | Demande le seul nouveau courrier, avec un nouveau code. | `codes_confirmation`, `echanges_interfaces` | INS33 |
| Déposer l’attestation | VC4 | Joint l’attestation d’inscription à l’Ordre à la déclaration. | `cabinets` | CAB22 |
| Déclarer | VC4 | Déclare le n° d’inscription à l’Ordre et le conseil régional. | `cabinets` | CAB22 |
| Enregistrer | VC4 | Enregistre la déclaration à l’Ordre corrigée. | `cabinets` | CAB22 |
| Enregistrer mon choix | VC6 | Enregistre le choix « Effacer maintenant » ou « Garder jusqu’aux délais légaux », avec la double authentification et le nom de la société retapé. | `societes` | DPE49 |
| Réactiver l’abonnement | WC13 | Avec la double authentification, réactive le cabinet le jour même ; refusé tant que son départ est en cours. | `abonnements`, `fonctions_societe`, `reglages_abonnement`, `societes`, `periodes_activite` | ABO64, ABO81 |

### Sans effet

- Saisir le code du courrier recommandé
- Faire vérifier votre inscription à l’Ordre
- Créer vos membres et déclarer vos experts-comptables
- Inviter vos clients
- Composer l’équipe de chaque dossier
- Déposer des pièces pour l’éditeur
- Déclarer l’inscription
- Modifier
- Corriger
- Télécharger l’export complet
- Réactiver
- Télécharger le PDF

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| R13.1 | `images-module-1d/images-module-13-R13.1-demander-le-courrier` | Accueil ; Vos étapes |
| VC1 | `images-module-2d/VC1-verification-cabinet-v2` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Code d’activitéiLe code est lu au répertoire Siren… |
| VC2 | `images-module-2d/VC2-bulle-inscription`, `images-module-2c/VC2-verification-cabinet-69-20Y-attestation`, `images-module-2d/VC2-verification-cabinet-69-20Y-attestation`, `images-module-2c/VC2-verification-cabinet-verifiee`, `images-module-2d/VC2-verification-cabinet-verifiee` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Code d’activitéiLe code est lu au répertoire Siren… |
| VC3 | `images-module-2d/VC3-code-expire-bientot`, `images-module-2d/VC3-courrier-attente`, `images-module-2d/VC3-courrier-epuise`, `images-module-2d/VC3-depot-de-pieces`, `images-module-2d/VC3-nouveau-courrier`, `images-module-2d/VC3-piece-deposee` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Où en est votre courrier ; Code d’activitéiLe code… |
| VC4 | `images-module-2d/VC4-attestation`, `images-module-2d/VC4-declarer`, `images-module-2d/VC4-modifier`, `images-module-2d/VC4-ordre-a-declarer`, `images-module-2d/VC4-ordre-a-reverifier`, `images-module-2d/VC4-ordre-en-attente`, `images-module-2d/VC4-ordre-introuvable`, `images-module-2d/VC4-ordre-radiee` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Code d’activitéiLe code est lu au répertoire Siren… |
| VC5 | `images-module-2d/VC5-code-en-attente` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Code d’activitéiLe code est lu au répertoire Siren… |
| VC6 | `images-module-2d/VC6-cabinet-resilie`, `images-module-2d/VC6-cabinet-revoque`, `images-module-2d/VC6-cabinet-suspendu` | Vérification du cabinet ; Export complet ; Réactiver votre cabinet ; Après votre départ ; Choisissez ce que devient votre cabinet dans PILIQI. ; Où en est votre cabinetiUn cabinet invite et lie ses c… |
| VC7 | `images-module-1d/images-module-2d-VC7-membre-a-declarer`, `images-module-1d/images-module-2c-VC7-membre-verifiee`, `images-module-1d/images-module-2d-VC7-membre-verifiee`, `images-module-1c/images-module-2d-VC7-membre-a-declarer`, `images-module-1c/images-module-2d-VC7-membre-verifiee` | Vérification du cabinet ; Où en est votre cabinetiUn cabinet invite et lie ses clients quand il est validé, que son code d’activité (69.20Y ou 69. ; Code d’activitéiLe code est lu au répertoire Siren… |
| WC10 | `images-module-1d/images-module-24-WC10-email-depart-du-cabinet` |  |
| WC13 | `images-module-1d/images-module-24-WC13-reactivation-refusee-depart-en-cours` | Abonnement ; Votre abonnement ; Factures des commissions |

## Boutons qui ouvrent

- « i » (VC1)
- « Abonnement » (WC13)

## Mène à

- `cabinet/accueil` : « Annuler », « Fermer »
- `cabinet/dossiers` : « Inviter vos clients »
- `cabinet/membres-et-equipes` : « Composer l’équipe de chaque dossier », « Créer vos membres et déclarer vos experts-comptables »
- `societe/abonnement` : « Factures de PILIQI », « Voir les factures de PILIQI »

## Tables

- `cabinets` : ce qu'une société de type cabinet a de plus qu'une autre : sa vérification à l'Ordre et son responsable du dispositif anti-blanchiment ; la ligne naît avec la société, par la fonction de la base qui la crée.

## Lot

- L46

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Lois à relire avant leur lot · [LOI140] L46 · Inscription et vérification du cabinet

- [LOI142] **S232** · Décret n° 2012-432, art. 147, 148, 151, 151-2, 151-3, 154, 4°, 163 et 168 ; arrêté qui agrée la norme professionnelle NP 2300 de l'Ordre, à citer avec elle ; code du travail, L. 3243-2 ; CGI, art. 99. Règles : « Équipe et dossiers du cabinet », « Lettre de mission (décision de Claude » ; « Autres missions du cabinet », « Paie (décision de Claude, option » ; « Production comptable du cabinet », « d'un dossier au régime de la déclaration contrôlée ». Aussi L47, L71 et L76.
