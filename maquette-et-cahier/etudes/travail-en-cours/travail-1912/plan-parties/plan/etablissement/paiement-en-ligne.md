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

- « Paiement en ligne » (entrée de menu) : Menus de la maquette : propriétaire, responsable, propriétaire d’un cabinet (établissement du cabinet). Accès : propriétaire et responsable, en lecture de l’état du compte Stripe qui sert à l’établissement (vue du responsable dans la maquette) ; le compte se connecte et se coupe dans « Intégrations » de l’espace de la société (`integrations-et-paiement-en-ligne.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Encaisser | E23.6 | Enregistre le paiement de la facture avec son reçu ; le mode « Paiement en ligne » ne fait que montrer le lien. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:16`, `paiements-et-avoirs.md:19` |
| Contre-passer | E23.6 | Enregistre le paiement opposé, avec son motif ; un paiement en ligne ne se contre-passe à la main que pour un compte débranché chez Stripe. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `paiements-et-avoirs.md:53`, `integrations-et-paiement-en-ligne.md:46` |
| Envoyer par e-mail | E23.6 | Envoie la facture au client, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `emails-audit-fichiers.md:26`, `integrations-et-paiement-en-ligne.md:34` |
| Continuer vers Stripe | N23.6 | Garde l’accord sur la commission et ouvre chez Stripe la connexion du compte de l’établissement. | `connexions_stripe_en_cours` | `integrations-et-paiement-en-ligne.md:17` |

### Sans effet

- Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux
- Télécharger le PDF
- Reconnecter

## Tâches

- `paiements_en_ligne` : le passage ouvert par « Payer » (`etablissement/lien-de-paiement`) et les notifications de Stripe (`integrations-et-paiement-en-ligne.md:39`, `integrations-et-paiement-en-ligne.md:42`).
- `remboursements_signales` : la notification d’un remboursement fait chez Stripe (`integrations-et-paiement-en-ligne.md:47`).
- `versements_prestataire` : la notification d’un versement de Stripe à la banque (`integrations-et-paiement-en-ligne.md:48`).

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

<!-- RÈGLES -->
integrations-et-paiement-en-ligne.md:57
integrations-et-paiement-en-ligne.md:59
integrations-et-paiement-en-ligne.md:62
integrations-et-paiement-en-ligne.md:64
