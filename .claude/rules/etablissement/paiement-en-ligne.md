---
paths:
  - "app/Integrations/PaiementEnLigne/**"
  - "app/Domain/PaiementEnLigne/**"
  - "app/Http/Controllers/PaiementEnLigne/**"
  - "app/Filament/App/**/*PaiementEnLigne*"
  - "tests/**/*PaiementEnLigne*"
  - "database/migrations/*_create_paiements_en_ligne_table.php"
  - "database/migrations/*_create_remboursements_signales_table.php"
  - "database/migrations/*_create_versements_prestataire_table.php"
---

# Paiement en ligne

Page « Paiement en ligne » de l’établissement : état du compte Stripe qui sert à l’établissement (compte de la société ou compte propre), paiements en ligne reçus, contestations, remboursements signalés et versements du prestataire, notifications de Stripe et leurs e-mails aux comptes de la société. Les règles du paiement d’une facture par un lien, que suivent aussi la page publique du lien, les factures, les paiements et les avoirs, sont dans `commun/lien-de-paiement`.

## Boutons qui l’ouvrent

- « Paiement en ligne » (entrée de menu) : Menus de la maquette : propriétaire, responsable, propriétaire d’un cabinet (établissement du cabinet). Accès : propriétaire et responsable, en lecture de l’état du compte Stripe qui sert à l’établissement (vue du responsable dans la maquette) ; le compte se connecte et se coupe dans « Intégrations » de l’espace de la société (« Intégrations et paiement en ligne »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Encaisser | E23.6 | Enregistre le paiement de la facture avec son reçu ; le mode « Paiement en ligne » ne fait que montrer le lien. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `PAI16`, `PAI19` |
| Contre-passer | E23.6 | Enregistre le paiement opposé, avec son motif ; un paiement en ligne ne se contre-passe à la main que pour un compte débranché chez Stripe. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `PAI53`, `IPL46` |
| Envoyer par e-mail | E23.6 | Envoie la facture au client, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `EAF26`, `IPL34` |
| Continuer vers Stripe | N23.6 | Garde l’accord sur la commission et ouvre chez Stripe la connexion du compte de l’établissement. | `connexions_stripe_en_cours` | `IPL17` |

### Sans effet

- Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux
- Télécharger le PDF
- Reconnecter

## Tâches

- `paiements_en_ligne` : le passage ouvert par « Payer » (`etablissement/lien-de-paiement`) et les notifications de Stripe (`IPL39`, `IPL42`).
- `remboursements_signales` : la notification d’un remboursement fait chez Stripe (`IPL47`).
- `versements_prestataire` : la notification d’un versement de Stripe à la banque (`IPL48`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E23.6 | `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Envois ; Transmission électronique |
| EM23.1 | `images-module-23/EM23.1-email-paiement-en-ligne-conteste` |  |
| EM23.2 | `images-module-23/EM23.2-email-compte-a-reconnecter` |  |
| EM23.3 | `images-module-23/EM23.3-email-alerte-de-securite-branche`, `images-module-23/EM23.3-email-alerte-de-securite-coupe`, `images-module-23/EM23.3-email-alerte-de-securite-debranche` |  |
| N23.1 | `images-module-1d/images-module-23-N23.1-compte-a-reconnecter`, `images-module-1d/images-module-23-N23.1-compte-branche`, `images-module-23/N23.1-compte-branche-cayenne`, `images-module-23/N23.1-compte-branche-sans-commission`, `images-module-1d/images-module-23-N23.1-compte-coupe`, `images-module-1d/images-module-23-N23.1-compte-coupe-d-office`, `images-module-23/N23.1-compte-debranche`, `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification`, `images-module-1d/images-module-23-N23.1-compte-en-erreur`, `images-module-1d/images-module-23-N23.1-compte-non-branche`, `images-module-23/N23.1-compte-vue-du-responsable` | Paiement en ligne ; Compte chez Stripe |
| N23.6 | `images-module-23/N23.6-fenetre-brancher-case-cochee` | Paiement en ligne ; Compte chez Stripe |
| N23.7 | `images-module-1d/images-module-23-N23.7-page-non-ouverte-a-votre-compte` | Paiement en ligne |
| N23.9 | `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe` | Paiement en ligne ; Compte chez Stripe |

## Boutons qui ouvrent

- « Compte » (N23.6)
- « Notifications » (N23.6)
- « Versements » (N23.6)

## Mène à

- `etablissement/avoirs` : « Avoir »
- `etablissement/factures` : « Encaisser », « Factures », « Ouvrir la facture », « Télécharger le PDF »
- `etablissement/paiements` : « Contre-passer »
- `societe/integrations` : « Ouvrir Intégrations », « Ouvrir « Intégrations » », « Reconnecter »

## Tables

- `paiements_en_ligne` : passage d'un client sur la page de paiement de Stripe depuis un lien, avec ce qui s'y est payé, sa contestation et le versement qui le porte.
- `remboursements_signales` : remboursement que la société a fait chez Stripe d'un paiement en ligne, signalé à PILIQI, qui prépare sa note sans rien enregistrer d'autre.
- `versements_prestataire` : versement de Stripe à la banque de la société, avec ce qu'il porte, jusqu'à son rapprochement d'une opération de banque ; la ligne porte l'établissement quand le compte Stripe est le sien.

## Lot

- L82, L22

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/lien-de-paiement`, `commun/double-authentification`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/commission-du-paiement-en-ligne`

## Règles

### Intégrations et paiement en ligne · [IPL57] Lectures permises hors portée

[IPL59] Ces lectures font partie des seules lectures permises hors de l'établissement ou de la société courants ; elles se lisent avec « Isolation des sociétés et des établissements, lectures permises hors portée », « Isolation, suite : lectures permises dans l'espace de la société » et « Isolation : lectures permises aux cabinets et entre cabinets et sociétés », chacune explicite, filtrée, limitée aux champs nommés et testée.
- [IPL62] La réception des notifications de Stripe, à la seule adresse de la plateforme : la signature vérifiée par le secret de la plateforme avant toute autre lecture ; puis, dans tout le logiciel, la seule ligne du compte connecté que nomme `account`, lue sur l'unicité de son identifiant (société, établissement pour le compte propre d'un établissement, état) ; puis le seul passage ou paiement que nomme la notification, par sa référence, dans cette société et, pour le compte propre d'un établissement, dans cet établissement ; le travail se fait depuis le contexte de son établissement ; un objet qui n'est pas de cette société, ou pas de cet établissement pour le compte propre d'un établissement, est ignoré, sans réponse qui le dise (décision de Claude, option recommandée).
- [IPL64] Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes, débranchement chez Stripe d'un compte coupé au terme de ses quinze mois, effacements, et, pour la commission de PILIQI, passages ouverts qui expirent à la date d'un nouveau prix, rapprochement de chaque nuit, qui lit chez Stripe les commissions et les événements `application_fee.refunded` de la plateforme puis, sur le compte connecté que chaque commission nomme, son paiement et, à défaut de commission, la session de ce paiement), qui lisent dans tout le logiciel l'identifiant, la société et l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle et par l'établissement (tâches de la commission : décision de Claude, option recommandée ; le reste : décision de Claude).
