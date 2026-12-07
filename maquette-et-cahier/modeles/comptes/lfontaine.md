# L. Fontaine · Administrateur, tous les établissements · Mobile Express

Compte `lfontaine` de la maquette · espace société et établissements. Dans la maquette : « Qui regarde » → L. Fontaine.

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Rôle dans la société** : Administrateur, tous les établissements
- **Société** : finances : oui · TVA : oui · page Cabinet comptable : oui · donner son accord : non · charges : toutes · stock : tous les établissements
- **Dans l’établissement PAR** : ✗ vendre (caisse, factures) · ✓ voir les documents de toute l’équipe · ✓ accorder des remises · ✓ contre-passer un paiement · ✓ voir et saisir les achats · ✓ valider les factures d’achat · ✓ régler les paramètres de l’établissement · ✗ créer des comptes dans l’équipe · ✓ voir l’équipe · ✓ nommer les responsables · ✓ redonner un accès · ✓ voir les graphiques du tableau de bord · ✓ télécharger les documents · ✗ ajouter les charges de l’établissement · ✓ clôturer la caisse · ✓ archiver

## Son menu, dans l’ordre

Il a accès à 3 établissements (PAR, MTR, VIN). Le menu et les écrans d'établissement ci-dessous sont ceux du premier, PAR ; les autres sont pareils, avec leurs propres données.

**Menu de la société**

- Tableau de bord
- Comptes
- Vérification
- Identité
- Établissements
- Paramètres fiscaux
- Les caisses
- Charges
- TVA
- Télécharger les documents
- *Avec votre cabinet proposé*
  - Vue d’ensemble
  - À faire
  - Messages
  - Documents
  - Banque
  - Comptabilité
  - Déclarations
  - Registres et occasions
  - Trésorerie
  - Juridique
  - Mission et honoraires
  - Le dossier vu par le cabinet
  - Liaison et partage

**Menu de l'établissement PAR**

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
- *Occasions*
  - Livre de police
- *Paramètres*
  - Coordonnées
  - Équipe de l'établissement
  - Factures et devis
  - Prix de vente
  - Relances

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — MOBILE EXPRESS

Menu de la société · route `{"v":"acc"}` · **vue propre à ce compte** (comparer avec l’écran 075)

<img src="lfontaine/01-mobile-express.webp" width="760" alt="MOBILE EXPRESS">

### Comptes

Menu de la société · route `{"v":"soc","t":"roles"}` · **vue propre à ce compte** (comparer avec l’écran 101)

<img src="lfontaine/02-comptes.webp" width="760" alt="Comptes">

### Vérification — Vérification de la société

Menu de la société · route `{"v":"s","t":"verif"}` · identique à l’écran 104 de la galerie

<img src="../ecrans/societe/104-verification-de-la-societe.webp" width="760" alt="Vérification de la société">

### Identité — Identité de la société

Menu de la société · route `{"v":"soc","t":"id"}` · **vue propre à ce compte** (comparer avec l’écran 100)

<img src="lfontaine/04-identite-de-la-societe.webp" width="760" alt="Identité de la société">

### Établissements

Menu de la société · route `{"v":"soc","t":"etabs"}` · **vue propre à ce compte** (comparer avec l’écran 105)

<img src="lfontaine/05-etablissements.webp" width="760" alt="Établissements">

### Paramètres fiscaux — Paramètres fiscaux de la société

Menu de la société · route `{"v":"s","t":"fisc"}` · identique à l’écran 106 de la galerie

<img src="../ecrans/societe/106-parametres-fiscaux-de-la-societe.webp" width="760" alt="Paramètres fiscaux de la société">

### Les caisses

Menu de la société · route `{"v":"s","t":"caisses"}` · **vue propre à ce compte** (comparer avec l’écran 107)

<img src="lfontaine/07-les-caisses.webp" width="760" alt="Les caisses">

### Charges

Menu de la société · route `{"v":"fin","t":"charges"}` · **vue propre à ce compte** (comparer avec l’écran 080)

<img src="lfontaine/08-charges.webp" width="760" alt="Charges">

### TVA

Menu de la société · route `{"v":"fin","t":"tva"}` · **vue propre à ce compte** (comparer avec l’écran 081)

<img src="lfontaine/09-tva.webp" width="760" alt="TVA">

### Télécharger les documents

Menu de la société · route `{"v":"s","t":"dl"}` · **vue propre à ce compte** (comparer avec l’écran 108)

<img src="lfontaine/10-telecharger-les-documents.webp" width="760" alt="Télécharger les documents">

### Vue d’ensemble

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"over"}` · **vue propre à ce compte** (comparer avec l’écran 088)

<img src="lfontaine/11-vue-d-ensemble.webp" width="760" alt="Vue d’ensemble">

### À faire

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"todo"}` · **vue propre à ce compte** (comparer avec l’écran 089)

<img src="lfontaine/12-a-faire.webp" width="760" alt="À faire">

### Messages

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"msg"}` · identique à l’écran 090 de la galerie

<img src="../ecrans/societe/090-messages.webp" width="760" alt="Messages">

### Documents

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"docs"}` · **vue propre à ce compte** (comparer avec l’écran 091)

<img src="lfontaine/14-documents.webp" width="760" alt="Documents">

### Banque

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"banque"}` · identique à l’écran 092 de la galerie

<img src="../ecrans/societe/092-banque.webp" width="760" alt="Banque">

### Comptabilité

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"compta"}` · **vue propre à ce compte** (comparer avec l’écran 093)

<img src="lfontaine/16-comptabilite.webp" width="760" alt="Comptabilité">

### Déclarations

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"decl"}` · identique à l’écran 094 de la galerie

<img src="../ecrans/societe/094-declarations.webp" width="760" alt="Déclarations">

### Registres et occasions — Stock et occasions

Menu de la société › Avec votre cabinet proposé · route `{"v":"fin","t":"stock"}` · **vue propre à ce compte** (comparer avec l’écran 109)

<img src="lfontaine/18-stock-et-occasions.webp" width="760" alt="Stock et occasions">

### Trésorerie

Menu de la société › Avec votre cabinet proposé · route `{"v":"fin","t":"treso"}` · identique à l’écran 082 de la galerie

<img src="../ecrans/societe/082-tresorerie.webp" width="760" alt="Trésorerie">

### Juridique

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"jur"}` · **vue propre à ce compte** (comparer avec l’écran 096)

<img src="lfontaine/20-juridique.webp" width="760" alt="Juridique">

### Mission et honoraires

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"mission"}` · **vue propre à ce compte** (comparer avec l’écran 097)

<img src="lfontaine/21-mission-et-honoraires.webp" width="760" alt="Mission et honoraires">

### Le dossier vu par le cabinet — SAS Mobile Express

Menu de la société › Avec votre cabinet proposé · route `{"v":"mir"}` · **vue propre à ce compte** (comparer avec l’écran 098)

<img src="lfontaine/22-sas-mobile-express.webp" width="760" alt="SAS Mobile Express">

### Liaison et partage

Menu de la société › Avec votre cabinet proposé · route `{"v":"mc","t":"liaison"}` · **vue propre à ce compte** (comparer avec l’écran 099)

<img src="lfontaine/23-liaison-et-partage.webp" width="760" alt="Liaison et partage">

### Tableau de bord

Menu de l’établissement PAR · route `{"v":"m","g":"PAR","t":"dash"}` · **vue propre à ce compte** (comparer avec l’écran 001)

<img src="lfontaine/24-tableau-de-bord.webp" width="760" alt="Tableau de bord">

### La société

Menu de l’établissement PAR · route `{"v":"m","g":"PAR","t":"societe"}` · identique à l’écran 003 de la galerie

<img src="../ecrans/etablissement/003-la-societe-etablissement-mtr.webp" width="760" alt="La société">

### Clients

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"clients"}` · **vue propre à ce compte** (comparer avec l’écran 005)

<img src="lfontaine/26-clients.webp" width="760" alt="Clients">

### Devis

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"devis"}` · identique à l’écran 006 de la galerie

<img src="../ecrans/etablissement/006-devis-etablissement-mtr.webp" width="760" alt="Devis">

### Factures

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"factures"}` · **vue propre à ce compte** (comparer avec l’écran 007)

<img src="lfontaine/28-factures.webp" width="760" alt="Factures">

### Avoirs

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"avoirs"}` · identique à l’écran 008 de la galerie

<img src="../ecrans/etablissement/008-avoirs-etablissement-mtr.webp" width="760" alt="Avoirs">

### Paiements

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"paiements"}` · **vue propre à ce compte** (comparer avec l’écran 009)

<img src="lfontaine/30-paiements.webp" width="760" alt="Paiements">

### Les caisses

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"releves"}` · **vue propre à ce compte** (comparer avec l’écran 010)

<img src="lfontaine/31-les-caisses.webp" width="760" alt="Les caisses">

### Clôtures de caisse

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"clotures"}` · identique à l’écran 011 de la galerie

<img src="../ecrans/etablissement/011-clotures-de-caisse-etablissement-mtr.webp" width="760" alt="Clôtures de caisse">

### E-reporting

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"ereporting"}` · identique à l’écran 012 de la galerie

<img src="../ecrans/etablissement/012-e-reporting-etablissement-mtr.webp" width="760" alt="E-reporting">

### Caisse sécurisée

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"registre"}` · identique à l’écran 013 de la galerie

<img src="../ecrans/etablissement/013-caisse-securisee-etablissement-mtr.webp" width="760" alt="Caisse sécurisée">

### Télécharger les documents

Menu de l’établissement PAR › Ventes · route `{"v":"m","g":"PAR","t":"dl"}` · identique à l’écran 014 de la galerie

<img src="../ecrans/etablissement/014-telecharger-les-documents-etablissement-mtr.webp" width="760" alt="Télécharger les documents">

### Produits

Menu de l’établissement PAR › Catalogue · route `{"v":"m","g":"PAR","t":"produits"}` · identique à l’écran 015 de la galerie

<img src="../ecrans/etablissement/015-produits-etablissement-mtr.webp" width="760" alt="Produits">

### Services

Menu de l’établissement PAR › Catalogue · route `{"v":"m","g":"PAR","t":"services"}` · identique à l’écran 016 de la galerie

<img src="../ecrans/etablissement/016-services-etablissement-mtr.webp" width="760" alt="Services">

### Fournisseurs

Menu de l’établissement PAR › Achats · route `{"v":"m","g":"PAR","t":"fournisseurs"}` · identique à l’écran 017 de la galerie

<img src="../ecrans/etablissement/017-fournisseurs-etablissement-mtr.webp" width="760" alt="Fournisseurs">

### Factures d’achat

Menu de l’établissement PAR › Achats · route `{"v":"m","g":"PAR","t":"achats"}` · identique à l’écran 018 de la galerie

<img src="../ecrans/etablissement/018-factures-d-achat-etablissement-mtr.webp" width="760" alt="Factures d’achat">

### Avoirs fournisseur

Menu de l’établissement PAR › Achats · route `{"v":"m","g":"PAR","t":"avf"}` · identique à l’écran 019 de la galerie

<img src="../ecrans/etablissement/019-avoirs-fournisseur-etablissement-mtr.webp" width="760" alt="Avoirs fournisseur">

### Inventaire d’ouverture

Menu de l’établissement PAR › Achats · route `{"v":"m","g":"PAR","t":"inventaire"}` · identique à l’écran 020 de la galerie

<img src="../ecrans/etablissement/020-inventaire-d-ouverture-etablissement-mtr.webp" width="760" alt="Inventaire d’ouverture">

### Livre de police

Menu de l’établissement PAR › Occasions · route `{"v":"m","g":"PAR","t":"police"}` · **vue propre à ce compte** (comparer avec l’écran 021)

<img src="lfontaine/42-livre-de-police.webp" width="760" alt="Livre de police">

### Coordonnées

Menu de l’établissement PAR › Paramètres · route `{"v":"m","g":"PAR","t":"coord"}` · identique à l’écran 022 de la galerie

<img src="../ecrans/etablissement/022-coordonnees-etablissement-mtr.webp" width="760" alt="Coordonnées">

### Équipe de l'établissement

Menu de l’établissement PAR › Paramètres · route `{"v":"m","g":"PAR","t":"equipe"}` · **vue propre à ce compte** (comparer avec l’écran 023)

<img src="lfontaine/44-equipe-de-l-etablissement.webp" width="760" alt="Équipe de l'établissement">

### Factures et devis

Menu de l’établissement PAR › Paramètres · route `{"v":"m","g":"PAR","t":"pfact"}` · identique à l’écran 025 de la galerie

<img src="../ecrans/etablissement/025-factures-et-devis-etablissement-mtr.webp" width="760" alt="Factures et devis">

### Prix de vente

Menu de l’établissement PAR › Paramètres · route `{"v":"m","g":"PAR","t":"pprix"}` · identique à l’écran 026 de la galerie

<img src="../ecrans/etablissement/026-prix-de-vente-etablissement-mtr.webp" width="760" alt="Prix de vente">

### Relances

Menu de l’établissement PAR › Paramètres · route `{"v":"m","g":"PAR","t":"prel"}` · identique à l’écran 027 de la galerie

<img src="../ecrans/etablissement/027-relances-etablissement-mtr.webp" width="760" alt="Relances">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Charges de l’établissement (établissement) · Caisse (établissement) · Postes reconnus (établissement) · Journal d’audit · Cabinet comptable.
