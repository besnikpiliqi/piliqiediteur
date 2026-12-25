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

- « Caisse » (entrée de menu) : Menus de la maquette : propriétaire, responsable, vendeur, observateur ; jamais dans un établissement d’un cabinet. Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (« Comptes et équipe », « Vendeurs et tableau de bord »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Ajouter un produit | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Ajoute le produit au panier en cours du vendeur. | `paniers_caisse` | DRE14, CAC89 |
| Ajouter un service | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Ajoute le service au panier en cours du vendeur. | `paniers_caisse` | DRE14, CAC89 |
| Encaisser | C8.7, E1.2, E12.6, E5.10, E6.1, E8.1, F12.9, N12.6, N19.14, N26.2, N6.11, N6.12, N6.16, N6.2, N6.3, N8.1, N8.12, N8.2 | Émet le ticket, ou la facture, du panier avec ses paiements, sort le stock et vide le panier ; la première vente ouvre la caisse du vendeur. | `factures`, `lignes_facture`, `sequences_documents`, `paiements`, `paiement_allocations`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles`, `clotures_caisse_personnelles_paiements`, `paniers_caisse`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `totaux_avoirs_ouverts`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `sejours`, `lignes_sejour`, `totaux_depots_jour`, `avoirs`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `traces_evenements` | CAC18, CAC120, DRE14, CPT26, HCL45 |
| Valider le séjour | C8.7, N8.2 | Ajoute au panier les nuitées saisies et leur taxe de séjour. | `paniers_caisse` | HCL31, CAC27 |
| Imprimer | E1.2, N6.12 | Imprime le ticket et marque sa première impression et le choix de sa remise. | `factures` | CAC102, CAC104 |
| Abandonner la vente | E12.6, E6.1, E8.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Vide le panier et inscrit la vente abandonnée au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | CAC87 |
| Déplacer | E12.6, E6.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Change l’ordre des lignes du panier. | `paniers_caisse` | DRE14, CAC89 |
| Supprimer | E12.6, E6.1, F12.9, N19.14, N26.2, N6.11, N6.16 | Retire la ligne du panier et l’inscrit au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | CAC87 |
| Mettre sur la chambre | E8.1 | Confirmé, porte le panier sur la note du séjour choisi, sans rien encaisser. | `lignes_sejour`, `sejours`, `paniers_caisse` | HCL55 |
| Choisir Marron | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | DRE14, CAC89 |
| Choisir cette déclinaison | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | DRE14, CAC89 |
| Choisir Bleu | N19.14 | Ajoute au panier la déclinaison choisie. | `paniers_caisse` | DRE14, CAC89 |
| Abandonner un panier | N6.11 | Abandonne un panier en attente et l’inscrit au journal des événements. | `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | CAC87 |
| Reprendre | N6.11, N8.12 | Reprend le panier ou la table en attente, ses prix relus sur les fiches. | `paniers_caisse` | CAC27, CAC32 |
| Appliquer 5 % | N6.16 | Applique la remise de fidélité au panier. | `paniers_caisse` | CAT83 |
| Valider | N6.3 | Garde le choix de remise du ticket et l’envoie par e-mail s’il est demandé. | `factures`, `envois_documents` | CAC100, CAC102 |
| Imprimer l’addition | N8.12 | Imprime l’addition provisoire et l’inscrit au journal des événements. | `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | CAC33, CAC87 |
| Mettre en attente | E6.1, N19.14, N6.16 | Garde le panier en attente sous un nom libre. | `paniers_caisse` | CAC27 |
| Ouvrir la table | N8.1, N8.12 | Ouvre une table : un panier en attente, vide, nommé par son numéro. | `paniers_caisse` | CAC32 |
| Envoyer par e-mail | N6.2 | Envoie le ticket retrouvé à l’adresse du client. | `envois_documents` | EAF25, EAF26 |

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

### Caisse et clôtures

- Caisse et clôtures (CAC16) :
  - [CAC18] Le propriétaire a, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »). Pour lui comme pour tout compte autorisé à vendre dans plusieurs établissements, ouvrir sa caisse ou encaisser dans un établissement quand sa caisse est ouverte dans un autre (une caisse vide se fermant d'elle-même : voir CAC40, « Fermer ma caisse ») est refusé : « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. », le nom étant celui de l'établissement de sa propre caisse, que le compte voit (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») (message : décision de Claude, option recommandée).
  - [CAC27] Vente en attente (décision de Claude, option recommandée) : « Mettre en attente » garde le panier sous un nom libre, qu'un vendeur de l'établissement, le même ou un autre, reprend d'un clic ; un panier en attente ne réserve aucun stock et ne fige aucun prix : repris, il relit les fiches ; à la clôture du jour, chaque panier encore en attente est abandonné et inscrit au journal des événements.
  - [CAC29] Pas de vente hors ligne (décision de Claude, option recommandée) : sans connexion, la caisse dit « Connexion perdue : la vente n'est pas encore enregistrée. Elle le sera dès le retour de la connexion. » ; le panier reste à l'écran, jamais gardé dans le navigateur au-delà de la page, et « Encaisser » se rejoue avec le même jeton, sans doublon ; la page de présentation dit qu'une connexion est nécessaire.
  - [CAC30] Pas de pourboire dans PILIQI : la caisse encaisse le montant de la vente ; un pourboire payé par carte se règle sur le terminal, hors de la vente, ce que l'aide dit (décision de Claude, option recommandée).
  - [CAC31] Tables d'un établissement « Restauration » (décision de Claude, option recommandée) :
    - [CAC32] Une table est un panier mis en attente, nommé par son numéro, avec son nombre de couverts, facultatif ; plusieurs tables sont ouvertes à la fois, et tout vendeur de l'établissement en reprend une.
    - [CAC33] « Imprimer l'addition » imprime « Addition provisoire, ne vaut pas ticket » et s'inscrit au journal des événements ; l'encaissement de la table émet le ticket.
    - [CAC34] À la clôture du jour, une table encore ouverte est abandonnée et inscrite au journal des événements.
  - [CAC112] Mode d'entraînement de la caisse : aucun. La démonstration est une page à part, hors de PILIQI, qui n'enregistre rien (« Démonstration : la maquette, réservée aux sociétés inscrites ») ; le journal des événements n'écrit jamais de JET 100 ni 105.

### Comptes et équipe

- Comptes et équipe (CEQ16) :
  - [CEQ93] Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire, qui vend dans chaque établissement, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.
