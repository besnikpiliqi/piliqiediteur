---
paths:
  - "app/Domain/Abonnements/**/AbonnementSociete*"
  - "app/Domain/Abonnements/**/MoyenDePaiement*"
  - "app/Domain/Abonnements/**/Impaye*"
  - "app/Domain/Abonnements/**/Resiliation*"
  - "app/Domain/Abonnements/**/Reactivation*"
  - "app/Filament/Societe/**/Abonnement*"
  - "tests/**/Abonnement*"
  - "app/Domain/Abonnements/**/PlaceDesDocuments*"
  - "tests/**/PlaceDesDocuments*"
  - "database/migrations/*_create_abonnements_table.php"
  - "database/migrations/*_create_moyens_paiement_abonnement_table.php"
  - "database/migrations/*_create_place_documents_table.php"
---

# Abonnement

Abonnement de la société : « S’abonner », qui paie le premier mois ou l’année, prend le SIREN et fait partir le courrier ; forfait et fonctions en vigueur, factures de PILIQI lues (émises par editeur/abonnements), moyen de paiement, impayé et suspension, résiliation, réactivation, changement de prix. Place des documents déposés (place_documents, une ligne par société, tenue par l’action de dépôt que les autres parties appellent).

## Boutons qui l’ouvrent

- « Abonnement » (entrée de menu) : Propriétaire ; administrateur de tous les établissements en lecture
- « Abonnement (menu de l’espace du cabinet) » (entrée de menu) : Propriétaire du cabinet
- « Changer le moyen de paiement (carte de l’« À faire » de l’accueil du cabinet) » (page hors menu) : Propriétaire du cabinet
- « S’abonner (premières étapes et page « Votre essai gratuit est terminé ») » (page hors menu) : Propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Payer 51,60 € et recevoir le courrier | N24.11 | Avec la case des conditions de l’abonnement, paie le premier mois ou l’année par carte ou prélèvement ; le paiement réussi émet sa facture, prend le SIREN, met fin à l’essai et fait partir le courrier et son code ; refusé, il ne prend ni n’envoie rien. | `societes`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `series_factures_editeur`, `moyens_paiement_abonnement`, `fonctions_societe`, `reglages_abonnement`, `users`, `verifications_societe`, `codes_confirmation`, `echanges_interfaces` | inscription-et-verification.md:25, inscription-et-verification.md:83, inscription-et-verification.md:89, inscription-et-verification.md:91, inscription-et-verification.md:92, abonnements.md:23 |
| Payer 51,60 € | N24.11 | Le même geste quand aucune adresse n’est lisible : aucun courrier ne part, l’éditeur est prévenu et le dépôt de pièces s’ouvre dans « Vérification ». | `societes`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `series_factures_editeur`, `moyens_paiement_abonnement`, `fonctions_societe`, `reglages_abonnement`, `users`, `verifications_societe`, `echanges_interfaces` | inscription-et-verification.md:28, inscription-et-verification.md:83 |
| Enregistrer | N24.11 | Garde le choix des fonctions, du paiement et du nombre de factures fait avant la validation (action de `societe/tableau-de-bord`). | `fonctions_societe`, `reglages_abonnement` | abonnements-formules.md:42, abonnements-formules.md:55 |
| Confirmer | E24.4 | Bouton de la page du fond : le propriétaire confirme le compte à confirmer d’un fournisseur, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | catalogue.md:105, comptes-et-equipe.md:100 |
| Annuler la nomination | E24.4 | Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | E24.4 | Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | E24.4 | Bouton de la page du fond : descend une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | E24.4, N24.3 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | E24.4 | Bouton de la page du fond : monte une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Accepter et continuer | E24.9 | Garde sur le compte la version des conditions générales acceptée et son instant (action de `commun/conditions-generales`). | `users` | comptes-et-equipe.md:23, comptes-et-equipe.md:24 |
| Revenir au paiement chaque mois | N24.1, N24.10, N24.13, N24.4 | Dans sa fenêtre, avec la double authentification, note le retour au paiement chaque mois, qui prend effet à la fin de l’année payée. | `reglages_abonnement` | abonnements-formules.md:49, abonnements.md:64 |
| Annuler ce changement | N24.1 | Annule la baisse ou le retrait à venir avant sa date, par le propriétaire seul, avec la double authentification, jamais depuis un poste reconnu. | `fonctions_societe`, `reglages_abonnement` | abonnements-formules.md:42, abonnements.md:64, comptes-et-equipe.md:101 |
| Annuler la résiliation | N24.1 | Annule la résiliation à venir avant sa date, par le propriétaire seul, avec la double authentification, jamais depuis un poste reconnu. | `abonnements` | abonnements.md:64, abonnements.md:78, comptes-et-equipe.md:101 |
| Résilier (société) | N24.4 | Avec le nom retapé et la double authentification, note la fin de l’abonnement au jour choisi. | `abonnements` | abonnements.md:64, abonnements.md:78 |
| Quitter PILIQI | N24.1 | La fenêtre, avec le nom retapé et la double authentification, note le départ du cabinet à la fin du jour choisi. | `abonnements` | cabinets-suite.md:47, cabinets-suite.md:48 |
| Enregistrer le changement | N24.10 | Avec la double authentification, note les fonctions et le nombre de factures choisis (action de `societe/fonctions-et-options`). | `fonctions_societe`, `reglages_abonnement` | abonnements-formules.md:42, abonnements-formules.md:43 |
| Passer à l’année | N24.13 | Avec la double authentification, note le paiement à l’année, qui prend effet le 1er du mois suivant. | `reglages_abonnement` | abonnements-formules.md:49, abonnements.md:64 |
| Continuer sur la page de Prestataire d’encaissement (fictif) | N24.3 | Avec la double authentification, mène à la page du prestataire : un nouveau moyen de paiement attend sa notification signée, et un règlement se note à la sienne. | `moyens_paiement_abonnement`, `echanges_interfaces` | abonnements.md:59, abonnements.md:61, abonnements.md:62, abonnements.md:64 |
| Confirmer la résiliation | N24.4 | Avec le nom retapé et la double authentification, note la fin de l’abonnement payé à l’année, à la fin de l’année ou au jour choisi. | `abonnements` | abonnements.md:64, abonnements.md:78 |
| Réactiver | N24.5 | Avec la double authentification, reprend l’abonnement le jour même, payé chaque mois, aux prix en vigueur. | `abonnements`, `fonctions_societe`, `reglages_abonnement`, `societes`, `periodes_activite` | abonnements.md:64, abonnements.md:81 |
| Annuler le départ | N24.1 | Annule le départ du cabinet avant sa date d’effet : les liens continuent, et chaque client lié est prévenu. | `abonnements` | cabinets-suite.md:52 |
| Retirer le moyen de paiement | N24.3 | La fenêtre, avec la double authentification, retire le moyen de paiement chez le prestataire. | `moyens_paiement_abonnement`, `echanges_interfaces` | abonnements.md:59, abonnements.md:64 |

### Sans effet

- Saisir le code du courrier
- Télécharger les documents
- Réactiver l’abonnement
- Corriger
- Résilier l’abonnement
- Télécharger (PDF)
- Se connecter
- Corriger, archiver, conserver
- Ajouter « Stockage »
- Régler maintenant
- Changer la carte
- Ajouter un moyen de paiement
- Prendre plus de factures
- Changer vos fonctions et vos options
- Changer
- Passer à l’année : 15 % de moins
- Changer votre formule et vos options
- Télécharger le PDF

## Tâches

- `place_documents` : la ligne naît avec la société ; chaque dépôt qui compte l’augmente et le retrait d’un fichier la diminue ; la vérification de chaque nuit, et l’ajout ou le retrait de « Stockage », la recomptent. (place-des-documents.md:13, vitesse-et-tables-de-totaux.md:97)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E24.3 | `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation` | Tableau de bord ; Télécharger vos documents ; Vos factures de PILIQI ; Vos factures d’achat |
| E24.4 | `images-module-1d/images-module-24-E24.4-menu-societe-abonnement` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| E24.9 | `images-module-1d/images-module-24-E24.9-conditions-changent-prix`, `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement` | Les conditions générales changent ; Conditions générales d’utilisation ; Les étapes du contrat ; Les comptes de l’équipe ; Les données ; L’abonnement ; Les versions |
| EM24.1 | `images-module-24/EM24.1-email-votre-facture-carte`, `images-module-24/EM24.1-email-votre-facture-prelevement` |  |
| EM24.10 | `images-module-24/EM24.10-email-rappel-designer-plateforme`, `images-module-24/EM24.10-email-resiliation-de-votre-abonnement` |  |
| EM24.11 | `images-module-24/EM24.11-email-le-prix-change` |  |
| EM24.12 | `images-module-24/EM24.12-email-alerte-moyen-de-paiement-change` |  |
| EM24.16 | `images-module-24/EM24.16-email-annee-qui-se-renouvelle` |  |
| EM24.17 | `images-module-24/EM24.17-email-place-des-documents-a-80` |  |
| EM24.18 | `images-module-24/EM24.18-email-place-des-documents-pleine` |  |
| EM24.2 | `images-module-24/EM24.2-email-paiement-refuse` |  |
| EM24.3 | `images-module-24/EM24.3-email-facture-en-retard` |  |
| EM24.4 | `images-module-24/EM24.4-email-rappel-facture`, `images-module-24/EM24.4-email-rappel-facture-carte` |  |
| EM24.5 | `images-module-24/EM24.5-email-mise-en-demeure`, `images-module-24/EM24.5-email-mise-en-demeure-resolution` |  |
| EM24.6 | `images-module-24/EM24.6-email-societe-suspendue-pour-impaye` |  |
| EM24.7 | `images-module-24/EM24.7-email-societe-de-nouveau-active` |  |
| EM24.8 | `images-module-24/EM24.8-email-carte-expire-bientot` |  |
| EM24.9 | `images-module-24/EM24.9-email-mandat-n-est-plus-valable` |  |
| N24.1 | `images-module-24/N24.1-abonnement-a-l-annee`, `images-module-24/N24.1-abonnement-actif`, `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle`, `images-module-24/N24.1-abonnement-au-dela-du-nombre`, `images-module-24/N24.1-abonnement-baisse-a-venir`, `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet`, `images-module-24/N24.1-abonnement-carte-expire`, `images-module-1d/images-module-24-N24.1-abonnement-compte-sans-acces`, `images-module-24/N24.1-abonnement-en-retard`, `images-module-24/N24.1-abonnement-fonction-ajoutee`, `images-module-24/N24.1-abonnement-forfait-seul`, `images-module-24/N24.1-abonnement-mandat-revoque`, `images-module-24/N24.1-abonnement-nombre-de-factures-proche`, `images-module-24/N24.1-abonnement-paiement-echoue`, `images-module-24/N24.1-abonnement-place-a-80`, `images-module-24/N24.1-abonnement-place-au-dela`, `images-module-24/N24.1-abonnement-poste-reconnu`, `images-module-24/N24.1-abonnement-prix-annonce`, `images-module-24/N24.1-abonnement-resiliation-a-venir`, `images-module-24/N24.1-abonnement-resiliee`, `images-module-24/N24.1-abonnement-suspendue-par-l-editeur`, `images-module-24/N24.1-abonnement-suspendue-pour-impaye`, `images-module-24/N24.1-abonnement-suspension-annoncee`, `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur`, `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple`, `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres`, `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple`, `images-module-1c/images-module-24-N24.1-abonnement-compte-sans-acces`, `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur` | Abonnement ; Votre abonnement ; Place des documents déposés ; Votre année ; Moyen de paiement ; Prochaine facture ; Votre contrat ; Ce mois-ci |
| N24.10 | `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee` | Abonnement ; Votre abonnement ; Votre année ; Moyen de paiement ; Prochaine facture ; Votre contrat |
| N24.11 | `images-module-1d/images-module-24-N24.11-s-abonner`, `images-module-1d/images-module-24-N24.11-s-abonner-adresse-introuvable`, `images-module-1d/images-module-24-N24.11-s-abonner-paiement-refuse`, `images-module-1d/images-module-24-N24.11-s-abonner-siren-deja-pris` | Bienvenue dans PILIQI ; Essai gratuit · il vous reste 14 jours ; Vos fonctions |
| N24.13 | `images-module-24/N24.13-passer-a-l-annee-fenetre`, `images-module-24/N24.13-revenir-au-mois-fenetre` | Abonnement ; Votre abonnement ; Ce mois-ci ; Moyen de paiement ; Prochaine facture ; Votre contrat ; Votre année |
| N24.2 | `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du`, `images-module-24/N24.2-factures-de-piliqi-vide` | Factures de PILIQI ; Factures et avoirs de PILIQI |
| N24.3 | `images-module-24/N24.3-fenetre-carte`, `images-module-24/N24.3-fenetre-code-incorrect`, `images-module-24/N24.3-fenetre-prelevement-sepa`, `images-module-1d/images-module-24-N24.3-fenetre-retirer-le-moyen-de-paiement`, `images-module-24/N24.3-regler-maintenant-choix`, `images-module-24/N24.3-regler-maintenant-rien-a-payer`, `images-module-24/N24.3-regler-maintenant-virement` | Abonnement ; Votre abonnement ; Ce mois-ci ; Place des documents déposés ; Moyen de paiement ; Prochaine facture ; Votre contrat |
| N24.4 | `images-module-24/N24.4-resilier-a-l-annee`, `images-module-24/N24.4-resilier-date-future`, `images-module-24/N24.4-resilier-fenetre`, `images-module-24/N24.4-resilier-refus-code`, `images-module-24/N24.4-resilier-refus-nom`, `images-module-24/N24.4-resilier-refus-poste-reconnu` | Abonnement ; Votre abonnement ; Votre année ; Moyen de paiement ; Prochaine facture ; Votre contrat ; Ce mois-ci |
| N24.5 | `images-module-24/N24.5-reactiver-fenetre`, `images-module-24/N24.5-reactiver-refus-societe-effacee`, `images-module-24/N24.5-reactiver-refus-societe-revoquee` | Abonnement ; Votre abonnement ; Ce mois-ci ; Moyen de paiement ; Prochaine facture ; Votre contrat |
| N24.6 | `images-module-24/N24.6-avoir-d-une-commission-remboursee`, `images-module-24/N24.6-avoir-de-piliqi`, `images-module-24/N24.6-facture-complementaire-des-commissions`, `images-module-24/N24.6-facture-de-l-annee`, `images-module-24/N24.6-facture-de-piliqi-deux-territoires`, `images-module-24/N24.6-facture-des-commissions`, `images-module-24/N24.6-facture-factures-au-dela`, `images-module-24/N24.6-facture-hausse-en-cours-d-annee` | Factures de PILIQI ; Factures et avoirs de PILIQI |
| N24.9 | `images-module-24/N24.9-apercu-pdf-version-conditions-generales`, `images-module-24/N24.9-enregistrement-en-cours`, `images-module-24/N24.9-moyen-enregistre`, `images-module-24/N24.9-moyen-refuse`, `images-module-24/N24.9-paiement-en-cours-de-confirmation`, `images-module-24/N24.9-rien-enregistre` | Conditions générales d’utilisation ; Les étapes du contrat ; Les comptes de l’équipe ; Les données ; L’abonnement ; Les versions ; Enregistrement en cours… ; Moyen de paiement |
| W30 | `images-module-1d/images-module-24-W30-alerte-fin-de-stockage`, `images-module-1d/images-module-24-W30-alerte-place-pleine-envoi-du-comptable` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; BOULANGERIE DES QUAIS ; Bonjour E. Collin |

## Boutons qui ouvrent

- « i » (E24.4)
- « Lire la nouvelle version » (E24.9) : E24.9 · Conditions générales : la partie « Abonnement »
- « Versions précédentes » (E24.9)
- « Inscription » (E24.9)
- « Comptes » (E24.9)
- « Données » (E24.9)
- « Abonnement » (E24.9)
- « Versions » (E24.9)
- « Avant la validation » (E24.9)
- « Le code saisi par une autre personne, la clôture sans code » (E24.9)
- « PDF » (E24.9) : N24.9 · Aperçu du PDF des conditions générales · PILIQI
- « Vos factures » (EM24.1) : N24.2 · Factures de PILIQI : avec factures, avoir et reste dû
- « Voir mon abonnement » (EM24.11) : N24.1 · Abonnement : changement de prix annoncé
- « Ouvrir « Abonnement » » (EM24.12) : N24.1 · Abonnement : actif
- « En savoir plus : Paiement par lien » (N24.1)
- « Factures de PILIQI » (N24.1) : N24.2 · Factures de PILIQI : avec factures, avoir et reste dû
- « Voir les factures de PILIQI » (N24.1) : N24.2 · Factures de PILIQI : avec factures, avoir et reste dû
- « Toutes » (N24.1)
- « Avoirs » (N24.1)
- « S’abonner » (N24.11)
- « Lire les conditions de l’abonnement » (N24.11) : E24.9 · Conditions générales : la partie « Abonnement »
- « À payer » (N24.2)
- « Revenir à l’abonnement » (N24.9) : N24.1 · Abonnement : actif
- « Revenir aux factures de PILIQI » (N24.9) : N24.2 · Factures de PILIQI : avec factures, avoir et reste dû

## Mène à

- `acces/connexion` : « P PILIQI »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… »
- `etablissement/telecharger-les-documents` : « Télécharger les documents »
- `site-public/aide-et-contact` : « Contacter l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Télécharger (PDF) », « Version acceptée (PDF) »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « Corriger »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/donnees-personnelles` : « Lire l’annonce », « Lire l’avis », « Ouvrir », « Ouvrir « Après votre départ » », « Voir », « Voir « Après votre départ » »
- `societe/fonctions-et-options` : « Changer vos fonctions et vos options », « Prendre plus de factures »
- `societe/fournisseurs` : « Confirmer »
- `societe/tableau-de-bord` : « Annuler », « Enregistrer », « Fermer », « Ouvrir PILIQI », « Payer 51,60 € et recevoir le courrier », « Plus tard », « Voir la liste », « Voir les chiffres »
- `societe/ventes` : « 10 »
- `societe/verification` : « Payer 51,60 € », « Saisir le code du courrier »

## Tables

- `abonnements` : abonnement d'une société, de sa validation à sa fin ; une réactivation en ouvre un autre ; celui d'un cabinet n'a ni prix ni moyen de paiement et porte ses factures des commissions.
- `moyens_paiement_abonnement` : mandat de prélèvement ou carte que le propriétaire enregistre sur la page du prestataire pour payer les factures de PILIQI ; ni IBAN ni numéro de carte ne se garde.
- `place_documents` : place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de la base, qui ajoutent un envoi, retirent un fichier effacé ou réévaluent les seuils.

## Lot

- L83, L11, L90

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/cabinets-et-liens`, `commun/a-faire`, `commun/double-authentification`, `commun/conditions-generales`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/commission-du-paiement-en-ligne`

## Règles

<!-- RÈGLES -->
abonnements.md:15
abonnements.md:19
abonnements.md:20
abonnements.md:22
abonnements.md:23
abonnements.md:24
abonnements.md:25
abonnements.md:26
abonnements.md:27
abonnements.md:28
abonnements.md:29
abonnements.md:30
abonnements.md:31
abonnements.md:32
abonnements.md:33
abonnements.md:34
abonnements.md:35
abonnements.md:36
abonnements.md:37
abonnements.md:38
abonnements.md:39
abonnements.md:41
abonnements.md:42
abonnements.md:43
abonnements.md:44
abonnements.md:45
abonnements.md:46
abonnements.md:47
abonnements.md:48
abonnements.md:49
abonnements.md:50
abonnements.md:51
abonnements.md:52
abonnements.md:53
abonnements.md:54
abonnements.md:55
abonnements.md:57
abonnements.md:58
abonnements.md:59
abonnements.md:60
abonnements.md:61
abonnements.md:62
abonnements.md:63
abonnements.md:64
abonnements.md:65
abonnements.md:67
abonnements.md:68
abonnements.md:69
abonnements.md:70
abonnements.md:71
abonnements.md:72
abonnements.md:73
abonnements.md:74
abonnements.md:75
abonnements.md:77
abonnements.md:78
abonnements.md:79
abonnements.md:80
abonnements.md:81
abonnements.md:82
abonnements.md:83
abonnements.md:87
abonnements.md:89
abonnements.md:91
abonnements.md:92
abonnements.md:93
abonnements.md:94
abonnements.md:96
abonnements.md:98
lois-a-relire.md:178
lois-a-relire.md:180
lois-a-relire.md:181
lois-a-relire.md:182
lois-a-relire.md:183
place-des-documents.md:22
