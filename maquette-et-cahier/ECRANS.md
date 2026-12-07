# Les écrans de la maquette

229 écrans, dans l’ordre des menus, trouvés en suivant le menu de chaque personne (liste produite par `maquette/outils/ecrans.js`). Chaque écran a son image dans `modeles/ecrans/` : c’est le modèle à reproduire. Les galeries montrent les images à la suite : [établissement](modeles/GALERIE-etablissement.md), [société](modeles/GALERIE-societe.md), [cabinet](modeles/GALERIE-cabinet.md).

Pour revoir un écran en direct, ou à une autre taille, depuis `maquette/` :

```bash
node outils/capture.js piliqi-demo.html <personne> '<route>' ecran.png 1440 clair pleine
```

La colonne « Accès » liste les personnes à qui l’écran s’ouvre. Aux autres, il affiche « Accès refusé » ou n’apparaît pas dans leur menu.

## Les personnes

| Clé | Nom | Rôle | Espace |
| --- | --- | --- | --- |
| `claire` | Claire D. | Expert-comptable associée | cabinet |
| `paul` | Paul R. | Chef de mission | cabinet |
| `ines` | Inès B. | Collaboratrice comptable | cabinet |
| `sarah` | Sarah V. | Gestionnaire de paie | cabinet |
| `marc` | Marc L. | Juriste | cabinet |
| `jmorel` | J. Morel | Président · SAS Atelier Morel | société et établissements |
| `srenaud` | S. Renaud | Gérant · SARL Hôtel des Tilleuls | société et établissements |
| `drak` | Dr A. K. | Médecin généraliste | société et établissements |
| `nlebrun` | N. Lebrun | Propriétaire · SAS Lebrun Mobile | société et établissements |
| `shaddad` | S. Haddad | Propriétaire · SAS Mobile Express | société et établissements |
| `lfontaine` | L. Fontaine | Administrateur, tous les établissements · Mobile Express | société et établissements |
| `hperrin` | H. Perrin | Responsable de l'établissement de Montreuil | société et établissements |
| `tgirard` | T. Girard | Vendeur · établissement de Vincennes | société et établissements |
| `jmasson` | J. Masson | Propriétaire · SARL Troc Multimédia | société et établissements |
| `cferrand` | C. Ferrand | Propriétaire · SAS Maison Ferrand | société et établissements |
| `lferrand` | L. Ferrand | Administrateur, une partie des établissements (Fort-de-France) | société et établissements |
| `mjoseph` | M. Joseph | Responsable de l'établissement des Halles (Lyon) | société et établissements |

## Espace établissement (panneau `app` de PILIQI) · 74 écrans

| N° | Titre affiché | Image | Personne | Route | Accès |
| --- | --- | --- | --- | --- | --- |
| 001 | Tableau de bord · établissement MTR | [ordinateur](modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/001-tableau-de-bord-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"dash"}` | hperrin |
| 002 | Charges de l'établissement · établissement MTR | [ordinateur](modeles/ecrans/etablissement/002-charges-de-l-etablissement-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/002-charges-de-l-etablissement-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"charges"}` | hperrin |
| 003 | La société · établissement MTR | [ordinateur](modeles/ecrans/etablissement/003-la-societe-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/003-la-societe-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"societe"}` | hperrin |
| 004 | Caisse · établissement MTR | [ordinateur](modeles/ecrans/etablissement/004-caisse-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/004-caisse-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"caisse"}` | hperrin |
| 005 | Clients · établissement MTR | [ordinateur](modeles/ecrans/etablissement/005-clients-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/005-clients-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"clients"}` | hperrin |
| 006 | Devis · établissement MTR | [ordinateur](modeles/ecrans/etablissement/006-devis-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/006-devis-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"devis"}` | hperrin |
| 007 | Factures · établissement MTR | [ordinateur](modeles/ecrans/etablissement/007-factures-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/007-factures-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"factures"}` | hperrin |
| 008 | Avoirs · établissement MTR | [ordinateur](modeles/ecrans/etablissement/008-avoirs-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/008-avoirs-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"avoirs"}` | hperrin |
| 009 | Paiements · établissement MTR | [ordinateur](modeles/ecrans/etablissement/009-paiements-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/009-paiements-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"paiements"}` | hperrin |
| 010 | Les caisses · établissement MTR | [ordinateur](modeles/ecrans/etablissement/010-les-caisses-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/010-les-caisses-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"releves"}` | hperrin |
| 011 | Clôtures de caisse · établissement MTR | [ordinateur](modeles/ecrans/etablissement/011-clotures-de-caisse-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/011-clotures-de-caisse-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"clotures"}` | hperrin |
| 012 | E-reporting · établissement MTR | [ordinateur](modeles/ecrans/etablissement/012-e-reporting-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/012-e-reporting-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"ereporting"}` | hperrin |
| 013 | Caisse sécurisée · établissement MTR | [ordinateur](modeles/ecrans/etablissement/013-caisse-securisee-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/013-caisse-securisee-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"registre"}` | hperrin |
| 014 | Télécharger les documents · établissement MTR | [ordinateur](modeles/ecrans/etablissement/014-telecharger-les-documents-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/014-telecharger-les-documents-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"dl"}` | hperrin |
| 015 | Produits · établissement MTR | [ordinateur](modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/015-produits-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"produits"}` | hperrin |
| 016 | Services · établissement MTR | [ordinateur](modeles/ecrans/etablissement/016-services-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/016-services-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"services"}` | hperrin |
| 017 | Fournisseurs · établissement MTR | [ordinateur](modeles/ecrans/etablissement/017-fournisseurs-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/017-fournisseurs-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"fournisseurs"}` | hperrin |
| 018 | Factures d’achat · établissement MTR | [ordinateur](modeles/ecrans/etablissement/018-factures-d-achat-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/018-factures-d-achat-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"achats"}` | hperrin |
| 019 | Avoirs fournisseur · établissement MTR | [ordinateur](modeles/ecrans/etablissement/019-avoirs-fournisseur-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/019-avoirs-fournisseur-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"avf"}` | hperrin |
| 020 | Inventaire d’ouverture · établissement MTR | [ordinateur](modeles/ecrans/etablissement/020-inventaire-d-ouverture-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/020-inventaire-d-ouverture-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"inventaire"}` | hperrin |
| 021 | Livre de police · établissement MTR | [ordinateur](modeles/ecrans/etablissement/021-livre-de-police-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/021-livre-de-police-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"police"}` | hperrin |
| 022 | Coordonnées · établissement MTR | [ordinateur](modeles/ecrans/etablissement/022-coordonnees-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/022-coordonnees-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"coord"}` | hperrin |
| 023 | Équipe de l'établissement · établissement MTR | [ordinateur](modeles/ecrans/etablissement/023-equipe-de-l-etablissement-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/023-equipe-de-l-etablissement-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"equipe"}` | hperrin |
| 024 | Postes reconnus · établissement MTR | [ordinateur](modeles/ecrans/etablissement/024-postes-reconnus-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/024-postes-reconnus-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"postes"}` | hperrin |
| 025 | Factures et devis · établissement MTR | [ordinateur](modeles/ecrans/etablissement/025-factures-et-devis-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/025-factures-et-devis-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"pfact"}` | hperrin |
| 026 | Prix de vente · établissement MTR | [ordinateur](modeles/ecrans/etablissement/026-prix-de-vente-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/026-prix-de-vente-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"pprix"}` | hperrin |
| 027 | Relances · établissement MTR | [ordinateur](modeles/ecrans/etablissement/027-relances-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/027-relances-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"prel"}` | hperrin |
| 028 | Tableau de bord · établissement VIN | [ordinateur](modeles/ecrans/etablissement/028-tableau-de-bord-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/028-tableau-de-bord-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"dash"}` | tgirard |
| 029 | La société · établissement VIN | [ordinateur](modeles/ecrans/etablissement/029-la-societe-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/029-la-societe-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"societe"}` | tgirard |
| 030 | Caisse · établissement VIN | [ordinateur](modeles/ecrans/etablissement/030-caisse-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/030-caisse-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"caisse"}` | tgirard |
| 031 | Clients · établissement VIN | [ordinateur](modeles/ecrans/etablissement/031-clients-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/031-clients-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"clients"}` | tgirard |
| 032 | Devis · établissement VIN | [ordinateur](modeles/ecrans/etablissement/032-devis-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/032-devis-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"devis"}` | tgirard |
| 033 | Factures · établissement VIN | [ordinateur](modeles/ecrans/etablissement/033-factures-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/033-factures-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"factures"}` | tgirard |
| 034 | Avoirs · établissement VIN | [ordinateur](modeles/ecrans/etablissement/034-avoirs-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/034-avoirs-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"avoirs"}` | tgirard |
| 035 | Paiements · établissement VIN | [ordinateur](modeles/ecrans/etablissement/035-paiements-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/035-paiements-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"paiements"}` | tgirard |
| 036 | Ma caisse · établissement VIN | [ordinateur](modeles/ecrans/etablissement/036-ma-caisse-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/036-ma-caisse-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"releves"}` | tgirard |
| 037 | Produits · établissement VIN | [ordinateur](modeles/ecrans/etablissement/037-produits-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/037-produits-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"produits"}` | tgirard |
| 038 | Services · établissement VIN | [ordinateur](modeles/ecrans/etablissement/038-services-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/038-services-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"services"}` | tgirard |
| 039 | Livre de police · établissement VIN | [ordinateur](modeles/ecrans/etablissement/039-livre-de-police-etablissement-vin.webp) · [téléphone](modeles/ecrans/telephone/039-livre-de-police-etablissement-vin.webp) | `tgirard` | `{"v":"m","g":"VIN","t":"police"}` | tgirard |
| 040 | Tableau de bord · établissement LYO | [ordinateur](modeles/ecrans/etablissement/040-tableau-de-bord-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/040-tableau-de-bord-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"dash"}` | mjoseph |
| 041 | Charges de l'établissement · établissement LYO | [ordinateur](modeles/ecrans/etablissement/041-charges-de-l-etablissement-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/041-charges-de-l-etablissement-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"charges"}` | mjoseph |
| 042 | La société · établissement LYO | [ordinateur](modeles/ecrans/etablissement/042-la-societe-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/042-la-societe-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"societe"}` | mjoseph |
| 043 | Caisse · établissement LYO | [ordinateur](modeles/ecrans/etablissement/043-caisse-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/043-caisse-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"caisse"}` | mjoseph |
| 044 | Clients · établissement LYO | [ordinateur](modeles/ecrans/etablissement/044-clients-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/044-clients-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"clients"}` | mjoseph |
| 045 | Devis · établissement LYO | [ordinateur](modeles/ecrans/etablissement/045-devis-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/045-devis-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"devis"}` | mjoseph |
| 046 | Factures · établissement LYO | [ordinateur](modeles/ecrans/etablissement/046-factures-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/046-factures-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"factures"}` | mjoseph |
| 047 | Avoirs · établissement LYO | [ordinateur](modeles/ecrans/etablissement/047-avoirs-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/047-avoirs-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"avoirs"}` | mjoseph |
| 048 | Paiements · établissement LYO | [ordinateur](modeles/ecrans/etablissement/048-paiements-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/048-paiements-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"paiements"}` | mjoseph |
| 049 | Les caisses · établissement LYO | [ordinateur](modeles/ecrans/etablissement/049-les-caisses-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/049-les-caisses-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"releves"}` | mjoseph |
| 050 | Clôtures de caisse · établissement LYO | [ordinateur](modeles/ecrans/etablissement/050-clotures-de-caisse-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/050-clotures-de-caisse-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"clotures"}` | mjoseph |
| 051 | E-reporting · établissement LYO | [ordinateur](modeles/ecrans/etablissement/051-e-reporting-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/051-e-reporting-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"ereporting"}` | mjoseph |
| 052 | Caisse sécurisée · établissement LYO | [ordinateur](modeles/ecrans/etablissement/052-caisse-securisee-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/052-caisse-securisee-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"registre"}` | mjoseph |
| 053 | Télécharger les documents · établissement LYO | [ordinateur](modeles/ecrans/etablissement/053-telecharger-les-documents-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/053-telecharger-les-documents-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"dl"}` | mjoseph |
| 054 | Produits · établissement LYO | [ordinateur](modeles/ecrans/etablissement/054-produits-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/054-produits-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"produits"}` | mjoseph |
| 055 | Services · établissement LYO | [ordinateur](modeles/ecrans/etablissement/055-services-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/055-services-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"services"}` | mjoseph |
| 056 | Fournisseurs · établissement LYO | [ordinateur](modeles/ecrans/etablissement/056-fournisseurs-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/056-fournisseurs-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"fournisseurs"}` | mjoseph |
| 057 | Factures d’achat · établissement LYO | [ordinateur](modeles/ecrans/etablissement/057-factures-d-achat-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/057-factures-d-achat-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"achats"}` | mjoseph |
| 058 | Avoirs fournisseur · établissement LYO | [ordinateur](modeles/ecrans/etablissement/058-avoirs-fournisseur-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/058-avoirs-fournisseur-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"avf"}` | mjoseph |
| 059 | Inventaire d’ouverture · établissement LYO | [ordinateur](modeles/ecrans/etablissement/059-inventaire-d-ouverture-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/059-inventaire-d-ouverture-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"inventaire"}` | mjoseph |
| 060 | Coordonnées · établissement LYO | [ordinateur](modeles/ecrans/etablissement/060-coordonnees-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/060-coordonnees-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"coord"}` | mjoseph |
| 061 | Équipe de l'établissement · établissement LYO | [ordinateur](modeles/ecrans/etablissement/061-equipe-de-l-etablissement-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/061-equipe-de-l-etablissement-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"equipe"}` | mjoseph |
| 062 | Postes reconnus · établissement LYO | [ordinateur](modeles/ecrans/etablissement/062-postes-reconnus-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/062-postes-reconnus-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"postes"}` | mjoseph |
| 063 | Factures et devis · établissement LYO | [ordinateur](modeles/ecrans/etablissement/063-factures-et-devis-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/063-factures-et-devis-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"pfact"}` | mjoseph |
| 064 | Prix de vente · établissement LYO | [ordinateur](modeles/ecrans/etablissement/064-prix-de-vente-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/064-prix-de-vente-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"pprix"}` | mjoseph |
| 065 | Relances · établissement LYO | [ordinateur](modeles/ecrans/etablissement/065-relances-etablissement-lyo.webp) · [téléphone](modeles/ecrans/telephone/065-relances-etablissement-lyo.webp) | `mjoseph` | `{"v":"m","g":"LYO","t":"prel"}` | mjoseph |
| 066 | Créer Devis · établissement MTR | [ordinateur](modeles/ecrans/etablissement/066-creer-devis-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/066-creer-devis-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"devis","x":"new"}` | hperrin |
| 067 | Créer Facture · établissement MTR | [ordinateur](modeles/ecrans/etablissement/067-creer-facture-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/067-creer-facture-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"factures","x":"new"}` | hperrin |
| 068 | Nouvel avoir · établissement MTR | [ordinateur](modeles/ecrans/etablissement/068-nouvel-avoir-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/068-nouvel-avoir-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"avoirs","x":"new"}` | hperrin |
| 069 | Nouveau paiement · établissement MTR | [ordinateur](modeles/ecrans/etablissement/069-nouveau-paiement-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/069-nouveau-paiement-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"paiements","x":"new"}` | hperrin |
| 070 | Nouveau produit · établissement MTR | [ordinateur](modeles/ecrans/etablissement/070-nouveau-produit-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/070-nouveau-produit-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"produits","x":"new"}` | hperrin |
| 071 | Nouveau service · établissement MTR | [ordinateur](modeles/ecrans/etablissement/071-nouveau-service-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/071-nouveau-service-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"services","x":"new"}` | hperrin |
| 072 | Nouveau fournisseur · établissement MTR | [ordinateur](modeles/ecrans/etablissement/072-nouveau-fournisseur-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/072-nouveau-fournisseur-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"fournisseurs","x":"new"}` | hperrin |
| 073 | Nouvelle facture d’achat · établissement MTR | [ordinateur](modeles/ecrans/etablissement/073-nouvelle-facture-d-achat-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/073-nouvelle-facture-d-achat-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"achats","x":"new"}` | hperrin |
| 074 | Créer Client · établissement MTR | [ordinateur](modeles/ecrans/etablissement/074-creer-client-etablissement-mtr.webp) · [téléphone](modeles/ecrans/telephone/074-creer-client-etablissement-mtr.webp) | `hperrin` | `{"v":"m","g":"MTR","t":"clients","x":"new"}` | hperrin |

## Espace société (panneau `societe` de PILIQI) · 35 écrans

| N° | Titre affiché | Image | Personne | Route | Accès |
| --- | --- | --- | --- | --- | --- |
| 075 | Bonjour J. Morel | [ordinateur](modeles/ecrans/societe/075-bonjour-j-morel.webp) | `jmorel` | `{"v":"acc"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph |
| 076 | Stock et occasions · Registre des objets | [ordinateur](modeles/ecrans/societe/076-stock-et-occasions-registre-des-objets.webp) | `jmorel` | `{"v":"fin","t":"stock","x":"reg"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph |
| 077 | Stock et occasions · Livre de police | [ordinateur](modeles/ecrans/societe/077-stock-et-occasions-livre-de-police.webp) | `jmorel` | `{"v":"fin","t":"stock","x":"lp"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph |
| 078 | Stock et occasions · Dépôt-vente | [ordinateur](modeles/ecrans/societe/078-stock-et-occasions-depot-vente.webp) | `jmorel` | `{"v":"fin","t":"stock","x":"dep"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph |
| 079 | Stock et occasions · TVA sur marge | [ordinateur](modeles/ecrans/societe/079-stock-et-occasions-tva-sur-marge.webp) | `jmorel` | `{"v":"fin","t":"stock","x":"marge"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph |
| 080 | Charges | [ordinateur](modeles/ecrans/societe/080-charges.webp) | `jmorel` | `{"v":"fin","t":"charges"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 081 | TVA | [ordinateur](modeles/ecrans/societe/081-tva.webp) | `jmorel` | `{"v":"fin","t":"tva"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 082 | Trésorerie | [ordinateur](modeles/ecrans/societe/082-tresorerie.webp) | `jmorel` | `{"v":"fin","t":"treso"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 083 | Impôts et taxes | [ordinateur](modeles/ecrans/societe/083-impots-et-taxes.webp) | `jmorel` | `{"v":"fin","t":"impots"}` | jmorel, srenaud, drak |
| 084 | Rémunérations | [ordinateur](modeles/ecrans/societe/084-remunerations.webp) | `jmorel` | `{"v":"fin","t":"remu"}` | jmorel, srenaud |
| 085 | Associés et dividendes | [ordinateur](modeles/ecrans/societe/085-associes-et-dividendes.webp) | `jmorel` | `{"v":"fin","t":"assoc"}` | jmorel, srenaud |
| 086 | Ventes | [ordinateur](modeles/ecrans/societe/086-ventes.webp) | `jmorel` | `{"v":"ventes"}` | jmorel, srenaud, drak |
| 087 | Achats et dépenses | [ordinateur](modeles/ecrans/societe/087-achats-et-depenses.webp) | `jmorel` | `{"v":"achats"}` | jmorel, srenaud, drak |
| 088 | Vue d’ensemble | [ordinateur](modeles/ecrans/societe/088-vue-d-ensemble.webp) | `jmorel` | `{"v":"mc","t":"over"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 089 | À faire | [ordinateur](modeles/ecrans/societe/089-a-faire.webp) | `jmorel` | `{"v":"mc","t":"todo"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 090 | Messages | [ordinateur](modeles/ecrans/societe/090-messages.webp) | `jmorel` | `{"v":"mc","t":"msg"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 091 | Documents | [ordinateur](modeles/ecrans/societe/091-documents.webp) | `jmorel` | `{"v":"mc","t":"docs"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 092 | Banque | [ordinateur](modeles/ecrans/societe/092-banque.webp) | `jmorel` | `{"v":"mc","t":"banque"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 093 | Comptabilité | [ordinateur](modeles/ecrans/societe/093-comptabilite.webp) | `jmorel` | `{"v":"mc","t":"compta"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 094 | Déclarations | [ordinateur](modeles/ecrans/societe/094-declarations.webp) | `jmorel` | `{"v":"mc","t":"decl"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 095 | Paie | [ordinateur](modeles/ecrans/societe/095-paie.webp) | `jmorel` | `{"v":"mc","t":"paie"}` | jmorel |
| 096 | Juridique | [ordinateur](modeles/ecrans/societe/096-juridique.webp) | `jmorel` | `{"v":"mc","t":"jur"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 097 | Mission et honoraires | [ordinateur](modeles/ecrans/societe/097-mission-et-honoraires.webp) | `jmorel` | `{"v":"mc","t":"mission"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 098 | SAS Atelier Morel | [ordinateur](modeles/ecrans/societe/098-sas-atelier-morel.webp) | `jmorel` | `{"v":"mir"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 099 | Liaison et partage | [ordinateur](modeles/ecrans/societe/099-liaison-et-partage.webp) | `jmorel` | `{"v":"mc","t":"liaison"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 100 | Identité et paramètres fiscaux | [ordinateur](modeles/ecrans/societe/100-identite-et-parametres-fiscaux.webp) | `jmorel` | `{"v":"soc","t":"id"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 101 | Comptes et rôles | [ordinateur](modeles/ecrans/societe/101-comptes-et-roles.webp) | `jmorel` | `{"v":"soc","t":"roles"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 102 | Journal d’audit | [ordinateur](modeles/ecrans/societe/102-journal-d-audit.webp) | `jmorel` | `{"v":"soc","t":"audit"}` | jmorel, srenaud, drak, nlebrun, shaddad, jmasson, cferrand |
| 103 | Cabinet comptable | [ordinateur](modeles/ecrans/societe/103-cabinet-comptable.webp) | `nlebrun` | `{"v":"s","t":"cab"}` | nlebrun, shaddad, jmasson, cferrand |
| 104 | Vérification de la société | [ordinateur](modeles/ecrans/societe/104-verification-de-la-societe.webp) | `nlebrun` | `{"v":"s","t":"verif"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 105 | Établissements | [ordinateur](modeles/ecrans/societe/105-etablissements.webp) | `nlebrun` | `{"v":"soc","t":"etabs"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 106 | Paramètres fiscaux de la société | [ordinateur](modeles/ecrans/societe/106-parametres-fiscaux-de-la-societe.webp) | `nlebrun` | `{"v":"s","t":"fisc"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand |
| 107 | Les caisses | [ordinateur](modeles/ecrans/societe/107-les-caisses.webp) | `nlebrun` | `{"v":"s","t":"caisses"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 108 | Télécharger les documents | [ordinateur](modeles/ecrans/societe/108-telecharger-les-documents.webp) | `nlebrun` | `{"v":"s","t":"dl"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand |
| 109 | Stock et occasions | [ordinateur](modeles/ecrans/societe/109-stock-et-occasions.webp) | `nlebrun` | `{"v":"fin","t":"stock"}` | nlebrun, shaddad, lfontaine, jmasson |

## Espace cabinet (panneau `cabinet` de PILIQI) · 120 écrans

| N° | Titre affiché | Image | Personne | Route | Accès |
| --- | --- | --- | --- | --- | --- |
| 110 | Bonjour Claire | [ordinateur](modeles/ecrans/cabinet/110-bonjour-claire.webp) | `claire` | `{"v":"home"}` | claire, paul, ines, sarah, marc |
| 111 | Atelier Morel · Synthèse | [ordinateur](modeles/ecrans/cabinet/111-atelier-morel-synthese.webp) | `claire` | `{"v":"dos","d":"0427","t":"syn"}` | claire, paul, ines, sarah, marc |
| 112 | Atelier Morel · Fiche | [ordinateur](modeles/ecrans/cabinet/112-atelier-morel-fiche.webp) | `claire` | `{"v":"dos","d":"0427","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 113 | Atelier Morel · Pièces | [ordinateur](modeles/ecrans/cabinet/113-atelier-morel-pieces.webp) | `claire` | `{"v":"dos","d":"0427","t":"pieces"}` | claire, paul, ines, sarah |
| 114 | Atelier Morel · Charges | [ordinateur](modeles/ecrans/cabinet/114-atelier-morel-charges.webp) | `claire` | `{"v":"dos","d":"0427","t":"charges"}` | claire, paul, ines, sarah |
| 115 | Atelier Morel · Banque | [ordinateur](modeles/ecrans/cabinet/115-atelier-morel-banque.webp) | `claire` | `{"v":"dos","d":"0427","t":"banque"}` | claire, paul, ines, sarah |
| 116 | Atelier Morel · Écritures | [ordinateur](modeles/ecrans/cabinet/116-atelier-morel-ecritures.webp) | `claire` | `{"v":"dos","d":"0427","t":"ecr"}` | claire, paul, ines, sarah |
| 117 | Atelier Morel · Comptes | [ordinateur](modeles/ecrans/cabinet/117-atelier-morel-comptes.webp) | `claire` | `{"v":"dos","d":"0427","t":"comptes"}` | claire, paul, ines, sarah |
| 118 | Atelier Morel · TVA | [ordinateur](modeles/ecrans/cabinet/118-atelier-morel-tva.webp) | `claire` | `{"v":"dos","d":"0427","t":"tva"}` | claire, paul, ines, sarah |
| 119 | Atelier Morel · Contrôles | [ordinateur](modeles/ecrans/cabinet/119-atelier-morel-controles.webp) | `claire` | `{"v":"dos","d":"0427","t":"ctrl"}` | claire, paul, ines, sarah |
| 120 | Atelier Morel · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/120-atelier-morel-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0427","t":"conseil"}` | claire, paul, ines, sarah |
| 121 | Atelier Morel · Mission | [ordinateur](modeles/ecrans/cabinet/121-atelier-morel-mission.webp) | `claire` | `{"v":"dos","d":"0427","t":"mission"}` | claire, paul, ines, sarah, marc |
| 122 | Atelier Morel · Échanges | [ordinateur](modeles/ecrans/cabinet/122-atelier-morel-echanges.webp) | `claire` | `{"v":"dos","d":"0427","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 123 | Hôtel des Tilleuls · Synthèse | [ordinateur](modeles/ecrans/cabinet/123-hotel-des-tilleuls-synthese.webp) | `claire` | `{"v":"dos","d":"0512","t":"syn"}` | claire, paul, ines, sarah, marc |
| 124 | Hôtel des Tilleuls · Fiche | [ordinateur](modeles/ecrans/cabinet/124-hotel-des-tilleuls-fiche.webp) | `claire` | `{"v":"dos","d":"0512","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 125 | Hôtel des Tilleuls · Pièces | [ordinateur](modeles/ecrans/cabinet/125-hotel-des-tilleuls-pieces.webp) | `claire` | `{"v":"dos","d":"0512","t":"pieces"}` | claire, paul, ines, sarah |
| 126 | Hôtel des Tilleuls · Charges | [ordinateur](modeles/ecrans/cabinet/126-hotel-des-tilleuls-charges.webp) | `claire` | `{"v":"dos","d":"0512","t":"charges"}` | claire, paul, ines, sarah |
| 127 | Hôtel des Tilleuls · Banque | [ordinateur](modeles/ecrans/cabinet/127-hotel-des-tilleuls-banque.webp) | `claire` | `{"v":"dos","d":"0512","t":"banque"}` | claire, paul, ines, sarah |
| 128 | Hôtel des Tilleuls · Écritures | [ordinateur](modeles/ecrans/cabinet/128-hotel-des-tilleuls-ecritures.webp) | `claire` | `{"v":"dos","d":"0512","t":"ecr"}` | claire, paul, ines, sarah |
| 129 | Hôtel des Tilleuls · Comptes | [ordinateur](modeles/ecrans/cabinet/129-hotel-des-tilleuls-comptes.webp) | `claire` | `{"v":"dos","d":"0512","t":"comptes"}` | claire, paul, ines, sarah |
| 130 | Hôtel des Tilleuls · TVA | [ordinateur](modeles/ecrans/cabinet/130-hotel-des-tilleuls-tva.webp) | `claire` | `{"v":"dos","d":"0512","t":"tva"}` | claire, paul, ines, sarah |
| 131 | Hôtel des Tilleuls · Contrôles | [ordinateur](modeles/ecrans/cabinet/131-hotel-des-tilleuls-controles.webp) | `claire` | `{"v":"dos","d":"0512","t":"ctrl"}` | claire, paul, ines, sarah |
| 132 | Hôtel des Tilleuls · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/132-hotel-des-tilleuls-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0512","t":"conseil"}` | claire, paul, ines, sarah |
| 133 | Hôtel des Tilleuls · Mission | [ordinateur](modeles/ecrans/cabinet/133-hotel-des-tilleuls-mission.webp) | `claire` | `{"v":"dos","d":"0512","t":"mission"}` | claire, paul, ines, sarah, marc |
| 134 | Hôtel des Tilleuls · Échanges | [ordinateur](modeles/ecrans/cabinet/134-hotel-des-tilleuls-echanges.webp) | `claire` | `{"v":"dos","d":"0512","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 135 | Dr A. K. · Synthèse | [ordinateur](modeles/ecrans/cabinet/135-dr-a-k-synthese.webp) | `claire` | `{"v":"dos","d":"0388","t":"syn"}` | claire, paul, ines, sarah, marc |
| 136 | Dr A. K. · Fiche | [ordinateur](modeles/ecrans/cabinet/136-dr-a-k-fiche.webp) | `claire` | `{"v":"dos","d":"0388","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 137 | Dr A. K. · Recettes et dépenses | [ordinateur](modeles/ecrans/cabinet/137-dr-a-k-recettes-et-depenses.webp) | `claire` | `{"v":"dos","d":"0388","t":"banque"}` | claire, paul, ines, sarah |
| 138 | Dr A. K. · Déclaration 2035 | [ordinateur](modeles/ecrans/cabinet/138-dr-a-k-declaration-2035.webp) | `claire` | `{"v":"dos","d":"0388","t":"bnc"}` | claire, paul, ines, sarah |
| 139 | Dr A. K. · Contrôles | [ordinateur](modeles/ecrans/cabinet/139-dr-a-k-controles.webp) | `claire` | `{"v":"dos","d":"0388","t":"ctrl"}` | claire, paul, ines, sarah |
| 140 | Dr A. K. · Mission | [ordinateur](modeles/ecrans/cabinet/140-dr-a-k-mission.webp) | `claire` | `{"v":"dos","d":"0388","t":"mission"}` | claire, paul, ines, sarah, marc |
| 141 | Dr A. K. · Échanges | [ordinateur](modeles/ecrans/cabinet/141-dr-a-k-echanges.webp) | `claire` | `{"v":"dos","d":"0388","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 142 | Lebrun Mobile · Synthèse | [ordinateur](modeles/ecrans/cabinet/142-lebrun-mobile-synthese.webp) | `claire` | `{"v":"dos","d":"0633","t":"syn"}` | claire, paul, ines, sarah, marc |
| 143 | Lebrun Mobile · Fiche | [ordinateur](modeles/ecrans/cabinet/143-lebrun-mobile-fiche.webp) | `claire` | `{"v":"dos","d":"0633","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 144 | Lebrun Mobile · Pièces | [ordinateur](modeles/ecrans/cabinet/144-lebrun-mobile-pieces.webp) | `claire` | `{"v":"dos","d":"0633","t":"pieces"}` | claire, paul, ines, sarah |
| 145 | Lebrun Mobile · Ventes et achats | [ordinateur](modeles/ecrans/cabinet/145-lebrun-mobile-ventes-et-achats.webp) | `claire` | `{"v":"dos","d":"0633","t":"vach"}` | claire, paul, ines, sarah |
| 146 | Lebrun Mobile · Charges | [ordinateur](modeles/ecrans/cabinet/146-lebrun-mobile-charges.webp) | `claire` | `{"v":"dos","d":"0633","t":"charges"}` | claire, paul, ines, sarah |
| 147 | Lebrun Mobile · Banque | [ordinateur](modeles/ecrans/cabinet/147-lebrun-mobile-banque.webp) | `claire` | `{"v":"dos","d":"0633","t":"banque"}` | claire, paul, ines, sarah |
| 148 | Lebrun Mobile · Écritures | [ordinateur](modeles/ecrans/cabinet/148-lebrun-mobile-ecritures.webp) | `claire` | `{"v":"dos","d":"0633","t":"ecr"}` | claire, paul, ines, sarah |
| 149 | Lebrun Mobile · Comptes | [ordinateur](modeles/ecrans/cabinet/149-lebrun-mobile-comptes.webp) | `claire` | `{"v":"dos","d":"0633","t":"comptes"}` | claire, paul, ines, sarah |
| 150 | Lebrun Mobile · TVA | [ordinateur](modeles/ecrans/cabinet/150-lebrun-mobile-tva.webp) | `claire` | `{"v":"dos","d":"0633","t":"tva"}` | claire, paul, ines, sarah |
| 151 | Lebrun Mobile · Stock et occasions | [ordinateur](modeles/ecrans/cabinet/151-lebrun-mobile-stock-et-occasions.webp) | `claire` | `{"v":"dos","d":"0633","t":"stock"}` | claire, paul, ines, sarah |
| 152 | Lebrun Mobile · Contrôles | [ordinateur](modeles/ecrans/cabinet/152-lebrun-mobile-controles.webp) | `claire` | `{"v":"dos","d":"0633","t":"ctrl"}` | claire, paul, ines, sarah |
| 153 | Lebrun Mobile · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/153-lebrun-mobile-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0633","t":"conseil"}` | claire, paul, ines, sarah |
| 154 | Lebrun Mobile · Mission | [ordinateur](modeles/ecrans/cabinet/154-lebrun-mobile-mission.webp) | `claire` | `{"v":"dos","d":"0633","t":"mission"}` | claire, paul, ines, sarah, marc |
| 155 | Lebrun Mobile · Échanges | [ordinateur](modeles/ecrans/cabinet/155-lebrun-mobile-echanges.webp) | `claire` | `{"v":"dos","d":"0633","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 156 | Mobile Express · Synthèse | [ordinateur](modeles/ecrans/cabinet/156-mobile-express-synthese.webp) | `claire` | `{"v":"dos","d":"0641","t":"syn"}` | claire, paul, ines, sarah, marc |
| 157 | Mobile Express · Fiche | [ordinateur](modeles/ecrans/cabinet/157-mobile-express-fiche.webp) | `claire` | `{"v":"dos","d":"0641","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 158 | Mobile Express · Pièces | [ordinateur](modeles/ecrans/cabinet/158-mobile-express-pieces.webp) | `claire` | `{"v":"dos","d":"0641","t":"pieces"}` | claire, paul, ines, sarah |
| 159 | Mobile Express · Ventes et achats | [ordinateur](modeles/ecrans/cabinet/159-mobile-express-ventes-et-achats.webp) | `claire` | `{"v":"dos","d":"0641","t":"vach"}` | claire, paul, ines, sarah |
| 160 | Mobile Express · Charges | [ordinateur](modeles/ecrans/cabinet/160-mobile-express-charges.webp) | `claire` | `{"v":"dos","d":"0641","t":"charges"}` | claire, paul, ines, sarah |
| 161 | Mobile Express · Banque | [ordinateur](modeles/ecrans/cabinet/161-mobile-express-banque.webp) | `claire` | `{"v":"dos","d":"0641","t":"banque"}` | claire, paul, ines, sarah |
| 162 | Mobile Express · Écritures | [ordinateur](modeles/ecrans/cabinet/162-mobile-express-ecritures.webp) | `claire` | `{"v":"dos","d":"0641","t":"ecr"}` | claire, paul, ines, sarah |
| 163 | Mobile Express · Comptes | [ordinateur](modeles/ecrans/cabinet/163-mobile-express-comptes.webp) | `claire` | `{"v":"dos","d":"0641","t":"comptes"}` | claire, paul, ines, sarah |
| 164 | Mobile Express · TVA | [ordinateur](modeles/ecrans/cabinet/164-mobile-express-tva.webp) | `claire` | `{"v":"dos","d":"0641","t":"tva"}` | claire, paul, ines, sarah |
| 165 | Mobile Express · Stock et occasions | [ordinateur](modeles/ecrans/cabinet/165-mobile-express-stock-et-occasions.webp) | `claire` | `{"v":"dos","d":"0641","t":"stock"}` | claire, paul, ines, sarah |
| 166 | Mobile Express · Contrôles | [ordinateur](modeles/ecrans/cabinet/166-mobile-express-controles.webp) | `claire` | `{"v":"dos","d":"0641","t":"ctrl"}` | claire, paul, ines, sarah |
| 167 | Mobile Express · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/167-mobile-express-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0641","t":"conseil"}` | claire, paul, ines, sarah |
| 168 | Mobile Express · Mission | [ordinateur](modeles/ecrans/cabinet/168-mobile-express-mission.webp) | `claire` | `{"v":"dos","d":"0641","t":"mission"}` | claire, paul, ines, sarah, marc |
| 169 | Mobile Express · Échanges | [ordinateur](modeles/ecrans/cabinet/169-mobile-express-echanges.webp) | `claire` | `{"v":"dos","d":"0641","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 170 | Troc Multimédia · Synthèse | [ordinateur](modeles/ecrans/cabinet/170-troc-multimedia-synthese.webp) | `claire` | `{"v":"dos","d":"0655","t":"syn"}` | claire, paul, ines, sarah, marc |
| 171 | Troc Multimédia · Fiche | [ordinateur](modeles/ecrans/cabinet/171-troc-multimedia-fiche.webp) | `claire` | `{"v":"dos","d":"0655","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 172 | Troc Multimédia · Pièces | [ordinateur](modeles/ecrans/cabinet/172-troc-multimedia-pieces.webp) | `claire` | `{"v":"dos","d":"0655","t":"pieces"}` | claire, paul, ines, sarah |
| 173 | Troc Multimédia · Ventes et achats | [ordinateur](modeles/ecrans/cabinet/173-troc-multimedia-ventes-et-achats.webp) | `claire` | `{"v":"dos","d":"0655","t":"vach"}` | claire, paul, ines, sarah |
| 174 | Troc Multimédia · Charges | [ordinateur](modeles/ecrans/cabinet/174-troc-multimedia-charges.webp) | `claire` | `{"v":"dos","d":"0655","t":"charges"}` | claire, paul, ines, sarah |
| 175 | Troc Multimédia · Banque | [ordinateur](modeles/ecrans/cabinet/175-troc-multimedia-banque.webp) | `claire` | `{"v":"dos","d":"0655","t":"banque"}` | claire, paul, ines, sarah |
| 176 | Troc Multimédia · Écritures | [ordinateur](modeles/ecrans/cabinet/176-troc-multimedia-ecritures.webp) | `claire` | `{"v":"dos","d":"0655","t":"ecr"}` | claire, paul, ines, sarah |
| 177 | Troc Multimédia · Comptes | [ordinateur](modeles/ecrans/cabinet/177-troc-multimedia-comptes.webp) | `claire` | `{"v":"dos","d":"0655","t":"comptes"}` | claire, paul, ines, sarah |
| 178 | Troc Multimédia · TVA | [ordinateur](modeles/ecrans/cabinet/178-troc-multimedia-tva.webp) | `claire` | `{"v":"dos","d":"0655","t":"tva"}` | claire, paul, ines, sarah |
| 179 | Troc Multimédia · Stock et occasions | [ordinateur](modeles/ecrans/cabinet/179-troc-multimedia-stock-et-occasions.webp) | `claire` | `{"v":"dos","d":"0655","t":"stock"}` | claire, paul, ines, sarah |
| 180 | Troc Multimédia · Contrôles | [ordinateur](modeles/ecrans/cabinet/180-troc-multimedia-controles.webp) | `claire` | `{"v":"dos","d":"0655","t":"ctrl"}` | claire, paul, ines, sarah |
| 181 | Troc Multimédia · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/181-troc-multimedia-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0655","t":"conseil"}` | claire, paul, ines, sarah |
| 182 | Troc Multimédia · Mission | [ordinateur](modeles/ecrans/cabinet/182-troc-multimedia-mission.webp) | `claire` | `{"v":"dos","d":"0655","t":"mission"}` | claire, paul, ines, sarah, marc |
| 183 | Troc Multimédia · Échanges | [ordinateur](modeles/ecrans/cabinet/183-troc-multimedia-echanges.webp) | `claire` | `{"v":"dos","d":"0655","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 184 | Maison Ferrand · Synthèse | [ordinateur](modeles/ecrans/cabinet/184-maison-ferrand-synthese.webp) | `claire` | `{"v":"dos","d":"0702","t":"syn"}` | claire, paul, ines, sarah, marc |
| 185 | Maison Ferrand · Fiche | [ordinateur](modeles/ecrans/cabinet/185-maison-ferrand-fiche.webp) | `claire` | `{"v":"dos","d":"0702","t":"fiche"}` | claire, paul, ines, sarah, marc |
| 186 | Maison Ferrand · Pièces | [ordinateur](modeles/ecrans/cabinet/186-maison-ferrand-pieces.webp) | `claire` | `{"v":"dos","d":"0702","t":"pieces"}` | claire, paul, ines, sarah |
| 187 | Maison Ferrand · Ventes et achats | [ordinateur](modeles/ecrans/cabinet/187-maison-ferrand-ventes-et-achats.webp) | `claire` | `{"v":"dos","d":"0702","t":"vach"}` | claire, paul, ines, sarah |
| 188 | Maison Ferrand · Charges | [ordinateur](modeles/ecrans/cabinet/188-maison-ferrand-charges.webp) | `claire` | `{"v":"dos","d":"0702","t":"charges"}` | claire, paul, ines, sarah |
| 189 | Maison Ferrand · Banque | [ordinateur](modeles/ecrans/cabinet/189-maison-ferrand-banque.webp) | `claire` | `{"v":"dos","d":"0702","t":"banque"}` | claire, paul, ines, sarah |
| 190 | Maison Ferrand · Écritures | [ordinateur](modeles/ecrans/cabinet/190-maison-ferrand-ecritures.webp) | `claire` | `{"v":"dos","d":"0702","t":"ecr"}` | claire, paul, ines, sarah |
| 191 | Maison Ferrand · Comptes | [ordinateur](modeles/ecrans/cabinet/191-maison-ferrand-comptes.webp) | `claire` | `{"v":"dos","d":"0702","t":"comptes"}` | claire, paul, ines, sarah |
| 192 | Maison Ferrand · TVA | [ordinateur](modeles/ecrans/cabinet/192-maison-ferrand-tva.webp) | `claire` | `{"v":"dos","d":"0702","t":"tva"}` | claire, paul, ines, sarah |
| 193 | Maison Ferrand · Contrôles | [ordinateur](modeles/ecrans/cabinet/193-maison-ferrand-controles.webp) | `claire` | `{"v":"dos","d":"0702","t":"ctrl"}` | claire, paul, ines, sarah |
| 194 | Maison Ferrand · Conseil et IS | [ordinateur](modeles/ecrans/cabinet/194-maison-ferrand-conseil-et-is.webp) | `claire` | `{"v":"dos","d":"0702","t":"conseil"}` | claire, paul, ines, sarah |
| 195 | Maison Ferrand · Mission | [ordinateur](modeles/ecrans/cabinet/195-maison-ferrand-mission.webp) | `claire` | `{"v":"dos","d":"0702","t":"mission"}` | claire, paul, ines, sarah, marc |
| 196 | Maison Ferrand · Échanges | [ordinateur](modeles/ecrans/cabinet/196-maison-ferrand-echanges.webp) | `claire` | `{"v":"dos","d":"0702","t":"echanges"}` | claire, paul, ines, sarah, marc |
| 197 | Mobile Express · Stock et occasions · Registre des objets | [ordinateur](modeles/ecrans/cabinet/197-mobile-express-stock-et-occasions-registre-des-obj.webp) | `claire` | `{"v":"dos","d":"0641","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc |
| 198 | Mobile Express · Stock et occasions · Livre de police | [ordinateur](modeles/ecrans/cabinet/198-mobile-express-stock-et-occasions-livre-de-police.webp) | `claire` | `{"v":"dos","d":"0641","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc |
| 199 | Mobile Express · Stock et occasions · Dépôt-vente | [ordinateur](modeles/ecrans/cabinet/199-mobile-express-stock-et-occasions-depot-vente.webp) | `claire` | `{"v":"dos","d":"0641","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc |
| 200 | Mobile Express · Stock et occasions · TVA sur marge | [ordinateur](modeles/ecrans/cabinet/200-mobile-express-stock-et-occasions-tva-sur-marge.webp) | `claire` | `{"v":"dos","d":"0641","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc |
| 201 | Troc Multimédia · Stock et occasions · Registre des objets | [ordinateur](modeles/ecrans/cabinet/201-troc-multimedia-stock-et-occasions-registre-des-ob.webp) | `claire` | `{"v":"dos","d":"0655","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc |
| 202 | Troc Multimédia · Stock et occasions · Livre de police | [ordinateur](modeles/ecrans/cabinet/202-troc-multimedia-stock-et-occasions-livre-de-police.webp) | `claire` | `{"v":"dos","d":"0655","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc |
| 203 | Troc Multimédia · Stock et occasions · Dépôt-vente | [ordinateur](modeles/ecrans/cabinet/203-troc-multimedia-stock-et-occasions-depot-vente.webp) | `claire` | `{"v":"dos","d":"0655","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc |
| 204 | Troc Multimédia · Stock et occasions · TVA sur marge | [ordinateur](modeles/ecrans/cabinet/204-troc-multimedia-stock-et-occasions-tva-sur-marge.webp) | `claire` | `{"v":"dos","d":"0655","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc |
| 205 | Lebrun Mobile · Stock et occasions · Registre des objets | [ordinateur](modeles/ecrans/cabinet/205-lebrun-mobile-stock-et-occasions-registre-des-obje.webp) | `claire` | `{"v":"dos","d":"0633","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc |
| 206 | Lebrun Mobile · Stock et occasions · Livre de police | [ordinateur](modeles/ecrans/cabinet/206-lebrun-mobile-stock-et-occasions-livre-de-police.webp) | `claire` | `{"v":"dos","d":"0633","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc |
| 207 | Lebrun Mobile · Stock et occasions · Dépôt-vente | [ordinateur](modeles/ecrans/cabinet/207-lebrun-mobile-stock-et-occasions-depot-vente.webp) | `claire` | `{"v":"dos","d":"0633","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc |
| 208 | Lebrun Mobile · Stock et occasions · TVA sur marge | [ordinateur](modeles/ecrans/cabinet/208-lebrun-mobile-stock-et-occasions-tva-sur-marge.webp) | `claire` | `{"v":"dos","d":"0633","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc |
| 209 | Cabinet Exemple | [ordinateur](modeles/ecrans/cabinet/209-cabinet-exemple.webp) | `claire` | `{"v":"c","t":"dash"}` | claire, paul, ines, sarah, marc |
| 210 | Collaborateurs | [ordinateur](modeles/ecrans/cabinet/210-collaborateurs.webp) | `claire` | `{"v":"c","t":"collab"}` | claire |
| 211 | Vérification du cabinet | [ordinateur](modeles/ecrans/cabinet/211-verification-du-cabinet.webp) | `claire` | `{"v":"c","t":"verif"}` | claire, paul, ines, sarah, marc |
| 212 | Identité du cabinet | [ordinateur](modeles/ecrans/cabinet/212-identite-du-cabinet.webp) | `claire` | `{"v":"c","t":"id"}` | claire |
| 213 | Clients | [ordinateur](modeles/ecrans/cabinet/213-clients.webp) | `claire` | `{"v":"c","t":"clients"}` | claire, paul, ines, sarah, marc |
| 214 | Télécharger les documents | [ordinateur](modeles/ecrans/cabinet/214-telecharger-les-documents.webp) | `claire` | `{"v":"c","t":"dl"}` | claire, paul, ines, marc |
| 215 | Journal d’audit | [ordinateur](modeles/ecrans/cabinet/215-journal-d-audit.webp) | `claire` | `{"v":"c","t":"audit"}` | claire |
| 216 | À traiter | [ordinateur](modeles/ecrans/cabinet/216-a-traiter.webp) | `claire` | `{"v":"queue"}` | claire, paul, ines |
| 217 | Échéancier | [ordinateur](modeles/ecrans/cabinet/217-echeancier.webp) | `claire` | `{"v":"ech"}` | claire, paul, ines, sarah, marc |
| 218 | Messagerie | [ordinateur](modeles/ecrans/cabinet/218-messagerie.webp) | `claire` | `{"v":"msgs"}` | claire, paul, ines, sarah, marc |
| 219 | Équipe et droits | [ordinateur](modeles/ecrans/cabinet/219-equipe-et-droits.webp) | `claire` | `{"v":"team"}` | claire, paul, ines, sarah, marc |
| 220 | Veille et mises à jour | [ordinateur](modeles/ecrans/cabinet/220-veille-et-mises-a-jour.webp) | `claire` | `{"v":"params"}` | claire, paul, ines, sarah, marc |
| 221 | Journal d’audit | [ordinateur](modeles/ecrans/cabinet/221-journal-d-audit.webp) | `claire` | `{"v":"audit"}` | claire, paul, ines |
| 222 | Atelier Morel · Paie et DSN | [ordinateur](modeles/ecrans/cabinet/222-atelier-morel-paie-et-dsn.webp) | `paul` | `{"v":"dos","d":"0427","t":"paie"}` | paul, ines, sarah, marc |
| 223 | Atelier Morel · Juridique | [ordinateur](modeles/ecrans/cabinet/223-atelier-morel-juridique.webp) | `paul` | `{"v":"dos","d":"0427","t":"juridique"}` | paul, ines, marc |
| 224 | Hôtel des Tilleuls · Juridique | [ordinateur](modeles/ecrans/cabinet/224-hotel-des-tilleuls-juridique.webp) | `paul` | `{"v":"dos","d":"0512","t":"juridique"}` | paul, ines, marc |
| 225 | Lebrun Mobile · Juridique | [ordinateur](modeles/ecrans/cabinet/225-lebrun-mobile-juridique.webp) | `paul` | `{"v":"dos","d":"0633","t":"juridique"}` | paul, ines, marc |
| 226 | Mobile Express · Juridique | [ordinateur](modeles/ecrans/cabinet/226-mobile-express-juridique.webp) | `paul` | `{"v":"dos","d":"0641","t":"juridique"}` | paul, ines, marc |
| 227 | Troc Multimédia · Juridique | [ordinateur](modeles/ecrans/cabinet/227-troc-multimedia-juridique.webp) | `paul` | `{"v":"dos","d":"0655","t":"juridique"}` | paul, ines |
| 228 | Maison Ferrand · Juridique | [ordinateur](modeles/ecrans/cabinet/228-maison-ferrand-juridique.webp) | `paul` | `{"v":"dos","d":"0702","t":"juridique"}` | paul, ines, marc |
| 229 | Juridique | [ordinateur](modeles/ecrans/cabinet/229-juridique.webp) | `marc` | `{"v":"jur"}` | marc |
