# T. Girard · Vendeur · magasin de Vincennes

Compte `tgirard` de la maquette · espace société et magasins. Dans la maquette : « Qui regarde » → T. Girard.

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsMag()` dans `app-mag.js` pour la société et les magasins).

- **Rôle dans la société** : Vendeur (magasins : VIN)
- **Société** : finances : non · TVA : non · page Cabinet comptable : non · donner son accord : non · charges : les siennes · stock : non
- **Dans le magasin VIN** : ✓ vendre (caisse, factures) · ✗ voir les documents de toute l’équipe · ✗ accorder des remises · ✗ contre-passer un paiement · ✗ voir et saisir les achats · ✗ valider les factures d’achat · ✗ régler les paramètres du magasin · ✗ créer des comptes dans l’équipe · ✗ voir l’équipe · ✗ nommer les responsables · ✗ redonner un accès · ✗ voir les graphiques du tableau de bord · ✗ télécharger les documents · ✗ ajouter les charges du magasin · ✗ clôturer la caisse · ✗ archiver

## Son menu, dans l’ordre

**Menu du magasin VIN**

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

Menu du magasin VIN · route `{"v":"m","g":"VIN","t":"dash"}` · identique à l’écran 028 de la galerie

<img src="../ecrans/magasin/028-tableau-de-bord-magasin-vin.webp" width="760" alt="Tableau de bord">

### La société

Menu du magasin VIN · route `{"v":"m","g":"VIN","t":"societe"}` · identique à l’écran 029 de la galerie

<img src="../ecrans/magasin/029-la-societe-magasin-vin.webp" width="760" alt="La société">

### Caisse

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"caisse"}` · identique à l’écran 030 de la galerie

<img src="../ecrans/magasin/030-caisse-magasin-vin.webp" width="760" alt="Caisse">

### Clients

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"clients"}` · identique à l’écran 031 de la galerie

<img src="../ecrans/magasin/031-clients-magasin-vin.webp" width="760" alt="Clients">

### Devis

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"devis"}` · identique à l’écran 032 de la galerie

<img src="../ecrans/magasin/032-devis-magasin-vin.webp" width="760" alt="Devis">

### Factures

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"factures"}` · identique à l’écran 033 de la galerie

<img src="../ecrans/magasin/033-factures-magasin-vin.webp" width="760" alt="Factures">

### Avoirs

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"avoirs"}` · identique à l’écran 034 de la galerie

<img src="../ecrans/magasin/034-avoirs-magasin-vin.webp" width="760" alt="Avoirs">

### Paiements

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"paiements"}` · identique à l’écran 035 de la galerie

<img src="../ecrans/magasin/035-paiements-magasin-vin.webp" width="760" alt="Paiements">

### Ma caisse

Menu du magasin VIN › Ventes · route `{"v":"m","g":"VIN","t":"releves"}` · identique à l’écran 036 de la galerie

<img src="../ecrans/magasin/036-ma-caisse-magasin-vin.webp" width="760" alt="Ma caisse">

### Produits

Menu du magasin VIN › Catalogue · route `{"v":"m","g":"VIN","t":"produits"}` · identique à l’écran 037 de la galerie

<img src="../ecrans/magasin/037-produits-magasin-vin.webp" width="760" alt="Produits">

### Services

Menu du magasin VIN › Catalogue · route `{"v":"m","g":"VIN","t":"services"}` · identique à l’écran 038 de la galerie

<img src="../ecrans/magasin/038-services-magasin-vin.webp" width="760" alt="Services">

### Livre de police

Menu du magasin VIN › Occasions · route `{"v":"m","g":"VIN","t":"police"}` · identique à l’écran 039 de la galerie

<img src="../ecrans/magasin/039-livre-de-police-magasin-vin.webp" width="760" alt="Livre de police">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Charges du magasin (magasin) · Clôtures de caisse (magasin) · E-reporting (magasin) · Caisse sécurisée (magasin) · Télécharger les documents (magasin) · Fournisseurs (magasin) · Factures d’achat (magasin) · Avoirs fournisseur (magasin) · Inventaire d’ouverture (magasin) · Coordonnées (magasin) · Équipe du magasin (magasin) · Postes reconnus (magasin) · Factures et devis (magasin) · Prix de vente (magasin) · Relances (magasin).
