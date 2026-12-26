---
paths:
  - "app/Domain/Tenancy/**/VerificationSociete*"
  - "app/Domain/Tenancy/**/PieceVerification*"
  - "app/Domain/Tenancy/**/EcartSirene*"
  - "app/Domain/Tenancy/**/CodeDuCourrier*"
  - "app/Filament/Societe/**/Verification*"
  - "app/Filament/Societe/**/CodeDuCourrier*"
  - "app/Integrations/Sirene/**/Siret*"
  - "app/Integrations/EnvoiRecommande/**"
  - "tests/**/VerificationSociete*"
  - "tests/**/CodeDuCourrier*"
  - "app/Domain/Tenancy/**/CodeConfirmation*"
  - "tests/**/CodeConfirmation*"
  - "app/Integrations/**/EchangeInterface*"
  - "tests/**/EchangeInterface*"
  - "database/migrations/*_create_codes_confirmation_table.php"
  - "database/migrations/*_create_ecarts_sirene_table.php"
  - "database/migrations/*_create_echanges_interfaces_table.php"
  - "database/migrations/*_create_pieces_verification_table.php"
  - "database/migrations/*_create_verifications_societe_table.php"
---

# Vérification

Vérification de la société par l'éditeur : courrier recommandé et son code, pièces déposées, contrôle de chaque établissement au répertoire Sirene, états et refus. Tables : verifications_societe, pieces_verification, ecarts_sirene, codes_confirmation (le premier code naît au paiement de l’abonnement par societe/abonnement, ou à « Demander le courrier » d’un cabinet par cabinet/verification, ceux des motifs recuperation et transfert_force par editeur/recuperations, chacun par l’action de cette partie) et echanges_interfaces, journal à part des échanges de chaque interface (emails-audit-fichiers.md:45), que le contrôle au répertoire Sirene écrit le premier (L09) et que les autres interfaces écrivent par l’action de cette partie.

## Boutons qui l’ouvrent

- « Vérification » (entrée de menu) : Propriétaire, qui fait la vérification ; chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, qui lit son état
- « Saisir le code du courrier (K1 à K6) » (page hors menu) : Propriétaire, une fois l’abonnement payé et le courrier reçu : validation de la société par le code du courrier recommandé

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Valider (code du courrier) | K1, K2, K3, K4, K5, K6, V2, V4, V5, V6, V7, V8 | Le bon code valide la société et fait de la personne qui le saisit son propriétaire ; l’abonnement commence, et ouvre la période d’activité de chaque établissement ouvert qui n’en a pas. | `codes_confirmation`, `societes`, `users`, `sessions`, `sirets_etablissements`, `abonnements`, `fonctions_societe`, `reglages_abonnement`, `periodes_activite` | inscription-et-verification.md:37, inscription-et-verification.md:43, inscription-et-verification.md:44, abonnements.md:33, societe-et-etablissements.md:22 |
| Valider (code d’une procédure de l’éditeur) | K1, K2, K3, K4, K5, K6, V2, V4, V5, V6, V7, V8 | Note le code d’une libération ou d’une récupération ; pour une récupération, les sept jours d’opposition s’ouvrent. | `codes_confirmation`, `recuperations_propriete` | administration-de-l-editeur.md:49, administration-de-l-editeur.md:50 |
| Revérifier auprès de l’INSEE | V2, VS1 | Contrôle de nouveau au répertoire Sirene la société et les établissements de la portée. | `verifications_societe`, `societes`, `etablissements`, `echanges_interfaces` | inscription-et-verification.md:23, inscription-et-verification.md:53, inscription-et-verification.md:54 |
| Envoyer un nouveau courrier | V5 | Confirmé, envoie le seul nouveau courrier, avec un nouveau code ; le premier ne vaut plus. | `codes_confirmation`, `echanges_interfaces` | inscription-et-verification.md:33 |
| Déposer la pièce | V7 | Dépose une pièce que l’éditeur examine. | `pieces_verification` | inscription-et-verification.md:33, inscription-et-verification.md:34 |

### Sans effet

- Ajouter un moyen de paiement
- Se connecter
- Télécharger (PDF)
- Modifier
- Demander un nouveau courrier
- Déposer des pièces pour l’éditeur

## Tâches

- `ecarts_sirene` : la revérification après la validation ajoute l’écart ; « C’est vérifié », dans l’« À faire » de l’espace de la société (`societe/tableau-de-bord`), le marque vérifié. (inscription-et-verification.md:58)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E24.1 | `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur`, `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire`, `images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur` | Vérification de la société ; Votre courrier ; Ce que la validation ouvre ; Votre abonnement commence |
| E9.15 | `images-module-1d/images-module-09-E9.15-verification-connexion-a-la-plateforme` | Vérification de la société ; Où en est votre société |
| K1 | `images-module-2b/K1-code-saisie-v2` | Saisir le code du courrier ; Voie courte ; Voie longue ; Ce que vous acceptez |
| K2 | `images-module-2b/K2-code-faux-v2` | Saisir le code du courrier ; Voie courte ; Voie longue ; Ce que vous acceptez |
| K3 | `images-module-2b/K3-code-trop-de-saisies-v2` | Saisir le code du courrier ; Voie courte ; Voie longue ; Ce que vous acceptez |
| K4 | `images-module-2b/K4-code-mot-de-passe-v2` | Saisir le code du courrier ; Voie courte ; Voie longue ; Ce que vous acceptez |
| K5 | `images-module-2b/K5-code-validation-impossible-v2` | Saisir le code du courrier ; Voie courte ; Voie longue ; Ce que vous acceptez |
| K6 | `images-module-2/K6-code-procedure-editeur` | Saisir le code du courrier |
| N8 | `images-module-2b/N8-courrier-recommande` |  |
| V2 | `images-module-1d/images-module-2-V2-verification-attente`, `images-module-2b/V2-verification-attente-diffusion-partielle`, `images-module-2b/V2-verification-courrier-impossible` | Vérification de la société ; Où en est votre courrier ; Destinataire du courrier ; Saisir le code ; Contrôle des établissements ; Le courrier n’arrive pas ? ; Courrier recommandé ; Des pièces pour l’… |
| V3 | `images-module-1d/images-module-2-V3-verification-valide` | Vérification de la société ; Votre courrier ; Ce que la validation ouvre |
| V4 | `images-module-1d/images-module-2-V4-verification-expire-bientot` | Vérification de la société ; Où en est votre courrier ; Saisir le code ; Le courrier n’arrive pas ? |
| V5 | `images-module-2b/V5-nouveau-courrier-diffusion-partielle`, `images-module-2b/V5-nouveau-courrier-v2` | Vérification de la société ; Où en est votre courrier ; Saisir le code ; Le courrier n’arrive pas ? |
| V6 | `images-module-1d/images-module-2-V6-courrier-epuise` | Vérification de la société ; Où en est votre courrier ; Saisir le code ; Le courrier n’arrive pas ? |
| V7 | `images-module-2b/V7-depot-de-pieces-v2` | Vérification de la société ; Où en est votre courrier ; Saisir le code ; Le courrier n’arrive pas ? |
| V8 | `images-module-1d/images-module-2-V8-piece-deposee` | Vérification de la société ; Où en est votre dossier ; Saisir le code ; Le courrier n’arrive pas ? |
| VS1 | `images-module-1d/images-module-2c-VS1-verification-administrateur-attente`, `images-module-1d/images-module-2c-VS1-verification-administrateur-courrier-epuise`, `images-module-1d/images-module-2c-VS1-verification-administrateur-expire-bientot`, `images-module-1d/images-module-2c-VS1-verification-administrateur-piece-deposee`, `images-module-1d/images-module-2c-VS1-verification-administrateur-valide`, `images-module-1c/images-module-2c-VS1-verification-administrateur-attente`, `images-module-1c/images-module-2c-VS1-verification-administrateur-courrier-epuise`, `images-module-1c/images-module-2c-VS1-verification-administrateur-expire-bientot`, `images-module-1c/images-module-2c-VS1-verification-administrateur-piece-deposee`, `images-module-1c/images-module-2c-VS1-verification-administrateur-valide` | Vérification de la société ; Où en est votre courrier ; Destinataire du courrier ; Contrôle des établissements ; Le courrier n’arrive pas ? ; Où en est votre dossier ; Votre courrier ; Ce que la vali… |
| VS2 | `images-module-2c/VS2-verification-invitation-cabinet` | Vérification de la société ; Votre inscription ; Ce que la validation ouvre |
| VS3 | `images-module-2c/VS3-verification-propriete-transmise` | Vérification de la société ; Votre courrier ; Ce que la validation ouvre |

## Boutons qui ouvrent

- « i » (E24.1)
- « Afficher le mot de passe » (K1)

## Mène à

- `acces/connexion` : « Me connecter pour demander un nouveau courrier », « P PILIQI », « Se connecter »
- `site-public/aide-et-contact` : « Aide »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Télécharger (PDF) », « conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité », « politique de confidentialité »
- `societe/abonnement` : « Lire les conditions de l’abonnement »

## Tables

- `codes_confirmation` : un courrier recommandé et son code à usage unique, pour vérifier la société, qui le demande en s'abonnant, ou pour une procédure de l'éditeur.
- `ecarts_sirene` : un écart relevé au répertoire Sirene après la validation, montré une seule fois jusqu'à « C'est vérifié ».
- `echanges_interfaces` : un échange avec un service extérieur, appel de PILIQI ou notification reçue, avec sa réponse.
- `pieces_verification` : un fichier déposé pour qu'un opérateur de l'éditeur examine une inscription qui n'a pas reçu son courrier.
- `verifications_societe` : un contrôle de la société ou d'un de ses établissements dans un registre public, ou l'examen de ses pièces par l'éditeur, avec son résultat.

## Lot

- L09, L11, L107

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/conditions-generales`, `commun/verification-par-courrier`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
inscription-et-verification.md:51
inscription-et-verification.md:52
inscription-et-verification.md:53
inscription-et-verification.md:54
inscription-et-verification.md:55
inscription-et-verification.md:56
inscription-et-verification.md:57
inscription-et-verification.md:58
inscription-et-verification.md:59
inscription-et-verification.md:60
inscription-et-verification.md:61
inscription-et-verification.md:62
