---
paths:
  - "app/Domain/Conseil/**/FoyerFiscal*"
  - "app/Filament/Cabinet/**/FoyerFiscal*"
  - "app/Filament/Societe/**/MaDeclarationDeRevenus*"
  - "tests/Feature/Conseil/FoyerFiscal*"
  - "tests/Browser/Cabinet/FoyerFiscal*"
  - "tests/Browser/Societe/MaDeclarationDeRevenus*"
  - "database/migrations/*_create_echeances_foyer_table.php"
  - "database/migrations/*_create_foyers_fiscaux_table.php"
  - "database/migrations/*_create_membres_foyer_table.php"
---

# Foyer fiscal

Dossier du foyer fiscal d'un dirigeant, donnée du cabinet tenue à part des dossiers par SIREN : pièces, notes et échéances, sans rien lire de la société, qui ne le lit jamais. Ses onglets sont des sous-onglets de son écran.

## Boutons qui l’ouvrent

- « Foyer fiscal » (page hors menu) : Équipe du dossier du foyer fiscal et propriétaire du cabinet
- « Fiche (onglet du foyer fiscal) » (onglet du dossier) : Équipe du dossier du foyer fiscal
- « Pièces (onglet du foyer fiscal) » (onglet du dossier) : Équipe du dossier du foyer fiscal
- « Notes (onglet du foyer fiscal) » (onglet du dossier) : Équipe du dossier du foyer fiscal
- « Échéances (onglet du foyer fiscal) » (onglet du dossier) : Équipe du dossier du foyer fiscal
- « Équipe (onglet du foyer fiscal) » (onglet du dossier) : Propriétaire du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter l’échéance | N18.7 | Note une échéance du foyer, faite avec sa pièce ou sans objet avec son motif. | `echeances_foyer`, `pieces_dossier`, `place_documents` | MIS47, PLD25 |
| Enregistrer les notes | N18.7 | Enregistre les notes du foyer. | `echeances_foyer` | MIS47 |
| Déposer la pièce | N18.7 | Dépose la pièce au dossier du foyer. | `pieces_dossier`, `place_documents` | MIS47, PLD25 |
| Rattacher | WC6 | Rattache le foyer à un autre dossier lié. | `foyers_fiscaux` | MIS46 |
| Ajouter le foyer fiscal | N18.7 | Crée le foyer fiscal rattaché au dossier, et son équipe. | `foyers_fiscaux`, `membres_foyer` | MIS46 |
| Ajouter à l’équipe | N18.7 | Donne à un membre du cabinet son rôle dans le foyer. | `membres_foyer` | MIS46, EQC25 |
| Enregistrer le rôle | N18.7 | Clôt le rôle du membre et lui donne le nouveau. | `membres_foyer` | MIS46, EQC25 |
| Retirer | N18.7 | Confirmé, retire un membre du cabinet de l’équipe du foyer. | `membres_foyer` | MIS46 |

### Sans effet

- Déposer une pièce
- Noter une échéance
- Modifier les notes
- Rattacher à un autre dossier
- Ajouter un foyer fiscal
- Mettre fin au lien
- Refuser la mission
- Ajouter un membre
- Changer le rôle

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N18.7 | `images-module-18/N18.7-apercu-piece-foyer-fiscal-avis-declaration-ifu`, `images-module-1d/images-module-18-N18.7-fenetre-ajouter-un-foyer-fiscal`, `images-module-18/N18.7-fenetre-noter-echeance-foyer-fiscal`, `images-module-18/N18.7-fenetre-noter-echeance-foyer-fiscal-apres`, `images-module-18/N18.7-foyer-fiscal-deposer-une-piece`, `images-module-18/N18.7-foyer-fiscal-echeances-et-notes`, `images-module-1d/images-module-18-N18.7-foyer-fiscal-equipe`, `images-module-18/N18.7-foyer-fiscal-fiche`, `images-module-18/N18.7-foyer-fiscal-hors-equipe`, `images-module-18/N18.7-foyer-fiscal-pieces`, `images-module-18/N18.7-notes-foyer-fiscal-cours-modification`, `images-module-18/N18.7-notes-foyer-fiscal-cours-modification-apres`, `images-module-1d/images-module-18-N18.7-fenetre-ajouter-un-membre-au-foyer`, `images-module-1d/images-module-18-N18.7-fenetre-changer-le-role-dans-le-foyer`, `images-module-1d/images-module-18-N18.7-fenetre-retirer-un-membre-du-foyer` | Foyer fiscal de J. Masson ; Pièces ; SAS Atelier Morel ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ;… |
| WC6 | `images-module-1d/images-module-18-WC6-foyer-fiscal-changer-le-dossier-de-rattachement` | Foyer fiscal de J. Masson ; Fiche |

## Boutons qui ouvrent

- « Fiche » (N18.7)
- « Pièces » (N18.7)
- « Notes » (N18.7)
- « Échéances » (N18.7)
- « Équipe » (N18.7)
- « Comptes » (N18.7)
- « i » (N18.7)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Mettre fin au lien »
- `cabinet/identification-du-client` : « Annuler », « Fermer »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- `echeances_foyer` : une échéance ou une note du foyer fiscal d'un dirigeant ; les échéances de la société cliente sont dans `echeances`.
- `foyers_fiscaux` : le dossier du foyer fiscal d'un dirigeant, rattaché au dossier d'un client lié ; ses pièces sont dans `pieces_dossier`, ses notes et ses échéances dans `echeances_foyer`, son équipe dans `membres_foyer`.
- `membres_foyer` : l'équipe du dossier d'un foyer fiscal : le rôle d'un compte du cabinet, une ligne par période ; un changement clôt la ligne et en ouvre une autre, et l'équipe du dossier de rattachement n'y entre pas.

## Lot

- L74

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Autres missions du cabinet

- [MIS46] Foyer fiscal d'un dirigeant (dossier gardé, rattaché à celui d'un client lié, jamais lu par la société et sans aucune facture : décision de l'éditeur ; le reste : décision de Claude) : le dossier du foyer, rattaché au dossier d'un client lié dont le dirigeant est celui du foyer, a sa propre équipe, que le rattachement n'élargit pas ; seul le propriétaire du cabinet le crée et le rattache à un autre dossier lié ; il suit le lien de son dossier de rattachement et passe en lecture seule à sa fin (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet ») ; il est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.
  - [MIS47] Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; une échéance se note faite, avec sa pièce, ou sans objet, avec un motif ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2).
