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

- « Services » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | C8.2, E4.6, E8.6 | Crée la fiche du service. | `services` | `CAT55`, `CAT59` |
| Importer 2 articles fabriqués | E19.11 | Crée les articles fabriqués des lignes retenues et note l’import appliqué. | `produits`, `imports_fichiers`, `lignes_import_fichier`, `sequences_documents`, `prix_de_vente` | `CAT77`, `CAT78` |
| Importer 2 services | N4.7 | Crée les services des lignes retenues et note l’import appliqué. | `services`, `imports_fichiers`, `lignes_import_fichier` | `CAT76`, `CAT78` |
| Enregistrer | N4.7 | Enregistre la fiche du service. | `services` | `CAT55`, `CAT59` |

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

### Clients, produits, fournisseurs

- Clients, produits, fournisseurs (CAT18) :
  - [CAT45] Dans un établissement qui a coché « Chantiers », la fiche d'un service porte la case « Travaux dans un logement », recopiée sur chaque ligne qui le vend (voir « Prix et TVA des ventes », « Taux de TVA »).
  - [CAT46] Dans un établissement qui a coché « Chantiers », la fiche d'un service porte aussi la case « Travaux soumis à l'assurance décennale », cochée d'office, recopiée sur chaque ligne qui le vend : elle fait joindre l'attestation d'assurance au devis et à la facture (voir « Hébergement, chantiers et location », « Chantiers ») (décision de Claude).
  - [CAT55] Fiche d'un service (décision de Claude) :
    - [CAT56] « Où ce service est-il taxé ? », liste fermée, « Règle générale » d'office : règle générale, immeuble, restauration, hébergement, location de courte durée, transport de personnes, manifestation ; chaque ligne recopie la catégorie, figée à l'émission (décision de Claude). Un service de nuitée peut désigner son hébergement ; la case « Moyen de transport » d'un service se reprend sur le contrat de location.
    - [CAT57] En règle générale, deux cases, recopiées de même : « Service électronique, de télécommunication ou de radiodiffusion » et « Prestation immatérielle » (cession de droits, publicité, conseil, ingénierie, études, expertise comptable, traitement de données et fourniture d'informations, opérations bancaires, financières et d'assurance, mise à disposition de personnel, obligation de ne pas exercer, accès aux réseaux d'énergie ; jamais une location de biens) ; leur effet est dans « Territoires et ventes hors de France » (décision de Claude) ; dans un établissement d'un cabinet d'expertise comptable, « Prestation immatérielle » est cochée d'office (décision de Claude, option recommandée).
    - [CAT58] « Unité de vente », facultative (« l'heure », « le quart d'heure »), imprimée sur chaque ligne qui le vend ; la quantité d'un service est entière, comme celle d'un produit (décision de Claude, option recommandée).
    - [CAT59] Autorisations des services : « Services : voir », « Services : créer » et « Services : modifier », chacune des deux dernières cochant aussi « Services : voir » ; fixer le prix d'un service suit l'autorisation des remises et du prix d'un service (voir « Prix et TVA des ventes ») (décision de Claude).
