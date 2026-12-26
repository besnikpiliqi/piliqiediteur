---
paths:
  - "app/Domain/Editeur/Facturation/**"
  - "app/Filament/Editeur/Resources/FactureEditeur*/**"
  - "tests/Feature/Editeur/Abonnements/**"
  - "tests/Browser/Editeur/Abonnements/**"
  - "**/*{FactureEditeur,FacturesEditeur,AvoirEditeur,VirementRecu}*"
  - "**/*{FactureEditeur,FacturesEditeur,AvoirEditeur,VirementRecu}*/**"
  - "app/Domain/Abonnements/**/Tarif*"
  - "database/migrations/*_create_commissions_mois_table.php"
  - "database/migrations/*_create_factures_editeur_table.php"
  - "database/migrations/*_create_lignes_facture_editeur_table.php"
  - "database/migrations/*_create_paiements_factures_editeur_table.php"
  - "database/migrations/*_create_relances_factures_editeur_table.php"
  - "database/migrations/*_create_remboursements_commissions_table.php"
  - "database/migrations/*_create_series_factures_editeur_table.php"
  - "database/migrations/*_create_tarifs_abonnement_table.php"
---

# Abonnements et factures de PILIQI

Vue du mois des abonnements, factures et avoirs de PILIQI (« Factures de PILIQI », N25.16), virement reçu noté. Tables : factures_editeur, lignes_facture_editeur, paiements_factures_editeur, series_factures_editeur, relances_factures_editeur (le reste des abonnements est dans les parties de la société). Qui lit ces factures : ADM97, dans commun/espace-de-l-editeur ; le prestataire d’encaissement de l’éditeur reste ouvert (Q24.4). Prix datés de la carte : tarifs_abonnement, table du site où seul l’éditeur ajoute un prix daté (TAB226).

## Boutons qui l’ouvrent

- « Abonnements » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Retirer ma préparation | N25.16 | Retire le geste que l’opérateur a préparé et qui attend : rien ne se fait. | `gestes_a_deux` | ADM33 |
| Préparer | N25.16 | Prépare l’avoir d’une facture de PILIQI ; à l’approbation d’un second opérateur, il est émis, diminue le reste dû ou laisse un crédit, ou constate le remboursement d’une commission. | `gestes_a_deux`, `factures_editeur`, `lignes_facture_editeur`, `series_factures_editeur`, `paiements_factures_editeur`, `remboursements_commissions` | ABO50, ABO85, ADM30 |
| Noter le virement | N25.16 | Enregistre, sans second opérateur, le virement reçu sur la facture ; une suspension pour impayé se lève au paiement du reste dû des factures échues. | `paiements_factures_editeur`, `factures_editeur`, `suspensions_societe`, `societes` | ABO85, ADM31, ADM59 |
| Noter le virement rendu | N25.16 | Enregistre, sans second opérateur, le virement par lequel l’éditeur rend l’excédent d’un virement reçu. | `paiements_factures_editeur` | ABO61, ADM31 |
| Préparer le remboursement | N25.16 | Prépare le remboursement du crédit d’un avoir ; il se fait à l’approbation d’un second opérateur. | `gestes_a_deux`, `paiements_factures_editeur`, `factures_editeur` | ABO50, ADM30 |
| Préparer la résolution | N25.8 | Prépare la résolution du contrat pour impayé ; elle se fait à l’approbation d’un second opérateur. | `gestes_a_deux`, `abonnements`, `societes` | ADM30 |

### Sans effet

- Émettre un avoir de PILIQI
- Noter un virement reçu
- Télécharger le PDF

## Tâches

- `factures_editeur`, `lignes_facture_editeur`, `series_factures_editeur` : la tâche de facturation du mois émet les factures de PILIQI.
- `paiements_factures_editeur` : la notification signée du prestataire d’encaissement note paiements et retours.
- `relances_factures_editeur` : la tâche des relances et de la suspension pour impayé.
- `commissions_mois` : écrit dans la transaction de chaque commission (`etablissement/paiement-en-ligne`) et recompté chaque nuit.
- `remboursements_commissions` : la notification de Stripe ou le rapprochement de la nuit note un remboursement.
- `tarifs_abonnement` : l’éditeur ajoute un prix daté par une migration, sans écran ; PILIQI la lit seulement.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.16 | `images-module-25/N25.16-avoir-d-une-commission-remboursee`, `images-module-25/N25.16-avoir-de-piliqi`, `images-module-25/N25.16-commissions-liste-du-mois`, `images-module-25/N25.16-commissions-refus-approbation`, `images-module-25/N25.16-commissions-totaux-du-mois`, `images-module-25/N25.16-facture-de-piliqi`, `images-module-1d/images-module-25-N25.16-rembourser-le-credit`, `images-module-25/N25.16-virement-recu`, `images-module-25/N25.16-vue-du-mois` | Avoir d’une commission remboursée ; La société ; Remboursements de commissions sans avoir ; Récapitulatif de l’avoir ; Ce que verra la société ; Émettre un avoir de PILIQI ; Avant ; Après |
| N25.8 | `images-module-1d/images-module-25-N25.8-resoudre-le-contrat-pour-impaye` | Résoudre le contrat pour impayé ; Société visée ; Ce qui fonde la résolution ; Ce qui va changer ; Avant ; Après ; Ce que verra la société |

## Boutons qui ouvrent

- « Avoir d’une commission remboursée » (N25.16) : N25.16 · Avoir d’une commission remboursée
- « Commissions » (N25.16)
- « Page suivante » (N25.16)
- « Voir la liste » (N25.16) : N25.16 · Commissions : liste d’un mois
- « Factures et avoirs » (N25.16) : N25.16 · Rembourser le crédit

## Mène à

- `editeur/a-traiter` : « Annuler », « Préparer la résolution », « Préparer le remboursement », « Retirer ma préparation »
- `editeur/connexion` : « Déconnexion »

## Tables

- `commissions_mois` : nombre et somme des commissions d'une société en un mois, écrits dans la transaction de chaque commission et recomptés chaque nuit.
- `factures_editeur` : chaque facture et chaque avoir que PILIQI émet à une société : premier mois ou année payés en s'abonnant, abonnement du mois ou de l'année, hausse en cours d'année, factures au-delà, commissions des paiements en ligne ; une pièce émise ne change plus et se corrige par un avoir.
- `lignes_facture_editeur` : lignes d'une facture ou d'un avoir de PILIQI, calculées une seule fois ; la TVA d'un taux est la somme de celles de ses lignes.
- `paiements_factures_editeur` : chaque mouvement d'une facture ou d'un avoir de PILIQI : paiement, retour d'un paiement, crédit d'un avoir, imputé ou remboursé, ou excédent d'un paiement, toujours remboursé ; un avoir s'impute d'abord, dans la transaction qui l'émet, sur ce qui reste dû de la facture qu'il corrige ; un retour ne retire jamais le paiement.
- `relances_factures_editeur` : chaque avis envoyé pour une facture de PILIQI en retard, de la première relance à la résolution du contrat, une seule fois chacun.
- `remboursements_commissions` : remboursement d'une commission que l'éditeur a fait à la main chez Stripe, vu par une notification ou par le rapprochement de la nuit, puis constaté par un avoir de PILIQI.
- `series_factures_editeur` : série de numéros des factures et avoirs de PILIQI d'une société : son code tiré au hasard et son dernier numéro.
- `tarifs_abonnement` : chaque prix public de PILIQI, daté : le forfait avec ce qu'il comprend, son plafond et sa remise à l'année, chaque option, chaque fonction et la commission d'un paiement en ligne ; une ligne vaut de sa date jusqu'à la suivante du même article.

## Lot

- L83, L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/calcul-des-ventes`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/commission-du-paiement-en-ligne`

## Règles

### Abonnements

- [ABO85] Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, dont celui d'une commission remboursée chez Stripe (voir « Commission du paiement en ligne »), la suspension par l'éditeur, la mise en demeure qui la précède et sa levée se font dans son espace par deux opérateurs, la note d'un virement reçu par un seul ; la relance, la mise en demeure et la suspension pour impayé restent l'œuvre de la tâche des relances (voir « Administration de l'éditeur ») (avoir d'une commission remboursée : décision de Claude, option recommandée, QW30-7 bis ; le reste : décision de Claude).
