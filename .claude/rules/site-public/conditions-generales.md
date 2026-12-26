---
paths:
  - "resources/views/site-public/conditions-generales*"
  - "tests/Browser/SitePublic/ConditionsGenerales*"
---

# Conditions générales d’utilisation

Texte des conditions générales (N11) et aperçu du PDF de chaque version (N24.9, N2b) ; partie « Abonnement » des conditions (AFO53). Versions et acceptations : commun/conditions-generales (CEQ21-25).

## Boutons qui l’ouvrent

- « Conditions générales » (page publique) : visiteur, propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet (menu du compte, Informations légales)
- « Télécharger (PDF) d’une version des conditions générales » (page hors menu) : visiteur, propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Accepter et continuer | N24.9 | Bouton de la page du fond : note la version des conditions générales acceptée et son instant sur le compte (action de `commun/conditions-generales`). | `users` | CEQ23, CEQ24 |

### Sans effet

- Se connecter
- Télécharger (PDF)
- Corriger, archiver, conserver
- Résilier l’abonnement
- Inscrire ma société

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11 | `images-module-2b/N11-conditions-generales` | Conditions générales d’utilisation ; Les étapes du contrat ; Corriger, archiver, conserver ; Avant la validation ; Le code saisi par une autre personne, la clôture sans code ; L’abonnement ; Le forfa… |
| N24.9 | `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20`, `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales` | Les conditions générales changent |
| N2b | `images-module-2b/N2b-apercu-pdf-version-conditions-generales` | Conditions générales d’utilisation ; Les étapes du contrat ; Les comptes de l’équipe ; Les données ; Les versions |

## Boutons qui ouvrent

- « Aller au contenu » (N11)
- « Menu » (N11)
- « Les étapes du contrat » (N11)
- « L’abonnement » (N11)
- « Les comptes de l’équipe » (N11)
- « Les données » (N11)
- « Après une panne » (N11)
- « Votre compte Stripe » (N11)
- « Les versions » (N11)
- « Conditions générales » (N11) : N11 · Conditions générales d’utilisation
- « Lire la nouvelle version » (N24.9) : N11 · Conditions générales d’utilisation
- « Version acceptée (PDF) » (N24.9) : N24.9 · Aperçu du PDF des conditions générales du 01/09/2027 · PILIQI
- « Versions précédentes » (N2b)
- « Inscription » (N2b)
- « Comptes » (N2b)
- « Données » (N2b)
- « Versions » (N2b)
- « Avant la validation » (N2b)
- « Le code saisi par une autre personne, la clôture sans code » (N2b)
- « PDF » (N2b) : N2b · Aperçu du PDF des conditions générales du 15/03/2027 · PILIQI
- « Conditions générales d’utilisation » (N2b) : N11 · Conditions générales d’utilisation

## Mène à

- `acces/connexion` : « P PILIQI », « PPILIQI », « Se connecter »
- `acces/inscription` : « Inscrire ma société »
- `site-public/aide-et-contact` : « Aide », « Aide et contact »
- `site-public/cookies-et-traceurs` : « Cookies et traceurs », « « Cookies et traceurs » »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/abonnement` : « Fermer », « Résilier l’abonnement »
- `societe/tableau-de-bord` : « Plus tard »

## Tables

- Aucune à elle.

## Lot

- L110, L83, L09

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`, `commun/conditions-generales`

## Règles

### Abonnements, forfait et fonctions

- [AFO53] Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, la place comprise des documents déposés, le refus d'un dépôt de la société qui la dépasserait, jamais d'un dépôt de son cabinet lié ou de son expert-comptable déclaré, et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, le premier paiement non remboursé quand le code du courrier n'est pas saisi, la date d'effet de chaque ajout, retrait et résiliation, la commission de chaque paiement en ligne, son prix TTC, le même dans tous les territoires, TVA comprise, retenu par Stripe sur le paiement, en plus des frais de Stripe, sa facture du mois, déjà payée, et qu'elle reste due sur un paiement remboursé ou contesté, et, pour un cabinet d'expertise comptable, PILIQI gratuit, sans condition ni limite de membres ni de place, hors cette commission, ce qu'il dépose chez un client comptant dans la place de ce client, hors ce qui ne compte jamais, sans jamais s'y refuser, sans jamais écrire que l'Ordre a validé cette gratuité ; tous les prix s'affichent hors taxes, hors celui de la commission de chaque paiement en ligne, dit TTC, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée ; commission TTC : décision de l'éditeur ; son exception à « tous les prix s'affichent hors taxes » : décision de Claude, option recommandée).
