---
paths:
  - "app/Domain/Facturation/**/*{Caisse,Panier,Ticket,ContexteDeVente,GardesDeLaVente}*"
  - "app/Filament/App/**/*{Caisse,Panier,Ticket,ContexteDeVente,GardesDeLaVente}*"
  - "app/Policies/*{Caisse,Panier,Ticket,ContexteDeVente,GardesDeLaVente}*"
  - "tests/**/*{Caisse,Panier,Ticket,ContexteDeVente,GardesDeLaVente}*"
  - "database/migrations/*_create_paniers_caisse_table.php"
---

# Caisse

Vente au comptoir (route `caisse`) : panier, ticket, encaissement, ventes en attente, tables d’un établissement « Restauration », séjour et dépôts vendus à la caisse, déclinaisons et remise de fidélité, remise du ticket. Ses gestes portent leur jeton unique dans `actions_traitees`, table de tous de `commun/demandes-repetees`, qu’elle écrit par les actions de ce fichier commun.

## Boutons qui l’ouvrent

- « Caisse » (entrée de menu) : Menus de la maquette : propriétaire, responsable, vendeur, observateur ; jamais dans un établissement d’un cabinet. Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Ajouter un produit | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Ajoute le produit au panier en cours du vendeur. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Ajouter un service | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Ajoute le service au panier en cours du vendeur. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Encaisser | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Émet le ticket, ou la facture, du panier avec ses paiements, sort le stock et vide le panier ; la première vente ouvre la caisse du vendeur. | `factures`, `lignes_facture`, `sequences_documents`, `paiements`, `paiement_allocations`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles`, `clotures_caisse_personnelles_paiements`, `paniers_caisse`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `totaux_avoirs_ouverts`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `sejours`, `lignes_sejour`, `totaux_depots_jour`, `avoirs`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `traces_evenements` | caisse-et-clotures.md:18, caisse-et-clotures.md:120, demandes-repetees.md:14, comptabilite.md:26, hebergement-chantiers-location.md:45 |
| Valider le séjour | C8.7, N8.2 | Ajoute au panier les nuitées saisies et leur taxe de séjour. | `paniers_caisse` | hebergement-chantiers-location.md:31, caisse-et-clotures.md:27 |
| Imprimer | E1.2, N6.12 | Imprime le ticket et marque sa première impression et le choix de sa remise. | `factures` | caisse-et-clotures.md:102, caisse-et-clotures.md:104 |
| Abandonner la vente | E12.6, E6.1, E8.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Vide le panier et inscrit la vente abandonnée au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:87 |
| Déplacer | E12.6, E6.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Change l’ordre des lignes du panier. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Supprimer | E12.6, E6.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Retire la ligne du panier et l’inscrit au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:87 |
| Mettre sur la chambre | E8.1 | Confirmé, porte le panier sur la note du séjour choisi, sans rien encaisser. | `lignes_sejour`, `sejours`, `paniers_caisse` | hebergement-chantiers-location.md:55 |
| Choisir Marron | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Choisir cette déclinaison | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Choisir Bleu | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | demandes-repetees.md:14, caisse-et-clotures.md:89 |
| Abandonner un panier | N6.11 | Abandonne un panier en attente et l’inscrit au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:87 |
| Reprendre | N6.11, N8.12 | Reprend le panier ou la table en attente, ses prix relus sur les fiches. | `paniers_caisse` | caisse-et-clotures.md:27, caisse-et-clotures.md:32 |
| Appliquer 5 % | N6.16 | Applique la remise de fidélité au panier. | `paniers_caisse` | catalogue.md:83 |
| Valider | N6.3 | Garde le choix de remise du ticket et l’envoie par e-mail s’il est demandé. | `factures`, `envois_documents` | caisse-et-clotures.md:100, caisse-et-clotures.md:102 |
| Imprimer l’addition | N8.12 | Imprime l’addition provisoire et l’inscrit au journal des événements. | `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:33, caisse-et-clotures.md:87 |
| Mettre en attente | E6.1, N19.14, N6.16 | Garde le panier en attente sous un nom libre. | `paniers_caisse` | caisse-et-clotures.md:27 |
| Ouvrir la table | N8.1, N8.12 | Ouvre une table : un panier en attente, vide, nommé par son numéro. | `paniers_caisse` | caisse-et-clotures.md:32 |
| Envoyer par e-mail | N6.2 | Envoie le ticket retrouvé à l’adresse du client. | `envois_documents` | emails-audit-fichiers.md:25, emails-audit-fichiers.md:26 |

### Sans effet

- Ajouter un mode de paiement
- Proposer la détaxe
- Ajouter une nuitée
- Recevoir un dépôt
- Rendre un dépôt
- Se connecter
- Inscrire ma société
- Écrire à l’éditeur
- Transformer en facture

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.7 | `images-module-08/C8.7-sejour-de-plus-de-trente-nuitees`, `images-module-08/C8.7-sejour-refuse-sans-motif` | Caisse ; Client ; Produits et services ; Règlement |
| E1.2 | `images-module-1b/E1.2-facture-mention-liquidation` | Caisse ; Client ; Produits et services ; Règlement |
| E12.6 | `images-module-1d/images-module-12-E12.6-caisse-detaxe`, `images-module-1d/images-module-12-E12.6-caisse-prix-total`, `images-module-1d/images-module-12-E12.6-caisse-reprise`, `images-module-1d/images-module-12-E12.6-caisse-reprise-deja-utilisee` | Caisse ; Client ; Produits et services ; Règlement |
| E5.10 | `images-module-05/E5.10-caisse-contributions-et-avertissements` | Caisse ; Client ; Produits et services ; Règlement |
| E6.1 | `images-module-1d/images-module-06-E6.1-caisse-client-non-resident`, `images-module-1d/images-module-06-E6.1-caisse-connexion-perdue`, `images-module-1d/images-module-06-E6.1-caisse-garantie-legale`, `images-module-06/E6.1-caisse-journee-cloturee`, `images-module-06/E6.1-caisse-lecture-seule`, `images-module-06/E6.1-caisse-numero-tgca-a-saisir`, `images-module-06/E6.1-caisse-ouverte-ailleurs`, `images-module-06/E6.1-caisse-refus-especes`, `images-module-06/E6.1-caisse-regime-de-tva-a-choisir`, `images-module-1d/images-module-06-E6.1-caisse-remise-et-attente`, `images-module-06/E6.1-caisse-retrouver-un-ticket`, `images-module-06/E6.1-caisse-societe-non-validee`, `images-module-1d/images-module-06-E6.1-caisse-titres-restaurant` | Caisse ; Client ; Produits et services ; Règlement |
| E8.1 | `images-module-1d/images-module-08-E8.1-caisse-hebergement-mettre-sur-la-chambre`, `images-module-1d/images-module-08-E8.1-caisse-hebergement-nuitee`, `images-module-1d/images-module-08-E8.1-caisse-location-depots`, `images-module-1d/images-module-08-E8.1-caisse-restauration-a-emporter`, `images-module-1d/images-module-08-E8.1-caisse-restauration-sur-place`, `images-module-1d/images-module-08-E8.1-caisse-restauration-tables` | Caisse ; Client ; Produits et services ; Règlement |
| F12.9 | `images-module-12/F12.9-caisse` | Caisse ; Client ; Produits et services ; Règlement |
| N12.6 | `images-module-12/N12.6-caisse-apres-abandon-vente` | Caisse ; Client ; Produits et services ; Règlement |
| N19.14 | `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse`, `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-recherche`, `images-module-19/N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock` | Caisse ; Client ; Produits et services ; Règlement |
| N26.2 | `images-module-26/N26.2-maintenance-caisse-15-minutes`, `images-module-26/N26.2-maintenance-caisse-pendant` | Caisse ; Client ; Produits et services ; Règlement |
| N6.11 | `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen`, `images-module-06/N6.11-ventes-en-attente`, `images-module-06/N6.11-ventes-en-attente-repris-ailleurs` | Enregistrer un paiement reçu ; Du paiement reçu à son enregistrement ; Choisissez le mode ; Indiquez la date de réception ; Restez dans les bornes ; Imputez le paiement ; La date, les espèces, les co… |
| N6.12 | `images-module-06/N6.12-ticket-80-mm`, `images-module-06/N6.12-ticket-80-mm-duplicata-saint-martin` | Caisse ; Client ; Produits et services ; Règlement |
| N6.16 | `images-module-06/N6.16-remise-de-fidelite-appliquee`, `images-module-06/N6.16-remise-de-fidelite-proposee`, `images-module-06/N6.16-remise-de-fidelite-proposee-sous-le-seuil`, `images-module-06/N6.16-remise-de-fidelite-proposee-vendeur` | Caisse ; Client ; Produits et services ; Règlement |
| N6.2 | `images-module-06/N6.2-retrouver-un-ticket`, `images-module-06/N6.2-retrouver-un-ticket-aucun`, `images-module-06/N6.2-retrouver-un-ticket-plusieurs`, `images-module-06/N6.2-retrouver-un-ticket-transforme`, `images-module-06/N6.2-retrouver-un-ticket-trouve` | Caisse ; Client ; Produits et services ; Règlement |
| N6.3 | `images-module-06/N6.3-ticket`, `images-module-06/N6.3-ticket-adresse-invalide`, `images-module-06/N6.3-ticket-e-mail-non-parti`, `images-module-06/N6.3-ticket-envoi-par-e-mail`, `images-module-06/N6.3-ticket-garantie-legale`, `images-module-06/N6.3-ticket-prestation` | Caisse ; Client ; Produits et services ; Règlement |
| N8.1 | `images-module-08/N8.1-caisse-apres-abandon-vente` | Caisse ; Client ; Produits et services ; Règlement |
| N8.12 | `images-module-08/N8.12-addition-provisoire`, `images-module-08/N8.12-nouvelle-table`, `images-module-08/N8.12-nouvelle-table-numero-deja-ouvert`, `images-module-08/N8.12-table-modifiee`, `images-module-08/N8.12-tables`, `images-module-08/N8.12-tables-aucune` | Caisse ; Client ; Produits et services ; Règlement |
| N8.2 | `images-module-08/N8.2-sejour`, `images-module-08/N8.2-sejour-exoneres-et-domicilie`, `images-module-08/N8.2-sejour-formule-petit-dejeuner`, `images-module-08/N8.2-sejour-meuble-sans-numero`, `images-module-08/N8.2-sejour-non-classe`, `images-module-08/N8.2-sejour-plafond`, `images-module-08/N8.2-sejour-plateforme`, `images-module-08/N8.2-sejour-refus-aucun-tarif`, `images-module-08/N8.2-sejour-refus-depart-avant-arrivee`, `images-module-08/N8.2-sejour-refus-exoneres` | Caisse ; Client ; Produits et services ; Règlement |

## Boutons qui ouvrent

- « Client comptoir » (C8.7)
- « Chercher un client » (C8.7)
- « Retour d’un ticket » (E12.6) : N6.2 · Retrouver un ticket
- « En savoir plus : TVA % » (E12.6)
- « Retrouver un ticket » (E6.1) : N6.2 · Retrouver un ticket
- « Mme Sophie Le Goff » (E8.1)
- « Tables (3) » (E8.1) : N8.12 · Caisse
- « Aller au contenu » (N6.11)
- « Menu » (N6.11)
- « Lucas Bernard » (N6.16)
- « Inès Garnier » (N6.16)
- « Nouvelle table » (N8.12) : N8.12 · Caisse

## Mène à

- `acces/connexion` : « Se connecter »
- `acces/inscription` : « Inscrire ma société »
- `etablissement/avoirs` : « Retour d’articles », « Retour d’un ticket »
- `etablissement/clients` : « Nouveau client »
- `etablissement/contrats-de-location` : « Recevoir un dépôt », « Rendre un dépôt »
- `etablissement/factures` : « Nouveau client », « Transformer en facture »
- `etablissement/produits` : « Annuler », « Choisir Marron », « Fermer »
- `site-public/conditions-generales` : « Conditions générales »
- `site-public/cookies-et-traceurs` : « Cookies et traceurs », « « Cookies et traceurs » »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `paniers_caisse` : panier en cours d'un vendeur, ou panier et table mis en attente, qui ne réserve aucun stock et ne fige aucun prix.

## Lot

- L24, L30, L31, L33, L43, L94, L95, L96

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/stock`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
caisse-et-clotures.md:18
caisse-et-clotures.md:27
caisse-et-clotures.md:29
caisse-et-clotures.md:30
caisse-et-clotures.md:31
caisse-et-clotures.md:32
caisse-et-clotures.md:33
caisse-et-clotures.md:34
caisse-et-clotures.md:112
comptes-et-equipe.md:93
lois-a-relire.md:78
