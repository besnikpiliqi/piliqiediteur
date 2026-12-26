# Éléments à décider · partie 04

1872 éléments à décider en 226 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|✓|chcase` · 200 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #32 « ✓ 3 »
  - suggestion : `E4.1-clients-societe-non-validee` (0.25) · Clients · société pas encore validée
  - suggestion : `F4.12-charges-aide-du-fournisseur` (0.25) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|·|chadd` · 148 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #43 « · »
  - suggestion : `F4.12-charges-aide-du-fournisseur` (0.33) · Ajouter une charge · l’aide du champ « Fournisseur »
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (0.17) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` (0.17) · Nouveau fournisseur · SIRET déjà pris dans la société

## `contenu|⋯|clmenu` · 66 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #49 « ⋯ »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (0.5) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `E4.2-creer-client-saint-martin` (0.25) · Créer Client · un professionnel de Saint-Martin
  - suggestion : `N4.4-tgca-et-engagement-stock` (0.25) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin

## `contenu|modifier|` · 63 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #33 « Modifier »
  - suggestion : `E4.13-101-comptes-portee-et-autorisations-de-societe` (1.0) · Comptes · portée et autorisations de société
  - suggestion : `F4.6-fournisseurs-bouton-selon-l-autorisation` (1.0) · Fournisseurs de l’établissement · « Nouveau fournisseur » selon l’autorisation
  - suggestion : `F4.7-client-modifier-selon-l-autorisation` (1.0) · Fiche d’un client · « Modifier » selon l’autorisation du vendeur

## `contenu|archiver|` · 61 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #34 « Archiver »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (1.0) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement
  - suggestion : `N4.2-archiver-un-fournisseur` (1.0) · Archiver un fournisseur · fenêtre

## `contenu|voir|` · 58 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #32 « Voir »

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|factures d’achat` · 53 élément(s) · 53 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.3-vies-avant` #22 « Factures d’achat »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` · Nouvelle facture d’achat · brouillon chez un fournisseur archivé

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|factures` · 49 élément(s) · 49 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.3-vies-avant` #11 « Factures »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` · Créer Facture · client entité publique

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|services` · 49 élément(s) · 49 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.3-vies-avant` #20 « Services »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|fournisseurs` · 45 élément(s) · 45 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.3-vies-avant` #21 « Fournisseurs »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société

## `fenetre|fermer|` · 32 élément(s) · 19 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N4.3-vies-avant` #43 « Fermer »
  - suggestion : `E4.3-fiche-client-verifications-vies` (0.592) · Fiche d’un client · onglet « VIES » : état, demandeur, document
  - suggestion : `E4.3-fiche-client-anonymisee` (0.424) · Fiche d’un client anonymisée
  - suggestion : `E4.3-fiche-client-particulier-menu` (0.419) · Fiche d’un particulier · « Données personnelles » dans le menu « ⋯ »

## `contenu|clients|go` · 27 élément(s) · 27 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N4.3-vies-avant` #33 « Clients »
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - suggestion : `N4.3-vies-indisponible` · Vérifier sur VIES · VIES indisponible

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|clients` · 27 élément(s) · 27 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.6-fiches-a-anonymiser` #9 « Clients »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.1-clients-societe-non-validee` · Clients · société pas encore validée
  - suggestion : `E4.2-creer-client-particulier` · Créer Client · un particulier : adresses, notes

## `contenu|paiement virement|go` · 24 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.4-tgca-et-engagement-stock` #42 « Paiement virement »
  - ailleurs : 06:E6.11-paiement-aucun-document-du, 06:E6.11-paiement-en-ligne-choisi, 06:E6.11-paiement-en-ligne-sans-compte-stripe

## `contenu|voir|go` · 22 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #45 « Voir »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|créer|` · 20 élément(s) · 20 page(s)
- motif : résultat à nommer
- premier : `E4.2-creer-client-particulier` #38 « Créer »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (1.0) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (1.0) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (1.0) · Créer Facture · client entité publique

## `contenu|modifier|go` · 20 élément(s) · 20 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.3-vies-avant` #36 « Modifier »
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - suggestion : `N4.3-vies-indisponible` · Vérifier sur VIES · VIES indisponible
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|nouveau devis|clvente` · 19 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-avant` #35 « Nouveau devis »
  - suggestion : `E4.3-fiche-client-reprendre-l-identite` (0.5) · Fiche d’un client lié · « Reprendre l’identité du dossier »
  - suggestion : `E4.4-creation-rapide-d-un-client` (0.5) · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.6-nouveau-service-ou-taxe` (0.5) · Nouveau service · « Où ce service est-il taxé ? » et « Unité »

## `contenu|nouvelle facture|clvente` · 19 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-avant` #34 « Nouvelle facture »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` (1.0) · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (1.0) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.5) · Créer Facture · adresse du client, livraison, référence

## `contenu|tk-mtr--|go` · 18 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #55 « TK-MTR-2027-008192 »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|⋯|clmenu2` · 16 élément(s) · 16 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-avant` #37 « ⋯ »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »

## `contenu|exporter|` · 14 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #18 « Exporter »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (1.0) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.5-services-exporter-importer-et-categories` (1.0) · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` (1.0) · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair

## `contenu|annuler|go` · 13 élément(s) · 13 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N4.7-modification-service-formulaire-nouveau-service` #35 « Annuler »
  - suggestion : `N4.4-tgca-annuler-un-engagement` (1.0) · TGCA et engagement stock · annuler un engagement

## `contenu|facture fac-mtr--|go` · 12 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.3-fiche-client-professionnel` #45 « Facture FAC-MTR-2027-000394 »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|nouveau fournisseur|` · 12 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #19 « Nouveau fournisseur »
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` (1.0) · Nouveau fournisseur · SIREN de la société elle-même
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` (1.0) · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` (1.0) · Nouveau fournisseur · SIRET déjà pris dans la société

## `contenu|supprimer|chdel` · 12 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #226 « Supprimer »

## `contenu|écrire les chiffres|chsc` · 12 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #225 « Écrire les chiffres »
  - suggestion : `E4.2-creer-client-siren-inexistant` (0.5) · Créer Client · SIREN dont la clé de contrôle est fausse
  - suggestion : `N4.7-importer-des-clients-apercu` (0.5) · Importer des clients · étape 2, l’aperçu

## `contenu|devis dev-mtr--|go` · 10 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.3-fiche-client-professionnel` #44 « Devis DEV-MTR-2027-000074 »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|siren ↕|` · 10 élément(s) · 10 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #27 « SIREN ↕ »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` (1.0) · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.2-creer-client-refus` (1.0) · Créer Client · SIREN de la société et délai trop long
  - suggestion : `E4.2-creer-client-siren-inexistant` (1.0) · Créer Client · SIREN dont la clé de contrôle est fausse

## `fenetre|annuler|` · 10 élément(s) · 10 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N4.5-anonymiser-la-fiche` #44 « Annuler »
  - suggestion : `E4.3-fiche-client-particulier-menu` (0.965) · Fiche d’un particulier · « Données personnelles » dans le menu « ⋯ »
  - suggestion : `E4.3-fiche-client-anonymisee` (0.764) · Fiche d’un client anonymisée
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (0.333) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement

## `contenu|achats de l’année ↕|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #30 « Achats de l’année ↕ »
  - suggestion : `N4.1-fournisseurs-de-la-societe-administrateur` (1.0) · Fournisseurs de la société · vue d’un administrateur d’une sélection d’établissements
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (0.5) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `F4.8-services-bouton-selon-l-autorisation` (0.5) · Services de l’établissement · « Nouveau service » selon l’autorisation

## `contenu|créée dans ↕|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #29 « Créée dans ↕ »
  - suggestion : `E4.3-fiche-client-professionnel` (1.0) · Fiche d’un client professionnel · phrase grise, statut, adresses, contact
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (1.0) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `F4.12-charges-aide-du-fournisseur` (1.0) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|facture fac-mar--|go` · 9 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.4-tgca-et-engagement-stock` #45 « Facture FAC-MAR-2027-000033 »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|fournisseur ↕|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #26 « Fournisseur ↕ »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` (1.0) · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (1.0) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (1.0) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société

## `contenu|n° de tva ↕|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe` #28 « N° de TVA ↕ »

## `contenu|!|chcase` · 8 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #126 « ! »
  - suggestion : `N4.2-archiver-un-fournisseur` (0.33) · Archiver un fournisseur · fenêtre

## `contenu|annuler|clann` · 7 élément(s) · 7 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E4.2-creer-client-particulier` #40 « Annuler »
  - suggestion : `N4.4-tgca-annuler-un-engagement` (1.0) · TGCA et engagement stock · annuler un engagement

## `contenu|coordonnées|clsom` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E4.2-creer-client-particulier` #36 « 2 Coordonnées »
  - suggestion : `E4.3-fiche-client-professionnel` (1.0) · Fiche d’un client professionnel · phrase grise, statut, adresses, contact

## `contenu|créer & ajouter un autre|clencore` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E4.2-creer-client-particulier` #39 « Créer & Ajouter un autre »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.33) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.33) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.33) · Créer Facture · client entité publique

## `contenu|fac-mtr--|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #61 « FAC-MTR-2027-000391 »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|identité|clsom` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E4.2-creer-client-particulier` #35 « 1 Identité »
  - suggestion : `E4.3-fiche-client-reprendre-l-identite` (1.0) · Fiche d’un client lié · « Reprendre l’identité du dossier »
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (1.0) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `N4.2-fiche-fournisseur-de-la-societe` (1.0) · Fiche d’un fournisseur · espace de la société

## `contenu|paiement et notes|clsom` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E4.2-creer-client-particulier` #37 « 3 Paiement et notes »
  - suggestion : `E4.2-creer-client-refus` (0.5) · Créer Client · SIREN de la société et délai trop long
  - suggestion : `E4.3-fiche-client-anonymisee` (0.5) · Fiche d’un client anonymisée

## `contenu|vérifier sur vies|clvies` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-avant` #42 « Vérifier sur VIES »
  - suggestion : `E4.3-fiche-client-verifications-vies` (1.0) · Fiche d’un client · onglet « VIES » : état, demandeur, document
  - suggestion : `N4.3-vies-indisponible` (1.0) · Vérifier sur VIES · VIES indisponible
  - suggestion : `N4.3-vies-nom-different` (1.0) · Vérifier sur VIES · nom renvoyé différent de la fiche

## `contenu|ajouter un produit|pvprod` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #37 « Ajouter un produit »
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (0.5) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société
  - suggestion : `F4.12-charges-aide-du-fournisseur` (0.5) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|ajouter un service|pvserv` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #38 « Ajouter un service »
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (0.5) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société
  - suggestion : `E4.2-creer-client-entite-publique` (0.5) · Créer Client · un professionnel, entité publique

## `contenu|alex martin|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #46 « Alex Martin »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|atelier mobile bruxelles srl|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #50 « Atelier Mobile Bruxelles SRL »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|camille roux|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #55 « Camille Roux »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|changer de rôle|m1adminrole` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #30 « Changer de rôle »
  - suggestion : `E4.6-nouveau-service-prix-en-lecture-seule` (0.5) · Nouveau service · prix de référence en lecture seule

## `contenu|chercher un client|pvclcherche` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #36 « Chercher un client »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.5) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.5) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique

## `contenu|client ↑|cltri` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #42 « Client ↑ »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (1.0) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (1.0) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (1.0) · Créer Facture · client entité publique

## `contenu|colonnes|clcols` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #41 « Colonnes »
  - suggestion : `E4.3-fiche-client-verifications-vies` (1.0) · Fiche d’un client · onglet « VIES » : état, demandeur, document
  - suggestion : `N4.1-fournisseurs-de-la-societe` (1.0) · Fournisseurs de la société · liste
  - suggestion : `N4.7-importer-des-services-apercu` (1.0) · Importer des services · aperçu

## `contenu|comptes|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #27 « Comptes »
  - suggestion : `N4.13-transmission-propriete-societe-administrateur-fo` · Comptes · transmettre la propriété
  - suggestion : `N4.13-suspension-compte-administrateur-fontaine-confir` · Comptes · suspendre un compte
  - suggestion : `N4.13-retrait-compte-administrateur-fontaine-societe-c` · Comptes · retirer un compte de la société

## `contenu|créer & ajouter un autre|pvautre` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #40 « Créer & Ajouter un autre »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.33) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.33) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.33) · Créer Facture · client entité publique

## `contenu|créer|pvclnew` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #35 « Créer »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (1.0) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (1.0) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (1.0) · Créer Facture · client entité publique

## `contenu|dernier achat ↕|cltri` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #45 « Dernier achat ↕ »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` (0.5) · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (0.5) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - suggestion : `N4.2-archiver-un-fournisseur` (0.5) · Archiver un fournisseur · fenêtre

## `contenu|devis dev-mar--|go` · 6 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.4-tgca-et-engagement-stock` #44 « Devis DEV-MAR-2027-000013 »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|eden faure|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #65 « Eden Faure »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|factures|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E4.4-creation-rapide-d-un-client` #33 « Factures »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` · Créer Facture · client entité publique

## `contenu|fournisseurs|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E4.8-nouveau-fournisseur-siren-et-pays` #33 « Fournisseurs »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même

## `contenu|lou garnier|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #69 « Lou Garnier »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier alex martin|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #48 « Modifier Alex Martin »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier atelier mobile bruxelles srl|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #53 « Modifier Atelier Mobile Bruxelles SRL »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier camille roux|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #58 « Modifier Camille Roux »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier eden faure|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #67 « Modifier Eden Faure »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier lou garnier|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #72 « Modifier Lou Garnier »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier noa petit|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #76 « Modifier Noa Petit »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier opérateur mobile exemple|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #81 « Modifier Opérateur Mobile Exemple »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier place de marché en ligne|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #86 « Modifier Place de marché en ligne »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier sa portée et ses autorisations de société|m1adminmod` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #29 « Modifier sa portée et ses autorisations de société »
  - suggestion : `E4.13-101-comptes-portee-et-autorisations-de-societe` (1.0) · Comptes · portée et autorisations de société
  - suggestion : `N4.13-fiche-administrateur-apres-enregistrement-sa-por` (0.75) · Comptes · fiche après enregistrement
  - suggestion : `N4.1-fournisseurs-de-la-societe-administrateur` (0.5) · Fournisseurs de la société · vue d’un administrateur d’une sélection d’établissements

## `contenu|modifier sacha bernard|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #91 « Modifier Sacha Bernard »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier sas nettoyage pro est|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #96 « Modifier SAS Nettoyage Pro Est »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|modifier éco-organisme (bonus réparation)|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #63 « Modifier Éco-organisme (bonus réparation) »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|noa petit|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #74 « Noa Petit »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|nouveau client n|clnew` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #33 « Nouveau client N »
  - suggestion : `E4.3-fiche-client-reprendre-l-identite` (1.0) · Fiche d’un client lié · « Reprendre l’identité du dossier »
  - suggestion : `E4.4-creation-rapide-d-un-client` (1.0) · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.5) · Créer Facture · adresse du client, livraison, référence

## `contenu|opérateur mobile exemple|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #78 « Opérateur Mobile Exemple »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|particuliers|clf` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #39 « Particuliers 6 »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` (1.0) · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »
  - suggestion : `N4.6-fiches-a-anonymiser` (1.0) · Fiches à anonymiser · fenêtre de l’« À faire »

## `contenu|place de marché en ligne|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #83 « Place de marché en ligne »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|professionnels|clf` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #40 « Professionnels 5 »
  - suggestion : `E4.2-creer-client-refus` (1.0) · Créer Client · SIREN de la société et délai trop long

## `contenu|redonner l’accès|m1acces` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #28 « Redonner l’accès »

## `contenu|retirer de la société|m1statut` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #33 « Retirer de la société »
  - suggestion : `N4.13-retrait-compte-administrateur-fontaine-societe-c` (1.0) · Comptes · retirer un compte de la société
  - suggestion : `E4.1-clients-societe-non-validee` (0.5) · Clients · société pas encore validée
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (0.5) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé

## `contenu|sacha bernard|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #88 « Sacha Bernard »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|sas nettoyage pro est|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #93 « SAS Nettoyage Pro Est »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|solde créditeur ↕|cltri` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #44 « Solde créditeur ↕ »

## `contenu|suspendre|m1statut` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #32 « Suspendre »
  - suggestion : `N4.13-suspension-compte-administrateur-fontaine-confir` (1.0) · Comptes · suspendre un compte

## `contenu|tous|clf` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #38 « Tous 11 »

## `contenu|transmettre la propriété|m1transmettre` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #31 « Transmettre la propriété »
  - suggestion : `N4.13-transmission-propriete-societe-administrateur-fo` (1.0) · Comptes · transmettre la propriété

## `contenu|voir alex martin|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #47 « Voir Alex Martin »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir atelier mobile bruxelles srl|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #52 « Voir Atelier Mobile Bruxelles SRL »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir camille roux|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #57 « Voir Camille Roux »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir eden faure|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #66 « Voir Eden Faure »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir lou garnier|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #71 « Voir Lou Garnier »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir noa petit|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #75 « Voir Noa Petit »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir opérateur mobile exemple|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #80 « Voir Opérateur Mobile Exemple »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir place de marché en ligne|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #85 « Voir Place de marché en ligne »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir sacha bernard|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #90 « Voir Sacha Bernard »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir sas nettoyage pro est|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #95 « Voir SAS Nettoyage Pro Est »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|voir éco-organisme (bonus réparation)|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #62 « Voir Éco-organisme (bonus réparation) »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `contenu|à encaisser ↕|cltri` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #43 « À encaisser ↕ »

## `contenu|éco-organisme (bonus réparation)|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-clients-fichier` #60 « Éco-organisme (bonus réparation) »
  - suggestion : `N4.3-vies-avant` · Vérifier sur VIES · avant la réponse
  - suggestion : `N4.3-vies-valide` · Vérifier sur VIES · réponse valide
  - suggestion : `N4.3-vies-non-valide` · Vérifier sur VIES · réponse non valide
  - ailleurs : 07:E7.3-fiche-client-cinq-salaries, 07:E7.9-fiche-client-prefere-le-papier, 08:C8.2-fiche-client-attestation-annuelle

## `fenetre|enregistrer|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N4.1-modification-fournisseur-societe-formulaire-remp` #61 « Enregistrer »
  - suggestion : `N4.4-tgca-et-engagement-stock` (1.0) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin

## `contenu|nouveau fournisseur n|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #34 « Nouveau fournisseur N »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir accessoires pro distribution|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #47 « Voir Accessoires Pro Distribution »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir assurance commerce plus|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #49 « Voir Assurance Commerce Plus »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir cabinet exemple|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #51 « Voir Cabinet Exemple »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir caisse pro solutions|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #53 « Voir Caisse Pro Solutions »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir télécom pro|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #83 « Voir Télécom Pro »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir énergie locale|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #59 « Voir Énergie Locale »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `fenetre|vérifier de nouveau|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-valide` #45 « Vérifier de nouveau »
  - suggestion : `N4.1-nouveau-fournisseur-doublon-de-siren` (1.0) · Nouveau fournisseur · même SIREN qu’une fiche existante
  - suggestion : `E4.3-fiche-client-reprendre-l-identite` (0.5) · Fiche d’un client lié · « Reprendre l’identité du dossier »
  - suggestion : `E4.3-fiche-client-verifications-vies` (0.5) · Fiche d’un client · onglet « VIES » : état, demandeur, document

## `contenu|fournisseurs|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `N4.2-fiche-fournisseur-de-la-societe` #18 « Fournisseurs »
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (1.0) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société
  - suggestion : `E4.13-101-comptes-portee-et-autorisations-de-societe` (1.0) · Comptes · portée et autorisations de société
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` (1.0) · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair

## `contenu|restaurer|` · 4 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N4.1-fournisseurs-de-la-societe-archives` #34 « Restaurer »
  - suggestion : `E4.3-fiche-client-archivee` (1.0) · Fiche d’un client archivé · lecture seule et « Restaurer »
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` (1.0) · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (1.0) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement

## `contenu|sas nettoyage pro est|pvclpick` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E4.10-creer-facture-adresse-et-reference` #34 « SAS Nettoyage Pro Est »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »

## `contenu|voir clim service|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #55 « Voir Clim Service »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir distrimobile france|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #57 « Voir Distrimobile France »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir fleurs et coffrets|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #61 « Voir Fleurs et Coffrets »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir foncière de l’est|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #63 « Voir Foncière de l’Est »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir hôtel du parc des expositions|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #65 « Voir Hôtel du Parc des Expositions »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir imprimerie rapide|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #67 « Voir Imprimerie Rapide »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir mobilteile großhandel gmbh|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #69 « Voir Mobilteile Großhandel GmbH »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir parking saint-ambroise|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #71 « Voir Parking Saint-Ambroise »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir reconditionneur atlantique|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #73 « Voir Reconditionneur Atlantique »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir restaurant le comptoir|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #75 « Voir Restaurant Le Comptoir »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir sci du château|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #77 « Voir SCI du Château »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir sci oberkampf|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #79 « Voir SCI Oberkampf »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir station du canal|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.7-fournisseurs-colonne-siren-et-pays` #81 « Voir Station du Canal »
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `E4.8-nouveau-fournisseur-siren-de-la-societe` · Nouveau fournisseur · SIREN de la société elle-même
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|carte microsd go|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #64 « Carte microSD 128 Go »
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|déconnexion|umout` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N4.6-fiches-a-anonymiser` #37 « Déconnexion »

## `contenu|fac-mar--|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.4-tgca-et-engagement-stock` #41 « FAC-MAR-2027-000033 »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|facture d’achat|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #36 « Facture d’achat »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - ailleurs : 05:E5.4-liste-achats, 05:E5.4-liste-achats-lecture-seule, 05:E5.4-liste-achats-vide

## `contenu|modifier diagnostic|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #42 « Modifier Diagnostic »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|modifier frais de port|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #43 « Modifier Frais de port »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|modifier pose de verre trempé|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #44 « Modifier Pose de verre trempé »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|modifier remplacement de batterie|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #46 « Modifier Remplacement de batterie »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|modifier remplacement d’écran|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #45 « Modifier Remplacement d’écran »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|modifier transfert de données|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #47 « Modifier Transfert de données »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|nouveau devis|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #35 « Nouveau devis »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|nouveau service n|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.7-importer-des-services-apercu` #33 « Nouveau service N »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »
  - ailleurs : 08:C8.2-service-reparation-ou-entretien, 08:E8.6-service-location-moyen-de-transport, 08:E8.6-service-nuitee

## `contenu|nouvelle facture|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #34 « Nouvelle facture »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `contenu|produits en stock bas|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #63 « Produits en stock bas »
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|services|go` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N4.7-modification-service-formulaire-nouveau-service` #33 « Services »
  - suggestion : `E4.5-services-exporter-importer-et-categories` (1.0) · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `F4.8-services-bouton-selon-l-autorisation` (1.0) · Services de l’établissement · « Nouveau service » selon l’autorisation
  - suggestion : `N4.7-importer-des-services-apercu` (1.0) · Importer des services · aperçu

## `contenu|toutes les factures|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N4.6-fiches-a-anonymiser` #54 « Toutes les factures »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante

## `contenu|voir les factures à encaisser|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N4.6-fiches-a-anonymiser` #62 « Voir les factures à encaisser »
  - suggestion : `E4.4-creation-rapide-d-un-client` · Création rapide d’un client · statut, SIRET et pays en liste
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - ailleurs : 06:E6.15-creer-facture-debours, 06:E6.2-factures-lecture-seule, 06:E6.2-factures-liste-vide

## `fenetre|enregistrer le n°|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N4.4-tgca-et-engagement-stock` #54 « Enregistrer le n° »

## `fenetre|noter un engagement|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N4.4-tgca-et-engagement-stock` #55 « Noter un engagement »
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique
  - suggestion : `E4.3-fiche-client-professionnel-menu` (0.5) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `N4.4-tgca-annuler-un-engagement` (0.5) · TGCA et engagement stock · annuler un engagement

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|factures` · 3 élément(s) · 3 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.4-tgca-et-engagement-stock` #11 « Factures »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` · Créer Facture · client entité publique

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|factures d’achat` · 3 élément(s) · 3 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.4-tgca-et-engagement-stock` #22 « Factures d’achat »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` · Nouvelle facture d’achat · brouillon chez un fournisseur archivé

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|fournisseurs` · 3 élément(s) · 3 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.4-tgca-et-engagement-stock` #21 « Fournisseurs »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|services` · 3 élément(s) · 3 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N4.4-tgca-et-engagement-stock` #20 « Services »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »

## `contenu|afficher|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E4.8-fiche-fournisseur-de-l-etablissement` #36 « Afficher »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - ailleurs : 05:E5.4-liste-achats, 05:E5.4-liste-achats-lecture-seule, 05:E5.4-liste-achats-vide

## `contenu|ajouter le lot|achlot` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.11-nouvelle-facture-d-achat-fournisseur` #38 « Ajouter le lot »
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (1.0) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société
  - suggestion : `F4.12-charges-aide-du-fournisseur` (1.0) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|ajouter un type|chtyadd` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #30 « Ajouter un type »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `F4.12-charges-aide-du-fournisseur` (0.5) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|ajouter une charge|chadd` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #28 « Ajouter une charge »
  - suggestion : `F4.12-charges-aide-du-fournisseur` (1.0) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|annuler|achann` · 2 élément(s) · 2 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E4.11-nouvelle-facture-d-achat-fournisseur` #40 « Annuler »
  - suggestion : `N4.4-tgca-annuler-un-engagement` (1.0) · TGCA et engagement stock · annuler un engagement

## `contenu|chercher un fournisseur|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.11-nouvelle-facture-d-achat-fournisseur` #36 « Chercher un fournisseur »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (0.5) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (0.5) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` (0.5) · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair

## `contenu|créer un fournisseur|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.11-nouvelle-facture-d-achat-fournisseur` #35 « Créer un fournisseur »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.5) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.5) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique

## `contenu|enregistrer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N4.7-modification-service-formulaire-nouveau-service` #34 « Enregistrer »
  - suggestion : `N4.4-tgca-et-engagement-stock` (1.0) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin

## `contenu|reconditionneur atlantique|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.11-nouvelle-facture-d-achat-fournisseur` #34 « Reconditionneur Atlantique »

## `contenu|supprimer un type|chtydel` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #31 « Supprimer un type »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel

## `contenu|types de charge|chtypes` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #29 « Types de charge »
  - suggestion : `F4.12-charges-aide-du-fournisseur` (0.5) · Ajouter une charge · l’aide du champ « Fournisseur »

## `contenu|télécharger|chetat` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #27 « Télécharger »
  - suggestion : `N4.7-importer-des-clients-fichier` (1.0) · Importer des clients · étape 1, le fichier
  - suggestion : `N4.7-importer-des-clients-resultat` (1.0) · Importer des clients · étape 3, le résultat

## `contenu|voir la pièce : facture-casque-audio.pdf|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #224 « Voir la pièce : facture-casque-audio.pdf »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.25) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.25) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.25) · Créer Facture · client entité publique

## `contenu|voir la pièce : facture-fleurs-et-coffrets.pdf|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #236 « Voir la pièce : facture-fleurs-et-coffrets.pdf »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.25) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.25) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.25) · Créer Facture · client entité publique

## `contenu|voir la pièce : facture-hotel-salon-mobile.pdf|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #230 « Voir la pièce : facture-hotel-salon-mobile.pdf »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.2) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.2) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.2) · Créer Facture · client entité publique

## `contenu|voir la pièce : photo-ticket-parking.jpg|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #239 « Voir la pièce : photo-ticket-parking.jpg »

## `contenu|voir la pièce : ticket-restaurant-le-comptoir.jpg|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #233 « Voir la pièce : ticket-restaurant-le-comptoir.jpg »

## `contenu|voir la pièce : ticket-station-du-canal.jpg|chview` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #227 « Voir la pièce : ticket-station-du-canal.jpg »

## `contenu|↩|chcase` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #114 « ↩ »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (0.25) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.25) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.25) · Créer Facture · client entité publique

## `contenu|◦|chcase` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #174 « ◦ »
  - suggestion : `E4.10-creer-facture-adresse-manquante` (0.17) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (0.17) · Créer Facture · client entité publique
  - suggestion : `E4.10-creer-facture-vies-non-valide` (0.17) · Créer Facture · n° de TVA refusé par VIES

## `fenetre|ajouter un autre taux|chgladd` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #245 « Ajouter un autre taux »
  - suggestion : `E4.6-nouveau-service-prix-en-lecture-seule` (0.33) · Nouveau service · prix de référence en lecture seule
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (0.33) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` (0.33) · Nouveau fournisseur · SIRET déjà pris dans la société

## `fenetre|annuler|mclose` · 2 élément(s) · 2 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E4.12-charges-fournisseur-de-la-societe` #247 « Annuler »
  - suggestion : `N4.13-fiche-administrateur-apres-enregistrement-sa-por` (0.065) · Comptes · fiche après enregistrement
  - suggestion : `N4.1-fournisseurs-de-la-societe-sans-revente` (0.047) · Fournisseurs de la société · aucun établissement ne revend d’articles
  - suggestion : `N4.1-fournisseurs-de-la-societe-vide` (0.046) · Fournisseurs de la société · aucune fiche

## `fenetre|anonymiser la fiche|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N4.5-donnees-personnelles-du-client` #46 « Anonymiser la fiche »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` (1.0) · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »
  - suggestion : `N4.5-anonymiser-la-fiche` (1.0) · Données personnelles du client · confirmer l’anonymisation
  - suggestion : `N4.6-fiches-a-anonymiser` (1.0) · Fiches à anonymiser · fenêtre de l’« À faire »

## `fenetre|choisir un fichier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #100 « Choisir un fichier »
  - suggestion : `E4.2-creer-client-entite-publique` (0.5) · Créer Client · un professionnel, entité publique
  - suggestion : `N4.7-importer-des-clients-fichier-refuse` (0.5) · Importer des clients · fichier refusé

## `fenetre|enregistrer (à valider par le comptable)|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #246 « Enregistrer (à valider par le comptable) »
  - suggestion : `N4.2-archiver-un-fournisseur` (0.33) · Archiver un fournisseur · fenêtre
  - suggestion : `N4.4-tgca-et-engagement-stock` (0.33) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin

## `fenetre|fermer|mclose` · 2 élément(s) · 2 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E4.12-charges-fournisseur-de-la-societe` #243 « Fermer »
  - suggestion : `N4.13-fiche-administrateur-apres-enregistrement-sa-por` (0.065) · Comptes · fiche après enregistrement
  - suggestion : `N4.1-fournisseurs-de-la-societe-sans-revente` (0.047) · Fournisseurs de la société · aucun établissement ne revend d’articles
  - suggestion : `N4.1-fournisseurs-de-la-societe-vide` (0.046) · Fournisseurs de la société · aucune fiche

## `fenetre|importer fiches|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-apercu` #100 « Importer 3 fiches »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` (0.5) · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.1-clients-societe-non-validee` (0.5) · Clients · société pas encore validée

## `fenetre|retirer cette ligne|chgldel` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E4.12-charges-fournisseur-de-la-societe` #244 « Retirer cette ligne »
  - suggestion : `N4.1-fournisseurs-de-la-societe` (0.5) · Fournisseurs de la société · liste
  - suggestion : `N4.1-fournisseurs-de-la-societe-archives` (0.5) · Fournisseurs de la société · archivés
  - suggestion : `N4.13-retrait-compte-administrateur-fontaine-societe-c` (0.5) · Comptes · retirer un compte de la société

## `fenetre|télécharger le modèle un fichier csv avec les colonnes et un exemple de ligne.|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-fichier` #99 « Télécharger le modèle Un fichier CSV avec les colonnes et un exemple de ligne. »
  - suggestion : `N4.1-fournisseurs-de-la-societe` (0.33) · Fournisseurs de la société · liste
  - suggestion : `N4.7-importer-des-clients-fichier-refuse` (0.33) · Importer des clients · fichier refusé
  - suggestion : `E4.3-fiche-client-verifications-vies` (0.17) · Fiche d’un client · onglet « VIES » : état, demandeur, document

## `menu|AM A. Morel Administrateur · SAS Mobile Express|comptes` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N4.1-fournisseurs-de-la-societe-administrateur` #6 « Comptes »
  - suggestion : `N4.13-fiche-administrateur-apres-enregistrement-sa-por` · Comptes · fiche après enregistrement

## `contenu|actifs|` · 1 élément(s) · 1 page(s)
- motif : onglet ou filtre : plusieurs pages le montrent courant
- premier : `N4.1-fournisseurs-de-la-societe-archives` #23 « Actifs »
  - suggestion : `N4.1-fournisseurs-de-la-societe` · Fournisseurs de la société · liste
  - suggestion : `N4.1-modification-fournisseur-societe-formulaire-remp` · Fournisseurs · modifier un fournisseur
  - suggestion : `N4.1-nouveau-fournisseur` · Nouveau fournisseur · fenêtre de la page de la société

## `contenu|archiver|foarch` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.8-fiche-fournisseur-de-l-etablissement` #35 « Archiver »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (1.0) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement
  - suggestion : `N4.2-archiver-un-fournisseur` (1.0) · Archiver un fournisseur · fenêtre

## `contenu|commune de val-des-roches|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.10-creer-facture-entite-publique` #34 « Commune de Val-des-Roches »

## `contenu|données personnelles|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-particulier-menu` #38 « Données personnelles »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `N4.5-anonymiser-la-fiche` (1.0) · Données personnelles du client · confirmer l’anonymisation
  - suggestion : `N4.5-donnees-personnelles-du-client` (1.0) · Données personnelles du client · fenêtre

## `contenu|fournisseurs non archivés|` · 1 élément(s) · 1 page(s)
- motif : onglet ou filtre : plusieurs pages le montrent courant
- premier : `N4.1-fournisseurs-de-la-societe-archives` #20 « Fournisseurs 7 Non archivés »
  - suggestion : `N4.1-fournisseurs-de-la-societe` · Fournisseurs de la société · liste
  - suggestion : `N4.1-modification-fournisseur-societe-formulaire-remp` · Fournisseurs · modifier un fournisseur
  - suggestion : `N4.1-nouveau-fournisseur` · Nouveau fournisseur · fenêtre de la page de la société

## `contenu|importer des clients : le modèle|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.1-clients-exporter-importer-et-statut` #35 « Importer des clients : le modèle »
  - suggestion : `N4.7-importer-des-clients-fichier` (1.0) · Importer des clients · étape 1, le fichier
  - suggestion : `N4.7-importer-des-clients-fichier-refuse` (1.0) · Importer des clients · fichier refusé
  - suggestion : `F4.7-client-modifier-selon-l-autorisation` (0.67) · Fiche d’un client · « Modifier » selon l’autorisation du vendeur

## `contenu|importer des clients|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.1-clients-exporter-importer-et-statut` #34 « Importer des clients »
  - suggestion : `N4.7-importer-des-clients-apercu` (1.0) · Importer des clients · étape 2, l’aperçu
  - suggestion : `N4.7-importer-des-clients-fichier` (1.0) · Importer des clients · étape 1, le fichier
  - suggestion : `N4.7-importer-des-clients-fichier-refuse` (1.0) · Importer des clients · fichier refusé

## `contenu|importer des services|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.5-services-exporter-importer-et-categories` #34 « Importer des services »
  - suggestion : `N4.7-importer-des-services-apercu` (1.0) · Importer des services · aperçu
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` (0.5) · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair

## `contenu|le modèle à télécharger|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.5-services-exporter-importer-et-categories` #35 « Le modèle à télécharger »
  - suggestion : `N4.7-importer-des-clients-fichier` (1.0) · Importer des clients · étape 1, le fichier
  - suggestion : `F4.7-client-modifier-selon-l-autorisation` (0.5) · Fiche d’un client · « Modifier » selon l’autorisation du vendeur
  - suggestion : `N4.7-importer-des-clients-fichier-refuse` (0.5) · Importer des clients · fichier refusé

## `contenu|limiter l’utilisation|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-professionnel-menu` #39 « Limiter l’utilisation »

## `contenu|modifier la portée et les autorisations de société l. fontaine · administrateur accès aux établissements tous les établissements, présents et futurs une sélection d’établissements autorisations de société établissements : créer (avec tous les établissements), modifier, fermer et rouvrir responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement) paramètres de la société : identité légale, siège, tva et fin d’exercice (avec tous les établissements) accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant) gérer les fournisseurs de la société créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée. annuler enregistrer|m1fermerfenetre-fond` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.13-101-comptes-portee-et-autorisations-de-societe` #34 « Modifier la portée et les autorisations de société L. Fontaine · Administrateur Accès aux établissements Tous les établissements, présents et futurs Une sélection d’établissements Autorisations de société Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement) Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements) Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant) Gérer les fournisseurs de la société Créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée. Annuler Enregistrer »
  - suggestion : `N4.1-fournisseurs-de-la-societe-administrateur` (0.17) · Fournisseurs de la société · vue d’un administrateur d’une sélection d’établissements
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (0.12) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement
  - suggestion : `N4.2-fiche-fournisseur-administrateur` (0.12) · Fiche d’un fournisseur · vue d’un administrateur d’une sélection

## `contenu|noter une demande|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-professionnel-menu` #38 « Noter une demande »
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` (0.5) · Nouveau fournisseur · SIRET déjà pris dans la société
  - suggestion : `N4.1-nouveau-fournisseur-doublon-de-siren` (0.5) · Nouveau fournisseur · même SIREN qu’une fiche existante
  - suggestion : `N4.4-tgca-et-engagement-stock` (0.5) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin

## `contenu|reprendre l’identité du dossier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-reprendre-l-identite` #28 « Reprendre l’identité du dossier »
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (0.33) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `N4.2-fiche-fournisseur-de-la-societe` (0.33) · Fiche d’un fournisseur · espace de la société

## `contenu|sas nettoyage pro est (ancienne fiche)|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-doublon-archive` #38 « SAS Nettoyage Pro Est (ancienne fiche) »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (0.5) · Fiche client professionnel · menu « ⋯ »

## `contenu|sélectionnez une option|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #34 « Sélectionnez une option »

## `contenu|voir game distribution france|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #46 « Voir Game Distribution France »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir garage du port|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #48 « Voir Garage du Port »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir menuiserie ouest agencement|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #50 « Voir Menuiserie Ouest Agencement »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir place de marché en ligne (irlande)|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #52 « Voir Place de marché en ligne (Irlande) »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir régie pub ouest|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #54 « Voir Régie Pub Ouest »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `contenu|voir sci talensac|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F4.6-fournisseurs-bouton-selon-l-autorisation` #56 « Voir SCI Talensac »
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair
  - suggestion : `E4.8-nouveau-fournisseur-siren-et-pays` · Nouveau fournisseur · « SIREN » et « Pays ou territoire » en liste
  - suggestion : `E4.8-nouveau-fournisseur-siret-deja-pris` · Nouveau fournisseur · SIRET déjà pris dans la société
  - ailleurs : 20:E20.4-072-nouveau-fournisseur-contact, 20:E20.4-fiche-fournisseur-de-l-etablissement-contact, 20:N20.4-page-modifier-fournisseur-etablissement

## `fenetre|afficher le mot de passe|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.13-transmission-propriete-societe-administrateur-fo` #34 « Afficher le mot de passe »

## `fenetre|annuler l’engagement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.4-tgca-annuler-un-engagement` #54 « Annuler l’engagement »
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique
  - suggestion : `N4.4-tgca-et-engagement-stock` (0.5) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin
  - suggestion : `N4.4-tgca-sans-numero` (0.5) · TGCA et engagement stock · client sans n° TGCA

## `fenetre|annuler|m1fermerfenetre` · 1 élément(s) · 1 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E4.13-101-comptes-portee-et-autorisations-de-societe` #35 « Annuler »
  - suggestion : `N4.13-fiche-administrateur-apres-enregistrement-sa-por` (0.83) · Comptes · fiche après enregistrement
  - suggestion : `N4.1-fournisseurs-de-la-societe-sans-revente` (0.168) · Fournisseurs de la société · aucun établissement ne revend d’articles
  - suggestion : `N4.1-fournisseurs-de-la-societe-vide` (0.154) · Fournisseurs de la société · aucune fiche

## `fenetre|anonymiser les fiches cochées|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.6-fiches-a-anonymiser` #69 « Anonymiser les fiches cochées »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` (0.67) · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »
  - suggestion : `N4.6-fiches-a-anonymiser-vide` (0.67) · Fiches à anonymiser · aucune fiche
  - suggestion : `E4.1-clients-societe-non-validee` (0.33) · Clients · société pas encore validée

## `fenetre|archiver|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.2-archiver-un-fournisseur` #23 « Archiver »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (1.0) · Fiche client professionnel · menu « ⋯ »
  - suggestion : `F4.2-fiche-fournisseur-sans-archiver` (1.0) · Fiche d’un fournisseur · « Archiver » retiré de l’établissement
  - suggestion : `N4.2-fiche-fournisseur-de-la-societe` (1.0) · Fiche d’un fournisseur · espace de la société

## `fenetre|changer de rôle|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.13-changement-role-administrateur-fontaine-fenetre` #35 « Changer de rôle »
  - suggestion : `E4.6-nouveau-service-prix-en-lecture-seule` (0.5) · Nouveau service · prix de référence en lecture seule

## `fenetre|créer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.4-creation-rapide-d-un-client` #45 « Créer »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` (1.0) · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` (1.0) · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` (1.0) · Créer Facture · client entité publique

## `fenetre|envoyer la proposition|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.13-transmission-propriete-societe-administrateur-fo` #36 « Envoyer la proposition »

## `fenetre|exporter ses données|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.5-donnees-personnelles-du-client` #45 « Exporter ses données »
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.3-fiche-client-particulier-menu` (0.5) · Fiche d’un particulier · « Données personnelles » dans le menu « ⋯ »
  - suggestion : `E4.3-fiche-client-professionnel-menu` (0.5) · Fiche client professionnel · menu « ⋯ »

## `fenetre|garder l’engagement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.4-tgca-annuler-un-engagement` #53 « Garder l’engagement »
  - suggestion : `E4.10-creer-facture-entite-publique` (0.5) · Créer Facture · client entité publique
  - suggestion : `N4.4-tgca-et-engagement-stock` (0.5) · TGCA et engagement stock · fenêtre de la fiche d’un client de Saint-Martin
  - suggestion : `N4.4-tgca-sans-numero` (0.5) · TGCA et engagement stock · client sans n° TGCA

## `fenetre|garder|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.6-fiches-a-anonymiser` #68 « Garder »

## `fenetre|importer services|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-services-apercu` #50 « Importer 2 services »
  - suggestion : `E4.5-services-exporter-importer-et-categories` (1.0) · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.1-clients-exporter-importer-et-statut` (0.5) · Clients · « Exporter », « Importer » et le statut d’un professionnel
  - suggestion : `E4.7-fournisseurs-colonne-siren-et-pays` (0.5) · Fournisseurs de l’établissement · colonne « SIREN » et pays en clair

## `fenetre|reprendre l’identité du dossier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E4.3-fiche-client-reprendre-l-identite` #39 « Reprendre l’identité du dossier »
  - suggestion : `E4.8-fiche-fournisseur-de-l-etablissement` (0.33) · Fiche d’un fournisseur dans l’établissement · SIREN, achats de l’établissement seulement
  - suggestion : `N4.2-fiche-fournisseur-de-la-societe` (0.33) · Fiche d’un fournisseur · espace de la société

## `fenetre|retirer de la société|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.13-retrait-compte-administrateur-fontaine-societe-c` #35 « Retirer de la société »
  - suggestion : `E4.1-clients-societe-non-validee` (0.5) · Clients · société pas encore validée
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` (0.5) · Nouvelle facture d’achat · brouillon chez un fournisseur archivé
  - suggestion : `E4.12-charges-fournisseur-de-la-societe` (0.5) · Ajouter une charge · le champ « Fournisseur » propose les fiches de la société

## `fenetre|suspendre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.13-suspension-compte-administrateur-fontaine-confir` #35 « Suspendre »

## `fenetre|tout cocher|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.6-fiches-a-anonymiser` #66 « Tout cocher »

## `fenetre|télécharger le rapport|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.7-importer-des-clients-resultat` #100 « Télécharger le rapport »
  - suggestion : `F4.8-services-bouton-selon-l-autorisation` (0.5) · Services de l’établissement · « Nouveau service » selon l’autorisation
  - suggestion : `N4.7-importer-des-clients-fichier` (0.5) · Importer des clients · étape 1, le fichier

## `fenetre|vérifier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N4.3-vies-avant` #45 « Vérifier »
  - suggestion : `E4.3-fiche-client-verifications-vies` (1.0) · Fiche d’un client · onglet « VIES » : état, demandeur, document
  - suggestion : `N4.1-nouveau-fournisseur-doublon-de-siren` (1.0) · Nouveau fournisseur · même SIREN qu’une fiche existante
  - suggestion : `N4.3-vies-indisponible` (1.0) · Vérifier sur VIES · VIES indisponible

## `menu|CD Claire D. Propriétaire · Cabinet Exemple|ca cabinet exemple · lyon e cabinet exemple · cab` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E4.3-fiche-client-reprendre-l-identite` #4 « CA Cabinet Exemple · Lyon 2e CABINET EXEMPLE · CAB »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »

## `menu|CD Claire D. Propriétaire · Cabinet Exemple|factures` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E4.3-fiche-client-reprendre-l-identite` #10 « Factures »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` · Créer Facture · client entité publique

## `menu|CD Claire D. Propriétaire · Cabinet Exemple|factures d’achat` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E4.3-fiche-client-reprendre-l-identite` #20 « Factures d’achat »
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur` · Nouvelle facture d’achat · choix du fournisseur : « + » et recherche
  - suggestion : `E4.11-nouvelle-facture-d-achat-fournisseur-archive` · Nouvelle facture d’achat · brouillon chez un fournisseur archivé

## `menu|CD Claire D. Propriétaire · Cabinet Exemple|services` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E4.3-fiche-client-reprendre-l-identite` #19 « Services »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »

## `menu|CD Claire D. Propriétaire · Cabinet Exemple|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E4.3-fiche-client-reprendre-l-identite` #5 « Tableau de bord »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|factures` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F4.7-client-modifier-selon-l-autorisation` #10 « Factures »
  - suggestion : `E4.10-creer-facture-adresse-et-reference` · Créer Facture · adresse du client, livraison, référence
  - suggestion : `E4.10-creer-facture-adresse-manquante` · Créer Facture · adresse du client manquante
  - suggestion : `E4.10-creer-facture-entite-publique` · Créer Facture · client entité publique

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|mt montreuil · croix-de-chavaux mobile express · mtr` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F4.7-client-modifier-selon-l-autorisation` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|services` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F4.7-client-modifier-selon-l-autorisation` #15 « Services »
  - suggestion : `N4.7-modification-service-formulaire-nouveau-service` · Services · modifier un service
  - suggestion : `E4.5-services-exporter-importer-et-categories` · Services · « Exporter », « Importer » et la catégorie du lieu
  - suggestion : `E4.6-nouveau-service-ou-taxe` · Nouveau service · « Où ce service est-il taxé ? » et « Unité »

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F4.7-client-modifier-selon-l-autorisation` #5 « Tableau de bord »
  - suggestion : `E4.1-a-faire-fiches-a-anonymiser` · Tableau de bord · carte « Fiches à anonymiser » de l’« À faire »
