# Étude des fonctions des logiciels comparables

Décision de l'éditeur du 14/12/2026 (`nouveau-piliqi.md`) : comparer les fonctions de PILIQI à celles des logiciels vendus en France, pas leurs sites. Pages publiques lues le 14/12/2026. Aucun compte, aucun essai, aucun formulaire.

Ce fichier donne les logiciels lus, les tableaux des fonctions par famille, une fiche par fonction qui manque à PILIQI ou qu'il a moins bien, puis ce que PILIQI fait mieux. Les propositions sont dans `propositions.md` ; les idées de site, dans `idees-site.md`.

## 1. Comment lire les tableaux

- Une ligne par logiciel, PILIQI en premier ; une colonne par fonction, son code renvoyant à la liste sous le tableau.
- Une case vaut « oui », « non », « en partie » ou « ? ». La lettre entre parenthèses renvoie à la page lue du logiciel (section 2). Ce qu'un site dit de lui-même se note tel quel, sans vérification.
- « ? » : les pages lues n'en disent rien. Ce n'est pas un « non » : une page de présentation ne dit pas tout.
- PILIQI : ce que disent ses règles (`.claude/rules/`), avec la ligne citée sous le tableau. « non, écartée » : une règle l'exclut. « soumise » : service extérieur soumis à l'éditeur, absent tant qu'il ne l'a pas accepté. « deux règles » : deux règles se contredisent.
- Le détail de chaque logiciel (ce que dit la page, case par case) est dans `sources/`.

## 2. Les logiciels lus (24)

| Logiciel | Famille | Pages lues | Cases remplies | Détail |
|---|---|---|---|---|
| Square | Caisse et commerce | (a) https://squareup.com/fr/fr/point-of-sale ; (b) https://squareup.com/fr/fr/point-of-sale/retail | 27 | `sources/square.md` |
| Shopify POS | Caisse et commerce | (a) https://www.shopify.com/fr/pdv | 13 | `sources/shopify-pos.md` |
| SumUp | Caisse et commerce | (a) https://www.sumup.com/fr-fr/caisse-enregistreuse/ | 9 | `sources/sumup.md` |
| PayPal POS (ex-Zettle) | Caisse et commerce | (a) https://www.zettle.com/fr ; (b) https://www.zettle.com/fr/caisse-enregistreuse | 7 | `sources/paypal-pos-ex-zettle.md` |
| Lightspeed | Caisse et commerce | (a) https://www.lightspeedhq.com/fr/ | 10 | `sources/lightspeed.md` |
| Hiboutik | Caisse et commerce | (a) https://www.hiboutik.com/fr/ ; (b) https://www.hiboutik.com/fr/fonctionnalites/ | 25 | `sources/hiboutik.md` |
| Tactill | Caisse et commerce | (a) https://www.tactill.com/ ; (b) https://www.tactill.com/logiciel-caisse/ | 16 | `sources/tactill.md` |
| Zelty | Caisse et commerce | (a) https://www.zelty.fr/ | 12 | `sources/zelty.md` |
| L'Addition | Caisse et commerce | (a) https://www.laddition.com/ ; (b) https://www.laddition.com/fr/fonctionnalites-caisse-enregistreuse | 14 | `sources/l-addition.md` |
| Axonaut | Facturation, gestion commerciale et stock | (a) https://axonaut.com/fonctionnalites | 33 | `sources/axonaut.md` |
| Sellsy | Facturation, gestion commerciale et stock | (a) https://go.sellsy.com/tarifs | 31 | `sources/sellsy.md` |
| Odoo | Facturation, gestion commerciale et stock | (a) https://www.odoo.com/fr_FR/app/invoicing-features ; (b) https://www.odoo.com/fr_FR/app/point-of-sale-features | 22 | `sources/odoo.md` |
| Henrri | Facturation, gestion commerciale et stock | (a) https://www.henrri.com/fonctionnalites/ | 17 | `sources/henrri.md` |
| Abby | Facturation, gestion commerciale et stock | (a) https://www.abby.fr/ | 17 | `sources/abby.md` |
| Evoliz | Facturation, gestion commerciale et stock | (a) https://www.evoliz.com/ | 18 | `sources/evoliz.md` |
| EBP | Facturation, gestion commerciale et stock | (a) https://www.ebp.com/ ; (b) https://www.ebp.com/logiciel-facturation/ ; (c) https://www.ebp.com/logiciel-comptabilite/ | 27 | `sources/ebp.md` |
| Pennylane | Comptabilité et cabinets | (a) https://www.pennylane.com/fr/ ; (b) https://www.pennylane.com/fr/expert-comptable | 18 | `sources/pennylane.md` |
| Tiime | Comptabilité et cabinets | (a) https://www.tiime.fr/ | 18 | `sources/tiime.md` |
| Indy | Comptabilité et cabinets | (a) https://www.indy.fr/ ; (b) https://www.indy.fr/declaration/ | 15 | `sources/indy.md` |
| Inqom | Comptabilité et cabinets | (a) https://www.inqom.com/ ; (b) https://www.inqom.com/expert/ | 14 | `sources/inqom.md` |
| ACD | Comptabilité et cabinets | (a) https://www.acd-groupe.fr/ | 8 | `sources/acd.md` |
| Dougs | Comptabilité et cabinets | (a) https://www.dougs.fr/ | 14 | `sources/dougs.md` |
| Qonto | Banques des professionnels | (a) https://qonto.com/fr | 15 | `sources/qonto.md` |
| Shine | Banques des professionnels | (a) https://www.shine.fr/ | 11 | `sources/shine.md` |

Pages essayées sans succès, remplacées par une autre page publique du même logiciel : des pages introuvables (erreur 404) chez SumUp, Lightspeed, Sellsy, Abby, Evoliz et Qonto, et une page refusée (erreur 403) chez PayPal. La page lue de Lightspeed est tournée vers la restauration : sa ligne vaut surtout pour la restauration. La page de Sellsy a été coupée à 100 000 caractères à la lecture.

## 3. Les fonctions comparées : 135 fonctions, 17 familles

135 fonctions × 25 logiciels, PILIQI compris ; 411 cases remplies pour les 24 autres logiciels, les autres à « ? ».

### 3.1 Vente et caisse

| Logiciel | VC1 | VC2 | VC3 | VC4 | VC5 | VC6 | VC7 | VC8 | VC9 | VC10 | VC11 | VC12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **non** | **oui** | **non, écartée** | **non, écartée** | **non, écartée** | **oui** | **non** | **non, écartée** |
| Square | oui (a) | ? | ? | ? | en partie (a) | oui (a) | oui (a) | ? | ? | oui (a) | oui (a) | oui (b) |
| Shopify POS | oui (a) | ? | ? | ? | ? | en partie (a) | oui (a) | ? | ? | ? | oui (a) | ? |
| SumUp | oui (a) | ? | ? | ? | oui (a) | oui (a) | oui (a) | ? | ? | en partie (a) | ? | ? |
| PayPal POS (ex-Zettle) | oui (b) | ? | ? | ? | ? | ? | oui (b) | ? | oui (b) | ? | ? | ? |
| Lightspeed | oui (a) | ? | ? | ? | oui (a) | ? | oui (a) | oui (a) | ? | ? | oui (a) | ? |
| Hiboutik | oui (a) | ? | oui (b) | ? | ? | oui (b) | ? | ? | ? | oui (b) | oui (a) | ? |
| Tactill | oui (b) | ? | ? | ? | ? | oui (b) | oui (b) | oui (b) | ? | oui (b) | en partie (b) | ? |
| Zelty | oui (a) | ? | ? | ? | oui (a) | ? | ? | ? | ? | en partie (a) | oui (a) | ? |
| L'Addition | oui (b) | ? | ? | ? | oui (b) | ? | oui (a) | oui (b) | ? | oui (b) | oui (b) | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Odoo | oui (b) | ? | oui (b) | ? | ? | ? | en partie (b) | oui (b) | oui (b) | ? | ? | oui (b) |
| Henrri | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| EBP | oui (a) | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | en partie (a) | ? | ? | ? | ? | ? |
| Tiime | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | en partie (a) | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |

- **VC1** Caisse dans le navigateur, sur ordinateur, tablette ou téléphone. PILIQI : fait ; `ecrans.md` l. 36 (« L'application de PILIQI est le site ouvert sur un téléphone »). Autres logiciels : 11 oui, 0 en partie.
- **VC2** Une vente réglée en plusieurs modes. PILIQI : fait ; `paiements-et-avoirs.md` l. 16 (« Une vente se règle en un ou plusieurs modes »). Autres logiciels : 0 oui, 0 en partie.
- **VC3** Mettre une vente en attente et la reprendre. PILIQI : fait ; `caisse-et-clotures.md` l. 26 (« « Mettre en attente » garde le panier sous un nom libre »). Autres logiciels : 2 oui, 0 en partie.
- **VC4** Restauration : tables ouvertes et addition provisoire. PILIQI : fait ; `caisse-et-clotures.md` l. 32 (« Une table est un panier mis en attente, nommé par son numéro »). Autres logiciels : 0 oui, 0 en partie.
- **VC5** Restauration : plan de salle, envoi en cuisine, commande à table. PILIQI : absente ; aucune règle (recherche « plan de salle », « cuisine » : rien) ; question de l'idée 75 du site. Autres logiciels : 4 oui, 1 en partie.
- **VC6** Ticket imprimé sur imprimante de caisse (80 mm). PILIQI : fait ; `caisse-et-clotures.md` l. 102 (« « Imprimer » donne aussi un ticket de 80 mm, par l'impression du navigateur »). Autres logiciels : 4 oui, 1 en partie.
- **VC7** Terminal de paiement relié à la caisse. PILIQI : écartée par la règle ; `paiements-et-avoirs.md` l. 33 (« PILIQI ne pilote aucun terminal de paiement sur place »). Autres logiciels : 7 oui, 3 en partie.
- **VC8** Vente hors ligne, sans internet. PILIQI : écartée par la règle ; `caisse-et-clotures.md` l. 28 (« Pas de vente hors ligne »). Autres logiciels : 4 oui, 0 en partie.
- **VC9** Pourboires encaissés avec la vente. PILIQI : écartée par la règle ; `caisse-et-clotures.md` l. 29 (« Pas de pourboire dans PILIQI »). Autres logiciels : 2 oui, 0 en partie.
- **VC10** Caisse sécurisée : clôtures du jour, du mois et de l'exercice. PILIQI : fait ; `caisse-et-clotures.md` l. 38 (« L'établissement clôture sa journée par un bouton »). Autres logiciels : 4 oui, 2 en partie.
- **VC11** Boutique en ligne ou commande en ligne fournie par le logiciel. PILIQI : absente ; `territoires-et-ventes-hors-de-france.md` l. 76 (« Une boutique en ligne en France vend comme tout établissement ») ; la règle dit comment s'enregistrent les ventes d'une boutique en ligne ; aucune ne fait fournir la boutique par PILIQI. Autres logiciels : 6 oui, 1 en partie.
- **VC12** Cartes cadeaux et bons d'achat. PILIQI : écartée par la règle ; `catalogue.md` l. 59 (« PILIQI ne vend ni carte cadeau ni bon d'achat »). Autres logiciels : 2 oui, 0 en partie.

### 3.2 Devis et factures

| Logiciel | DF1 | DF2 | DF3 | DF4 | DF5 | DF6 | DF7 | DF8 | DF9 | DF10 |
|---|---|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **non** | **non** | **non, écartée** | **non, écartée** | **non** | **en partie** |
| Square | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | en partie (b) | ? | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | ? | oui (a) | oui (a) | ? | ? | ? | ? | oui (a) |
| Sellsy | oui (a) | ? | oui (a) | oui (a) | oui (a) | oui (a) | oui (a) | ? | oui (a) | oui (a) |
| Odoo | ? | ? | ? | ? | oui (a) | oui (a) | oui (a) | en partie (a) | ? | ? |
| Henrri | en partie (a) | ? | oui (a) | oui (a) | oui (a) | oui (a) | ? | ? | ? | ? |
| Abby | oui (a) | ? | oui (a) | ? | ? | oui (a) | oui (a) | ? | ? | ? |
| Evoliz | ? | ? | oui (a) | ? | oui (a) | oui (a) | ? | ? | ? | ? |
| EBP | oui (b) | ? | oui (b) | oui (b) | oui (b) | oui (b) | en partie (b) | ? | oui (b) | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Tiime | oui (a) | oui (a) | ? | ? | ? | oui (a) | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |

- **DF1** Devis envoyé par un lien, accepté ou refusé en ligne. PILIQI : fait ; `devis.md` l. 38 (« Par un lien secret propre à cet envoi »). Autres logiciels : 4 oui, 1 en partie.
- **DF2** Devis accepté transformé en facture. PILIQI : fait ; `devis.md` l. 70 (« Un devis accepté se transforme en facture, une seule fois »). Autres logiciels : 1 oui, 1 en partie.
- **DF3** Factures d'acompte déduites de la facture finale. PILIQI : fait ; `paiements-et-avoirs.md` l. 42 (« la facture finale le déduit de son net à payer »). Autres logiciels : 5 oui, 0 en partie.
- **DF4** Factures de situation (avancement d'un chantier). PILIQI : fait ; `hebergement-chantiers-location.md` l. 65 (« Un chantier réunit un client, une adresse et un devis accepté »). Autres logiciels : 4 oui, 0 en partie.
- **DF5** Factures récurrentes ou d'abonnement émises d'elles-mêmes. PILIQI : absente ; aucune règle (recherche « récurren », « périodique » : rien pour les ventes). Autres logiciels : 6 oui, 0 en partie.
- **DF6** Modèle de facture personnalisé (logo, couleurs). PILIQI : absente ; aucune règle (recherche « logo » : rien) ; le PDF suit un modèle unique. Autres logiciels : 7 oui, 0 en partie.
- **DF7** Documents en langue étrangère ou en devise étrangère. PILIQI : écartée par la règle ; `ecrans.md` l. 86 (« tout ce que PILIQI montre ou envoie est en français ») ; `territoires-et-ventes-hors-de-france.md` l. 78 (« en euros, seule monnaie des ventes »). Autres logiciels : 3 oui, 1 en partie.
- **DF8** Échéancier de paiement d'une facture (plusieurs échéances). PILIQI : écartée par la règle ; `paiements-et-avoirs.md` l. 74 (« Une facture n'a qu'une échéance, sans échéancier »). Autres logiciels : 0 oui, 1 en partie.
- **DF9** Bon de commande ou bon de livraison émis au client. PILIQI : absente ; aucune règle (le bon de commande et le bon de livraison ne sont que des documents joints à un achat, achats-et-stock.md l. 31). Autres logiciels : 2 oui, 0 en partie.
- **DF10** Suivi de l'envoi du document (remis, ouvert). PILIQI : fait ; `emails-audit-fichiers.md` l. 23 (« « Remis au serveur du destinataire » ») ; l'état de remise est gardé ; l'ouverture par le client n'est pas suivie. Autres logiciels : 2 oui, 0 en partie.

### 3.3 Paiements et relances

| Logiciel | PR1 | PR2 | PR3 | PR4 | PR5 | PR6 | PR7 | PR8 |
|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **en partie, soumise** | **non, écartée** | **oui** | **non, écartée** | **non, écartée** | **oui** | **non, écartée** |
| Square | ? | oui (a) | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | oui (b) |
| Axonaut | oui (a) | oui (a) | oui (a) | oui (a) | oui (a) | oui (a) | ? | oui (a) |
| Sellsy | oui (a) | oui (a) | oui (a) | oui (a) | oui (a) | ? | ? | ? |
| Odoo | oui (a) | oui (a) | ? | ? | ? | en partie (a) | ? | ? |
| Henrri | oui (a) | oui (a) | ? | oui (a) | ? | ? | ? | ? |
| Abby | en partie (a) | oui (a) | ? | ? | oui (a) | ? | ? | ? |
| Evoliz | oui (a) | ? | ? | oui (a) | oui (a) | oui (a) | ? | ? |
| EBP | oui (b) | oui (b) | ? | oui (c) | oui (c) | ? | ? | ? |
| Pennylane | ? | ? | ? | oui (a) | oui (b) | ? | ? | ? |
| Tiime | ? | ? | ? | oui (a) | oui (a) | ? | ? | ? |
| Indy | oui (a) | ? | ? | ? | oui (a) | ? | ? | ? |
| Inqom | ? | ? | ? | oui (b) | oui (b) | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | oui (a) | ? | ? | ? | oui (a) | ? | ? | ? |
| Qonto | ? | oui (a) | ? | oui (a) | ? | oui (a) | ? | oui (a) |
| Shine | ? | ? | ? | ? | ? | ? | ? | oui (a) |

- **PR1** Relances automatiques des factures impayées. PILIQI : fait ; `emails-audit-fichiers.md` l. 16 (« Les relances automatiques ne partent qu'aux clients professionnels »). Autres logiciels : 8 oui, 1 en partie.
- **PR2** Paiement d'une facture par un lien (carte en ligne). PILIQI : service soumis à l'éditeur ; `integrations-et-paiement-en-ligne.md` l. 29 (« Le lien de paiement ») ; seulement si l'éditeur accepte le prestataire. Autres logiciels : 8 oui, 0 en partie.
- **PR3** Prélèvement SEPA des clients (mandat). PILIQI : écartée par la règle ; `integrations-et-paiement-en-ligne.md` l. 17 (« PILIQI n'initie aucun paiement ») ; `integrations-et-paiement-en-ligne.md` l. 37 (« jamais le prélèvement SEPA ») ; le prélèvement n'existe que pour l'abonnement à PILIQI, chez son prestataire (abonnements.md l. 52). Autres logiciels : 2 oui, 0 en partie.
- **PR4** Rapprochement bancaire proposé depuis les relevés. PILIQI : fait ; `comptabilite.md` l. 91 (« PILIQI propose chaque rapprochement sans rien créer »). Autres logiciels : 9 oui, 0 en partie.
- **PR5** Synchronisation bancaire automatique (agrégateur). PILIQI : écartée par la règle ; `comptabilite.md` l. 90 (« sans aucun service extérieur ni clé de banque ») ; l'agrégateur reste un service soumis à l'éditeur (outillage.md l. 28). Autres logiciels : 10 oui, 0 en partie.
- **PR6** Paiement des fournisseurs depuis le logiciel (virements). PILIQI : écartée par la règle ; `catalogue.md` l. 104 (« PILIQI ne prépare aucun fichier de virements »). Autres logiciels : 3 oui, 1 en partie.
- **PR7** Remboursement d'un client noté, ou avoir. PILIQI : fait ; `paiements-et-avoirs.md` l. 58 (« « Avoir » ou « Remboursement », avec son mode »). Autres logiciels : 0 oui, 0 en partie.
- **PR8** Financement des factures (avance, affacturage). PILIQI : écartée par la règle ; `paiements-et-avoirs.md` l. 60 (« PILIQI ne fait aucune opération de banque ») ; le crédit est réservé aux établissements de crédit et aux sociétés de financement (code monétaire et financier, L. 511-5). Autres logiciels : 4 oui, 0 en partie.

### 3.4 Clients et fidélité

| Logiciel | CF1 | CF2 | CF3 | CF4 | CF5 | CF6 | CF7 | CF8 |
|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **non** | **non** | **non** | **oui** | **non** |
| Square | oui (a) | ? | ? | oui (a) | oui (a) | ? | ? | ? |
| Shopify POS | oui (a) | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | oui (a) | oui (a) | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | oui (a) | ? | ? | ? | ? |
| Hiboutik | oui (b) | ? | ? | oui (b) | oui (a) | ? | oui (b) | ? |
| Tactill | oui (b) | ? | ? | oui (b) | ? | ? | ? | ? |
| Zelty | oui (a) | ? | ? | oui (a) | ? | ? | ? | ? |
| L'Addition | oui (b) | ? | ? | oui (b) | ? | ? | ? | ? |
| Axonaut | oui (a) | ? | oui (a) | ? | oui (a) | oui (a) | ? | oui (a) |
| Sellsy | ? | ? | ? | ? | oui (a) | oui (a) | ? | oui (a) |
| Odoo | oui (b) | ? | ? | oui (b) | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? | ? |
| Tiime | ? | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? |

- **CF1** Fiche client avec ses documents. PILIQI : fait ; `catalogue.md` l. 27 (« la fiche et les documents du client »). Autres logiciels : 8 oui, 0 en partie.
- **CF2** Création d'un client depuis la vente. PILIQI : fait ; `catalogue.md` l. 74 (« crée un client depuis la vente, dans une fenêtre, sans la quitter »). Autres logiciels : 0 oui, 0 en partie.
- **CF3** Import des clients par un fichier. PILIQI : fait ; `catalogue.md` l. 75 (« les clients et les services s'importent par un fichier CSV dans un établissement »). Autres logiciels : 1 oui, 0 en partie.
- **CF4** Programme de fidélité (points, récompenses). PILIQI : absente ; aucune règle ; une récompense en bon d'achat est exclue (catalogue.md l. 59). Autres logiciels : 8 oui, 0 en partie.
- **CF5** Campagnes d'e-mails ou de SMS aux clients. PILIQI : absente ; aucune règle. Autres logiciels : 5 oui, 0 en partie.
- **CF6** Suivi des prospects et des affaires (CRM). PILIQI : absente ; aucune règle. Autres logiciels : 2 oui, 0 en partie.
- **CF7** Avoir laissé en crédit au client. PILIQI : fait ; `paiements-et-avoirs.md` l. 58 (« « Avoir » ou « Remboursement » »). Autres logiciels : 1 oui, 0 en partie.
- **CF8** Espace en ligne où le client retrouve ses factures. PILIQI : absente ; aucune règle (le lien secret ne sert qu'au devis, devis.md l. 38). Autres logiciels : 2 oui, 0 en partie.

### 3.5 Produits et stock

| Logiciel | PS1 | PS2 | PS3 | PS4 | PS5 | PS6 | PS7 | PS8 | PS9 |
|---|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **non** | **oui** | **oui** | **oui** | **non, écartée** | **en partie, deux règles** | **en partie** | **oui** |
| Square | oui (b) | ? | oui (a) | ? | oui (b) | ? | oui (b) | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | en partie (a) | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | oui (b) | oui (b) | oui (b) | oui (b) | en partie (b) | oui (b) | ? | ? |
| Tactill | ? | oui (b) | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | oui (a) | ? | ? | en partie (a) | ? | en partie (a) | ? |
| Sellsy | ? | oui (a) | ? | ? | ? | ? | ? | ? | ? |
| Odoo | ? | oui (b) | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| EBP | ? | oui (b) | ? | ? | ? | ? | en partie (b) | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Tiime | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? | ? |

- **PS1** Code-barres et douchette. PILIQI : fait ; `catalogue.md` l. 71 (« Un produit se cherche aussi par son code-barres scanné. »). Autres logiciels : 1 oui, 0 en partie.
- **PS2** Variantes d'un produit (taille, couleur). PILIQI : absente ; aucune règle. Autres logiciels : 5 oui, 0 en partie.
- **PS3** Alertes de stock bas. PILIQI : fait ; `emails-audit-fichiers.md` l. 17 (« Les alertes de stock bas ou négatif »). Autres logiciels : 3 oui, 0 en partie.
- **PS4** Inventaire, comptage et casse. PILIQI : fait ; `achats-et-stock.md` l. 72 (« passe toujours par un document numéroté (fiche de comptage ou de casse) avec son motif »). Autres logiciels : 1 oui, 0 en partie.
- **PS5** Étiquettes de prix imprimées. PILIQI : fait ; `catalogue.md` l. 81 (« PILIQI imprime depuis le navigateur, sans appeler le serveur »). Autres logiciels : 2 oui, 0 en partie.
- **PS6** Lots, dates limites, numéros de série. PILIQI : écartée par la règle ; `achats-et-stock.md` l. 97 (« ni numéro de lot ni date limite ») ; l'IMEI d'un objet d'occasion est suivi (livre-de-police-et-occasion.md l. 39). Autres logiciels : 0 oui, 2 en partie.
- **PS7** Transfert de stock entre établissements. PILIQI : deux règles se contredisent ; `achats-et-stock.md` l. 89 (« Transfert entre établissements de la société ») ; `societe-et-etablissements.md` l. 96 (« aucun transfert de marchandises entre établissements ») ; deux règles se contredisent ; idée 181 ouverte. Autres logiciels : 2 oui, 2 en partie.
- **PS8** Nomenclatures et fabrication (stock des composants). PILIQI : fait ; `catalogue.md` l. 38 (« tout établissement en crée au catalogue, à côté des produits et des services ») ; articles fabriqués vendus sans stock ; aucune nomenclature. Autres logiciels : 0 oui, 1 en partie.
- **PS9** Valorisation du stock au coût moyen, grand livre. PILIQI : fait ; `achats-et-stock.md` l. 61 (« Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme »). Autres logiciels : 0 oui, 0 en partie.

### 3.6 Achats et fournisseurs

| Logiciel | AF1 | AF2 | AF3 | AF4 | AF5 | AF6 | AF7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **non** | **non, soumise** | **oui** | **oui** | **oui** | **non** |
| Square | ? | oui (b) | ? | ? | ? | ? | en partie (b) |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | oui (b) |
| Tactill | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | oui (a) | oui (a) | ? | ? | en partie (a) | ? |
| Sellsy | ? | ? | en partie (a) | ? | ? | ? | ? |
| Odoo | ? | ? | oui (a) | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | oui (a) | ? | ? | ? | ? | ? |
| EBP | ? | en partie (b) | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? |
| Tiime | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | oui (a) | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? |

- **AF1** Facture d'achat saisie avec sa pièce. PILIQI : fait ; `achats-et-stock.md` l. 25 (« porte la pièce du fournisseur (PDF ou photo) »). Autres logiciels : 0 oui, 0 en partie.
- **AF2** Bon de commande au fournisseur émis par le logiciel. PILIQI : absente ; `achats-et-stock.md` l. 31 (« Documents joints : un bon de commande, un bon de livraison ») ; le bon de commande se joint à l'achat ; aucune règle ne le fait émettre. Autres logiciels : 3 oui, 1 en partie.
- **AF3** Lecture automatique des pièces (OCR). PILIQI : service soumis à l'éditeur ; `emails-audit-fichiers.md` l. 100 (« n'existe qu'une fois son service accepté par l'éditeur »). Autres logiciels : 3 oui, 1 en partie.
- **AF4** Détection des pièces en double. PILIQI : fait ; `tableau-de-bord.md` l. 42 (« la carte « Achats à vérifier » »). Autres logiciels : 0 oui, 0 en partie.
- **AF5** Coordonnées bancaires des fournisseurs vérifiées. PILIQI : fait ; `tableau-de-bord.md` l. 43 (« la carte « Comptes bancaires à vérifier » »). Autres logiciels : 0 oui, 0 en partie.
- **AF6** Réception de marchandise avant la facture. PILIQI : fait ; `achats-et-stock.md` l. 28 (« Facture à recevoir »). Autres logiciels : 0 oui, 1 en partie.
- **AF7** Réapprovisionnement proposé (quantités à commander). PILIQI : absente ; aucune règle. Autres logiciels : 1 oui, 1 en partie.

### 3.7 Facture électronique

| Logiciel | FE1 | FE2 | FE3 | FE4 | FE5 | FE6 | FE7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **oui** | **oui** | **non** |
| Square | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | en partie (a) | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | oui (a) | oui (a) | ? | ? | ? | ? | ? |
| Odoo | ? | en partie (a) | ? | ? | ? | ? | ? |
| Henrri | ? | oui (a) | oui (a) | ? | ? | ? | ? |
| Abby | oui (a) | oui (a) | oui (a) | ? | ? | ? | ? |
| Evoliz | ? | oui (a) | ? | ? | ? | ? | ? |
| EBP | oui (c) | oui (b) | ? | ? | ? | ? | ? |
| Pennylane | ? | oui (a) | oui (a) | ? | ? | ? | oui (a) |
| Tiime | oui (a) | oui (a) | ? | ? | ? | ? | ? |
| Indy | oui (a) | oui (a) | ? | ? | ? | ? | oui (a) |
| Inqom | ? | en partie (a) | ? | ? | ? | ? | ? |
| ACD | ? | en partie (a) | ? | ? | ? | ? | ? |
| Dougs | oui (a) | oui (a) | ? | ? | ? | ? | oui (a) |
| Qonto | oui (a) | oui (a) | ? | ? | ? | ? | ? |
| Shine | oui (a) | oui (a) | ? | ? | ? | ? | oui (a) |

- **FE1** Réception des factures électroniques par une plateforme agréée. PILIQI : fait ; `facture-electronique.md` l. 15 (« reçoit ses factures électroniques depuis le 01/09/2026 »). Autres logiciels : 8 oui, 0 en partie.
- **FE2** Émission des factures électroniques par une plateforme agréée. PILIQI : fait ; `facture-electronique.md` l. 17 (« émet ses factures par la plateforme agréée »). Autres logiciels : 11 oui, 4 en partie.
- **FE3** E-reporting des ventes aux particuliers et des paiements. PILIQI : fait ; `facture-electronique.md` l. 101 (« Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations »). Autres logiciels : 3 oui, 0 en partie.
- **FE4** Statuts de la facture (rejetée, refusée, encaissée). PILIQI : fait ; `facture-electronique.md` l. 55 (« c'est le statut 212 « Encaissée » »). Autres logiciels : 0 oui, 0 en partie.
- **FE5** Facture reçue changée en achat ou en charge. PILIQI : fait ; `facture-electronique.md` l. 39 (« s'importe en brouillon de facture d'achat »). Autres logiciels : 0 oui, 0 en partie.
- **FE6** Factures reçues rangées par établissement (SIRET). PILIQI : fait ; `facture-electronique.md` l. 30 (« elle est attribuée automatiquement à l'établissement »). Autres logiciels : 0 oui, 0 en partie.
- **FE7** Le logiciel est lui-même plateforme agréée. PILIQI : fait ; `facture-electronique.md` l. 14 (« émet et reçoit par SUPER PDP ») ; PILIQI passe par une plateforme agréée. Autres logiciels : 4 oui, 0 en partie.

### 3.8 Charges et notes de frais

| Logiciel | CN1 | CN2 | CN3 | CN4 | CN5 | CN6 | CN7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **non** | **oui** | **non** | **non, écartée** | **oui** |
| Square | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | oui (a) | oui (a) | oui (a) | oui (a) | ? | ? | ? |
| Sellsy | ? | ? | ? | ? | ? | ? | ? |
| Odoo | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | oui (a) | ? | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | oui (a) | ? |
| Tiime | en partie (a) | oui (a) | oui (a) | ? | ? | ? | ? |
| Indy | ? | oui (a) | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | oui (a) | ? | ? | ? | oui (a) | ? |
| Shine | en partie (a) | oui (a) | ? | ? | ? | oui (a) | ? |

- **CN1** Charge déposée avec sa pièce, photo comprise. PILIQI : fait ; `charges-et-tva.md` l. 30 (« la pièce compte jusqu'à dix fichiers dans leur ordre »). Autres logiciels : 1 oui, 2 en partie.
- **CN2** Notes de frais des salariés. PILIQI : fait ; `comptes-et-equipe.md` l. 60 (« « Charges : déposer mes notes de frais » »). Autres logiciels : 6 oui, 0 en partie.
- **CN3** Indemnités kilométriques au barème. PILIQI : absente ; aucune règle (recherche « kilométrique » : rien). Autres logiciels : 2 oui, 0 en partie.
- **CN4** Validation des charges, renvoi avec un mot. PILIQI : fait ; `charges-et-tva.md` l. 45 (« Renvoyée au client avec un mot obligatoire »). Autres logiciels : 1 oui, 0 en partie.
- **CN5** Suivi du remboursement des frais avancés par un salarié. PILIQI : absente ; aucune règle. Autres logiciels : 0 oui, 0 en partie.
- **CN6** Cartes de paiement pour les salariés. PILIQI : écartée par la règle ; `integrations-et-paiement-en-ligne.md` l. 17 (« Hors des services de paiement ») ; `paiements-et-avoirs.md` l. 60 (« PILIQI ne fait aucune opération de banque ») ; émettre une carte est un service de paiement ; PILIQI reste hors des services de paiement. Autres logiciels : 3 oui, 0 en partie.
- **CN7** TVA déductible proposée ligne par ligne, avec sa raison. PILIQI : fait ; `charges-et-tva.md` l. 56 (« donne sa TVA déductible proposée, chaque fois avec une phrase grise qui dit pourquoi »). Autres logiciels : 0 oui, 0 en partie.

### 3.9 TVA

| Logiciel | TV1 | TV2 | TV3 | TV4 | TV5 | TV6 | TV7 | TV8 |
|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **non, écartée** | **oui** | **non, écartée** | **oui** | **non, écartée** | **oui** | **oui** |
| Square | ? | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | en partie (a) | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | ? | ? | ? | ? | ? | ? | ? | ? |
| Odoo | ? | ? | ? | ? | ? | oui (a) | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | en partie (a) | ? | ? | ? | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? | ? |
| Tiime | en partie (a) | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | en partie (b) | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | en partie (b) | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | oui (a) | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? |

- **TV1** TVA de la période calculée en continu. PILIQI : fait ; `tva-exigible-et-regimes.md` l. 15 (« l'estimation tant que la période n'est pas déclarée »). Autres logiciels : 0 oui, 3 en partie.
- **TV2** Déclaration de TVA télétransmise par la société seule. PILIQI : écartée par la règle ; `declaration-de-tva.md` l. 27 (« une société sans cabinet lié ne la prépare pas dans PILIQI »). Autres logiciels : 0 oui, 1 en partie.
- **TV3** Déclaration de TVA préparée par le comptable, accord du dirigeant, télétransmise. PILIQI : fait ; `declaration-de-tva.md` l. 36 (« Seul le propriétaire donne l'accord de la société sur une CA3 préparée par le cabinet lié »). Autres logiciels : 1 oui, 1 en partie.
- **TV4** Déclaration annuelle simplifiée (CA12). PILIQI : écartée par la règle ; `tva-exigible-et-regimes.md` l. 87 (« ne calcule jamais de CA12 »). Autres logiciels : 0 oui, 0 en partie.
- **TV5** Listes des ventes dans l'Union à déclarer. PILIQI : fait ; `territoires-et-ventes-hors-de-france.md` l. 115 (« prépare, pour un mois, deux listes »). Autres logiciels : 0 oui, 0 en partie.
- **TV6** Guichet unique (OSS) des ventes à distance. PILIQI : écartée par la règle ; `territoires-et-ventes-hors-de-france.md` l. 73 (« refuse, avec un message clair, la vente qui ferait dépasser 10 000 € »). Autres logiciels : 1 oui, 0 en partie.
- **TV7** Franchise en base : plafonds suivis. PILIQI : fait ; `societe-et-etablissements.md` l. 77 (« Plafonds de la franchise en base »). Autres logiciels : 0 oui, 0 en partie.
- **TV8** TVA sur la marge et prorata de déduction. PILIQI : fait ; `prix-et-tva.md` l. 140 (« se taxent de plein droit sur la marge ») ; `charges-et-tva.md` l. 76 (« prorata de déduction »). Autres logiciels : 0 oui, 0 en partie.

### 3.10 Comptabilité

| Logiciel | CO1 | CO2 | CO3 | CO4 | CO5 | CO6 | CO7 | CO8 |
|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **non, écartée** | **non** | **oui** | **en partie** |
| Square | ? | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | en partie (a) | ? | ? | ? | ? | ? | ? | oui (a) |
| Sellsy | en partie (a) | ? | ? | ? | ? | ? | ? | oui (a) |
| Odoo | ? | ? | ? | ? | ? | ? | ? | ? |
| Henrri | en partie (a) | ? | ? | ? | ? | ? | ? | ? |
| Abby | oui (a) | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? | ? |
| EBP | oui (c) | oui (c) | oui (c) | oui (c) | ? | oui (c) | ? | oui (c) |
| Pennylane | oui (a) | ? | ? | ? | ? | ? | ? | en partie (a) |
| Tiime | oui (a) | ? | ? | ? | ? | ? | ? | ? |
| Indy | oui (a) | ? | ? | oui (b) | oui (b) | ? | ? | ? |
| Inqom | oui (b) | oui (b) | oui (b) | oui (b) | oui (b) | ? | ? | ? |
| ACD | oui (a) | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | oui (a) | ? | ? | oui (a) | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | oui (a) |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? |

- **CO1** Écritures passées d'elles-mêmes depuis chaque document. PILIQI : fait ; `comptabilite.md` l. 25 (« Une écriture générée naît validée, dans la transaction du document ou de l'événement qui la fait »). Autres logiciels : 7 oui, 3 en partie.
- **CO2** Fichier des écritures comptables (FEC). PILIQI : fait ; `comptabilite.md` l. 13 (« Le FEC de la société se produit et se télécharge »). Autres logiciels : 2 oui, 0 en partie.
- **CO3** Immobilisations et amortissements. PILIQI : fait ; `comptabilite.md` l. 12 (« immobilisations et amortissements »). Autres logiciels : 2 oui, 0 en partie.
- **CO4** Liasse fiscale préparée. PILIQI : fait ; `comptabilite.md` l. 77 (« Liasse fiscale »). Autres logiciels : 4 oui, 0 en partie.
- **CO5** Liasse et comptes annuels déposés depuis le logiciel. PILIQI : écartée par la règle ; `production-comptable-du-cabinet.md` l. 38 (« PILIQI ne dépose ni la liasse »). Autres logiciels : 2 oui, 0 en partie.
- **CO6** Comptabilité analytique. PILIQI : absente ; aucune règle (recherche « analytique » : rien). Autres logiciels : 1 oui, 0 en partie.
- **CO7** Clôture de l'exercice et comptes annuels. PILIQI : fait ; `comptabilite.md` l. 68 (« Comptes annuels »). Autres logiciels : 1 oui, 0 en partie.
- **CO8** Trésorerie prévisionnelle. PILIQI : fait ; `comptabilite.md` l. 103 (« ne montre que ce que PILIQI tient ») ; la page « Trésorerie » montre la banque, les espèces, les factures à encaisser, la TVA estimée et les échéances connues ; ni projection datée ni scénario. Autres logiciels : 4 oui, 1 en partie.

### 3.11 Cabinet et échanges

| Logiciel | CE1 | CE2 | CE3 | CE4 | CE5 | CE6 | CE7 | CE8 | CE9 |
|---|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **oui** | **non, écartée** | **non, soumise** | **oui** | **oui** |
| Square | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | ? | ? | ? | ? | ? | ? | ? | ? | oui (a) |
| Odoo | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? | ? | oui (a) |
| Abby | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? | ? | oui (c) |
| Pennylane | oui (b) | ? | ? | ? | oui (b) | ? | en partie (b) | ? | oui (b) |
| Tiime | ? | ? | ? | ? | ? | ? | ? | ? | oui (a) |
| Indy | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Inqom | oui (b) | ? | ? | ? | ? | ? | oui (b) | ? | oui (a) |
| ACD | oui (a) | ? | en partie (a) | ? | oui (a) | oui (a) | ? | ? | oui (a) |
| Dougs | ? | ? | ? | ? | ? | oui (a) | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? | ? | ? |

- **CE1** Espace du cabinet avec ses dossiers clients. PILIQI : fait ; `cabinets.md` l. 66 (« L'espace du cabinet est un panneau à lui »). Autres logiciels : 3 oui, 0 en partie.
- **CE2** Question du comptable posée sur la pièce même. PILIQI : fait ; `cabinets.md` l. 25 (« y pose une question au client »). Autres logiciels : 0 oui, 0 en partie.
- **CE3** Demandes de documents avec une date attendue. PILIQI : fait ; `echanges-cabinet-client.md` l. 17 (« une demande de documents vise une pièce, une opération ou une période, avec un texte et une date attendue »). Autres logiciels : 0 oui, 1 en partie.
- **CE4** Lettre de mission signée dans le logiciel. PILIQI : fait ; `isolation-cabinets.md` l. 59 (« la signature de la lettre de mission par le propriétaire d'un client lié »). Autres logiciels : 0 oui, 0 en partie.
- **CE5** Temps passés et honoraires à facturer. PILIQI : fait ; `production-comptable-du-cabinet.md` l. 27 (« la page « Honoraires à facturer » de l'espace du cabinet propose »). Autres logiciels : 2 oui, 0 en partie.
- **CE6** Paie : bulletins calculés. PILIQI : écartée par la règle ; `missions-du-cabinet.md` l. 19 (« PILIQI ne calcule aucun bulletin »). Autres logiciels : 2 oui, 0 en partie.
- **CE7** Pré-comptabilité automatique par lecture des pièces. PILIQI : service soumis à l'éditeur ; `emails-audit-fichiers.md` l. 100 (« n'existe qu'une fois son service accepté par l'éditeur ») ; les documents de PILIQI donnent déjà leur écriture ou leur proposition sans lecture (production-comptable-du-cabinet.md l. 23). Autres logiciels : 1 oui, 1 en partie.
- **CE8** Échéancier fiscal de chaque dossier. PILIQI : fait ; `production-comptable-du-cabinet.md` l. 30 (« chaque dossier a ses échéances fiscales et juridiques »). Autres logiciels : 0 oui, 0 en partie.
- **CE9** Le client et son expert-comptable sur les mêmes données. PILIQI : fait ; `cabinets.md` l. 40 (« le client lié la lit en lecture seule, sur les mêmes écrans (vue miroir) ») ; `charges-et-tva.md` l. 12 (« que l'expert-comptable déclaré y ouvre aussi »). Autres logiciels : 7 oui, 0 en partie.

### 3.12 Équipe et droits

| Logiciel | EQ1 | EQ2 | EQ3 | EQ4 | EQ5 | EQ6 | EQ7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **non** | **non** | **oui** | **oui** |
| Square | oui (a) | ? | ? | ? | oui (b) | ? | ? |
| Shopify POS | oui (a) | ? | ? | ? | ? | ? | ? |
| SumUp | oui (a) | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | oui (b) | ? | ? | ? | en partie (b) | ? | ? |
| Tactill | oui (b) | ? | ? | ? | ? | ? | ? |
| Zelty | oui (a) | ? | ? | ? | ? | ? | ? |
| L'Addition | en partie (b) | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | oui (a) | ? | ? | ? | ? | ? | ? |
| Odoo | ? | ? | ? | oui (b) | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? |
| Tiime | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? |

- **EQ1** Rôles et autorisations cochées une à une. PILIQI : fait ; `comptes-et-equipe.md` l. 37 (« et coche ses autorisations »). Autres logiciels : 7 oui, 1 en partie.
- **EQ2** Accès limité à certains établissements. PILIQI : fait ; `comptes-et-equipe.md` l. 37 (« ou à une sélection d'établissements »). Autres logiciels : 0 oui, 0 en partie.
- **EQ3** Comptes de vendeurs sans adresse e-mail. PILIQI : fait ; `connexion-et-securite.md` l. 23 (« L'adresse e-mail de tout autre compte est facultative »). Autres logiciels : 0 oui, 0 en partie.
- **EQ4** Changement rapide de vendeur à la caisse (code court). PILIQI : absente ; aucune règle ; chaque compte se connecte avec son identifiant et son mot de passe (connexion-et-securite.md l. 21). Autres logiciels : 1 oui, 0 en partie.
- **EQ5** Planning et pointage des équipes. PILIQI : absente ; aucune règle. Autres logiciels : 1 oui, 1 en partie.
- **EQ6** Ventes par vendeur. PILIQI : fait ; `tableau-de-bord.md` l. 14 (« son tableau de bord montre « Mes ventes » ») ; aucune commission calculée. Autres logiciels : 0 oui, 0 en partie.
- **EQ7** Journal d'audit des gestes. PILIQI : fait ; `emails-audit-fichiers.md` l. 36 (« consultable par le propriétaire seul »). Autres logiciels : 0 oui, 0 en partie.

### 3.13 Téléphone et hors ligne

| Logiciel | TH1 | TH2 | TH3 | TH4 | TH5 | TH6 |
|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **non, écartée** | **non, écartée** | **oui** | **non, écartée** | **non, écartée** |
| Square | ? | oui (a) | ? | ? | oui (a) | ? |
| Shopify POS | ? | oui (a) | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | oui (a) | ? | ? | oui (a) | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? |
| Tactill | ? | oui (b) | ? | ? | ? | ? |
| Zelty | ? | oui (a) | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | oui (a) | ? |
| Axonaut | ? | oui (a) | ? | ? | ? | ? |
| Sellsy | ? | oui (a) | ? | ? | ? | ? |
| Odoo | oui (b) | ? | ? | ? | ? | ? |
| Henrri | ? | oui (a) | ? | ? | en partie (a) | ? |
| Abby | ? | oui (a) | ? | ? | ? | ? |
| Evoliz | ? | oui (a) | ? | ? | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | oui (a) | ? | ? | ? | ? |
| Tiime | ? | oui (a) | ? | ? | ? | ? |
| Indy | ? | oui (a) | ? | ? | oui (a) | ? |
| Inqom | ? | ? | ? | ? | ? | ? |
| ACD | ? | oui (a) | ? | ? | ? | ? |
| Dougs | ? | oui (a) | ? | ? | ? | ? |
| Qonto | ? | oui (a) | ? | ? | ? | ? |
| Shine | ? | oui (a) | ? | ? | ? | ? |

- **TH1** Utilisable sur un téléphone, dans le navigateur. PILIQI : fait ; `ecrans.md` l. 36 (« Sur un téléphone, les listes de l'établissement s'affichent en cartes »). Autres logiciels : 1 oui, 0 en partie.
- **TH2** Application à installer (iOS, Android). PILIQI : écartée par la règle ; `ecrans.md` l. 36 (« sans application à installer »). Autres logiciels : 17 oui, 0 en partie.
- **TH3** Travail hors ligne. PILIQI : écartée par la règle ; `caisse-et-clotures.md` l. 28 (« Pas de vente hors ligne »). Autres logiciels : 0 oui, 0 en partie.
- **TH4** Photo d'une pièce prise avec le téléphone. PILIQI : fait ; `ecrans.md` l. 36 (« une photo se prend par le champ de fichier du navigateur »). Autres logiciels : 0 oui, 0 en partie.
- **TH5** Le téléphone sert de terminal de paiement sans contact. PILIQI : écartée par la règle ; `paiements-et-avoirs.md` l. 33 (« PILIQI ne pilote aucun terminal de paiement sur place »). Autres logiciels : 4 oui, 1 en partie.
- **TH6** Code-barres lu par la caméra du téléphone. PILIQI : écartée par la règle ; `ecrans.md` l. 59 (« `Permissions-Policy` qui ferme caméra, micro et position »). Autres logiciels : 0 oui, 0 en partie.

### 3.14 Imports et exports

| Logiciel | IE1 | IE2 | IE3 | IE4 | IE5 | IE6 | IE7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **oui** | **non, soumise** | **non, soumise** |
| Square | ? | ? | ? | ? | ? | oui (a) | oui (a) |
| Shopify POS | ? | ? | ? | ? | ? | ? | oui (a) |
| SumUp | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | en partie (b) |
| Lightspeed | ? | ? | ? | ? | ? | ? | oui (a) |
| Hiboutik | ? | ? | ? | ? | ? | oui (a) | ? |
| Tactill | ? | ? | ? | ? | ? | oui (b) | oui (b) |
| Zelty | ? | ? | ? | ? | ? | ? | oui (a) |
| L'Addition | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | oui (a) | ? | ? | ? | ? | oui (a) | oui (a) |
| Sellsy | ? | ? | ? | ? | ? | oui (a) | oui (a) |
| Odoo | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | ? | ? | ? |
| Abby | ? | ? | ? | ? | ? | oui (a) | oui (a) |
| Evoliz | ? | ? | ? | ? | ? | oui (a) | ? |
| EBP | ? | ? | ? | ? | ? | oui (b) | ? |
| Pennylane | ? | ? | ? | ? | ? | oui (a) | oui (a) |
| Tiime | ? | ? | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | oui (b) | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | oui (a) |
| Shine | ? | ? | ? | ? | ? | ? | ? |

- **IE1** Import des clients et des services (CSV). PILIQI : fait ; `catalogue.md` l. 75 (« s'importent par un fichier CSV »). Autres logiciels : 1 oui, 0 en partie.
- **IE2** Import du stock de départ (inventaire). PILIQI : fait ; `achats-et-stock.md` l. 41 (« un fichier crée un brouillon d'inventaire d'ouverture de l'établissement actif »). Autres logiciels : 0 oui, 0 en partie.
- **IE3** Reprise comptable d'ouverture (FEC ou balance). PILIQI : fait ; `comptabilite.md` l. 81 (« importé d'un FEC de l'exercice précédent »). Autres logiciels : 0 oui, 0 en partie.
- **IE4** Export des documents d'une période (ZIP, tableur). PILIQI : fait ; `emails-audit-fichiers.md` l. 53 (« Téléchargement des documents par période »). Autres logiciels : 0 oui, 0 en partie.
- **IE5** Export complet au départ. PILIQI : fait ; `outillage.md` l. 75 (« PILIQI livre l'export complet dans les 30 jours »). Autres logiciels : 0 oui, 0 en partie.
- **IE6** API publique. PILIQI : service soumis à l'éditeur ; `outillage.md` l. 28 (« API publique REST avec webhooks et OAuth 2.0 »). Autres logiciels : 10 oui, 0 en partie.
- **IE7** Connecteurs vers d'autres outils (boutique, outils comptables). PILIQI : service soumis à l'éditeur ; `integrations-et-paiement-en-ligne.md` l. 52 (« connecteurs d'outils comptables »). Autres logiciels : 10 oui, 1 en partie.

### 3.15 Tableaux de bord

| Logiciel | TB1 | TB2 | TB3 | TB4 | TB5 | TB6 | TB7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **oui** | **oui** | **oui** | **non** | **non** |
| Square | ? | oui (a) | ? | oui (b) | oui (a) | ? | ? |
| Shopify POS | ? | en partie (a) | ? | ? | oui (a) | ? | ? |
| SumUp | ? | oui (a) | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | oui (a) | ? | ? | oui (a) | ? | ? |
| Hiboutik | ? | oui (b) | ? | ? | oui (b) | ? | ? |
| Tactill | ? | oui (b) | ? | ? | oui (b) | ? | ? |
| Zelty | ? | oui (a) | ? | ? | oui (a) | ? | ? |
| L'Addition | ? | oui (b) | ? | ? | oui (b) | ? | ? |
| Axonaut | ? | oui (a) | ? | ? | ? | ? | ? |
| Sellsy | ? | oui (a) | ? | ? | ? | en partie (a) | ? |
| Odoo | ? | ? | ? | ? | oui (b) | ? | ? |
| Henrri | ? | oui (a) | ? | ? | ? | ? | ? |
| Abby | ? | oui (a) | ? | ? | ? | ? | ? |
| Evoliz | ? | oui (a) | ? | ? | ? | ? | ? |
| EBP | ? | oui (b) | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | ? | ? |
| Tiime | ? | oui (a) | ? | ? | ? | ? | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | oui (a) | ? | ? | ? | ? | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | oui (a) | ? | ? | ? | ? | ? |

- **TB1** Liste de ce qui reste à faire. PILIQI : fait ; `tableau-de-bord.md` l. 16 (« calculé à chaque affichage, tout ce qui reste en attente »). Autres logiciels : 0 oui, 0 en partie.
- **TB2** Chiffres clés et graphiques. PILIQI : fait ; `tableau-de-bord.md` l. 24 (« ses quatre chiffres clés et ses dix-neuf graphiques »). Autres logiciels : 16 oui, 1 en partie.
- **TB3** Comparaison avec l'année précédente. PILIQI : fait ; `tableau-de-bord.md` l. 78 (« « Comparer avec l'année précédente » »). Autres logiciels : 0 oui, 0 en partie.
- **TB4** Marge brute et meilleurs produits. PILIQI : fait ; `tableau-de-bord.md` l. 79 (« marge brute des articles suivis au coût moyen rejoué du grand livre »). Autres logiciels : 1 oui, 0 en partie.
- **TB5** Tous les établissements réunis. PILIQI : fait ; `tableau-de-bord.md` l. 77 (« « Tous mes établissements » ou un seul »). Autres logiciels : 8 oui, 0 en partie.
- **TB6** Rapports construits à la demande. PILIQI : absente ; aucune règle. Autres logiciels : 0 oui, 1 en partie.
- **TB7** Objectifs de chiffre d'affaires. PILIQI : absente ; aucune règle. Autres logiciels : 0 oui, 0 en partie.

### 3.16 Aide et prise en main

| Logiciel | AP1 | AP2 | AP3 | AP4 | AP5 | AP6 | AP7 | AP8 |
|---|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **oui** | **non, écartée** | **oui** | **non** | **non** | **en partie** | **non, écartée** |
| Square | ? | ? | ? | ? | oui (a) | ? | ? | ? |
| Shopify POS | ? | ? | oui (a) | ? | en partie (a) | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | oui (b) | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | oui (a) | ? | ? | ? |
| Hiboutik | ? | ? | oui (a) | ? | en partie (a) | ? | ? | ? |
| Tactill | ? | ? | ? | ? | en partie (a) | ? | ? | ? |
| Zelty | ? | ? | ? | ? | oui (a) | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | oui (b) | ? | ? | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | ? | ? | oui (a) | ? | oui (a) | ? | ? | ? |
| Odoo | ? | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | oui (a) | ? | ? | ? | ? | ? |
| Abby | ? | ? | oui (a) | ? | ? | oui (a) | ? | ? |
| Evoliz | ? | ? | oui (a) | ? | oui (a) | oui (a) | ? | ? |
| EBP | ? | ? | ? | ? | oui (a) | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | oui (a) | ? | ? |
| Tiime | ? | ? | oui (a) | ? | oui (a) | ? | ? | ? |
| Indy | ? | ? | oui (a) | ? | en partie (a) | oui (a) | ? | ? |
| Inqom | ? | ? | ? | ? | ? | ? | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | oui (a) | ? | oui (a) | ? | ? | ? |
| Qonto | ? | ? | ? | ? | oui (a) | oui (a) | ? | ? |
| Shine | ? | ? | oui (a) | ? | oui (a) | ? | ? | ? |

- **AP1** Démonstration ouverte sans inscription. PILIQI : fait ; `demonstration.md` l. 20 (« sans inscription, sans compte et sans formulaire »). Autres logiciels : 0 oui, 0 en partie.
- **AP2** Premières étapes guidées. PILIQI : fait ; `inscription-et-verification.md` l. 48 (« Avant la validation, aucune opération commerciale réelle ») ; écran accepté V1-premieres-etapes. Autres logiciels : 0 oui, 0 en partie.
- **AP3** Essai gratuit. PILIQI : écartée par la règle ; `abonnements.md` l. 23 (« il n'y a pas de période d'essai »). Autres logiciels : 10 oui, 0 en partie.
- **AP4** Aide dans l'écran, à l'endroit du geste. PILIQI : fait ; `ecrans.md` l. 67 (« Une longue explication sous un champ devient une bulle « i » »). Autres logiciels : 0 oui, 0 en partie.
- **AP5** Assistance par messagerie ou téléphone. PILIQI : absente ; aucune règle (question Q7 de l'étude des sites). Autres logiciels : 12 oui, 4 en partie.
- **AP6** Centre d'aide public. PILIQI : absente ; aucune règle. Autres logiciels : 5 oui, 0 en partie.
- **AP7** Reprise des données d'un ancien logiciel. PILIQI : fait ; `catalogue.md` l. 75 (« s'importent par un fichier CSV ») ; imports par fichier ; aucun service de reprise par l'éditeur. Autres logiciels : 0 oui, 0 en partie.
- **AP8** Mode d'entraînement. PILIQI : écartée par la règle ; `caisse-et-clotures.md` l. 148 (« Mode d'entraînement de la caisse : aucun. »). Autres logiciels : 0 oui, 0 en partie.

### 3.17 Sécurité

| Logiciel | SE1 | SE2 | SE3 | SE4 | SE5 | SE6 | SE7 |
|---|---|---|---|---|---|---|---|
| **PILIQI** | **oui** | **en partie** | **non, soumise** | **oui** | **oui** | **non** | **oui** |
| Square | ? | ? | ? | ? | ? | ? | ? |
| Shopify POS | ? | ? | ? | ? | ? | ? | ? |
| SumUp | ? | ? | ? | ? | ? | ? | ? |
| PayPal POS (ex-Zettle) | ? | ? | ? | ? | ? | ? | ? |
| Lightspeed | ? | ? | ? | ? | ? | ? | ? |
| Hiboutik | ? | ? | ? | ? | ? | ? | ? |
| Tactill | ? | ? | ? | ? | ? | ? | ? |
| Zelty | ? | ? | ? | ? | ? | ? | ? |
| L'Addition | ? | ? | ? | ? | ? | ? | ? |
| Axonaut | ? | ? | ? | ? | ? | ? | ? |
| Sellsy | ? | ? | ? | ? | ? | ? | ? |
| Odoo | ? | ? | ? | ? | ? | ? | ? |
| Henrri | ? | ? | ? | ? | oui (a) | ? | ? |
| Abby | ? | ? | ? | ? | ? | ? | ? |
| Evoliz | ? | ? | ? | ? | en partie (a) | ? | ? |
| EBP | ? | ? | ? | ? | ? | ? | ? |
| Pennylane | ? | ? | ? | ? | ? | oui (a) | ? |
| Tiime | ? | ? | ? | ? | ? | oui (a) | ? |
| Indy | ? | ? | ? | ? | ? | ? | ? |
| Inqom | ? | ? | ? | ? | oui (b) | ? | ? |
| ACD | ? | ? | ? | ? | ? | ? | ? |
| Dougs | ? | ? | ? | ? | ? | oui (a) | ? |
| Qonto | ? | ? | ? | ? | ? | ? | ? |
| Shine | ? | ? | ? | ? | ? | ? | ? |

- **SE1** Double authentification. PILIQI : fait ; `connexion-et-securite.md` l. 33 (« avec dix codes de secours à usage unique »). Autres logiciels : 0 oui, 0 en partie.
- **SE2** Clés d'accès (sans mot de passe). PILIQI : fait ; `connexion-et-securite.md` l. 46 (« aucune avant la mise en production ») ; après la mise en production. Autres logiciels : 0 oui, 0 en partie.
- **SE3** Connexion par un compte Google ou Microsoft (SSO). PILIQI : service soumis à l'éditeur ; `outillage.md` l. 28 (« authentification unique SSO »). Autres logiciels : 0 oui, 0 en partie.
- **SE4** Journal d'audit consultable. PILIQI : fait ; `emails-audit-fichiers.md` l. 36 (« consultable par le propriétaire seul »). Autres logiciels : 0 oui, 0 en partie.
- **SE5** Hébergement dit, en France. PILIQI : fait ; `outillage.md` l. 73 (« hébergées en France, chez Scaleway »). Autres logiciels : 2 oui, 1 en partie.
- **SE6** Certification de sécurité (ISO 27001, SOC 2). PILIQI : absente ; aucune règle. Autres logiciels : 3 oui, 0 en partie.
- **SE7** Appareils connectés et alertes de connexion. PILIQI : fait ; `connexion-et-securite.md` l. 48 (« quand son compte se connecte depuis un appareil jamais vu »). Autres logiciels : 0 oui, 0 en partie.

## 4. Les fiches

Une fiche par fonction qu'un autre logiciel lu a et que PILIQI n'a pas, ou a moins bien. « Qui l'a » vient des pages lues (section 2). Les fonctions écartées par une règle ont leur tableau en 4.2, sans proposition.

### 4.1 Fonctions qui manquent à PILIQI ou qu'il a moins bien (28)

#### DF5 · Factures récurrentes

- **Ce que c'est** : Un modèle de facture qui revient à date fixe (chaque mois, chaque trimestre) pour le même client.
- **Qui l'a** : Axonaut (oui, page a : factures récurrentes et abonnements) ; Sellsy (oui, page a : factures récurrentes et abonnements) ; Odoo (oui, page a : facturation selon un contrat) ; Henrri (oui, page a : factures récurrentes) ; Evoliz (oui, page a : factures récurrentes) ; EBP (oui, page b : abonnements et forfaits).
- **Ce que la société y gagne** : Les abonnements, l'entretien, les forfaits et les loyers d'un local se facturent sans ressaisie ni oubli.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Aucune règle ne prévoit de facture qui revient. Rien ne s'y oppose si chaque facture reste un document neuf, calculé une seule fois à son émission, avec les prix et la fiche du client du jour. Lignes : `prix-et-tva.md` l. 72 (« se calcule une seule fois, à son enregistrement »).
- **La loi** : Chaque facture reste complète et prend le numéro suivant de sa série, sans trou (CGI, ann. II, art. 242 nonies A, I, 2°). Une facture périodique, qui réunit plusieurs opérations d'un même mois, est autre chose (CGI, art. 289, I, 3) ; la règle de l'abonnement de PILIQI le rappelle déjà (abonnements.md l. 39).
- **L'isolation** : Le modèle appartient à l'établissement (BelongsToEtablissement) et vise son client par une clé composée (etablissement_id, client_id). La tâche planifiée qui prépare les factures du jour filtre par établissement et relit le client et les produits avant d'écrire.
- **Partie de PILIQI et écrans** : Devis et factures. « Factures » : onglet « Modèles répétés » (liste, création, prochaine date) ; fiche du client (ses modèles) ; « À faire » (« Factures répétées à émettre »).
- **Coût** : moyen.
- **Proposition** : QL1.

#### PS2 · Variantes d'un produit (taille, couleur)

- **Ce que c'est** : Un même article décliné en tailles, couleurs ou contenances, chaque déclinaison avec sa référence, son code-barres et son stock.
- **Qui l'a** : Hiboutik (oui, page b : déclinaisons) ; Tactill (oui, page b : déclinaisons tailles, couleurs, prix) ; Sellsy (oui, page a : déclinaisons, formules supérieures) ; Odoo (oui, page b : variantes) ; EBP (oui, page b : variantes).
- **Ce que la société y gagne** : Mode, chaussures, cosmétiques : une seule fiche à créer et à chercher, une grille pour saisir l'achat, compter et étiqueter.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Aucune règle ne prévoit de déclinaison. Rien ne s'y oppose si chaque déclinaison reste un produit à part entière, avec sa référence unique, et naît comme tout produit suivi en stock. Lignes : `catalogue.md` l. 69 (« Une référence produit est unique dans l'établissement ») ; `societe-et-etablissements.md` l. 111 (« nés d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police »).
- **La loi** : Aucune loi propre. Chaque déclinaison garde le taux de TVA de son article.
- **L'isolation** : L'article et ses déclinaisons sont des produits de l'établissement ; chaque déclinaison vise son article par une clé composée (etablissement_id, article_id).
- **Partie de PILIQI et écrans** : Produits et stock. Fiche produit (grille des déclinaisons) ; caisse (choix de la déclinaison après le nom) ; facture d'achat (saisie en grille) ; inventaire et étiquettes.
- **Coût** : moyen.
- **Proposition** : QL2.

#### CO8 · Trésorerie prévisionnelle

- **Ce que c'est** : Une vue des semaines à venir : ce qui doit entrer et sortir, chaque montant à sa date d'échéance.
- **Qui l'a** : Axonaut (oui, page a : prévisionnel de trésorerie et scénarios) ; Sellsy (oui, page a : budget prévisionnel de trésorerie) ; EBP (oui, page c : trésorerie prévisionnelle) ; Pennylane (en partie, page a : pilotage de la trésorerie) ; Qonto (oui, page a : analyses et prévisions).
- **Ce que la société y gagne** : Voir un creux de trésorerie avant qu'il arrive, et relancer ou décaler à temps.
- **Ce que disent les règles** : PILIQI l'a en partie. La page « Trésorerie » existe et ne montre que ce que PILIQI tient, sans date à venir par semaine. Une vue par échéance reste dans cette règle si elle ne montre que des montants que PILIQI connaît. Lignes : `comptabilite.md` l. 103 (« ne montre que ce que PILIQI tient ») ; `charges-et-tva.md` l. 34 (« la date de paiement »).
- **La loi** : Aucune loi propre.
- **L'isolation** : Page de l'espace de la société, pour qui voit les finances ; elle ne lit que les établissements de sa portée, par une table de totaux par établissement et par jour d'échéance (developpement.md l. 37).
- **Partie de PILIQI et écrans** : Comptabilité. Page « Trésorerie » : onglet « Semaines à venir » (encaissements attendus, achats à payer, TVA de la CA3, solde de départ).
- **Coût** : moyen.
- **Proposition** : QL3.

#### AF2 · Bon de commande au fournisseur

- **Ce que c'est** : Une commande écrite dans le logiciel, envoyée au fournisseur, puis reprise à la réception de la marchandise.
- **Qui l'a** : Square (oui, page b : bons de commande, automatiques en formule supérieure) ; Axonaut (oui, page a : bons de commande fournisseurs) ; Evoliz (oui, page a : bons de commande fournisseurs) ; EBP (en partie, page b : bons de commande et réception).
- **Ce que la société y gagne** : Ne plus commander par téléphone ou dans un tableur, et comparer la livraison à la commande.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. La règle ne garde que le numéro du bon de commande sur l'achat. Rien n'empêche PILIQI de l'émettre, s'il ne crée ni produit, ni stock, ni écriture. Lignes : `achats-et-stock.md` l. 32 (« l'achat porte aussi, facultatif, le numéro du bon de commande de la société »).
- **La loi** : Un bon de commande n'est pas une facture : il ne porte ni TVA à déduire ni écriture ; seule la facture du fournisseur ouvre la déduction (CGI, art. 271, II, 1, a).
- **L'isolation** : La commande appartient à l'établissement et vise un fournisseur de la société par une clé composée (societe_id, fournisseur_id) ; ses lignes visent des produits de l'établissement (etablissement_id, produit_id).
- **Partie de PILIQI et écrans** : Achats et fournisseurs. « Achats » : « Commandes » (liste, création, PDF, envoi par e-mail, état reçue en partie ou en entier) ; facture d'achat : « Reprendre une commande ».
- **Coût** : moyen.
- **Proposition** : QL4.

#### AF7 · Réapprovisionnement proposé

- **Ce que c'est** : Le logiciel propose les quantités à commander d'après le stock bas et les ventes des dernières semaines.
- **Qui l'a** : Square (en partie, page b : bons de commande automatiques) ; Hiboutik (oui, page b : réassorts déclenchés par les ventes).
- **Ce que la société y gagne** : Moins de ruptures et moins de stock qui dort.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. L'alerte de stock bas existe ; rien ne propose une quantité à commander. Rien ne s'y oppose. Lignes : `emails-audit-fichiers.md` l. 17 (« Les alertes de stock bas ou négatif vont au propriétaire de la société »).
- **La loi** : Aucune loi propre.
- **L'isolation** : Lit le stock et les totaux de ventes de l'établissement seul, par ses tables de totaux.
- **Partie de PILIQI et écrans** : Achats et fournisseurs. « Commandes » : bouton « Proposer depuis le stock bas » (quantités modifiables avant l'envoi).
- **Coût** : petit.
- **Proposition** : QL4.

#### DF6 · Logo sur les documents

- **Ce que c'est** : Le logo de l'établissement en tête de ses factures, devis, avoirs et tickets en PDF.
- **Qui l'a** : Sellsy (oui, page a : modèles personnalisés) ; Odoo (oui, page a : design, style et logo) ; Henrri (oui, page a : documents personnalisés) ; Abby (oui, page a : logo et couleurs) ; Evoliz (oui, page a : à l'image de la marque) ; EBP (oui, page b : documents personnalisables) ; Tiime (oui, page a : documents personnalisés).
- **Ce que la société y gagne** : Des documents à l'image de la société, sans autre outil.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Le PDF a une forme unique, sans logo. Rien ne s'y oppose si le logo s'ajoute à l'en-tête sans retirer aucune mention. Lignes : `documents-de-vente.md` l. 61 (« En tête, l'établissement qui vend (nom, adresse, SIRET, coordonnées) »).
- **La loi** : Toutes les mentions obligatoires restent (CGI, ann. II, art. 242 nonies A) ; le logo n'en remplace aucune.
- **L'isolation** : Le fichier appartient à l'établissement, suit les règles des fichiers reçus (contrôle, taille, format) et n'est lu que par ses documents et la page du lien de ses devis.
- **Partie de PILIQI et écrans** : Devis et factures. Réglages de l'établissement : « Logo » (dépôt, aperçu, retrait) ; aperçu du PDF.
- **Coût** : petit.
- **Proposition** : QL5.

#### CN3 · Indemnités kilométriques

- **Ce que c'est** : Une note de frais faite de kilomètres, que le logiciel change en euros au barème publié par l'administration.
- **Qui l'a** : Axonaut (oui, page a : indemnités kilométriques) ; Tiime (oui, page a : indemnités kilométriques).
- **Ce que la société y gagne** : Le salarié ou le dirigeant qui roule avec son véhicule est remboursé juste, sans calcul à la main ni tableur.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Les notes de frais existent, sans type « kilomètres ». Rien ne s'y oppose. Lignes : `comptes-et-equipe.md` l. 60 (« le vendeur dépose ses notes de frais et ne voit que les siennes ») ; `comptabilite.md` l. 47 (« `4216` (note de frais) au crédit »).
- **La loi** : Le barème se publie chaque année, une grille par motorisation (impots.gouv.fr, « Frais de transport », lue le 14/12/2026) ; pour les automobiles, une ligne par puissance administrative et trois tranches de distance annuelle : jusqu'à 5 000 km, de 5 001 à 20 000 km, au-delà (BOFiP BOI-BAREME-000001, version du 26/03/2019 lue pour sa forme ; les montants changent chaque année). Une indemnité n'a pas de facture : aucune TVA à déduire (CGI, art. 271, II, 1, a).
- **L'isolation** : La note est dans l'établissement où elle est déposée. Le cumul des kilomètres de l'année se compte par personne et par véhicule dans la société ; il ne s'affiche qu'à la personne et à qui voit tous les établissements où elle a des notes.
- **Partie de PILIQI et écrans** : Charges et notes de frais. « Mes notes de frais » : type « Kilomètres » (date, trajet, motif, kilomètres, véhicule) ; profil : « Mes véhicules » (puissance fiscale, motorisation) ; validation des charges.
- **Coût** : moyen.
- **Proposition** : QL6.

#### DF9 · Bon de livraison au client

- **Ce que c'est** : Un document remis avec la marchandise : les quantités sans les prix, signé par le client à la livraison.
- **Qui l'a** : Sellsy (oui, page a : bons de commande et de livraison) ; EBP (oui, page b : bons de commande et de livraison).
- **Ce que la société y gagne** : Une preuve de livraison signée, utile au négoce, au bâtiment et à la livraison à domicile.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Le bon de livraison n'existe que côté achats, joint à l'achat. Côté ventes, aucune règle. Rien ne s'y oppose s'il ne change ni le stock ni la facture. Lignes : `achats-et-stock.md` l. 31 (« un bon de livraison, un procès-verbal de réception ») ; `emails-audit-fichiers.md` l. 95 (« bon de livraison signé, bon de commande annoté »).
- **La loi** : La facture porte la date de la livraison (CGI, ann. II, art. 242 nonies A) ; une facture périodique peut réunir les livraisons d'un même mois (CGI, art. 289, I, 3).
- **L'isolation** : Il s'imprime depuis un document de l'établissement ; aucune donnée nouvelle n'est gardée.
- **Partie de PILIQI et écrans** : Devis et factures. Facture émise et devis accepté : bouton « Imprimer le bon de livraison ».
- **Coût** : petit.
- **Proposition** : QL7.

#### CF4 · Fidélité

- **Ce que c'est** : Récompenser le client qui revient, par des points ou par une remise après un certain montant d'achats.
- **Qui l'a** : Square (oui, page a : programme de fidélité) ; SumUp (oui, page a : programme de fidélité) ; Lightspeed (oui, page a : programme de fidélité) ; Hiboutik (oui, page b : programme de points) ; Tactill (oui, page b : fidélité) ; Zelty (oui, page a : fidélité) ; L'Addition (oui, page b : fidélité) ; Odoo (oui, page b : points et cartes de fidélité).
- **Ce que la société y gagne** : Faire revenir les clients d'un commerce de proximité.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, mais une règle en limite la forme. Aucune règle sur la fidélité. Une récompense en bon d'achat ou en carte est écartée. Une remise reste permise, avec son autorisation. La fiche du client ne recueille que ce que la règle liste : pas de compteur de points. Lignes : `catalogue.md` l. 59 (« PILIQI ne vend ni carte cadeau ni bon d'achat ») ; `prix-et-tva.md` l. 65 (« Accorder une remise, fixer le prix d'un service ») ; `catalogue.md` l. 26 (« La fiche ne recueille que le nom, les adresses »).
- **La loi** : Une remise consentie directement au client sort de la base de la TVA (CGI, art. 267, II, 1° ; BOI-TVA-BASE-10-10-30).
- **L'isolation** : Le cumul des achats se lit dans la table de totaux par client de l'établissement ; un client d'un autre établissement n'est jamais lu.
- **Partie de PILIQI et écrans** : Clients et fidélité. Réglages de l'établissement : « Fidélité » (seuil, remise) ; caisse et facture : « Remise de fidélité » proposée ; fiche du client : cumul et droit ouvert.
- **Coût** : moyen.
- **Proposition** : QL8.

#### AP6 · Centre d'aide public

- **Ce que c'est** : Des pages d'aide publiques, une par geste, avec une recherche.
- **Qui l'a** : Abby (oui, page a : centre d'aide) ; Evoliz (oui, page a : centre d'aide) ; Pennylane (oui, page a : centre d'aide) ; Indy (oui, page a : base d'aide) ; Qonto (oui, page a : centre d'aide).
- **Ce que la société y gagne** : La société trouve seule la réponse, avant de s'inscrire comme après.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. L'aide est dans l'écran (bulles). Aucune règle ne prévoit de pages d'aide publiques ; rien ne s'y oppose. Lignes : `ecrans.md` l. 67 (« Une longue explication sous un champ devient une bulle « i » »).
- **La loi** : Aucune loi propre ; les pages publiques visent le niveau AA d'accessibilité (ecrans.md l. 65).
- **L'isolation** : Pages publiques, sans aucune donnée de société.
- **Partie de PILIQI et écrans** : Aide et prise en main. Site public : « Aide » (sommaire par geste, recherche, une page par geste) ; lien « En savoir plus » depuis une bulle.
- **Coût** : moyen.
- **Proposition** : QL9.

#### AP5 · Assistance par messagerie ou téléphone

- **Ce que c'est** : Joindre l'éditeur par messagerie, e-mail ou téléphone, à des horaires dits.
- **Qui l'a** : Square (oui, page a : téléphone en semaine, e-mail) ; Shopify POS (en partie, page a : service client dédié, sans canal dit) ; PayPal POS (ex-Zettle) (oui, page b : téléphone en semaine, horaires dits) ; Lightspeed (oui, page a : assistance 24 h sur 24, 7 j sur 7) ; Hiboutik (en partie, page a : téléphone) ; Tactill (en partie, page a : téléphone, sans horaires) ; Zelty (oui, page a : 7 j sur 7, téléphone, e-mail, chat) ; L'Addition (oui, page b : assistance téléphonique) ; Sellsy (oui, page a : chat, téléphone selon la formule) ; Evoliz (oui, page a : e-mail et chat) ; EBP (oui, page a : assistance) ; Tiime (oui, page a : téléphone, e-mail, webinaires) ; Indy (en partie, page a : messagerie et e-mail) ; Dougs (oui, page a : semaine, 9 h à 18 h) ; Qonto (oui, page a : chat, e-mail, téléphone, 24 h sur 24) ; Shine (oui, page a : conseillers 7 j sur 7).
- **Ce que la société y gagne** : Une réponse humaine quand on bloque.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. La règle prévoit l'ouverture des données à l'éditeur à la demande du propriétaire, pas le canal pour le joindre. L'idée 134 du site pose déjà la question. Lignes : `administration-de-l-editeur.md` l. 39 (« à la demande du propriétaire (« Assistance de PILIQI », double authentification »).
- **La loi** : Aucune loi propre.
- **L'isolation** : Une demande d'assistance ne montre aucune donnée de la société à l'éditeur, hors l'ouverture que demande le propriétaire.
- **Partie de PILIQI et écrans** : Aide et prise en main. Page publique « Aide et contact » ; menu du compte : « Écrire à l'éditeur ».
- **Coût** : petit.
- **Proposition** : QL10.

#### PR2 · Paiement d'une facture par un lien

- **Ce que c'est** : Le client paie une facture par carte ou depuis sa banque, en ligne, depuis un lien reçu.
- **Qui l'a** : Square (oui, page a : liens de paiement) ; Axonaut (oui, page a : paiement par carte en ligne) ; Sellsy (oui, page a : paiement en ligne par partenaires) ; Odoo (oui, page a : prestataires de paiement en ligne) ; Henrri (oui, page a : paiement par carte en ligne) ; Abby (oui, page a : paiement par carte) ; EBP (oui, page b : paiement en ligne) ; Qonto (oui, page a : paiement en ligne).
- **Ce que la société y gagne** : Être payé plus vite, sans ressaisir le paiement.
- **Ce que disent les règles** : absente : service soumis à l'éditeur (`outillage.md` l. 28). La règle est écrite ; le prestataire attend l'accord de l'éditeur. Tant qu'il n'est pas accepté, aucun écran ne l'annonce. Lignes : `integrations-et-paiement-en-ligne.md` l. 29 (« Le lien de paiement (décision de Claude du 13/12/2026) ») ; `integrations-et-paiement-en-ligne.md` l. 52 (« aucun écran de PILIQI ne les annonce, ni « bientôt », ni bouton grisé »).
- **La loi** : PILIQI reste hors des services de paiement (code monétaire et financier, L. 314-1, III, 7°, et L. 521-2, cités par integrations-et-paiement-en-ligne.md l. 17).
- **L'isolation** : Déjà réglée par la règle : compte du prestataire par établissement, lien secret par facture.
- **Partie de PILIQI et écrans** : Paiements et relances. Déjà décrits par la règle (lien de paiement, page du prestataire, versements).
- **Coût** : moyen.
- **Proposition** : QL11.

#### IE7 · Connecteurs vers d'autres outils

- **Ce que c'est** : Des branchements tout faits vers une boutique en ligne, un outil d'automatisation ou un logiciel comptable.
- **Qui l'a** : Square (oui, page a : intégrations nommées) ; Shopify POS (oui, page a : applications et intégrations) ; PayPal POS (ex-Zettle) (en partie, page b : outils d'e-commerce et de comptabilité) ; Lightspeed (oui, page a : suite d'intégrations) ; Tactill (oui, page b : Zapier) ; Zelty (oui, page a : plus de 150 partenaires) ; Axonaut (oui, page a : Zapier, boutiques en ligne) ; Sellsy (oui, page a : Zapier et autres) ; Abby (oui, page a : intégrations, Zapier) ; Pennylane (oui, page a : plus de 300 intégrations) ; Qonto (oui, page a : plus de 2 000 intégrations).
- **Ce que la société y gagne** : Les données passent d'un outil à l'autre sans ressaisie.
- **Ce que disent les règles** : absente : service soumis à l'éditeur (`outillage.md` l. 28). Service soumis à l'éditeur, un par un. Lignes : `integrations-et-paiement-en-ligne.md` l. 52 (« connecteurs d'outils comptables) restent hors de PILIQI tant que l'éditeur ne les a pas acceptés »).
- **La loi** : Aucune loi propre ; un outil qui enregistre des paiements de particuliers a sa propre attestation (api-et-webhooks.md l. 35).
- **L'isolation** : À écrire avec le service, s'il est accepté.
- **Partie de PILIQI et écrans** : Imports et exports. Aucun tant que le service n'est pas accepté.
- **Coût** : grand.
- **Proposition** : QL12.

#### IE6 · API publique

- **Ce que c'est** : Une interface documentée qui laisse un autre programme lire et écrire les données de la société.
- **Qui l'a** : Square (oui, page a : plateforme développeurs) ; Hiboutik (oui, page a : API) ; Tactill (oui, page b : API ouverte) ; Axonaut (oui, page a : API documentée) ; Sellsy (oui, page a : API) ; Abby (oui, page a : API documentée) ; Evoliz (oui, page a : API) ; EBP (oui, page b : API) ; Pennylane (oui, page a : API documentée) ; Inqom (oui, page b : connecteurs en API).
- **Ce que la société y gagne** : Relier PILIQI à un outil maison ou à un site.
- **Ce que disent les règles** : absente : service soumis à l'éditeur (`outillage.md` l. 28). Service soumis à l'éditeur ; la règle `api-et-webhooks.md` est prête s'il l'accepte. Lignes : `outillage.md` l. 28 (« API publique REST avec webhooks et OAuth 2.0) se soumet à l'éditeur, un par un »).
- **La loi** : Aucune loi propre ; l'API ne fait ni ticket ni clôture (caisse-et-clotures.md l. 30).
- **L'isolation** : Déjà écrite dans `api-et-webhooks.md` (jeton par établissement ou par société).
- **Partie de PILIQI et écrans** : Imports et exports. Déjà prévus par la règle si l'éditeur l'accepte.
- **Coût** : grand.
- **Proposition** : QL13.

#### AF3 · Lecture automatique des pièces (OCR)

- **Ce que c'est** : Le logiciel lit une facture ou un ticket photographié et remplit le fournisseur, la date et les montants.
- **Qui l'a** : Axonaut (oui, page a : dépenses créées par reconnaissance de caractères) ; Sellsy (en partie, page a : scan des factures fournisseurs) ; Odoo (oui, page a : numérisation et lecture assistée) ; Qonto (oui, page a : factures fournisseurs importées par l'IA).
- **Qui l'a aussi, côté cabinet (CE7)** : Pennylane (en partie, page b : révision automatisée) ; Inqom (oui, page b : l'IA lit chaque pièce).
- **Ce que la société y gagne** : Moins de saisie pour les charges et les achats.
- **Ce que disent les règles** : absente : service soumis à l'éditeur (`outillage.md` l. 28). Service soumis à l'éditeur. La facture électronique reçue donne déjà ses données sans lecture. Lignes : `emails-audit-fichiers.md` l. 100 (« n'existe qu'une fois son service accepté par l'éditeur »).
- **La loi** : La lecture ne remplace pas la pièce : la déduction suit la facture (CGI, art. 271, II, 1, a).
- **L'isolation** : À écrire avec le service : la pièce ne quitte l'établissement que vers ce service, s'il est accepté.
- **Partie de PILIQI et écrans** : Achats et fournisseurs. Aucun tant que le service n'est pas accepté.
- **Coût** : moyen.
- **Proposition** : QL14.

#### VC5 · Plan de salle et envoi en cuisine

- **Ce que c'est** : Les tables dessinées comme dans la salle, et chaque commande envoyée en cuisine sur un bon ou un écran.
- **Qui l'a** : Square (en partie, page a : écran de cuisine, produit à part) ; SumUp (oui, page a : plan de salle et envoi en cuisine, formule supérieure) ; Lightspeed (oui, page a : plans de salle, écran de cuisine, commande à table) ; Zelty (oui, page a : écran de cuisine, QR code, borne) ; L'Addition (oui, page b : envoi en cuisine, commande à table).
- **Ce que la société y gagne** : Un restaurant à service à table suit ses tables d'un coup d'œil et la cuisine reçoit les commandes sans papier perdu.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Les tables existent comme paniers en attente ; ni plan ni envoi en cuisine. L'idée 75 du site pose déjà la question. Lignes : `caisse-et-clotures.md` l. 32 (« Une table est un panier mis en attente, nommé par son numéro »).
- **La loi** : Aucune loi propre : une commande en cuisine n'est pas une vente ; la vente reste le ticket de la caisse sécurisée.
- **L'isolation** : Plan et bons de cuisine appartiennent à l'établissement.
- **Partie de PILIQI et écrans** : Vente et caisse. Caisse : « Plan de salle » ; bon de cuisine imprimé par le navigateur.
- **Coût** : moyen.
- **Proposition** : QL15.

#### DF10 · Suivi de l'ouverture d'un document

- **Ce que c'est** : Savoir quand le client a ouvert l'e-mail ou le document envoyé.
- **Qui l'a** : Axonaut (oui, page a : alerte quand le client consulte le document) ; Sellsy (oui, page a : suivi d'ouverture).
- **Ce que la société y gagne** : Relancer au bon moment.
- **Ce que disent les règles** : PILIQI l'a en partie. PILIQI garde l'état de remise de l'e-mail, pas son ouverture. Il ne pose que des traceurs exemptés de consentement. La page du lien d'un devis sait déjà quand le client la visite. Lignes : `emails-audit-fichiers.md` l. 23 (« et l'état de remise ») ; `ecrans.md` l. 43 (« il n'en pose que d'exemptés de consentement ») ; `devis.md` l. 39 (« dès la première visite »).
- **La loi** : Un pixel de suivi dans un e-mail lit le terminal du destinataire : il demande son consentement (loi n° 78-17 du 06/01/1978, art. 82).
- **L'isolation** : La date de la première visite du lien se garde sur le devis de l'établissement.
- **Partie de PILIQI et écrans** : Devis et factures. Devis : « Lien ouvert le … » sur la fiche du devis.
- **Coût** : petit.
- **Proposition** : QL16.

#### VC11 · Boutique en ligne

- **Ce que c'est** : Un site marchand fourni par le logiciel, relié au stock et à la caisse.
- **Qui l'a** : Square (oui, page a : boutique en ligne et retrait en boutique) ; Shopify POS (oui, page a : vente en ligne et retrait en boutique) ; Lightspeed (oui, page a : commande en ligne) ; Hiboutik (oui, page a : boutique web) ; Tactill (en partie, page b : site relié par l'API) ; Zelty (oui, page a : click and collect, livraison, plateformes) ; L'Addition (oui, page b : click and collect).
- **Ce que la société y gagne** : Vendre en ligne sans autre outil.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. La règle dit comment s'enregistrent les ventes d'une boutique en ligne ; aucune ne fait fournir la boutique par PILIQI. Lignes : `territoires-et-ventes-hors-de-france.md` l. 76 (« Une boutique en ligne en France vend comme tout établissement »).
- **La loi** : Vente à distance à un particulier : droit de rétractation de quatorze jours et ses informations (code de la consommation, L. 221-18) ; paiement en ligne soumis à l'éditeur.
- **L'isolation** : La boutique serait un établissement de la société, isolé comme les autres.
- **Partie de PILIQI et écrans** : Vente et caisse. Un site public par établissement, son panier, ses commandes, ses retours : un module entier.
- **Coût** : grand.
- **Proposition** : QL17.

#### CF5 · Campagnes d'e-mails ou de SMS

- **Ce que c'est** : Écrire à ses clients pour une promotion ou une nouveauté, depuis le logiciel.
- **Qui l'a** : Square (oui, page a : marketing par e-mail) ; SumUp (oui, page a : campagnes) ; Hiboutik (oui, page a : campagnes) ; Axonaut (oui, page a : campagnes SMS et e-mails) ; Sellsy (oui, page a : campagnes e-mail).
- **Ce que la société y gagne** : Faire revenir les clients.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, mais une règle en limite la forme. Aucune règle. La fiche du client ne garde aucun accord de prospection : il faudrait l'y ajouter. Lignes : `catalogue.md` l. 26 (« La fiche ne recueille que le nom, les adresses »).
- **La loi** : La prospection par e-mail ou SMS vers une personne physique demande son accord préalable, sauf pour des produits analogues vendus au même client, avec un refus simple dans chaque message (code des postes et des communications électroniques, L. 34-5). Le Conseil constitutionnel a jugé contraires à la Constitution ses sixième, huitième et avant-dernier alinéas, qui permettent de sanctionner deux fois les mêmes faits, abrogés au 31/10/2027 (décision n° 2026-1210 QPC du 25/06/2026, lue sur conseil-constitutionnel.fr) ; la règle de l'accord préalable n'est pas en cause.
- **L'isolation** : La liste d'envoi ne lirait que les clients de l'établissement.
- **Partie de PILIQI et écrans** : Clients et fidélité. Fiche du client (accord de prospection daté) ; « Campagnes » (message, liste, envoi, désinscription).
- **Coût** : grand.
- **Proposition** : QL18.

#### CF8 · Espace en ligne du client

- **Ce que c'est** : Une page où le client retrouve ses devis, ses factures et ses paiements.
- **Qui l'a** : Axonaut (oui, page a : portail client) ; Sellsy (oui, page a : portail client).
- **Ce que la société y gagne** : Moins de demandes de duplicata.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Le lien secret ne sert qu'au devis, au lien de paiement et à la facture reçue. Aucun compte client. Lignes : `devis.md` l. 38 (« Par un lien secret propre à cet envoi »).
- **La loi** : Aucune loi propre ; la facture envoyée reste celle de l'e-mail ou de la plateforme agréée.
- **L'isolation** : Un lien secret par client et par établissement, comme les autres liens secrets (isolation-et-lectures.md l. 94).
- **Partie de PILIQI et écrans** : Clients et fidélité. Page publique du client (liste de ses documents) ; fiche du client : « Envoyer son lien ».
- **Coût** : moyen.
- **Proposition** : QL19.

#### CF6 · Suivi des prospects et des affaires (CRM)

- **Ce que c'est** : Suivre les prospects, les relances commerciales et les affaires en cours, par étape.
- **Qui l'a** : Axonaut (oui, page a : suivi de prospection) ; Sellsy (oui, page a : pipelines).
- **Ce que la société y gagne** : Ne pas perdre une affaire.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, mais une règle en limite la forme. La fiche du client garde un seul contact, sans carnet ni liste. Un CRM demanderait de rouvrir cette règle. Lignes : `catalogue.md` l. 24 (« sans carnet d'adresses ni liste de contacts »).
- **La loi** : Données de prospects : règlement général sur la protection des données ; aucune loi fiscale.
- **L'isolation** : Les prospects seraient des fiches de l'établissement.
- **Partie de PILIQI et écrans** : Clients et fidélité. « Affaires » (étapes, montants, relances) ; fiche du prospect.
- **Coût** : grand.
- **Proposition** : QL20.

#### EQ5 · Planning et pointage des équipes

- **Ce que c'est** : Les horaires des vendeurs, et leurs arrivées et départs pointés.
- **Qui l'a** : Square (oui, page b : pointage et fiches de présence) ; Hiboutik (en partie, page b : planning et prise de rendez-vous).
- **Ce que la société y gagne** : Organiser la semaine et compter les heures.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Aucune règle. La paie se fait hors de PILIQI ; le pointage la nourrirait. Lignes : `missions-du-cabinet.md` l. 19 (« PILIQI ne calcule aucun bulletin »).
- **La loi** : Quand les salariés n'ont pas tous le même horaire collectif, l'employeur tient le décompte de leur durée du travail (code du travail, L. 3171-2).
- **L'isolation** : Le planning appartiendrait à l'établissement ; un vendeur de deux établissements aurait deux plannings.
- **Partie de PILIQI et écrans** : Équipe et droits. « Planning » de l'établissement ; pointage à la caisse.
- **Coût** : grand.
- **Proposition** : QL21.

#### EQ4 · Changement rapide de vendeur à la caisse (code court)

- **Ce que c'est** : Chaque vendeur passe la main sur le même poste avec un code court, sans retaper son identifiant et son mot de passe.
- **Qui l'a** : Odoo (oui, page b : badges ou codes des comptes de caisse).
- **Ce que la société y gagne** : Au comptoir, chacun encaisse à son nom sans perdre de temps.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, mais une règle en limite la forme. Sur un poste reconnu, chaque compte se connecte à chaque fois. Un code court serait une connexion plus faible. L'idée 39 du site pose déjà la question. Lignes : `connexion-et-securite.md` l. 30 (« où il se connecte à chaque fois (décision du 08/12/2026) »).
- **La loi** : Caisse sécurisée : chaque opération garde qui l'a faite (caisse-et-clotures.md).
- **L'isolation** : Le code ne vaudrait que sur un poste reconnu de l'établissement.
- **Partie de PILIQI et écrans** : Équipe et droits. Caisse : « Changer de vendeur » ; profil : « Mon code de caisse ».
- **Coût** : moyen.
- **Proposition** : QL22.

#### TB6 · Rapports construits à la demande

- **Ce que c'est** : Choisir ses colonnes, ses filtres et ses regroupements pour faire son propre rapport.
- **Qui l'a** : Sellsy (en partie, page a : rapports par collaborateur).
- **Ce que la société y gagne** : Répondre à une question que les graphiques ne posent pas.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, mais une règle en limite la forme. Aucune règle. Un rapport libre lirait tous les documents, ce que la règle de vitesse refuse. Lignes : `developpement.md` l. 35 (« aucun écran ne lit plus que ce qu'il montre ») ; `developpement.md` l. 37 (« Graphiques, chiffres clés et résumés lisent des tables de totaux, jamais tous les documents »).
- **La loi** : Aucune loi propre.
- **L'isolation** : Il ne lirait que les établissements de la portée du compte.
- **Partie de PILIQI et écrans** : Tableaux de bord. « Rapports » : choix des colonnes et des filtres.
- **Coût** : grand.
- **Proposition** : QL23.

#### CO6 · Comptabilité analytique

- **Ce que c'est** : Ranger les charges et les produits par axe (activité, chantier, projet) en plus des comptes.
- **Qui l'a** : EBP (oui, page c : axes analytiques).
- **Ce que la société y gagne** : Savoir ce que rapporte chaque activité.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Aucune règle. Les écritures naissent de chaque document de l'établissement ; l'établissement sert déjà d'axe. Lignes : `comptabilite.md` l. 25 (« Une écriture générée naît validée, dans la transaction du document ou de l'événement qui la fait »).
- **La loi** : Aucune obligation légale.
- **L'isolation** : Un axe appartiendrait à la société ou à l'établissement.
- **Partie de PILIQI et écrans** : Comptabilité. Réglages : « Axes » ; une colonne sur les écritures et les charges.
- **Coût** : grand.
- **Proposition** : QL24.

#### PS8 · Nomenclatures et fabrication

- **Ce que c'est** : Un article fabriqué qui consomme le stock de ses composants.
- **Qui l'a** : Axonaut (en partie, page a : contrôle de fabrication).
- **Ce que la société y gagne** : Le stock des matières premières suit la production.
- **Ce que disent les règles** : PILIQI l'a en partie. L'article fabriqué existe, sans stock ni composants. Lignes : `catalogue.md` l. 41 (« il n'a jamais de stock »).
- **La loi** : Aucune loi propre.
- **L'isolation** : Les composants seraient des produits de l'établissement.
- **Partie de PILIQI et écrans** : Produits et stock. Fiche de l'article fabriqué : « Composants » ; « Fabriquer ».
- **Coût** : grand.
- **Proposition** : QL25.

#### SE6 · Certification de sécurité (ISO 27001)

- **Ce que c'est** : Un organisme extérieur certifie la gestion de la sécurité de l'éditeur.
- **Qui l'a** : Pennylane (oui, page a : ISO 27001) ; Tiime (oui, page a : ISO 27001) ; Dougs (oui, page a : ISO 27001).
- **Ce que la société y gagne** : Rassurer les grandes sociétés et les cabinets.
- **Ce que disent les règles** : absente : aucune règle ne la prévoit, aucune ne s'y oppose. Aucune règle. Ce n'est pas une fonction du logiciel, mais une démarche de l'éditeur. Lignes : `outillage.md` l. 72 (« hébergement en France, chez Scaleway »).
- **La loi** : Aucune obligation pour PILIQI.
- **L'isolation** : Sans objet.
- **Partie de PILIQI et écrans** : Sécurité. Aucun ; une ligne du site si elle est obtenue.
- **Coût** : grand.
- **Proposition** : QL26.

#### PS7 · Transfert de stock entre établissements

- **Ce que c'est** : Faire passer de la marchandise d'un établissement à un autre de la même société.
- **Qui l'a** : Square (oui, page b : transfert de stock d'un point de vente à l'autre) ; Shopify POS (en partie, page a : stocks dans tous les emplacements) ; Hiboutik (oui, page b : transferts entre boutiques) ; EBP (en partie, page b : plusieurs dépôts).
- **Ce que la société y gagne** : Équilibrer le stock entre plusieurs boutiques.
- **Ce que disent les règles** : deux règles se contredisent. Deux règles se contredisent ; l'idée 181 du site est ouverte. Aucune proposition ici. Lignes : `achats-et-stock.md` l. 89 (« Transfert entre établissements de la société ») ; `societe-et-etablissements.md` l. 96 (« aucun transfert de marchandises entre établissements »).
- **La loi** : Sans objet ici.
- **L'isolation** : Sans objet ici.
- **Partie de PILIQI et écrans** : Produits et stock. Sans objet ici.
- **Coût** : moyen.
- **Proposition** : aucune (deux règles se contredisent ; l'idée 181 du site est ouverte).

### 4.2 Fonctions écartées par une règle (19)

Une décision ne se contredit pas : ces fonctions ont leur fiche, courte, sans proposition. Celles qu'aucun logiciel lu ne dit avoir (TV4, TH3, TH6, AP8) restent seulement dans les tableaux.

#### VC7 · Terminal de paiement relié à la caisse

- **Ce que c'est** : Le terminal de carte reçoit le montant de la caisse et lui renvoie le paiement.
- **Qui l'a** : Square (oui, page a : matériel de paiement de la marque) ; Shopify POS (oui, page a : paiements intégrés) ; SumUp (oui, page a : paiement par carte à la caisse) ; PayPal POS (ex-Zettle) (oui, page b : terminal tout-en-un de la marque) ; Lightspeed (oui, page a : paiements intégrés) ; Tactill (oui, page b : terminal relié à l'application) ; L'Addition (oui, page a : terminal relié à la caisse, paiement à table) ; Odoo (en partie, page b : terminaux externes connectés) ; Pennylane (en partie, page a : terminaux de paiement vendus) ; Qonto (en partie, page a : terminal de paiement vendu).
- **Ce que la société y gagnerait** : Pas de montant retapé, pas d'écart de caisse.
- **Ce que disent les règles** : écartée. Lignes : `paiements-et-avoirs.md` l. 33 (« PILIQI ne pilote aucun terminal de paiement sur place »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Vente et caisse ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### VC8 · Vente hors ligne, sans internet

- **Ce que c'est** : La caisse continue de vendre quand internet coupe, puis envoie les ventes au retour du réseau.
- **Qui l'a** : Lightspeed (oui, page a : sans connexion, synchronisé au retour du réseau) ; Tactill (oui, page b : fonctionne sans connexion) ; L'Addition (oui, page b : routeur qui crée un réseau interne) ; Odoo (oui, page b : session hors ligne, synchronisée à la reconnexion).
- **Ce que la société y gagnerait** : Ne jamais arrêter de vendre.
- **Ce que disent les règles** : écartée. Lignes : `caisse-et-clotures.md` l. 28 (« Pas de vente hors ligne »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Vente et caisse ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### VC9 · Pourboires encaissés avec la vente

- **Ce que c'est** : Le client ajoute un pourboire au paiement, et la caisse le compte à part.
- **Qui l'a** : PayPal POS (ex-Zettle) (oui, page b : pourboires payables à l'écran) ; Odoo (oui, page b : pourboires).
- **Ce que la société y gagnerait** : Les pourboires suivis sans calcul à la main.
- **Ce que disent les règles** : écartée. Lignes : `caisse-et-clotures.md` l. 29 (« Pas de pourboire dans PILIQI »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Vente et caisse ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### VC12 · Cartes cadeaux et bons d'achat

- **Ce que c'est** : Vendre et encaisser des cartes cadeaux ou des bons d'achat.
- **Qui l'a** : Square (oui, page b : cartes cadeaux électroniques) ; Odoo (oui, page b : cartes cadeaux).
- **Ce que la société y gagnerait** : Une vente de plus, surtout aux fêtes.
- **Ce que disent les règles** : écartée. Lignes : `catalogue.md` l. 59 (« PILIQI ne vend ni carte cadeau ni bon d'achat »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Vente et caisse ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### DF7 · Documents en langue étrangère ou en devise étrangère

- **Ce que c'est** : Un document écrit dans une autre langue, ou chiffré dans une autre monnaie.
- **Qui l'a** : Sellsy (oui, page a : plusieurs devises et langues) ; Odoo (oui, page a : plusieurs devises) ; Abby (oui, page a : devises et langues, formule supérieure) ; EBP (en partie, page b : plusieurs devises).
- **Ce que la société y gagnerait** : Facturer un client étranger dans sa langue ou sa monnaie.
- **Ce que disent les règles** : écartée. Lignes : `ecrans.md` l. 86 (« tout ce que PILIQI montre ou envoie est en français ») ; `territoires-et-ventes-hors-de-france.md` l. 78 (« en euros, seule monnaie des ventes »).
- **La loi** : Celle que cite la règle : loi n° 94-665 du 4 août 1994, art. 2 (citée par `ecrans.md` l. 86).
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Devis et factures ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### DF8 · Échéancier de paiement d'une facture (plusieurs échéances)

- **Ce que c'est** : Une facture payée en plusieurs échéances datées.
- **Qui l'a** : Odoo (en partie, page a : conditions de paiement réglables).
- **Ce que la société y gagnerait** : Étaler un paiement sans faire plusieurs factures.
- **Ce que disent les règles** : écartée. Lignes : `paiements-et-avoirs.md` l. 74 (« Une facture n'a qu'une échéance, sans échéancier »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Devis et factures ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### PR3 · Prélèvement SEPA des clients (mandat)

- **Ce que c'est** : Le client signe un mandat, et la société prélève ses factures sur son compte.
- **Qui l'a** : Axonaut (oui, page a : prélèvement automatique) ; Sellsy (oui, page a : prélèvement par un partenaire).
- **Ce que la société y gagnerait** : Être payé à date, sans relance.
- **Ce que disent les règles** : écartée. Lignes : `integrations-et-paiement-en-ligne.md` l. 17 (« PILIQI n'initie aucun paiement ») ; `integrations-et-paiement-en-ligne.md` l. 37 (« jamais le prélèvement SEPA ») (le prélèvement n'existe que pour l'abonnement à PILIQI, chez son prestataire (abonnements.md l. 52)).
- **La loi** : Celle que cite la règle : code monétaire et financier, L. 314-1, III, 7°, et L. 521-2 (cités par `integrations-et-paiement-en-ligne.md` l. 17).
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Paiements et relances ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### PR5 · Synchronisation bancaire automatique (agrégateur)

- **Ce que c'est** : Les opérations du compte bancaire arrivent d'elles-mêmes, par un service qui lit la banque.
- **Qui l'a** : Axonaut (oui, page a : connexion bancaire en temps réel) ; Sellsy (oui, page a : synchronisation bancaire) ; Abby (oui, page a : plus de 400 banques) ; Evoliz (oui, page a : comptes synchronisés chaque jour) ; EBP (oui, page c : synchronisation bancaire) ; Pennylane (oui, page b : connecteurs bancaires) ; Tiime (oui, page a : synchronisation selon l'offre) ; Indy (oui, page a : transactions synchronisées) ; Inqom (oui, page b : connexion aux banques) ; Dougs (oui, page a : transactions en temps réel).
- **Ce que la société y gagnerait** : Plus d'import de relevés.
- **Ce que disent les règles** : écartée. Lignes : `comptabilite.md` l. 90 (« sans aucun service extérieur ni clé de banque ») (l'agrégateur reste un service soumis à l'éditeur (outillage.md l. 28)).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Paiements et relances ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### PR6 · Paiement des fournisseurs depuis le logiciel (virements)

- **Ce que c'est** : Payer les fournisseurs par virement depuis le logiciel, ou par un fichier de virements.
- **Qui l'a** : Axonaut (oui, page a : paiement des fournisseurs) ; Odoo (en partie, page a : paiements groupés des fournisseurs) ; Evoliz (oui, page a : payer ses fournisseurs) ; Qonto (oui, page a : virements aux fournisseurs).
- **Ce que la société y gagnerait** : Payer sans ressaisir les coordonnées bancaires.
- **Ce que disent les règles** : écartée. Lignes : `catalogue.md` l. 104 (« PILIQI ne prépare aucun fichier de virements »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Paiements et relances ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### PR8 · Financement des factures (avance, affacturage)

- **Ce que c'est** : Une avance d'argent sur les factures à encaisser, par le logiciel ou un partenaire.
- **Qui l'a** : L'Addition (oui, page b : avance de trésorerie) ; Axonaut (oui, page a : avance de trésorerie) ; Qonto (oui, page a : financement) ; Shine (oui, page a : financement).
- **Ce que la société y gagnerait** : De la trésorerie tout de suite.
- **Ce que disent les règles** : écartée. Lignes : `paiements-et-avoirs.md` l. 60 (« PILIQI ne fait aucune opération de banque ») (le crédit est réservé aux établissements de crédit et aux sociétés de financement (code monétaire et financier, L. 511-5)).
- **La loi** : La règle n'en cite pas ; le crédit à titre habituel est réservé aux établissements de crédit et aux sociétés de financement (code monétaire et financier, L. 511-5, Légifrance, trouvé par recherche le 14/12/2026).
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Paiements et relances ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### PS6 · Lots, dates limites, numéros de série

- **Ce que c'est** : Suivre chaque lot, sa date limite ou chaque numéro de série.
- **Qui l'a** : Hiboutik (en partie, page b : numéros de série) ; Axonaut (en partie, page a : gestion des lots).
- **Ce que la société y gagnerait** : Retirer un lot rappelé, vendre d'abord ce qui périme.
- **Ce que disent les règles** : écartée. Lignes : `achats-et-stock.md` l. 97 (« ni numéro de lot ni date limite ») (l'IMEI d'un objet d'occasion est suivi (livre-de-police-et-occasion.md l. 39)).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Produits et stock ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### CN6 · Cartes de paiement pour les salariés

- **Ce que c'est** : Des cartes de paiement données aux salariés, rattachées à leurs dépenses.
- **Qui l'a** : Pennylane (oui, page a : compte et cartes) ; Qonto (oui, page a : cartes physiques et virtuelles) ; Shine (oui, page a : cartes).
- **Ce que la société y gagnerait** : Moins d'avances de frais par les salariés.
- **Ce que disent les règles** : écartée. Lignes : `integrations-et-paiement-en-ligne.md` l. 17 (« Hors des services de paiement ») ; `paiements-et-avoirs.md` l. 60 (« PILIQI ne fait aucune opération de banque ») (émettre une carte est un service de paiement ; PILIQI reste hors des services de paiement).
- **La loi** : Celle que cite la règle : code monétaire et financier, L. 314-1, III, 7°, et L. 521-2 (cités par `integrations-et-paiement-en-ligne.md` l. 17).
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Charges et notes de frais ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### TV2 · Déclaration de TVA télétransmise par la société seule

- **Ce que c'est** : La société sans comptable prépare et télétransmet seule sa déclaration de TVA.
- **Qui l'a** : Indy (en partie, page b : déclaration validée puis envoyée ; la TVA n'est pas détaillée).
- **Ce que la société y gagnerait** : Déclarer sans passer par l'espace en ligne de l'administration.
- **Ce que disent les règles** : écartée. Lignes : `declaration-de-tva.md` l. 27 (« une société sans cabinet lié ne la prépare pas dans PILIQI »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : TVA ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### TV6 · Guichet unique (OSS) des ventes à distance

- **Ce que c'est** : Déclarer la TVA des ventes à distance dans l'Union par le guichet unique.
- **Qui l'a** : Odoo (oui, page a : taxes du guichet unique).
- **Ce que la société y gagnerait** : Vendre à des particuliers de toute l'Union au-delà du seuil.
- **Ce que disent les règles** : écartée. Lignes : `territoires-et-ventes-hors-de-france.md` l. 73 (« refuse, avec un message clair, la vente qui ferait dépasser 10 000 € »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : TVA ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### CO5 · Liasse et comptes annuels déposés depuis le logiciel

- **Ce que c'est** : Déposer la liasse fiscale et les comptes annuels depuis le logiciel.
- **Qui l'a** : Indy (oui, page b : liasse transmise à l'administration ou à l'organisme agréé) ; Inqom (oui, page b : liasse télétransmise).
- **Ce que la société y gagnerait** : Pas de double saisie sur un autre service.
- **Ce que disent les règles** : écartée. Lignes : `production-comptable-du-cabinet.md` l. 38 (« PILIQI ne dépose ni la liasse »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Comptabilité ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### CE6 · Paie : bulletins calculés

- **Ce que c'est** : Calculer les bulletins de paie des salariés.
- **Qui l'a** : ACD (oui, page a : établissement des paies) ; Dougs (oui, page a : fiches de paie et DSN).
- **Ce que la société y gagnerait** : La paie dans le même outil.
- **Ce que disent les règles** : écartée. Lignes : `missions-du-cabinet.md` l. 19 (« PILIQI ne calcule aucun bulletin »).
- **La loi** : Celle que cite la règle : C. trav., L. 3243-2 (cité par `missions-du-cabinet.md` l. 19).
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Cabinet et échanges ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### TH2 · Application à installer (iOS, Android)

- **Ce que c'est** : Une application à installer sur le téléphone ou la tablette.
- **Qui l'a** : Square (oui, page a : application iOS et Android) ; Shopify POS (oui, page a : application mobile) ; PayPal POS (ex-Zettle) (oui, page a : application iOS et Android) ; Tactill (oui, page b : application) ; Zelty (oui, page a : pilotage depuis smartphone) ; Axonaut (oui, page a : applications iOS et Android) ; Sellsy (oui, page a : application mobile) ; Henrri (oui, page a : application iOS et Android) ; Abby (oui, page a : application iOS et Android) ; Evoliz (oui, page a : application mobile) ; Pennylane (oui, page a : application mobile) ; Tiime (oui, page a : application mobile) ; Indy (oui, page a : application mobile) ; ACD (oui, page a : web et mobile) ; Dougs (oui, page a : application mobile) ; Qonto (oui, page a : application mobile) ; Shine (oui, page a : application mobile).
- **Ce que la société y gagnerait** : Une icône sur l'écran d'accueil et les notifications du téléphone.
- **Ce que disent les règles** : écartée. Lignes : `ecrans.md` l. 36 (« sans application à installer »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Téléphone et hors ligne ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### TH5 · Le téléphone sert de terminal de paiement sans contact

- **Ce que c'est** : Le téléphone encaisse une carte sans contact, sans terminal.
- **Qui l'a** : Square (oui, page a : paiement sans contact sur téléphone) ; PayPal POS (ex-Zettle) (oui, page a : paiement sans contact sur téléphone) ; L'Addition (oui, page a : paiement sans contact sur iPhone) ; Henrri (en partie, page a : encaissement sur mobile) ; Indy (oui, page a : paiement sans contact sur téléphone).
- **Ce que la société y gagnerait** : Encaisser partout sans matériel.
- **Ce que disent les règles** : écartée. Lignes : `paiements-et-avoirs.md` l. 33 (« PILIQI ne pilote aucun terminal de paiement sur place »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Téléphone et hors ligne ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

#### AP3 · Essai gratuit

- **Ce que c'est** : Utiliser le logiciel gratuitement quelques jours avant de payer.
- **Qui l'a** : Shopify POS (oui, page a : essai gratuit) ; Hiboutik (oui, page a : compte gratuit, options payantes) ; Sellsy (oui, page a : essai gratuit) ; Henrri (oui, page a : formule gratuite) ; Abby (oui, page a : 14 jours) ; Evoliz (oui, page a : 15 jours) ; Tiime (oui, page a : 60 jours) ; Indy (oui, page a : formule gratuite) ; Dougs (oui, page a : 30 jours) ; Shine (oui, page a : 30 jours).
- **Ce que la société y gagnerait** : Essayer avec ses propres données.
- **Ce que disent les règles** : écartée. Lignes : `abonnements.md` l. 23 (« il n'y a pas de période d'essai »).
- **La loi** : la règle n'en cite pas ; sans objet : écartée par la règle.
- **L'isolation** : sans objet : écartée par la règle.
- **Partie de PILIQI et écrans** : Aide et prise en main ; sans objet : écartée par la règle.
- **Coût** : sans objet : écartée par la règle.
- **Proposition** : aucune (écartée par la règle).

### 4.3 Écarts sans fiche

- **FE7** Le logiciel est lui-même plateforme agréée : Pennylane (oui, page a : se dit immatriculée plateforme agréée) ; Indy (oui, page a : se dit immatriculée plateforme agréée) ; Dougs (oui, page a : se dit certifiée par l'État) ; Shine (oui, page a : se présente comme plateforme agréée). PILIQI passe par une plateforme agréée, ce que la loi permet ; ce n'est pas une fonction qui manque à la société.
- **CN5** Suivi du remboursement des frais d'un salarié, **TB7** objectifs de chiffre d'affaires, **SE3** connexion par un compte Google ou Microsoft, **SE2** clés d'accès, **AP7** service de reprise par l'éditeur : aucun logiciel lu ne le dit sur les pages lues ; pas de fiche. Le remboursement d'une note de frais se voit déjà au rapprochement du compte `4216` (`comptabilite.md` l. 47 et 58).

## 5. Ce que PILIQI fait mieux

Les points où PILIQI fait mieux que tous les logiciels lus, ou presque, vrais selon ses règles. « Aussi chez » compte les logiciels dont les pages lues disent avoir la même fonction ; un « ? » n'y compte pas, et une page de présentation ne dit pas tout : ces points restent à dire sans jamais comparer (idées 3 et 5 du site). Chaque point a son idée de site : une idée nouvelle (300 et suivantes, `idees-site.md`) ou une idée déjà retenue.

### 5.1 Comparés aux logiciels lus

1. **Tout dans un seul logiciel, le comptable compris.** Caisse sécurisée, factures, achats et stock, TVA, comptabilité générale et FEC, et l'espace du cabinet d'expertise comptable sur les mêmes données que son client.
   - Aussi chez : VC10 : 4 oui, 2 en partie ; CO2 : 2 oui, 0 en partie ; CE1 : 3 oui, 0 en partie ; toutes ensemble : 0.
   - Règles : `caisse-et-clotures.md` l. 38 (« L'établissement clôture sa journée par un bouton ») ; `comptabilite.md` l. 13 (« Le FEC de la société se produit et se télécharge ») ; `cabinets.md` l. 66 (« L'espace du cabinet est un panneau à lui ») ; `cabinets.md` l. 40 (« le client lié la lit en lecture seule, sur les mêmes écrans (vue miroir) »).
   - Idée de site : idées déjà retenues 8, 197.

2. **Chaque établissement strictement isolé.** Plusieurs logiciels lus gèrent plusieurs points de vente ; les pages lues ne disent rien de ce qu'un point de vente voit des autres.
   - Aussi chez : TB5 : 8 oui, 0 en partie.
   - Règles : `isolation-et-lectures.md` l. 21 (« dans une société chaque établissement est strictement isolé »).
   - Idée de site : idée déjà retenue 41.

3. **La question du comptable posée sur la pièce même.** Le cabinet marque chaque pièce « Traitée » ou y pose sa question ; le client répond sur la fiche de la pièce.
   - Aussi chez : CE2 : 0 oui, 0 en partie.
   - Règles : `cabinets.md` l. 25 (« y pose une question au client »).
   - Idée de site : idée déjà retenue 202.

4. **La CA3 préparée par le cabinet, l'accord du propriétaire par double authentification.** Seul le propriétaire donne l'accord ; le cabinet télétransmet dès l'accord, et l'accusé revient dans les deux espaces.
   - Aussi chez : TV3 : 1 oui, 1 en partie.
   - Règles : `declaration-de-tva.md` l. 36 (« Seul le propriétaire donne l'accord de la société sur une CA3 préparée par le cabinet lié »).
   - Idée de site : idée déjà retenue 201.

5. **Achats en double et comptes bancaires des fournisseurs vérifiés.** Une même pièce saisie deux fois est signalée ; un compte bancaire nouveau ou différent attend la confirmation du propriétaire.
   - Aussi chez : AF4 : 0 oui, 0 en partie ; AF5 : 0 oui, 0 en partie ; toutes ensemble : 0.
   - Règles : `tableau-de-bord.md` l. 42 (« la carte « Achats à vérifier » ») ; `tableau-de-bord.md` l. 43 (« que seul le propriétaire confirme ou refuse »).
   - Idée de site : idée nouvelle 300.

6. **La TVA déductible proposée, avec sa raison.** Chaque ligne de charge reçoit sa TVA déductible proposée et une phrase qui dit pourquoi.
   - Aussi chez : CN7 : 0 oui, 0 en partie.
   - Règles : `charges-et-tva.md` l. 56 (« donne sa TVA déductible proposée, chaque fois avec une phrase grise qui dit pourquoi »).
   - Idée de site : idée déjà retenue 29.

7. **La marchandise reçue avant la facture.** La réception se valide « Facture à recevoir » : le stock entre au coût attendu, sans TVA tant que la facture manque.
   - Aussi chez : AF6 : 0 oui, 1 en partie.
   - Règles : `achats-et-stock.md` l. 28 (« un achat dont la marchandise arrive avant la facture se valide « Facture à recevoir » »).
   - Idée de site : idée nouvelle 302.

8. **La marge au coût moyen, comparée à l'année précédente.** Le grand livre du stock donne le coût moyen ; les graphiques montrent la marge brute et se comparent à l'année précédente.
   - Aussi chez : PS9 : 0 oui, 0 en partie ; TB3 : 0 oui, 0 en partie ; TB4 : 1 oui, 0 en partie ; toutes ensemble : 0.
   - Règles : `achats-et-stock.md` l. 61 (« Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme ») ; `tableau-de-bord.md` l. 78 (« « Comparer avec l'année précédente » ») ; `tableau-de-bord.md` l. 79 (« marge brute des articles suivis au coût moyen rejoué du grand livre »).
   - Idée de site : idée nouvelle 303.

9. **Facture électronique : chaque facture reçue à son établissement, l'e-reporting à chaque clôture.** Une facture reçue va d'elle-même à l'établissement que désigne son SIRET ; les ventes aux particuliers se déclarent par clôture du jour.
   - Aussi chez : FE6 : 0 oui, 0 en partie ; FE3 : 3 oui, 0 en partie ; toutes ensemble : 0.
   - Règles : `facture-electronique.md` l. 30 (« elle est attribuée automatiquement à l'établissement ») ; `facture-electronique.md` l. 101 (« Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations »).
   - Idée de site : idées déjà retenues 48, 51.

10. **Les métiers réglementés tenus par la loi.** « Sur place » ou « À emporter » à chaque vente d'un restaurant, taxe de séjour au réel, livre de police numéroté sans trou, TVA sur la marge.
   - Aussi chez : TV8 : 0 oui, 0 en partie.
   - Règles : `prix-et-tva.md` l. 50 (« chaque ticket ou facture d'un établissement « Restauration » choisit « Sur place » ou « À emporter » ») ; `hebergement-chantiers-location.md` l. 24 (« Taxe de séjour au réel ») ; `livre-de-police-et-occasion.md` l. 36 (« chaque objet reçoit un numéro d'ordre, reporté sur l'objet, à la suite des précédents, sans trou ») ; `prix-et-tva.md` l. 140 (« se taxent de plein droit sur la marge »).
   - Idée de site : idées déjà retenues 73, 82.

11. **Le remboursement noté avec l'avoir.** À un retour, le vendeur choisit « Avoir » ou « Remboursement » et son mode ; PILIQI note le remboursement sans faire d'opération de banque.
   - Aussi chez : PR7 : 0 oui, 0 en partie.
   - Règles : `paiements-et-avoirs.md` l. 58 (« « Avoir » ou « Remboursement », avec son mode (décision de l'éditeur du 12/12/2026) ») ; `paiements-et-avoirs.md` l. 60 (« PILIQI note le remboursement avec son mode, sa date, son montant et sa référence »).
   - Idée de site : idée nouvelle 304.

12. **Une équipe sans adresse e-mail, des droits cochés un à un.** Un vendeur n'a pas besoin d'adresse e-mail ; chaque compte a ses autorisations, dans les établissements choisis.
   - Aussi chez : EQ3 : 0 oui, 0 en partie ; EQ1 : 7 oui, 1 en partie ; EQ2 : 0 oui, 0 en partie ; toutes ensemble : 0.
   - Règles : `connexion-et-securite.md` l. 23 (« L'adresse e-mail de tout autre compte est facultative ») ; `comptes-et-equipe.md` l. 37 (« et coche ses autorisations »).
   - Idée de site : idées déjà retenues 37, 38.

13. **Les alertes de connexion et la liste des appareils.** Un e-mail part à chaque connexion depuis un appareil jamais vu ; le profil liste les appareils connectés et les déconnecte.
   - Aussi chez : SE7 : 0 oui, 0 en partie.
   - Règles : `connexion-et-securite.md` l. 48 (« quand son compte se connecte depuis un appareil jamais vu ») ; `connexion-et-securite.md` l. 58 (« « Déconnecter tous les autres appareils » »).
   - Idée de site : idée nouvelle 305.

14. **La lettre de mission signée dans le logiciel.** Le signataire du cabinet signe d'abord, puis le propriétaire du client, chacun avec la double authentification ; la lettre signée est copiée dans la société.
   - Aussi chez : CE4 : 0 oui, 0 en partie.
   - Règles : `equipe-du-cabinet.md` l. 63 (« Le signataire signe d'abord, avec la double authentification redemandée ») ; `isolation-cabinets.md` l. 59 (« copiés dans la société comme un livrable remis »).
   - Idée de site : idée nouvelle 306.

15. **La démonstration ouverte, sans inscription.** Dix logiciels lus proposent un essai gratuit ; la démonstration de PILIQI s'ouvre sans inscription, sans compte et sans formulaire.
   - Aussi chez : AP1 : 0 oui, 0 en partie.
   - Règles : `demonstration.md` l. 20 (« sans inscription, sans compte et sans formulaire »).
   - Idée de site : idée déjà retenue 136.

16. **Partir avec tout, garder dix ans.** L'export complet se livre dans les 30 jours ; l'exercice clos de la caisse donne une archive signée, conservée dix ans.
   - Aussi chez : IE5 : 0 oui, 0 en partie.
   - Règles : `outillage.md` l. 75 (« PILIQI livre l'export complet dans les 30 jours ») ; `caisse-et-clotures.md` l. 65 (« l'exercice clos donne une archive signée, conservée dix ans »).
   - Idée de site : idées déjà retenues 110, 111.

17. **Les ventes dans l'Union préparées chaque mois.** Deux listes par mois, une ligne par numéro de TVA du client, tous les établissements réunis.
   - Aussi chez : TV5 : 0 oui, 0 en partie.
   - Règles : `territoires-et-ventes-hors-de-france.md` l. 115 (« prépare, pour un mois, deux listes »).
   - Idée de site : idée déjà retenue 184.

18. **La comptabilité reprise là où elle s'arrête.** Le bilan d'ouverture s'importe du FEC de l'exercice précédent ou d'une balance, et se contrôle équilibré.
   - Aussi chez : IE3 : 0 oui, 0 en partie.
   - Règles : `comptabilite.md` l. 81 (« importé d'un FEC de l'exercice précédent ») ; `comptabilite.md` l. 81 (« il se contrôle équilibré »).
   - Idée de site : idée nouvelle 307.

### 5.2 Atouts tenus par les règles, non comparés

Ces points ne sont pas dans la grille des 135 fonctions : aucune page lue n'a été examinée pour eux. Ils restent des atouts de PILIQI selon ses règles, sans prétendre que les autres ne les ont pas.

19. **L'avertissement sous le prix d'achat.** Une remise qui fait passer une ligne sous son seuil avertit, sans bloquer la vente, et l'avertissement s'inscrit au journal d'audit.
   - Aussi chez : non comparée : hors de la grille des 135 fonctions.
   - Règles : `prix-et-tva.md` l. 36 (« « Ce prix est sous votre prix d'achat. » »).
   - Idée de site : idée nouvelle 301.

20. **L'outre-mer et ses taux.** Guadeloupe, Martinique et La Réunion ont leurs taux propres, proposés d'office.
   - Aussi chez : non comparée : hors de la grille des 135 fonctions.
   - Règles : `prix-et-tva.md` l. 44 (« Guadeloupe, Martinique et La Réunion : 8,5 %, 2,1 %, 1,75 %, 1,05 % et 0 %. »).
   - Idée de site : idée déjà retenue 88.

21. **Un calcul fait une seule fois, ligne par ligne.** Chaque vente se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne.
   - Aussi chez : non comparée : hors de la grille des 135 fonctions.
   - Règles : `prix-et-tva.md` l. 72 (« se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne »).
   - Idée de site : idée déjà retenue 18.

## 6. Ce qui reste douteux

- Les pages lues sont des pages de présentation, résumées à la lecture : une fonction qu'elles taisent reste « ? », et ce qu'elles disent n'est pas vérifié.
- Lightspeed n'a été lu que sur sa page de restauration ; la page de Sellsy a été coupée à 100 000 caractères.
- Les règles ont été lues par sections ciblées, pour chaque fonction, et non chaque fichier en entier.
- Le calcul des indemnités kilométriques (QL6) touche un montant : il est soumis à l'éditeur avant toute règle.
- Les références de loi viennent de pages de Légifrance, du BOFiP, d'impots.gouv.fr et du Conseil constitutionnel lues ou trouvées par recherche le 14/12/2026 ; certaines pages de Légifrance ont refusé la lecture directe (erreur 403) : les articles cités (CGI 267, 271, 289 ; C. com. ; C. conso. L. 221-18 ; CMF L. 511-5 ; C. trav. L. 3171-2) sont à relire en version en vigueur avant d'écrire une règle.
- Les pages lues de Tiime et de Qonto ne disent pas si ces logiciels sont eux-mêmes plateforme agréée.
