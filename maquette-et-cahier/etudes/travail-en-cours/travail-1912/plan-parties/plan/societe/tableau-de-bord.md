---
paths:
  - "app/Domain/TableauDeBord/**/TableauDeBordSociete*"
  - "app/Domain/TableauDeBord/**/PremieresEtapes*"
  - "app/Filament/Societe/**/TableauDeBord*"
  - "app/Filament/Societe/**/Accueil*"
  - "app/Filament/Societe/**/PremieresEtapes*"
  - "tests/**/TableauDeBordSociete*"
  - "tests/**/PremieresEtapes*"
---

# Tableau de bord

Page d'arrivée de l'espace de la société : « À faire » de chaque compte (achats à vérifier, comptes bancaires de fournisseurs à vérifier, TVA à déclarer, comptabilité, médiateur, données personnelles, actes de l'éditeur, abonnement et bandeaux), dont les règles sont dans commun/a-faire, chiffres clés et graphiques lus dans les tables de totaux, états de la société (suspendue, résiliée, révoquée), premières étapes.

## Boutons qui l’ouvrent

- « Tableau de bord » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chacun avec son « À faire » ; « Bonjour [nom] », rôle, À faire, chiffres clés et graphiques selon ses autorisations ; route `/societe/{uuid}`
- « Administration de la société (menu du compte) » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, depuis le panneau d’un établissement : passage à l’espace de la société
- « Ouvrir l’administration de la société (bloc « Votre société » de l’accueil du cabinet) » (page hors menu) : Propriétaire d’un cabinet d’expertise comptable, pour la société de son cabinet
- « Premières étapes » (page hors menu) : Propriétaire d’une société pas encore validée ou qui commence son abonnement

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la nomination | E10.3, E11.5, E12.6, E19.5, E21.1, E23.9, E24.6, E25.2, E25.8, E7.9, E9.8, F11.5, F11.6, F26.17, N20.4, N24.8, N5.9, N9.8 | Annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | E10.3, E11.5, E12.6, E19.5, E21.1, E23.9, E24.6, E25.2, E25.8, E7.9, E9.8, F11.5, F11.6, F26.17, N20.4, N24.8, N5.9, N9.8 | Garde la nomination d’un responsable : la carte s’en va (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | E10.3, E11.5, E12.6, E15.7, E19.5, E21.1, E23.9, E3.5, E3.8, E7.9, E9.8, F11.4, F11.5, F11.6, F26.17, N20.4, N24.8, N5.9, N9.8 | Descend une carte de graphique et garde le choix du compte. | `users` | tableau-de-bord.md:79 |
| Retirer | E10.3, E11.5, E12.6, E15.7, E19.5, E21.1, E23.9, E3.5, E3.8, E7.9, E9.8, F11.4, F11.5, F11.6, F26.17, N20.4, N24.8, N5.9, N9.8 | Retire une carte de graphique et garde le choix du compte. | `users` | tableau-de-bord.md:79 |
| Monter | E10.3, E11.5, E12.6, E15.7, E19.5, E21.1, E23.9, E3.5, E3.8, E7.9, E9.8, F11.4, F11.5, F11.6, F26.17, N20.4, N24.8, N5.9, N9.8 | Monte une carte de graphique et garde le choix du compte. | `users` | tableau-de-bord.md:79 |
| Confirmer (compte bancaire d’un fournisseur) | E10.3, E21.1, E23.9, E24.6, E25.2, E25.8, E3.8, N20.4, N24.8 | Confirmé par le propriétaire, le compte « À confirmer » devient le compte en cours du fournisseur, avec la double authentification. | `rib_fournisseurs` | catalogue.md:105, tableau-de-bord.md:44, comptes-et-equipe.md:100 |
| Confirmer (fin de l’exercice en cours) | E10.3, E21.1, E23.9, E24.6, E25.2, E25.8, E3.8, N20.4, N24.8 | Confirmée dans sa fenêtre, la date de fin de l’exercice en cours est notée, avec la double authentification, même sur un appareil de confiance. | `exercices`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:95, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Fermer l’accès | E25.8 | Le propriétaire ferme l’ouverture en cours : l’éditeur ne lit plus rien. | `ouvertures_editeur` | administration-de-l-editeur.md:44 |
| J’ai compris | N11.15 | Note que le rappel du régime réel est compris : la carte s’en va, le choix gardé au seul journal d’audit. | — | regime-micro-et-reel.md:29 |
| Enregistrer | N24.11 | Garde le choix des fonctions, du paiement et du nombre de factures fait avant la validation. | `fonctions_societe`, `reglages_abonnement` | abonnements-formules.md:42, abonnements-formules.md:55 |
| Refuser l’invitation | N24.14 | Confirmé avec la double authentification par le propriétaire, refuse l’invitation du cabinet. | `invitations_cabinet` | cabinets.md:47, cabinets.md:52 |
| C’est vérifié (achats saisis deux fois) | N5.9 | La fenêtre note la paire vérifiée : la carte « Achats à vérifier » ne la montre plus. | `factures_achat` | achats-et-stock.md:108, isolation-espace-de-la-societe.md:55 |
| C’est vérifié (documents émis en franchise) | E3.8 | Dit vérifiés les documents émis en franchise après sa fin : ils sortent de l’« À faire ». | `verifications_documents` | societe-et-etablissements.md:89, tva-exigible-et-regimes.md:71 |
| Vérifié après appel | E21.1, E23.9, E24.6, E25.2, E25.8, N20.4, N24.8 | Note la facture reçue vérifiée : son alerte de compte différent s’en va. | `transmissions_pdp` | facture-electronique.md:51, tableau-de-bord.md:44 |

### Sans effet

- Confirmer (carte du prorata)
- Ajouter « Stockage »
- Noter une CA3
- Corriger
- Valider
- Affecter
- Clôturer
- Importer
- Reprendre
- Répondre
- Indiquer
- Régler maintenant
- Ajouter un moyen de paiement
- Changer la carte
- Télécharger les documents
- Saisir le code
- Choisir vos fonctions
- Répondre à l’éditeur
- Je m’oppose
- Saisir
- Saisir le code du courrier recommandé
- Choisir le régime de TVA
- Ajouter un établissement
- Ajouter votre équipe
- Choisir le régime
- Choisir
- Passer au mensuel
- Attribuer
- Connecter
- Changer vos fonctions et vos options
- Prendre plus de factures
- Mettre en service

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11 | `images-module-1d/images-module-24-C11-societe-au-forfait-seul` | ATELIER LEMOINE ; Bonjour R. Lemoine ; À faire ; Établissements ; Abonnement |
| C24 | `images-module-1d/images-module-24-C24-a-faire-place-a-80` | BOULANGERIE DES QUAIS ; Bonjour E. Collin ; À faire |
| E10.3 | `images-module-1d/images-module-10-E10.3-a-faire-ca3-non-deposee`, `images-module-1d/images-module-10-E10.3-a-faire-ca3-sans-majoration`, `images-module-1d/images-module-10-E10.3-a-faire-janvier` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| E11.5 | `images-module-1d/images-module-11-E11.5-accueil-de-la-societe`, `images-module-1d/images-module-11-E11.5-accueil-de-la-societe-fin-d-annee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| E12.6 | `images-module-1d/images-module-12-E12.6-a-faire-demenagement` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| E15.7 | `images-module-1d/images-module-15-E15.7-075-administrateur`, `images-module-1d/images-module-15-E15.7-075-mon-expert-comptable`, `images-module-18/F18.9-E15.7-075-mon-cabinet` | MOBILE EXPRESS ; Bonjour L. Fontaine ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Échanges ; Vérification de la société |
| E19.5 | `images-module-1d/images-module-19-E19.5-a-faire-comptable-don` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| E21.1 | `images-module-1d/images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| E23.9 | `images-module-1d/images-module-23-E23.9-a-faire-societe` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| E24.2 | `images-module-1d/images-module-24-E24.2-societe-suspendue-par-l-editeur`, `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur`, `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire`, `images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur` | Tableau de bord ; Ce qui reste possible ; Ce qui est arrêté |
| E24.6 | `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix`, `images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement`, `images-module-1d/images-module-24-E24.6-a-faire-plateforme-a-designer`, `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension`, `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur`, `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Tableau de bord ; Télécharger vos documents ; Bonjour L. Fontaine |
| E24.8 | `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture` | Bienvenue dans PILIQI |
| E25.2 | `images-module-1d/images-module-25-E25.2-societe-mise-en-demeure`, `images-module-1d/images-module-25-E25.2-societe-suspendue-par-l-editeur-motif-proprietaire`, `images-module-1d/images-module-25-E25.2-societe-suspension-levee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Tableau de bord ; Ce qui reste possible ; Ce qui est arrêté |
| E25.3 | `images-module-1d/images-module-25-E25.3-societe-revoquee` | Tableau de bord ; Télécharger vos documents ; Vos factures de PILIQI ; Vos factures d’achat |
| E25.8 | `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur`, `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire`, `images-module-1c/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur` | MOBILE EXPRESS ; Bonjour L. Fontaine ; À faire ; À confirmer ; Factures avec un autre compte ; Bonjour S. Haddad |
| E3.5 | `images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles` | LEBRUN MOBILE ; Bonjour N. Lebrun ; À faire ; Vos premières étapes ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la soc… |
| E3.8 | `images-module-1d/images-module-03-E3.8-a-faire-franchise-documents-et-versions`, `images-module-1d/images-module-03-E3.8-a-faire-regimes-et-exercice` | LEBRUN MOBILE ; Bonjour N. Lebrun ; À faire ; Vos premières étapes ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la soc… |
| E7.9 | `images-module-1d/images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| E9.8 | `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe`, `images-module-1d/images-module-09-E9.8-a-faire-de-la-societe-non-connectee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| F11.4 | `images-module-1d/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur`, `images-module-1c/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur` | MOBILE EXPRESS ; Bonjour A. Morel ; À faire ; Chiffre d’affaires HT par mois ; Chiffre d’affaires par établissement ; Vérification de la société ; Vos établissements |
| F11.5 | `images-module-11/F11.5-valeur-negative-des-graphiques` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| F11.6 | `images-module-11/F11.6-achats-ht-du-mois` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| F24.1 | `images-module-24/F24.1-societe-suspendue-declaration-de-tva` | Tableau de bord ; Ce qui reste possible ; Ce qui est arrêté |
| F26.17 | `images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N11.11 | `images-module-11/N11.11-page-tableau-bord-societe-entrepreneur-individue`, `images-module-11/N11.11-page-tableau-bord-societe-micro-entrepreneur-sar` | ATELIER COLIN ; Bonjour P. Colin ; À faire ; ATELIER REY ; Bonjour M. Rey ; Chiffre d’affaires HT par mois ; Vérification de la société ; Vos établissements |
| N11.15 | `images-module-11/N11.15-a-faire-passage-au-reel-formule`, `images-module-11/N11.15-a-faire-plafond-du-micro`, `images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree` | ATELIER LEMOINE ; Bonjour R. Lemoine ; À faire |
| N11.16 | `images-module-11/N11.16-page-tableau-bord-menu-entrepreneur-individuel-b` | STUDIO MARCHAL ; Bonjour A. Marchal ; À faire |
| N20.4 | `images-module-20/N20.4-aucun-compte-a-verifier`, `images-module-20/N20.4-carte-apres-verifie-administrateur`, `images-module-1d/images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur`, `images-module-20/N20.4-carte-comptes-bancaires-a-verifier-proprietaire`, `images-module-1d/images-module-20-N20.4-carte-ecart-repertoire-sirene` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N24 | `images-module-24/N24-confirmation-verifie-apres-appel-alerte` | MOBILE EXPRESS ; Bonjour L. Fontaine ; À faire ; À confirmer |
| N24.11 | `images-module-1d/images-module-24-N24.11-paiement-en-cours`, `images-module-24/N24.11-premieres-etapes-micro-entrepreneur`, `images-module-24/N24.11-premieres-etapes-votre-formule`, `images-module-24/N24.11-societe-invitee-par-son-cabinet` | Bienvenue dans PILIQI ; Paiement en cours : votre courrier part dès qu’il est reçu ; Essai gratuit · il vous reste 14 jours ; Vos fonctions |
| N24.12 | `images-module-24/N24.12-a-faire-nombre-de-factures` | HOTEL DES TILLEULS ; Bonjour S. Renaud ; À faire |
| N24.14 | `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien`, `images-module-24/N24.14-faire-apres-refus-sans-entree-avec-invitation-ca` | BOULANGERIE DES QUAIS ; Bonjour E. Collin ; À faire |
| N24.8 | `images-module-24/N24.8-changement-de-prix`, `images-module-24/N24.8-plateforme-a-designer`, `images-module-24/N24.8-prelevement-rejete`, `images-module-24/N24.8-sans-moyen`, `images-module-24/N24.8-suspension-annoncee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| N25.2 | `images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire` | Cabinet Exemple ; Bonjour Claire D. ; À faire ; Vérification de la société ; Vos établissements |
| N5.9 | `images-module-05/N5.9-achats-a-verifier-cest-verifie`, `images-module-05/N5.9-achats-a-verifier-liste`, `images-module-05/N5.9-carte-achats-a-verifier` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N9.8 | `images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| S1 | `images-module-1d/images-module-2-S1-societe-suspendue` | Tableau de bord ; Ce qui reste possible ; Ce qui est arrêté |
| S2 | `images-module-1d/images-module-2-S2-societe-resiliee` | Tableau de bord ; Télécharger vos documents |
| V1 | `images-module-1d/images-module-2b-V1-premieres-etapes-v2` | Bienvenue dans PILIQI |

## Boutons qui ouvrent

- « i » (E10.3)
- « Voir les chiffres » (E10.3)
- « Voir le tableau » (E15.7)
- « Voir la liste » (E21.1) : N5.9 · Tableau de bord
- « Vérifié après appel » (E21.1) : N20.4 · Tableau de bord de la société : la carte après une facture vérifiée
- « C’est vérifié » (N20.4) : E3.8 · Bonjour
- « Masquer les chiffres » (N9.8)

## Mène à

- `acces/connexion` : « Déconnexion »
- `acces/demonstration` : « Voir la démonstration »
- `cabinet/echanges` : « Ouvrir « Mon expert-comptable » », « Ouvrir « Échanges » », « Répondre », « Voir »
- `commun/veille-et-mises-a-jour` : « Voir ce qui change »
- `editeur/recuperations` : « Je m’oppose »
- `etablissement/caisse-securisee` : « Ouvrir l’attestation »
- `etablissement/factures` : « 10 », « 2 »
- `etablissement/paiement-en-ligne` : « Ouvrir »
- `etablissement/tableau-de-bord` : « 10 », « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir », « Voir les chiffres »
- `etablissement/telecharger-les-documents` : « Télécharger les documents »
- `site-public/aide-et-contact` : « Contacter l’éditeur »
- `societe/abonnement` : « Ajouter un moyen de paiement », « Ajouter « Stockage » », « Changer la carte », « Changer vos fonctions et vos options », « Lire les conditions de l’abonnement », « Prendre plus de factures », « Régler maintenant », « S’abonner » …
- `societe/achats-et-depenses` : « Ouvrir »
- `societe/assistance` : « Fermer l’accès », « Voir l’accès »
- `societe/banque` : « Affecter », « Voir »
- `societe/cabinet-comptable` : « Cabinet Exemple », « Cabinet comptable : Cabinet Exemple », « Refuser l’invitation »
- `societe/charges` : « Corriger »
- `societe/cloture-de-l-exercice` : « Clôturer »
- `societe/comptes` : « Ajouter votre équipe », « Annuler la nomination », « Comptes », « Garder », « Voir »
- `societe/credit-de-tva-et-prorata` : « Confirmer », « Saisir », « Voir », « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? »
- `societe/declaration-ca3` : « Noter une CA3 »
- `societe/donnees-personnelles` : « Lire l’annonce », « Lire l’avis », « Ouvrir », « Ouvrir « Après votre départ » », « Voir », « Voir les factures de PILIQI », « Voir « Après votre départ » »
- `societe/ecritures` : « Valider »
- `societe/etablissements` : « Ajouter un établissement »
- `societe/facture-electronique` : « Attribuer », « Connecter », « Voir »
- `societe/fonctions-et-options` : « Changer vos fonctions et vos options »
- `societe/fournisseurs` : « Confirmer »
- `societe/identite` : « Indiquer »
- `societe/integrations` : « Connecter », « Ouvrir »
- `societe/journal-d-audit` : « Voir »
- `societe/parametres-fiscaux` : « Choisir », « Choisir le régime », « Confirmer », « Passer au mensuel », « Voir la liste », « Voir les réglages fiscaux »
- `societe/tenue-de-l-exercice` : « Importer », « Reprendre »
- `societe/tva` : « Voir »
- `societe/ventes` : « 10 », « Voir »
- `societe/verification` : « Saisir le code », « Saisir le code du courrier recommandé »

## Tables

- Aucune à elle.

## Lot

- L36, L79, L84, L29

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/versions-des-regles-fiscales`, `commun/a-faire`, `commun/lien-de-paiement`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
