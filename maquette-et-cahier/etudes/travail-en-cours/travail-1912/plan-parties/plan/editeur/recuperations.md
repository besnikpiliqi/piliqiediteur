---
paths:
  - "app/Filament/Editeur/Resources/Recuperation*/**"
  - "tests/Feature/Editeur/Recuperations/**"
  - "tests/Browser/Editeur/Recuperations/**"
  - "**/*{DemandeRecuperation,RecuperationPropriete,PieceDemandeRecuperation,Opposition}*"
  - "**/*{DemandeRecuperation,RecuperationPropriete,PieceDemandeRecuperation,Opposition}*/**"
  - "database/migrations/*_create_demandes_recuperation_table.php"
  - "database/migrations/*_create_pieces_demande_recuperation_table.php"
  - "database/migrations/*_create_recuperations_propriete_table.php"
---

# Récupération de l’accès du propriétaire et transfert forcé

Demande reçue depuis « Aide et contact » (le formulaire public E25.5 est dans site-public/aide-et-contact, qui l’écrit par l’action de cette partie), pièces, courrier recommandé et son code, opposition de sept jours et sa page « Je m’oppose » (N25.20, vue de la société et vue du propriétaire du cabinet, arrêtée, terminée), ouverte par l’e-mail, l’« À faire » et la cloche de la société et par l’« À faire » de l’accueil du cabinet, double authentification redemandée, décision à deux, récupération ou transfert forcé par invitation, e-mails EM25 à EM25.7. Tables : demandes_recuperation, pieces_demande_recuperation, recuperations_propriete.

## Boutons qui l’ouvrent

- « Récupérations » (entrée de menu) : administrateur de l’éditeur, opérateur
- « Plus de code : les étapes de la récupération (côté propriétaire) » (page hors menu) : propriétaire
- « Je m’oppose : page d’opposition à une récupération ou à un transfert (e-mail, « À faire » et cloche de la société ; « À faire » de l’accueil du cabinet) » (page hors menu) : propriétaire et administrateurs de tous les établissements de la société ; propriétaire du cabinet, pour la société de son cabinet (« À faire » de l’accueil du cabinet) ; pendant les sept jours de la procédure, connecté, double authentification redemandée

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Valider | E25.6 | Le code juste du courrier est noté, l’opposition de sept jours s’ouvre et la société est prévenue ; il ne connecte personne. | `codes_confirmation`, `recuperations_propriete` | administration-de-l-editeur.md:49, administration-de-l-editeur.md:50 |
| Je m’oppose | EM25.5, N25.20 | Avec la double authentification redemandée, l’opposition arrête la procédure ; la société et le demandeur sont prévenus. | `recuperations_propriete` | administration-de-l-editeur.md:50 |
| Confirmer mon adresse | EM25.7 | La nouvelle adresse, confirmée par son lien, devient l’adresse de connexion du propriétaire, sa double authentification repart de zéro, ses appareils de confiance sont retirés, ses sessions fermées et la procédure finit. | `recuperations_propriete`, `users`, `codes_de_secours`, `appareils_de_confiance`, `sessions` | administration-de-l-editeur.md:51 |
| Envoyer le courrier | N25.9 | Rapproche la demande de la société, ouvre la procédure et fait partir le courrier et son code au représentant légal. | `demandes_recuperation`, `recuperations_propriete`, `codes_confirmation` | administration-de-l-editeur.md:48, administration-de-l-editeur.md:49 |
| Refuser | N25.9 | Refuse la demande avec son motif, envoyé au demandeur. | `demandes_recuperation` | administration-de-l-editeur.md:48 |
| Préparer la décision | N25.9 | Prépare la récupération ou le transfert forcé ; à l’approbation d’un second opérateur, le lien de confirmation part, ou la propriété est proposée au compte désigné, créé au besoin. | `gestes_a_deux`, `recuperations_propriete`, `users`, `transmissions_propriete`, `affectations` | administration-de-l-editeur.md:30, administration-de-l-editeur.md:51, administration-de-l-editeur.md:52 |
| Envoyer un nouveau courrier | N25.9 | Fait partir au représentant légal un nouveau courrier avec un nouveau code. | `codes_confirmation` | administration-de-l-editeur.md:49, inscription-et-verification.md:33 |

### Sans effet

- Écrire à l’éditeur
- Annuler la connexion
- Se connecter
- Revenir au code de l’application
- Ouvrir dans la page

## Tâches

- `demandes_recuperation`, `pieces_demande_recuperation` : écrites par la demande du formulaire public de `site-public/aide-et-contact`, par la fonction de la base `ranger_une_demande_de_recuperation`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E25.4 | `images-module-25/E25.4-plus-de-code-proprietaire-les-etapes` | Vous n’avez plus de code |
| E25.6 | `images-module-25/E25.6-code-du-courrier-recuperation-code-reconnu` | Saisir le code du courrier |
| EM25 | `images-module-25/EM25-courrier-recommande-recuperation`, `images-module-25/EM25-courrier-recommande-transfert` | Lettre recommandée avec avis de réception ; Récupération de l’accès du propriétaire ; Si cette demande vient de vous ; Si vous n’avez rien demandé ; Vos données (RGPD, art. 14) ; Transfert de la prop… |
| EM25.4 | `images-module-25/EM25.4-email-courrier-recommande-part`, `images-module-25/EM25.4-email-recue`, `images-module-25/EM25.4-email-refusee` |  |
| EM25.5 | `images-module-25/EM25.5-email-recuperation`, `images-module-25/EM25.5-email-transfert` |  |
| EM25.6 | `images-module-25/EM25.6-email-la-procedure-est-arretee-par-une-opposition` |  |
| EM25.7 | `images-module-25/EM25.7-email-confirmez-votre-adresse-de-connexion`, `images-module-25/EM25.7-email-l-acces-du-proprietaire-a-ete-rendu`, `images-module-25/EM25.7-email-la-propriete-de-la-societe-a-change` |  |
| F25.1 | `images-module-25/F25.1-plus-de-code-proprietaire-le-code-du-courrier` | Vous n’avez plus de code |
| N25.20 | `images-module-1d/images-module-25-N25.20-opposition-arretee-par-un-autre-compte`, `images-module-25/N25.20-opposition-cabinet`, `images-module-25/N25.20-opposition-en-cours`, `images-module-1d/images-module-25-N25.20-opposition-en-cours-administrateur`, `images-module-25/N25.20-opposition-opposee`, `images-module-25/N25.20-opposition-opposee-vue-proprietaire-cabinet-clai`, `images-module-25/N25.20-opposition-terminee`, `images-module-25/N25.20-opposition-transfert-en-cours`, `images-module-1c/images-module-25-N25.20-opposition-arretee-par-un-autre-compte`, `images-module-1c/images-module-25-N25.20-opposition-en-cours-administrateur` | S’opposer à une récupération de l’accès du propriétaire ; Procédure arrêtée ; Opposition ; Procédure terminée ; S’opposer à un transfert de la propriété |
| N25.9 | `images-module-25/N25.9-piece-demandeur-ouverte-dans-page-kbis-piece-ide`, `images-module-25/N25.9-recuperation-a-decider`, `images-module-25/N25.9-recuperation-abandonnee`, `images-module-25/N25.9-recuperation-arretee-par-une-opposition`, `images-module-25/N25.9-recuperation-close-propriete-transmise`, `images-module-25/N25.9-recuperation-courrier-envoye`, `images-module-25/N25.9-recuperation-decidee`, `images-module-25/N25.9-recuperation-decision-refusee-proprietaire-change`, `images-module-25/N25.9-recuperation-opposition-en-cours`, `images-module-25/N25.9-recuperation-recue`, `images-module-25/N25.9-recuperation-refusee`, `images-module-25/N25.9-recuperation-transfert-compte-existant`, `images-module-25/N25.9-recuperation-transfert-compte-nouveau`, `images-module-25/N25.9-recuperations-liste` | Récupération de l’accès du propriétaire ; Déroulement ; Pièces du demandeur ; Comparaison au registre national des entreprises ; Décision ; Ce que verra la société ; Courrier recommandé ; Transfert f… |
| N8 | `images-module-2b/N8-courrier-recommande-recuperation` |  |

## Boutons qui ouvrent

- « Ouvrir dans la page » (N25.9) : N25.9 · Pièce du demandeur · extrait Kbis · PILIQI

## Mène à

- `acces/connexion` : « Annuler la connexion », « P PILIQI », « Revenir au code de l’application », « Se connecter »
- `editeur/connexion` : « Déconnexion »
- `site-public/aide-et-contact` : « Écrire à l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `demandes_recuperation` : une demande de récupération de l'accès du propriétaire ou de transfert forcé, reçue de la page publique ; la fonction de la base qui la range ne lit aucune société et ne rend que son uuid.
- `pieces_demande_recuperation` : une pièce chiffrée jointe à une demande de récupération ou de transfert forcé, écrite par la fonction de la base qui range la demande et ouverte dans la page par un opérateur, jamais téléchargée.
- `recuperations_propriete` : la procédure de l'éditeur, de la demande rapprochée d'une société à l'accès rendu ou à la propriété transférée ; la saisie du code du courrier, sans compte, l'opposition, la confirmation de l'adresse par son lien, l'acceptation de la propriété, l'abandon à son terme et la clôture par une transmission du propriétaire s'écrivent chacun par sa fonction de la base, et la liste de l'éditeur se lit par la sienne.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/double-authentification`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
administration-de-l-editeur.md:47
administration-de-l-editeur.md:48
administration-de-l-editeur.md:49
administration-de-l-editeur.md:50
administration-de-l-editeur.md:51
administration-de-l-editeur.md:52
administration-de-l-editeur.md:53
administration-de-l-editeur.md:95
administration-de-l-editeur.md:96
