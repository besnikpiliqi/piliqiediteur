# C. Ferrand · Propriétaire · SAS Maison Ferrand

Compte `cferrand` de la maquette · espace société et magasins. Dans la maquette : « Qui regarde » → C. Ferrand.

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsMag()` dans `app-mag.js` pour la société et les magasins).

- **Rôle dans la société** : Propriétaire
- **Société** : finances : oui · TVA : oui · page Cabinet comptable : oui · donner son accord : oui · charges : toutes · stock : tous les magasins
- **Dans le magasin LYO** : ✗ vendre (caisse, factures) · ✓ voir les documents de toute l’équipe · ✓ accorder des remises · ✓ contre-passer un paiement · ✓ voir et saisir les achats · ✓ valider les factures d’achat · ✓ régler les paramètres du magasin · ✓ créer des comptes dans l’équipe · ✓ voir l’équipe · ✓ nommer les responsables · ✓ redonner un accès · ✓ voir les graphiques du tableau de bord · ✓ télécharger les documents · ✗ ajouter les charges du magasin · ✓ clôturer la caisse · ✓ archiver

## Son menu, dans l’ordre

Il a accès à 2 magasins (LYO, FDF). Le menu et les écrans de magasin ci-dessous sont ceux du premier, LYO ; les autres sont pareils, avec leurs propres données.

**Menu de la société**

- Tableau de bord
- Cabinet comptable
- Comptes
- Vérification
- Identité
- Magasins
- Paramètres fiscaux
- Les caisses
- Charges
- TVA
- Télécharger les documents
- Journal d’audit
- *Avec votre cabinet proposé*
  - Vue d’ensemble
  - À faire
  - Messages
  - Documents
  - Banque
  - Comptabilité
  - Déclarations
  - Trésorerie
  - Juridique
  - Mission et honoraires
  - Le dossier vu par le cabinet
  - Liaison et partage

**Menu du magasin LYO**

- Tableau de bord
- La société
- *Ventes*
  - Clients
  - Devis
  - Factures
  - Avoirs
  - Paiements
  - Les caisses
  - Clôtures de caisse
  - E-reporting
  - Caisse sécurisée
  - Télécharger les documents
- *Catalogue*
  - Produits
  - Services
- *Achats*
  - Fournisseurs
  - Factures d’achat
  - Avoirs fournisseur
  - Inventaire d’ouverture
- *Paramètres*
  - Coordonnées
  - Équipe du magasin
  - Postes reconnus
  - Factures et devis
  - Prix de vente
  - Relances

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — MAISON FERRAND

Menu de la société · route `{"v":"acc"}` · **vue propre à ce compte** (comparer avec l’écran 075)

<img src="cferrand/01-maison-ferrand.webp" width="760" alt="MAISON FERRAND">

### Cabinet comptable

Menu de la société · route `{"v":"s","t":"cab"}` · identique à l’écran 103 de la galerie

<img src="../ecrans/societe/103-cabinet-comptable.webp" width="760" alt="Cabinet comptable">

### Comptes

Menu de la société · route `{"v":"soc","t":"roles"}` · **vue propre à ce compte** (comparer avec l’écran 101)

<img src="cferrand/03-comptes.webp" width="760" alt="Comptes">

### Vérification — Vérification de la société

Menu de la société · route `{"v":"s","t":"verif"}` · identique à l’écran 104 de la galerie

<img src="../ecrans/societe/104-verification-de-la-societe.webp" width="760" alt="Vérification de la société">

### Identité — Identité de la société

Menu de la société · route `{"v":"soc","t":"id"}` · **vue propre à ce compte** (comparer avec l’écran 100)

<img src="cferrand/05-identite-de-la-societe.webp" width="760" alt="Identité de la société">

### Magasins

Menu de la société · route `{"v":"soc","t":"mags"}` · **vue propre à ce compte** (comparer avec l’écran 105)

<img src="cferrand/06-magasins.webp" width="760" alt="Magasins">

### Paramètres fiscaux — Paramètres fiscaux de la société

Menu de la société · route `{"v":"s","t":"fisc"}` · identique à l’écran 106 de la galerie

<img src="../ecrans/societe/106-parametres-fiscaux-de-la-societe.webp" width="760" alt="Paramètres fiscaux de la société">

### Les caisses

Menu de la société · route `{"v":"s","t":"caisses"}` · **vue propre à ce compte** (comparer avec l’écran 107)

<img src="cferrand/08-les-caisses.webp" width="760" alt="Les caisses">

### Charges

Menu de la société · route `{"v":"fin","t":"charges"}` · **vue propre à ce compte** (comparer avec l’écran 080)

<img src="cferrand/09-charges.webp" width="760" alt="Charges">

### TVA

Menu de la société · route `{"v":"fin","t":"tva"}` · **vue propre à ce compte** (comparer avec l’écran 081)

<img src="cferrand/10-tva.webp" width="760" alt="TVA">

### Télécharger les documents

Menu de la société · route `{"v":"s","t":"dl"}` · **vue propre à ce compte** (comparer avec l’écran 108)

<img src="cferrand/11-telecharger-les-documents.webp" width="760" alt="Télécharger les documents">

### Journal d’audit

Menu de la société · route `{"v":"soc","t":"audit"}` · **vue propre à ce compte** (comparer avec l’écran 102)

<img src="cferrand/12-journal-d-audit.webp" width="760" alt="Journal d’audit">

### Vue d’ensemble

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"over"}` · **vue propre à ce compte** (comparer avec l’écran 088)

<img src="cferrand/13-vue-d-ensemble.webp" width="760" alt="Vue d’ensemble">

### À faire

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"todo"}` · **vue propre à ce compte** (comparer avec l’écran 089)

<img src="cferrand/14-a-faire.webp" width="760" alt="À faire">

### Messages

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"msg"}` · identique à l’écran 090 de la galerie

<img src="../ecrans/societe/090-messages.webp" width="760" alt="Messages">

### Documents

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"docs"}` · **vue propre à ce compte** (comparer avec l’écran 091)

<img src="cferrand/16-documents.webp" width="760" alt="Documents">

### Banque

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"banque"}` · identique à l’écran 092 de la galerie

<img src="../ecrans/societe/092-banque.webp" width="760" alt="Banque">

### Comptabilité

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"compta"}` · **vue propre à ce compte** (comparer avec l’écran 093)

<img src="cferrand/18-comptabilite.webp" width="760" alt="Comptabilité">

### Déclarations

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"decl"}` · identique à l’écran 094 de la galerie

<img src="../ecrans/societe/094-declarations.webp" width="760" alt="Déclarations">

### Trésorerie

Menu de la société › Avec votre cabinet proposé · route `{"v":"fin","t":"treso"}` · identique à l’écran 082 de la galerie

<img src="../ecrans/societe/082-tresorerie.webp" width="760" alt="Trésorerie">

### Juridique

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"jur"}` · **vue propre à ce compte** (comparer avec l’écran 096)

<img src="cferrand/21-juridique.webp" width="760" alt="Juridique">

### Mission et honoraires

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"mission"}` · **vue propre à ce compte** (comparer avec l’écran 097)

<img src="cferrand/22-mission-et-honoraires.webp" width="760" alt="Mission et honoraires">

### Le dossier vu par le cabinet — SAS Maison Ferrand

Menu de la société › Avec votre cabinet proposé · route `{"v":"mir"}` · **vue propre à ce compte** (comparer avec l’écran 098)

<img src="cferrand/23-sas-maison-ferrand.webp" width="760" alt="SAS Maison Ferrand">

### Liaison et partage

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"liaison"}` · **vue propre à ce compte** (comparer avec l’écran 099)

<img src="cferrand/24-liaison-et-partage.webp" width="760" alt="Liaison et partage">

### Tableau de bord

Menu du magasin LYO · route `{"v":"m","g":"LYO","t":"dash"}` · **vue propre à ce compte** (comparer avec l’écran 040)

<img src="cferrand/25-tableau-de-bord.webp" width="760" alt="Tableau de bord">

### La société

Menu du magasin LYO · route `{"v":"m","g":"LYO","t":"societe"}` · identique à l’écran 042 de la galerie

<img src="../ecrans/magasin/042-la-societe-magasin-lyo.webp" width="760" alt="La société">

### Clients

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"clients"}` · identique à l’écran 044 de la galerie

<img src="../ecrans/magasin/044-clients-magasin-lyo.webp" width="760" alt="Clients">

### Devis

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"devis"}` · identique à l’écran 045 de la galerie

<img src="../ecrans/magasin/045-devis-magasin-lyo.webp" width="760" alt="Devis">

### Factures

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"factures"}` · **vue propre à ce compte** (comparer avec l’écran 046)

<img src="cferrand/29-factures.webp" width="760" alt="Factures">

### Avoirs

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"avoirs"}` · identique à l’écran 047 de la galerie

<img src="../ecrans/magasin/047-avoirs-magasin-lyo.webp" width="760" alt="Avoirs">

### Paiements

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"paiements"}` · **vue propre à ce compte** (comparer avec l’écran 048)

<img src="cferrand/31-paiements.webp" width="760" alt="Paiements">

### Les caisses

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"releves"}` · **vue propre à ce compte** (comparer avec l’écran 049)

<img src="cferrand/32-les-caisses.webp" width="760" alt="Les caisses">

### Clôtures de caisse

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"clotures"}` · identique à l’écran 050 de la galerie

<img src="../ecrans/magasin/050-clotures-de-caisse-magasin-lyo.webp" width="760" alt="Clôtures de caisse">

### E-reporting

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"ereporting"}` · identique à l’écran 051 de la galerie

<img src="../ecrans/magasin/051-e-reporting-magasin-lyo.webp" width="760" alt="E-reporting">

### Caisse sécurisée

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"registre"}` · identique à l’écran 052 de la galerie

<img src="../ecrans/magasin/052-caisse-securisee-magasin-lyo.webp" width="760" alt="Caisse sécurisée">

### Télécharger les documents

Menu du magasin LYO › Ventes · route `{"v":"m","g":"LYO","t":"dl"}` · identique à l’écran 053 de la galerie

<img src="../ecrans/magasin/053-telecharger-les-documents-magasin-lyo.webp" width="760" alt="Télécharger les documents">

### Produits

Menu du magasin LYO › Catalogue · route `{"v":"m","g":"LYO","t":"produits"}` · identique à l’écran 054 de la galerie

<img src="../ecrans/magasin/054-produits-magasin-lyo.webp" width="760" alt="Produits">

### Services

Menu du magasin LYO › Catalogue · route `{"v":"m","g":"LYO","t":"services"}` · identique à l’écran 055 de la galerie

<img src="../ecrans/magasin/055-services-magasin-lyo.webp" width="760" alt="Services">

### Fournisseurs

Menu du magasin LYO › Achats · route `{"v":"m","g":"LYO","t":"fournisseurs"}` · identique à l’écran 056 de la galerie

<img src="../ecrans/magasin/056-fournisseurs-magasin-lyo.webp" width="760" alt="Fournisseurs">

### Factures d’achat

Menu du magasin LYO › Achats · route `{"v":"m","g":"LYO","t":"achats"}` · identique à l’écran 057 de la galerie

<img src="../ecrans/magasin/057-factures-d-achat-magasin-lyo.webp" width="760" alt="Factures d’achat">

### Avoirs fournisseur

Menu du magasin LYO › Achats · route `{"v":"m","g":"LYO","t":"avf"}` · identique à l’écran 058 de la galerie

<img src="../ecrans/magasin/058-avoirs-fournisseur-magasin-lyo.webp" width="760" alt="Avoirs fournisseur">

### Inventaire d’ouverture

Menu du magasin LYO › Achats · route `{"v":"m","g":"LYO","t":"inventaire"}` · identique à l’écran 059 de la galerie

<img src="../ecrans/magasin/059-inventaire-d-ouverture-magasin-lyo.webp" width="760" alt="Inventaire d’ouverture">

### Coordonnées

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"coord"}` · identique à l’écran 060 de la galerie

<img src="../ecrans/magasin/060-coordonnees-magasin-lyo.webp" width="760" alt="Coordonnées">

### Équipe du magasin

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"equipe"}` · **vue propre à ce compte** (comparer avec l’écran 061)

<img src="cferrand/44-equipe-du-magasin.webp" width="760" alt="Équipe du magasin">

### Postes reconnus

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"postes"}` · identique à l’écran 062 de la galerie

<img src="../ecrans/magasin/062-postes-reconnus-magasin-lyo.webp" width="760" alt="Postes reconnus">

### Factures et devis

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"pfact"}` · identique à l’écran 063 de la galerie

<img src="../ecrans/magasin/063-factures-et-devis-magasin-lyo.webp" width="760" alt="Factures et devis">

### Prix de vente

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"pprix"}` · identique à l’écran 064 de la galerie

<img src="../ecrans/magasin/064-prix-de-vente-magasin-lyo.webp" width="760" alt="Prix de vente">

### Relances

Menu du magasin LYO › Paramètres · route `{"v":"m","g":"LYO","t":"prel"}` · identique à l’écran 065 de la galerie

<img src="../ecrans/magasin/065-relances-magasin-lyo.webp" width="760" alt="Relances">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Charges du magasin (magasin) · Caisse (magasin) · Livre de police (magasin).
