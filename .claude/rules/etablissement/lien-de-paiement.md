---
paths:
  - "app/Domain/PaiementEnLigne/**/*{LienDePaiement,LienPaiement,Passage}*"
  - "app/Http/Controllers/**/*{LienDePaiement,Payer}*"
  - "resources/views/**/*{lien-de-paiement,payer}*"
  - "tests/**/*{LienDePaiement,PageDuLien,Passage}*"
  - "database/migrations/*_create_commissions_paiement_en_ligne_table.php"
  - "database/migrations/*_create_liens_paiement_table.php"
---

# Lien de paiement

Page publique du lien de paiement d’une facture : ce qu’elle montre de la facture, choix des traceurs de Stripe, passage à la page de Stripe et retour (réussi, refusé, en attente), et ses états (payée, réglée autrement, expirée, sept jours d’un devis signé hors de l’établissement, indisponible, introuvable).

## Boutons qui l’ouvrent

- « Lien de paiement » (page hors menu) : Tout visiteur qui a le lien d’une facture (`/payer/<uuid public>.<secret>`), sans compte ni session ; puis la page de Stripe et le retour de Stripe (« Intégrations et paiement en ligne »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Payer 177,06 € | N23.3 | Ouvre chez Stripe un passage au restant dû de ce moment, la commission figée, puis y mène le client. | `paiements_en_ligne` | `IPL39` |

### Sans effet

- Accepter
- Refuser
- Payer 177,06 € sur la page de Stripe

## Tâches

- `commissions_paiement_en_ligne` : la notification de Stripe qui confirme un paiement réussi par un lien (`IPL38`, `IPL42`).
- `liens_paiement` : les boutons « Créer le lien », « Créer un nouveau lien » et « Retirer le lien » de `etablissement/factures`, et la fermeture du lien quand la facture est soldée ou à son terme (`IPL35`, `IPL36`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N23.3 | `images-module-23/N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou`, `images-module-23/N23.3-page-du-prestataire`, `images-module-23/N23.3-page-publique-a-payer`, `images-module-23/N23.3-page-publique-en-attente`, `images-module-23/N23.3-page-publique-expiree`, `images-module-23/N23.3-page-publique-indisponible`, `images-module-23/N23.3-page-publique-introuvable`, `images-module-23/N23.3-page-publique-payee`, `images-module-23/N23.3-page-publique-reglee-autrement`, `images-module-23/N23.3-page-publique-sept-jours`, `images-module-23/N23.3-page-publique-traceurs-acceptes`, `images-module-23/N23.3-page-publique-traceurs-refuses` | Les traceurs de Stripe sur cette page ; À quoi ils servent ; Ce qu’ils lisent ; Les traceurs, leur nom et leur durée ; Qui en est responsable ; Vos droits ; Votre facture ; Traceurs de Stripe |
| N23.4 | `images-module-23/N23.4-retour-en-attente`, `images-module-23/N23.4-retour-refuse`, `images-module-23/N23.4-retour-reussi` | Votre facture |

## Boutons qui ouvrent

- « Politique de confidentialité de Stripe » (N23.3)
- « Réglages des témoins de Stripe » (N23.3)
- « Retour à la page de paiement » (N23.3) : N23.3 · Lien de paiement : à payer
- « En savoir plus sur ces traceurs » (N23.3) : N23.3 · Traceurs de Stripe · PILIQI
- « Revenir à la facture » (N23.4) : N23.3 · Lien de paiement : à payer

## Mène à

- `site-public/aide-et-contact` : « Aide »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `commissions_paiement_en_ligne` : commission de PILIQI sur un paiement réussi par un lien, retenue par Stripe et facturée le mois suivant ; elle reste due quoi que devienne le paiement.
- `liens_paiement` : lien public par lequel le client paie une facture en ligne, de sa création à sa fermeture ; une facture n'a qu'un lien ouvert.

## Lot

- L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/lien-de-paiement`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/commission-du-paiement-en-ligne`

## Règles

### Intégrations et paiement en ligne · Lectures permises hors portée

- [IPL61] La page publique d'un lien de paiement, avant toute portée : la ligne du lien que désigne l'uuid public qu'il porte, son secret comparé à l'empreinte, puis la seule facture désignée et ce que la page en montre ; tout refus rend la même page (décision de Claude).
- [IPL63] Le passage à la page du prestataire : la facture du lien et son restant dû, relus dans l'établissement du lien (décision de Claude).
