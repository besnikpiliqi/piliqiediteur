---
paths:
  - "app/Domain/Contacts/**"
  - "app/Domain/Recherche/**"
  - "app/Filament/App/**/*Client*"
  - "app/Policies/*Client*"
  - "tests/**/*Client*"
  - "app/Integrations/Vies/**"
  - "database/migrations/*_create_clients_table.php"
  - "database/migrations/*_create_consultations_vies_table.php"
  - "database/migrations/*_create_engagements_clients_table.php"
---

# Clients

Fiches des clients de l’établissement (route `clients`) : création, recherche, import, crédit d’avoir, anonymisation et limitation, documents du client, mode de paiement préféré.

## Boutons qui l’ouvrent

- « Clients » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Choisir un fichier | E19.11, N4.7 | Contrôle le fichier déposé et en montre l’aperçu ligne par ligne, sans créer aucune fiche. | `imports_fichiers`, `lignes_import_fichier` | `catalogue.md:76`, `catalogue.md:78` |
| Exporter ses données | E21.4, N4.5 | Prépare la fiche et les documents du client, en CSV et en PDF dans un ZIP, inscrit au journal d’audit. | `exports_personnes` | `catalogue.md:27` |
| Anonymiser la fiche | E21.4, N4.5 | La confirmation remplace les données d’identité du client particulier par des valeurs neutres, sans supprimer la fiche. | `clients` | `catalogue.md:33`, `catalogue.md:34` |
| Archiver | E21.4, E4.3, E7.3, E7.9 | Archive la fiche du client. | `clients` | `catalogue.md:31` |
| Limiter l’utilisation | E21.4, E4.3 | Limite l’utilisation des données de la fiche. | `clients` | `catalogue.md:34` |
| Noter la demande | E21.4 | Note la demande de la personne sur ses données, avec sa nature, sa date de réception et son canal. | `demandes_personnes` | `donnees-personnelles.md:18` |
| Lever la limitation | E21.4 | Lève la limitation de la fiche. | `clients` | `catalogue.md:34` |
| Créer | E4.2, F4.11 | Crée la fiche du client. | `clients` | `catalogue.md:18`, `catalogue.md:75` |
| Créer & Ajouter un autre | E4.2, F4.11 | Crée la fiche du client et rouvre un formulaire vide. | `clients` | `catalogue.md:18`, `catalogue.md:75` |
| Restaurer | E4.3 | Restaure la fiche archivée. | `clients` | `catalogue.md:31` |
| Reprendre l’identité du dossier | E4.3 | Recopie sur la fiche l’identité du dossier lié. | `clients` | `catalogue.md:75` |
| Sauvegarder les modifications | E7.3, E7.9 | Enregistre les changements de la fiche. | `clients` | `catalogue.md:18` |
| Vérifier | N4.3 | Interroge VIES sur le n° de TVA du client et garde la réponse. | `consultations_vies`, `clients` | `territoires-et-ventes-hors-de-france.md:55` |
| Vérifier de nouveau | N4.3 | Interroge VIES de nouveau et garde la réponse. | `consultations_vies`, `clients` | `territoires-et-ventes-hors-de-france.md:55` |
| Enregistrer le n° | N4.4 | Enregistre le numéro d’identification TGCA du client. | `clients` | `catalogue.md:30` |
| Noter un engagement | N4.4 | Note l’engagement remis par le client professionnel, avec sa pièce. | `engagements_clients`, `pieces_fiche_stock`, `fichiers_en_controle` | `catalogue.md:30` |
| Importer 3 fiches | N4.7 | Crée les fiches des lignes retenues et note l’import appliqué. | `clients`, `imports_fichiers`, `lignes_import_fichier` | `catalogue.md:78`, `catalogue.md:79` |
| Annuler l’engagement | N4.4 | Annule un engagement noté par erreur, par une annulation tracée. | `engagements_clients` | `catalogue.md:30` |
| Créer la fiche | WC3 | Crée, dans l’établissement d’un cabinet, la fiche du client d’un dossier au lien en cours, avec son identité légale. | `clients`, `etablissements_facturation_dossier` | cabinets.md:26, cabinets-suite.md:18 |

### Sans effet

- Modifier
- Modifier Alex Martin
- Modifier Atelier Mobile Bruxelles SRL
- Modifier Camille Roux
- Modifier Éco-organisme (bonus réparation)
- Modifier Eden Faure
- Modifier Lou Garnier
- Modifier Noa Petit
- Modifier Opérateur Mobile Exemple
- Modifier Place de marché en ligne
- Modifier Sacha Bernard
- Modifier SAS Nettoyage Pro Est
- Télécharger le modèle Un fichier CSV avec les colonnes et un exemple de ligne.
- Télécharger le rapport
- Noter une demande
- Importer des clients
- Importer des clients : le modèle
- Exporter
- Vérifier sur VIES
- Garder l’engagement
- Modifier SAS Atelier Morel
- Modifier SARL Café Rivoli
- Modifier SARL Hôtel des Tilleuls
- Modifier SAS Lebrun Mobile
- Modifier SAS Maison Ferrand
- Modifier SAS Mobile Express
- Modifier SARL Troc Multimédia

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.2 | `images-module-08/C8.2-fiche-client-attestation-annuelle` | SAS Nettoyage Pro Est ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement ; Attestation annuelle d’opérateur |
| E19.11 | `images-module-1d/images-module-19-E19.11-clients-fichier`, `images-module-1d/images-module-19-E19.11-clients-fichier-autre-entreprise`, `images-module-1d/images-module-19-E19.11-clients-resultat`, `images-module-1d/images-module-19-E19.11-en-cours`, `images-module-1d/images-module-19-E19.11-fichier-refuse-deja-importe`, `images-module-1d/images-module-19-E19.11-fichier-refuse-modele`, `images-module-1d/images-module-19-E19.11-fichier-refuse-trop-gros`, `images-module-1d/images-module-19-E19.11-repris-apres-erreur` | Clients |
| E21.4 | `images-module-1d/images-module-21-E21.4-donnees-personnelles-du-client-anonymisation-refusee`, `images-module-1d/images-module-21-E21.4-fiche-client-demandes-de-cette-personne`, `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-anonymiser`, `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-menu`, `images-module-1d/images-module-21-E21.4-fiche-client-limiter-l-utilisation`, `images-module-1d/images-module-21-E21.4-fiche-client-menu-noter-une-demande-et-limiter`, `images-module-1d/images-module-21-E21.4-fiche-client-noter-une-demande`, `images-module-1d/images-module-21-E21.4-fiche-client-utilisation-limitee` | Camille Roux ; À encaisser ; Activité récente ; Coordonnées ; Paiement ; Demandes de cette personne ; Karim Aubert EI ; Identifiants |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-clients-telephone` | Clients |
| E4.1 | `images-module-1d/images-module-04-E4.1-clients-exporter-importer-et-statut`, `images-module-1d/images-module-04-E4.1-clients-societe-non-validee` | Clients |
| E4.2 | `images-module-1d/images-module-04-E4.2-creer-client-entite-publique`, `images-module-1d/images-module-04-E4.2-creer-client-particulier`, `images-module-1d/images-module-04-E4.2-creer-client-refus`, `images-module-1d/images-module-04-E4.2-creer-client-saint-martin`, `images-module-1d/images-module-04-E4.2-creer-client-siren-inexistant`, `images-module-1d/images-module-04-E4.2-creer-client-union-europeenne` | Créer Client ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| E4.3 | `images-module-1d/images-module-04-E4.3-fiche-client-anonymisee`, `images-module-1d/images-module-04-E4.3-fiche-client-archivee`, `images-module-1d/images-module-04-E4.3-fiche-client-doublon-archive`, `images-module-1d/images-module-04-E4.3-fiche-client-particulier-menu`, `images-module-1d/images-module-04-E4.3-fiche-client-professionnel`, `images-module-04/E4.3-fiche-client-professionnel-menu`, `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite`, `images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies` | Client anonymisé ; À encaisser ; Activité récente ; Coordonnées ; Paiement ; SAS Nettoyage Pro Est ; Identifiants ; Camille Roux |
| E7.3 | `images-module-1d/images-module-07-E7.3-fiche-client-cinq-salaries` | Modifier SAS Nettoyage Pro Est ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| E7.9 | `images-module-1d/images-module-07-E7.9-fiche-client-prefere-le-papier` | Modifier Camille Roux ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| F4.11 | `images-module-04/F4.11-client-numero-xi-et-grece` | Créer Client ; Identité ; Type de client * ; Coordonnées ; Paiement et notes ; Sur vos factures et devis ; Ce que PILIQI contrôle |
| F4.7 | `images-module-04/F4.7-client-modifier-selon-l-autorisation` | SAS Nettoyage Pro Est ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement |
| N26.20 | `images-module-26/N26.20-clients-panneau-etablissement-vue-fontaine-admin`, `images-module-26/N26.20-clients-panneau-etablissement-vue-s-haddad-propr` | Clients |
| N4.3 | `images-module-04/N4.3-vies-avant`, `images-module-04/N4.3-vies-indisponible`, `images-module-04/N4.3-vies-nom-different`, `images-module-04/N4.3-vies-non-valide`, `images-module-04/N4.3-vies-sans-numero-de-consultation`, `images-module-04/N4.3-vies-valide` | Atelier Mobile Bruxelles SRL ; Vérifications VIES |
| N4.4 | `images-module-1d/images-module-04-N4.4-tgca-annuler-un-engagement`, `images-module-1d/images-module-04-N4.4-tgca-et-engagement-stock`, `images-module-1d/images-module-04-N4.4-tgca-sans-numero` | Les Cayes Marine SARL ; À encaisser ; Activité récente ; Coordonnées ; Identifiants ; Paiement |
| N4.5 | `images-module-04/N4.5-anonymiser-la-fiche`, `images-module-04/N4.5-donnees-personnelles-du-client` | Camille Roux ; À encaisser ; Activité récente ; Coordonnées ; Paiement |
| N4.7 | `images-module-04/N4.7-importer-des-clients-apercu`, `images-module-04/N4.7-importer-des-clients-fichier`, `images-module-04/N4.7-importer-des-clients-fichier-refuse`, `images-module-04/N4.7-importer-des-clients-resultat` | Clients |
| N7.5 | `images-module-07/N7.5-clients-vu-observateur-etablissement-c-morel-lec` | Clients |
| WC3 | `images-module-1d/images-module-26-WC3-nouveau-client-depuis-un-dossier` | Clients |

## Boutons qui ouvrent

- « Clients » (C8.2) : E4.1 · Clients
- « Synthèse » (C8.2)
- « Fiche » (C8.2)
- « Documents 9 » (C8.2)
- « Nouveau client N » (E19.11) : E4.2 · Créer Client · un particulier : adresses, notes
- « Clients 11 5 professionnels · 6 particuliers » (E19.11)
- « À encaisser 7 727,32 € 3 clients ont une facture ouverte » (E19.11)
- « En retard 1 353,20 € 1 facture échue · 1 client » (E19.11)
- « Crédit d’avoir 0,00 € Aucun crédit en attente » (E19.11)
- « Tous 11 » (E19.11)
- « Particuliers 6 » (E19.11)
- « Professionnels 5 » (E19.11)
- « Colonnes » (E19.11)
- « Client ↑ » (E19.11)
- « À encaisser ↕ » (E19.11)
- « Solde créditeur ↕ » (E19.11)
- « Dernier achat ↕ » (E19.11)
- « Alex Martin » (E19.11) : E4.3 · Fiche d’un client
- « Voir Alex Martin » (E19.11) : E4.3 · Fiche d’un client
- « Atelier Mobile Bruxelles SRL » (E19.11) : E4.3 · Fiche d’un client
- « Voir Atelier Mobile Bruxelles SRL » (E19.11) : E4.3 · Fiche d’un client
- « Camille Roux » (E19.11) : E4.3 · Fiche d’un client
- « Voir Camille Roux » (E19.11) : E4.3 · Fiche d’un client
- « Éco-organisme (bonus réparation) » (E19.11) : E4.3 · Fiche d’un client
- « Voir Éco-organisme (bonus réparation) » (E19.11) : E4.3 · Fiche d’un client
- « Eden Faure » (E19.11) : E4.3 · Fiche d’un client
- « Voir Eden Faure » (E19.11) : E4.3 · Fiche d’un client
- « Lou Garnier » (E19.11) : E4.3 · Fiche d’un client
- « Voir Lou Garnier » (E19.11) : E4.3 · Fiche d’un client
- « Noa Petit » (E19.11) : E4.3 · Fiche d’un client
- « Voir Noa Petit » (E19.11) : E4.3 · Fiche d’un client
- « Opérateur Mobile Exemple » (E19.11) : E4.3 · Fiche d’un client
- « Voir Opérateur Mobile Exemple » (E19.11) : E4.3 · Fiche d’un client
- « Place de marché en ligne » (E19.11) : E4.3 · Fiche d’un client
- « Voir Place de marché en ligne » (E19.11) : E4.3 · Fiche d’un client
- « Sacha Bernard » (E19.11) : E4.3 · Fiche d’un client
- « Voir Sacha Bernard » (E19.11) : E4.3 · Fiche d’un client
- « SAS Nettoyage Pro Est » (E19.11) : E4.3 · Fiche d’un client
- « Voir SAS Nettoyage Pro Est » (E19.11) : E4.3 · Fiche d’un client
- « Documents 0 » (E21.4)
- « i » (E21.4)
- « Autres actions » (E21.4)
- « Données personnelles » (E21.4) : E21.4 · Données personnelles du client : anonymisation refusée
- « Autres gestes de la liste » (E4.1)
- « 1Identité » (E4.2)
- « 2Coordonnées » (E4.2)
- « 3Paiement et notes » (E4.2)
- « SAS Nettoyage Pro Est (ancienne fiche) » (E4.3) : E4.3 · Fiche d’un client
- « VIES 4 » (E4.3)
- « Documents 6 » (F4.7)
- « achats@ateliermobile.example » (N26.20)
- « camille.roux@courriel.example » (N26.20)
- « compta@ecoorganismebo.example » (N26.20)
- « lou.garnier@courriel.example » (N26.20)
- « compta@operateurmobil.example » (N26.20)
- « compta@placedemarchee.example » (N26.20)
- « sacha.bernard@courriel.example » (N26.20)
- « compta@sasnettoyagepr.example » (N26.20)
- « VIES 1 » (N4.3)
- « Clients 7 7 professionnels » (WC3)
- « À encaisser 6 516,00 € 5 clients ont une facture ouverte » (WC3)
- « En retard 936,00 € 1 facture échue · 1 client » (WC3)
- « Crédit d’avoir 90,00 € 1 avoir non utilisé » (WC3)
- « Tous 7 » (WC3)
- « Particuliers 0 » (WC3)
- « Professionnels 7 » (WC3)
- « SAS Atelier Morel » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Atelier Morel » (WC3) : E4.3 · Fiche d’un client
- « SARL Café Rivoli » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Café Rivoli » (WC3) : E4.3 · Fiche d’un client
- « SARL Hôtel des Tilleuls » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Hôtel des Tilleuls » (WC3) : E4.3 · Fiche d’un client
- « SAS Lebrun Mobile » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Lebrun Mobile » (WC3) : E4.3 · Fiche d’un client
- « SAS Maison Ferrand » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Maison Ferrand » (WC3) : E4.3 · Fiche d’un client
- « SAS Mobile Express » (WC3) : E4.3 · Fiche d’un client
- « Voir SAS Mobile Express » (WC3) : E4.3 · Fiche d’un client
- « SARL Troc Multimédia » (WC3) : E4.3 · Fiche d’un client
- « Voir SARL Troc Multimédia » (WC3) : E4.3 · Fiche d’un client

## Mène à

- `etablissement/devis` : « Devis DEV-MAR-2027-000013 », « Devis DEV-MTR-2027-000074 », « Devis DEV-RRN-2027-000074 », « Nouveau devis »
- `etablissement/factures` : « FAC-MAR-2027-000033 », « FAC-MTR-2027-000394 », « Facture FAC-MAR-2027-000033 », « Facture FAC-MTR-2027-000394 », « Nouvelle facture »
- `etablissement/paiements` : « Paiement virement »

## Tables

- `clients` : fiche d'un client de l'établissement, particulier ou professionnel, ou son client comptoir ; dans un cabinet, fiche née du dossier d'un client lié.
- `consultations_vies` : chaque interrogation de VIES sur le n° de TVA d'un client, preuve d'une facture exonérée émise le même jour.
- `engagements_clients` : engagement qu'un client professionnel remet à l'établissement (comptabiliser en stock les biens achetés à Saint-Martin, ou attestation annuelle d'opérateur de travaux), et l'annulation d'un engagement noté par erreur.

## Lot

- L13, L78, L96, L80

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/encaissements`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
catalogue.md:18
catalogue.md:19
catalogue.md:20
catalogue.md:21
catalogue.md:22
catalogue.md:23
catalogue.md:24
catalogue.md:25
catalogue.md:26
catalogue.md:27
catalogue.md:28
catalogue.md:30
catalogue.md:31
catalogue.md:32
catalogue.md:33
catalogue.md:34
catalogue.md:35
catalogue.md:36
catalogue.md:61
catalogue.md:62
catalogue.md:63
catalogue.md:64
catalogue.md:65
catalogue.md:75
catalogue.md:76
catalogue.md:77
catalogue.md:78
catalogue.md:79
catalogue.md:80
