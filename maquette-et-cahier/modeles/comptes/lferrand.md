# L. Ferrand · Administrateur, une partie des établissements (Fort-de-France)

Compte `lferrand` de la maquette · espace société et établissements. Dans la maquette : « Qui regarde » → L. Ferrand.

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Rôle dans la société** : Administrateur, une partie des établissements (établissements : FDF)
- **Société** : finances : non · TVA : non · page Cabinet comptable : non · donner son accord : non · charges : celles de ses établissements · stock : ses établissements
- **Dans l’établissement FDF** : ✗ vendre (caisse, factures) · ✓ voir les documents de toute l’équipe · ✓ accorder des remises · ✓ contre-passer un paiement · ✓ voir et saisir les achats · ✓ valider les factures d’achat · ✓ régler les paramètres de l’établissement · ✗ créer des comptes dans l’équipe · ✓ voir l’équipe · ✗ nommer les responsables · ✓ redonner un accès · ✗ voir les graphiques du tableau de bord · ✓ télécharger les documents · ✗ ajouter les charges de l’établissement · ✓ clôturer la caisse · ✓ archiver

## Son menu, dans l’ordre

**Menu de la société**

- Tableau de bord
- Comptes
- Vérification
- Établissements
- Les caisses
- Charges
- Télécharger les documents

**Menu de l'établissement FDF**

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
  - Équipe de l'établissement
  - Factures et devis
  - Prix de vente
  - Relances

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — MAISON FERRAND

Menu de la société · route `{"v":"acc"}` · **vue propre à ce compte** (comparer avec l’écran 075)

<img src="lferrand/01-maison-ferrand.webp" width="760" alt="MAISON FERRAND">

### Comptes

Menu de la société · route `{"v":"soc","t":"roles"}` · **vue propre à ce compte** (comparer avec l’écran 101)

<img src="lferrand/02-comptes.webp" width="760" alt="Comptes">

### Vérification — Vérification de la société

Menu de la société · route `{"v":"s","t":"verif"}` · identique à l’écran 104 de la galerie

<img src="../ecrans/societe/104-verification-de-la-societe.webp" width="760" alt="Vérification de la société">

### Établissements

Menu de la société · route `{"v":"soc","t":"etabs"}` · **vue propre à ce compte** (comparer avec l’écran 105)

<img src="lferrand/04-etablissements.webp" width="760" alt="Établissements">

### Les caisses

Menu de la société · route `{"v":"s","t":"caisses"}` · **vue propre à ce compte** (comparer avec l’écran 107)

<img src="lferrand/05-les-caisses.webp" width="760" alt="Les caisses">

### Charges

Menu de la société · route `{"v":"fin","t":"charges"}` · **vue propre à ce compte** (comparer avec l’écran 080)

<img src="lferrand/06-charges.webp" width="760" alt="Charges">

### Télécharger les documents

Menu de la société · route `{"v":"s","t":"dl"}` · **vue propre à ce compte** (comparer avec l’écran 108)

<img src="lferrand/07-telecharger-les-documents.webp" width="760" alt="Télécharger les documents">

### Tableau de bord

Menu de l’établissement FDF · route `{"v":"m","g":"FDF","t":"dash"}` · **vue propre à ce compte** (comparer avec l’écran 001)

<img src="lferrand/08-tableau-de-bord.webp" width="760" alt="Tableau de bord">

### La société

Menu de l’établissement FDF · route `{"v":"m","g":"FDF","t":"societe"}` · identique à l’écran 003 de la galerie

<img src="../ecrans/etablissement/003-la-societe-etablissement-mtr.webp" width="760" alt="La société">

### Clients

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"clients"}` · **vue propre à ce compte** (comparer avec l’écran 005)

<img src="lferrand/10-clients.webp" width="760" alt="Clients">

### Devis

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"devis"}` · identique à l’écran 006 de la galerie

<img src="../ecrans/etablissement/006-devis-etablissement-mtr.webp" width="760" alt="Devis">

### Factures

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"factures"}` · **vue propre à ce compte** (comparer avec l’écran 007)

<img src="lferrand/12-factures.webp" width="760" alt="Factures">

### Avoirs

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"avoirs"}` · identique à l’écran 008 de la galerie

<img src="../ecrans/etablissement/008-avoirs-etablissement-mtr.webp" width="760" alt="Avoirs">

### Paiements

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"paiements"}` · **vue propre à ce compte** (comparer avec l’écran 009)

<img src="lferrand/14-paiements.webp" width="760" alt="Paiements">

### Les caisses

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"releves"}` · **vue propre à ce compte** (comparer avec l’écran 010)

<img src="lferrand/15-les-caisses.webp" width="760" alt="Les caisses">

### Clôtures de caisse

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"clotures"}` · identique à l’écran 011 de la galerie

<img src="../ecrans/etablissement/011-clotures-de-caisse-etablissement-mtr.webp" width="760" alt="Clôtures de caisse">

### E-reporting

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"ereporting"}` · identique à l’écran 012 de la galerie

<img src="../ecrans/etablissement/012-e-reporting-etablissement-mtr.webp" width="760" alt="E-reporting">

### Caisse sécurisée

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"registre"}` · identique à l’écran 013 de la galerie

<img src="../ecrans/etablissement/013-caisse-securisee-etablissement-mtr.webp" width="760" alt="Caisse sécurisée">

### Télécharger les documents

Menu de l’établissement FDF › Ventes · route `{"v":"m","g":"FDF","t":"dl"}` · identique à l’écran 014 de la galerie

<img src="../ecrans/etablissement/014-telecharger-les-documents-etablissement-mtr.webp" width="760" alt="Télécharger les documents">

### Produits

Menu de l’établissement FDF › Catalogue · route `{"v":"m","g":"FDF","t":"produits"}` · **vue propre à ce compte** (comparer avec l’écran 015)

<img src="lferrand/20-produits.webp" width="760" alt="Produits">

### Services

Menu de l’établissement FDF › Catalogue · route `{"v":"m","g":"FDF","t":"services"}` · **vue propre à ce compte** (comparer avec l’écran 016)

<img src="lferrand/21-services.webp" width="760" alt="Services">

### Fournisseurs

Menu de l’établissement FDF › Achats · route `{"v":"m","g":"FDF","t":"fournisseurs"}` · **vue propre à ce compte** (comparer avec l’écran 017)

<img src="lferrand/22-fournisseurs.webp" width="760" alt="Fournisseurs">

### Factures d’achat

Menu de l’établissement FDF › Achats · route `{"v":"m","g":"FDF","t":"achats"}` · **vue propre à ce compte** (comparer avec l’écran 018)

<img src="lferrand/23-factures-d-achat.webp" width="760" alt="Factures d’achat">

### Avoirs fournisseur

Menu de l’établissement FDF › Achats · route `{"v":"m","g":"FDF","t":"avf"}` · **vue propre à ce compte** (comparer avec l’écran 019)

<img src="lferrand/24-avoirs-fournisseur.webp" width="760" alt="Avoirs fournisseur">

### Inventaire d’ouverture

Menu de l’établissement FDF › Achats · route `{"v":"m","g":"FDF","t":"inventaire"}` · identique à l’écran 020 de la galerie

<img src="../ecrans/etablissement/020-inventaire-d-ouverture-etablissement-mtr.webp" width="760" alt="Inventaire d’ouverture">

### Coordonnées

Menu de l’établissement FDF › Paramètres · route `{"v":"m","g":"FDF","t":"coord"}` · identique à l’écran 022 de la galerie

<img src="../ecrans/etablissement/022-coordonnees-etablissement-mtr.webp" width="760" alt="Coordonnées">

### Équipe de l'établissement

Menu de l’établissement FDF › Paramètres · route `{"v":"m","g":"FDF","t":"equipe"}` · **vue propre à ce compte** (comparer avec l’écran 023)

<img src="lferrand/27-equipe-de-l-etablissement.webp" width="760" alt="Équipe de l'établissement">

### Factures et devis

Menu de l’établissement FDF › Paramètres · route `{"v":"m","g":"FDF","t":"pfact"}` · identique à l’écran 025 de la galerie

<img src="../ecrans/etablissement/025-factures-et-devis-etablissement-mtr.webp" width="760" alt="Factures et devis">

### Prix de vente

Menu de l’établissement FDF › Paramètres · route `{"v":"m","g":"FDF","t":"pprix"}` · **vue propre à ce compte** (comparer avec l’écran 026)

<img src="lferrand/29-prix-de-vente.webp" width="760" alt="Prix de vente">

### Relances

Menu de l’établissement FDF › Paramètres · route `{"v":"m","g":"FDF","t":"prel"}` · identique à l’écran 027 de la galerie

<img src="../ecrans/etablissement/027-relances-etablissement-mtr.webp" width="760" alt="Relances">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Charges de l’établissement (établissement) · Caisse (établissement) · Livre de police (établissement) · Postes reconnus (établissement) · Identité et paramètres fiscaux · Journal d’audit · Cabinet comptable · Paramètres fiscaux de la société.
