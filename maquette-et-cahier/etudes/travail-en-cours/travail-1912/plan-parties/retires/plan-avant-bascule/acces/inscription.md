---
paths:
  - "app/Domain/Tenancy/**/*Inscription*"
  - "app/Integrations/Sirene/**"
  - "routes/web.php"
  - "tests/Feature/Inscription/**"
  - "tests/Browser/Inscription/**"
  - "**/*{Inscription,DemandeInscription,ConditionsGenerales,TypeActivite,Sirene}*"
  - "**/*{Inscription,DemandeInscription,ConditionsGenerales,TypeActivite,Sirene}*/**"
  - "database/migrations/*_create_demandes_inscription_table.php"
---

# Inscription d’une société

Demande du lien (SIREN, type d’activité, adresse et mot de passe du propriétaire, deux cases des conditions générales et de la politique de confidentialité, anti-robot), refus d’après le répertoire Sirene, lien valable 24 heures, page du lien (établissements, NIC, vente, confirmation, courriers), « Commencer l’essai gratuit », qui crée la société et son propriétaire sans courrier ni moyen de paiement, accusé de réception, essai gratuit de quatorze jours, ses e-mails, l’espace bloqué à sa fin, « Quitter PILIQI », clôture de l’inscription et page « Inscription close » avec son menu du compte. Tables : demandes_inscription ; le courrier et son premier code partent au paiement de l’abonnement (societe/abonnement) ou à « Demander le courrier » d’un cabinet (cabinet/verification) ; crée societes, etablissements, users du propriétaire. Les règles des conditions générales (comptes-et-equipe.md:21-25) sont dans commun/conditions-generales ; leurs versions et leurs acceptations n’ont pas encore de table dans cahier/2 (remarques, « Points ouverts — acces/inscription »). L’inscription par le lien d’invitation d’un cabinet (comptes-et-equipe.md:30) est dans societe/cabinet-comptable, qui a ses écrans N13.5 ; la saisie du code du courrier (K1–K6) est dans societe/verification. E-mails : EM01 (lien), EM02 (accusé), EM07 (clôture), et ceux de l’essai (trois jours avant sa fin, le jour où l’espace se bloque, sept jours avant la clôture).

## Boutons qui l’ouvrent

- « Inscrire ma société » (page publique) : visiteur (site public, page de connexion)
- « Lien d’inscription reçu par e-mail (/inscription/{jeton}) » (page hors menu) : futur propriétaire
- « Inscription close (page seule d’un compte d’une inscription close) » (page hors menu) : propriétaire d’une inscription close
- « Votre essai gratuit est terminé (page seule d’un compte d’une société dont l’essai est fini sans abonnement) » (page hors menu) : chaque compte de la société ; « S’abonner » et « Quitter PILIQI » au propriétaire seul

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Commencer l’essai gratuit | L3 | Crée la société avec sa place à zéro, ses établissements et le compte du propriétaire, note le dernier jour de l’essai et consomme la demande ; aucun courrier ne part et le SIREN n’est pas pris. | `societes`, `etablissements`, `periodes_activite`, `users`, `cabinets`, `demandes_inscription`, `place_documents`, `verifications_societe`, `echanges_interfaces` | comptes-et-equipe.md:29, comptes-et-equipe.md:31, inscription-et-verification.md:81, inscription-et-verification.md:87, emails-audit-fichiers.md:45 |
| Quitter PILIQI | X2 | Fenêtre avec la double authentification et le nom retapé, au propriétaire seul : clôt l’inscription aussitôt et propose le choix d’effacer ou de garder. | `societes`, `users`, `sessions` | inscription-et-verification.md:48, inscription-et-verification.md:86, comptes-et-equipe.md:101 |
| Recevoir le lien d’inscription | A3 | Garde la demande avec la version des conditions acceptée et envoie à l’adresse un lien de 24 heures. | `demandes_inscription` | comptes-et-equipe.md:19, comptes-et-equipe.md:20, inscription-et-verification.md:19 |

### Sans effet

- Saisir un NIC
- Se connecter
- Continuer
- Lire au répertoire Sirene
- Saisir le code du courrier
- Télécharger (PDF)
- Continuer mon inscription
- Modifier
- Recommencer l’inscription
- Télécharger mes données
- Télécharger

## Tâches

- `societes` : la tâche de l’essai gratuit envoie les e-mails (trois jours avant la fin, le jour où l’espace se bloque, sept jours avant la clôture), bloque l’espace à la fin de l’essai et clôt l’inscription trente jours après. (inscription-et-verification.md:48, inscription-et-verification.md:85, inscription-et-verification.md:86)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| A1 | `images-module-2/A1-inscription-type`, `images-module-2/A1-inscription-type-choisi`, `images-module-2/A1-inscription-type-refus` | Inscrire votre société ; Votre activité |
| A2 | `images-module-2/A2-cabinet-code`, `images-module-2b/A2-diffusion-partielle-v2`, `images-module-2/A2-inscription-cabinet`, `images-module-2/A2-inscription-siren`, `images-module-2/A2-repertoire-indisponible`, `images-module-2/A2-siren-ferme`, `images-module-2/A2-siren-inconnu`, `images-module-2/A2-siren-invalide`, `images-module-2/A2-siren-pris` | Votre entreprise ; BOUTIQUE LEMOINE ; Entrepreneur individuel ; CABINET DELMAS EXPERTISE ; BRASSERIE DU QUAI ; ATELIER ROCHE |
| A3 | `images-module-2/A3-inscription-adresse-exemple`, `images-module-2b/A3-inscription-anti-robot-echec`, `images-module-1d/images-module-2b-A3-inscription-anti-robot-en-cours`, `images-module-2/A3-inscription-champs-obligatoires`, `images-module-2/A3-inscription-erreurs`, `images-module-2b/A3-inscription-proprietaire-v2`, `images-module-2b/A3-mot-de-passe-refus-v2` | Le propriétaire ; Ce que vous acceptez ; Voie courte ; Voie longue |
| A4 | `images-module-2/A4-inscription-envoyee` | Vérifiez vos e-mails |
| EM | `images-module-1d/images-module-2-EM-abonnement-courrier-parti`, `images-module-1d/images-module-2-EM-essai-finit-dans-trois-jours`, `images-module-1d/images-module-2-EM-essai-termine`, `images-module-1d/images-module-2-EM-inscription-close-dans-sept-jours` | Votre paiement est reçu, votre courrier est parti ; Votre essai gratuit finit dans trois jours ; Votre essai gratuit est terminé ; Votre inscription sera close dans sept jours |
| EM01 | `images-module-2b/EM01-lien-inscription` | Confirmez votre inscription dans PILIQI |
| EM02 | `images-module-2b/EM02-accuse-de-reception` | Votre société est créée dans PILIQI |
| EM07 | `images-module-2b/EM07-inscription-close` | L’inscription de la SARL Garage Lambert est close |
| L1 | `images-module-2/L1-lien-aucun-etablissement`, `images-module-2b/L1-lien-avertissement-v2`, `images-module-2/L1-lien-code-refuse`, `images-module-2b/L1-lien-diffusion-partielle-v2`, `images-module-2/L1-lien-etablissements`, `images-module-2/L1-lien-nic-refuse` | Vos établissements ; Établissements actifs de votre SIREN ; Cave du Quai et Traiteur du Quai : deux codes refusés ; Établissements saisis à la main : cinq essais refusés |
| L3 | `images-module-2/L3-lien-case-non-cochee`, `images-module-2/L3-lien-confirmation`, `images-module-2/L3-lien-trop-de-courriers` | Confirmez votre inscription ; Votre activité |
| L4 | `images-module-2/L4-lien-invalide` | Ce lien n’est plus valable. |
| X1 | `images-module-1d/images-module-2-X1-inscription-close`, `images-module-1d/images-module-2-X1-inscription-close-apres-l-essai`, `images-module-2/X1-inscription-close-menu-du-compte`, `images-module-2/X1-inscription-close-telecharger-mes-donnees` | Inscription close le 05/12/2027 ; Inscription close le 02/11/2027 |
| X2 | `images-module-1d/images-module-2-X2-essai-termine-administrateur`, `images-module-1d/images-module-2-X2-essai-termine-proprietaire`, `images-module-1d/images-module-2-X2-quitter-piliqi` | Votre essai gratuit est terminé |

## Boutons qui ouvrent

- « Afficher le mot de passe » (A3)
- « i » (A3)
- « recommencez la demande » (A4) : A3 · Inscription · le propriétaire (v2)
- « S’abonner » (EM) : X2 · Votre essai gratuit est terminé · propriétaire · PILIQI
- « Commencer l’essai gratuit » (L3)

## Mène à

- `acces/connexion` : « P PILIQI », « Se connecter »
- `acces/profil` : « Télécharger mes données », « Votre profil »
- `site-public/aide-et-contact` : « Aide », « Aide et contact », « Contacter l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Télécharger (PDF) »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité », « politique de confidentialité »
- `societe/abonnement` : « S’abonner »
- `societe/tableau-de-bord` : « Commencer l’essai gratuit »
- `societe/verification` : « Ouvrir la page « Vérification » »

## Tables

- `demandes_inscription` : une demande d'inscription d'une société qui attend que son lien soit suivi, avant toute société.

## Lot

- L09, L46, L48, L04

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/conservation`, `commun/demandes-repetees`, `commun/conditions-generales`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
comptes-et-equipe.md:19
comptes-et-equipe.md:20
comptes-et-equipe.md:26
comptes-et-equipe.md:27
comptes-et-equipe.md:28
comptes-et-equipe.md:29
comptes-et-equipe.md:31
inscription-et-verification.md:19
inscription-et-verification.md:20
inscription-et-verification.md:21
inscription-et-verification.md:22
inscription-et-verification.md:23
inscription-et-verification.md:47
inscription-et-verification.md:48
inscription-et-verification.md:49
inscription-et-verification.md:50
inscription-et-verification.md:64
inscription-et-verification.md:65
inscription-et-verification.md:66
inscription-et-verification.md:67
inscription-et-verification.md:68
inscription-et-verification.md:69
inscription-et-verification.md:70
inscription-et-verification.md:71
inscription-et-verification.md:72
inscription-et-verification.md:73
inscription-et-verification.md:80
inscription-et-verification.md:81
inscription-et-verification.md:82
inscription-et-verification.md:83
inscription-et-verification.md:84
inscription-et-verification.md:85
inscription-et-verification.md:86
inscription-et-verification.md:87
inscription-et-verification.md:88
inscription-et-verification.md:89
inscription-et-verification.md:90
inscription-et-verification.md:91
inscription-et-verification.md:92
inscription-et-verification.md:93
