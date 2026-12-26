---
paths:
  - "app/Domain/Catalogue/Models/Service.php"
  - "app/Domain/Catalogue/**/*TrouverOuCreerService*"
  - "app/Filament/App/**/*ServiceResource*"
  - "app/Filament/App/Resources/ServiceResource/**"
  - "app/Policies/ServicePolicy.php"
  - "tests/**/*{ServiceResource,ServicePolicy,TrouverOuCreerService}*"
  - "database/migrations/*_create_services_table.php"
---

# Services

Services de l’établissement (route `services`) : fiches, prix de référence, taux, import.

## Boutons qui l’ouvrent

- « Services » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | C8.2, E4.6, E8.6 | Crée la fiche du service. | `services` | `catalogue.md:55`, `catalogue.md:59` |
| Importer 2 articles fabriqués | E19.11 | Crée les articles fabriqués des lignes retenues et note l’import appliqué. | `produits`, `imports_fichiers`, `lignes_import_fichier`, `sequences_documents`, `prix_de_vente` | `catalogue.md:77`, `catalogue.md:78` |
| Importer 2 services | N4.7 | Crée les services des lignes retenues et note l’import appliqué. | `services`, `imports_fichiers`, `lignes_import_fichier` | `catalogue.md:76`, `catalogue.md:78` |
| Enregistrer | N4.7 | Enregistre la fiche du service. | `services` | `catalogue.md:55`, `catalogue.md:59` |

### Sans effet

- Modifier Diagnostic
- Modifier Frais de port
- Modifier Remplacement d’écran
- Modifier Remplacement de batterie
- Modifier Transfert de données
- Modifier Pose de verre trempé
- Importer des services
- Exporter

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.2 | `images-module-08/C8.2-service-reparation-ou-entretien` | Nouveau service |
| E19.11 | `images-module-1d/images-module-19-E19.11-articles-fabriques-apercu` | Services |
| E19.7 | `images-module-1d/images-module-19-E19.7-services` | Services |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-services-telephone` | Services |
| E4.5 | `images-module-1d/images-module-04-E4.5-services-exporter-importer-et-categories` | Services |
| E4.6 | `images-module-1d/images-module-04-E4.6-nouveau-service-ou-taxe`, `images-module-1d/images-module-04-E4.6-nouveau-service-prix-en-lecture-seule` | Nouveau service |
| E8.6 | `images-module-1d/images-module-08-E8.6-service-location-moyen-de-transport`, `images-module-1d/images-module-08-E8.6-service-nuitee`, `images-module-1d/images-module-08-E8.6-service-travaux-decennale` | Nouveau service |
| F4.8 | `images-module-04/F4.8-services-bouton-selon-l-autorisation` | Services |
| N26.20 | `images-module-26/N26.20-services-panneau-etablissement-vue-fontaine-admi`, `images-module-26/N26.20-services-panneau-etablissement-vue-s-haddad-prop` | Services |
| N4.7 | `images-module-04/N4.7-importer-des-services-apercu`, `images-module-04/N4.7-modification-service-formulaire-nouveau-service` | Services ; Modifier le service |

## Boutons qui ouvrent

- « Services » (C8.2) : E4.5 · Services
- « Nouveau service N » (E19.11) : E4.6 · Nouveau service
- « Services 6 6 proposés à la caisse » (E19.11)
- « Retirés de la caisse 0 Plus proposés à la vente » (E19.11)
- « Prix fixé à la vente 1 Saisi par un vendeur autorisé » (E19.11)
- « Colonnes » (E19.11)
- « Service ↑ » (E19.11)
- « Proposé à la caisse ↕ » (E19.11)
- « Prix de référence TTC ↕ » (E19.11)
- « TVA % ↕ » (E19.11)
- « Autres gestes de la liste » (E19.7)
- « Le modèle à télécharger » (E19.7)

## Mène à

- `etablissement/produits` : « Importer 2 articles fabriqués »

## Tables

- `services` : fiche d'un service vendu par l'établissement, avec son prix de référence, son taux et ce qui décide de sa TVA et de ses mentions.

## Lot

- L15

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
catalogue.md:45
catalogue.md:46
catalogue.md:55
catalogue.md:56
catalogue.md:57
catalogue.md:58
catalogue.md:59
