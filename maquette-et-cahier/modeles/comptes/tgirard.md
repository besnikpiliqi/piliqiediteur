# T. Girard · Vendeur · établissement de Vincennes

Compte `tgirard` de la maquette · espace société et établissements. Dans la maquette : « Qui regarde » → T. Girard.

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Rôle dans la société** : Vendeur (établissements : VIN)
- **Société** : finances : non · TVA : non · page Cabinet comptable : non · donner son accord : non · charges : les siennes · stock : non
- **Dans l’établissement VIN** : ✓ vendre (caisse, factures) · ✗ voir les documents de toute l’équipe · ✗ accorder des remises · ✗ contre-passer un paiement · ✗ voir et saisir les achats · ✗ valider les factures d’achat · ✗ régler les paramètres de l’établissement · ✗ créer des comptes dans l’équipe · ✗ voir l’équipe · ✗ nommer les responsables · ✗ redonner un accès · ✗ voir les graphiques du tableau de bord · ✗ télécharger les documents · ✗ ajouter les charges de l’établissement · ✗ clôturer la caisse · ✗ archiver

## Son menu, dans l’ordre

**Menu de l'établissement VIN**

- Tableau de bord
- La société
- *Ventes*
  - Caisse
  - Clients
  - Devis
  - Factures
  - Avoirs
  - Paiements
  - Ma caisse
- *Catalogue*
  - Produits
  - Services
- *Occasions*
  - Livre de police

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord

Menu de l’établissement VIN · route `{"v":"m","g":"VIN","t":"dash"}` · identique à l’écran 028 de la galerie

<img src="../ecrans/etablissement/028-tableau-de-bord-etablissement-vin.webp" width="760" alt="Tableau de bord">

### La société

Menu de l’établissement VIN · route `{"v":"m","g":"VIN","t":"societe"}` · identique à l’écran 029 de la galerie

<img src="../ecrans/etablissement/029-la-societe-etablissement-vin.webp" width="760" alt="La société">

### Caisse

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"caisse"}` · identique à l’écran 030 de la galerie

<img src="../ecrans/etablissement/030-caisse-etablissement-vin.webp" width="760" alt="Caisse">

### Clients

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"clients"}` · identique à l’écran 031 de la galerie

<img src="../ecrans/etablissement/031-clients-etablissement-vin.webp" width="760" alt="Clients">

### Devis

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"devis"}` · identique à l’écran 032 de la galerie

<img src="../ecrans/etablissement/032-devis-etablissement-vin.webp" width="760" alt="Devis">

### Factures

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"factures"}` · identique à l’écran 033 de la galerie

<img src="../ecrans/etablissement/033-factures-etablissement-vin.webp" width="760" alt="Factures">

### Avoirs

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"avoirs"}` · identique à l’écran 034 de la galerie

<img src="../ecrans/etablissement/034-avoirs-etablissement-vin.webp" width="760" alt="Avoirs">

### Paiements

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"paiements"}` · identique à l’écran 035 de la galerie

<img src="../ecrans/etablissement/035-paiements-etablissement-vin.webp" width="760" alt="Paiements">

### Ma caisse

Menu de l’établissement VIN › Ventes · route `{"v":"m","g":"VIN","t":"releves"}` · identique à l’écran 036 de la galerie

<img src="../ecrans/etablissement/036-ma-caisse-etablissement-vin.webp" width="760" alt="Ma caisse">

### Produits

Menu de l’établissement VIN › Catalogue · route `{"v":"m","g":"VIN","t":"produits"}` · identique à l’écran 037 de la galerie

<img src="../ecrans/etablissement/037-produits-etablissement-vin.webp" width="760" alt="Produits">

### Services

Menu de l’établissement VIN › Catalogue · route `{"v":"m","g":"VIN","t":"services"}` · identique à l’écran 038 de la galerie

<img src="../ecrans/etablissement/038-services-etablissement-vin.webp" width="760" alt="Services">

### Livre de police

Menu de l’établissement VIN › Occasions · route `{"v":"m","g":"VIN","t":"police"}` · identique à l’écran 039 de la galerie

<img src="../ecrans/etablissement/039-livre-de-police-etablissement-vin.webp" width="760" alt="Livre de police">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Charges de l’établissement (établissement) · Clôtures de caisse (établissement) · E-reporting (établissement) · Caisse sécurisée (établissement) · Télécharger les documents (établissement) · Fournisseurs (établissement) · Factures d’achat (établissement) · Avoirs fournisseur (établissement) · Inventaire d’ouverture (établissement) · Coordonnées (établissement) · Équipe de l’établissement (établissement) · Postes reconnus (établissement) · Factures et devis (établissement) · Prix de vente (établissement) · Relances (établissement).
