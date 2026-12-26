---
paths:
  - "app/Domain/Tenancy/**/OuvertureEtablissement*"
  - "app/Domain/Tenancy/**/FermetureEtablissement*"
  - "app/Domain/Tenancy/**/ReouvertureEtablissement*"
  - "app/Domain/Tenancy/**/CessionEtablissement*"
  - "app/Domain/Tenancy/**/PeriodeActivite*"
  - "app/Domain/Tenancy/**/SiretEtablissement*"
  - "app/Domain/Tenancy/**/Coordonnees*"
  - "app/Filament/Societe/**/Etablissements*"
  - "app/Filament/Societe/**/Coordonnees*"
  - "tests/**/EtablissementsSociete*"
  - "tests/**/Coordonnees*"
  - "tests/**/CessionEtablissement*"
  - "database/migrations/*_create_etablissements_table.php"
  - "database/migrations/*_create_periodes_activite_table.php"
  - "database/migrations/*_create_sirets_etablissements_table.php"
---

# Établissements

Établissements de la société : ouverture par le SIRET, territoire, activités cochées, coordonnées, suspension, fermeture, réouverture et cession (fenêtre de cession et sortie du stock, achats-et-stock.md:89-93) ; la lecture seule d'une société ou d'un établissement suspendu, fermé, résilié ou révoqué est dans commun/lecture-seule-et-fermeture ; bandeau « Suspendu par l'éditeur » d'un établissement.

## Boutons qui l’ouvrent

- « Établissements » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chaque geste selon ses autorisations
- « Coordonnées (panneau de l’établissement) » (entrée de menu) : Responsable de l’établissement et comptes qui peuvent modifier ses coordonnées

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer l’établissement | A, E24.5 | Crée l’établissement sous le SIREN de la société, après son contrôle au répertoire Sirene ; son SIRET est réservé quand la société est validée. | `etablissements`, `periodes_activite`, `sirets_etablissements`, `verifications_societe`, `echanges_interfaces` | societe-et-etablissements.md:43, societe-et-etablissements.md:44, societe-et-etablissements.md:28, inscription-et-verification.md:53 |
| Changer de SIRET | A, C19.12, C3, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | La confirmation enregistre le nouveau SIRET du même établissement, contrôlé au répertoire Sirene ; l’ancien reste réservé et son adresse de réception est retirée, sa nouvelle adresse de réception inscrite le même jour. | `etablissements`, `sirets_etablissements`, `verifications_societe`, `echanges_interfaces`, `adresses_reception_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:105, facture-electronique.md:25 |
| Fermer l’établissement | A, C19.12, C3, C5, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | Confirmé avec le mot de passe redemandé, ferme l’établissement, clôt sa période d’activité et ses journées en attente ; pour cessation, fait aussi les clôtures finales et l’archive signée. | `etablissements`, `periodes_activite`, `clotures_caisse`, `lignes_cloture`, `clotures_periodes`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `archives_fiscales` | societe-et-etablissements.md:22, caisse-et-clotures.md:108, caisse-et-clotures.md:109 |
| Céder l’établissement | A, C19.12, C3, E1.3, E19.10, E19.9, E24.5, E25.7, E9.12, F1.4, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, N9.12, R13.5 | Par le propriétaire seul, le nom de l’établissement retapé et le mot de passe redemandé, une fois la société validée, ferme l’établissement pour cession ; une tâche sort son stock au coût moyen, ses clôtures finales se font et son adresse de réception est retirée. | `etablissements`, `periodes_activite`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `adresses_reception_pdp`, `clotures_caisse`, `lignes_cloture`, `clotures_periodes`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `archives_fiscales`, `traces_evenements` | societe-et-etablissements.md:26, societe-et-etablissements.md:107, achats-et-stock.md:93, facture-electronique.md:25 |
| Indiquer comme principal | A, C19.12, E19.10, E19.9, E24.5, E25.7, E9.12, F19.1, N1.1, N1.2, N1.3, N19.10, N24.5, R13.5 | Confirmé, fait de l’établissement le seul établissement principal de la société. | `etablissements` | societe-et-etablissements.md:96 |
| Rouvrir l’établissement | A, E24.5, E25.7, N1.1, N1.2, N24.5 | Confirmé avec le mot de passe redemandé, rouvre l’établissement après son contrôle au répertoire Sirene et ouvre une période d’activité dans une société validée. | `etablissements`, `periodes_activite`, `verifications_societe`, `echanges_interfaces` | societe-et-etablissements.md:22 |
| Enregistrer | A, C3, C5, N26.2, N26.20, N26.8, N9.12 | Enregistre la fiche ou les coordonnées de l’établissement. | `etablissements` | societe-et-etablissements.md:96, societe-et-etablissements.md:97 |
| Enregistrer les activités | A, C3, E1.3, F1.4, N1.3, N9.12 | Enregistre les activités cochées de l’établissement et note le changement au journal des événements ; une activité qui a déjà des données ne se décoche pas. | `etablissements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | activites-et-limites.md:19, activites-et-limites.md:20 |
| Sauvegarder les modifications | E1.3, F1.4, N1.3 | Enregistre les modifications de la fiche, dont l’exploitation du fonds. | `etablissements` | societe-et-etablissements.md:96 |
| Confirmer | E25.7 | Carte de la page du fond : le propriétaire confirme le compte bancaire du fournisseur, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | catalogue.md:105, comptes-et-equipe.md:100 |
| Annuler la nomination | E25.7 | Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | E25.7 | Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Ne plus l’indiquer comme établissement principal | E1.3 | Confirmé, la société n’a plus d’établissement principal. | `etablissements` | societe-et-etablissements.md:96 |
| Ne plus l’indiquer comme principal | N1.3 | Même geste depuis la liste des établissements. | `etablissements` | societe-et-etablissements.md:96 |

### Sans effet

- Modifier
- Continuer
- Créer un établissement N
- Créer un établissement
- Télécharger l’état du stock (PDF)
- Télécharger l’état du stock (Excel)
- Télécharger les chiffres d’affaires mensuels
- Ajouter un moyen de paiement
- Changer la carte
- Corriger
- Affecter
- Retirer CLI-2473

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| A | `images-module-1d/images-module-1-A-creation`, `images-module-1d/images-module-1-A-creation-bulle`, `images-module-1d/images-module-1-A-creation-etape-1`, `images-module-1d/images-module-1-A-creation-etape-4`, `images-module-1d/images-module-1-A-creation-guyane`, `images-module-1d/images-module-1-A-etablissements`, `images-module-1d/images-module-1-A-modification`, `images-module-1d/images-module-1-A-modification-decocher-occasion`, `images-module-1d/images-module-1-A-modification-decocher-revente` | Créer un établissement ; Activités de l’établissement ; Dans tout établissement ; Répertoire Sirene ; Territoire ; Nom et code ; Établissement ; Activités |
| C19.12 | `images-module-1d/images-module-19-C19.12-documents-de-la-cession-deux-documents` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| C3 | `images-module-1d/images-module-1-C3-refus-activite-utilisee` | Lyon · Les Halles ; Répertoire Sirene ; Établissement ; Activités de l’établissement |
| C4 | `images-module-1d/images-module-1-C4-refus-occasion-sans-revente` | Créer un établissement ; Activités de l’établissement ; Dans tout établissement |
| C5 | `images-module-1/C5-refus-activites-administrateur` | Fort-de-France · Martinique ; Répertoire Sirene ; Établissement ; Activités de l’établissement |
| E1.3 | `images-module-1d/images-module-1b-E1.3-fiche-etablissement-exploitation-du-fonds` | Lyon Â· Les Halles ; RÃ©pertoire Sirene ; Ãtablissement ; Exploitation du fonds ; ActivitÃ©s de lâÃ©tablissement |
| E12.6 | `images-module-1d/images-module-12-E12.6-limites-occasion` | Créer un établissement ; Activités de l’établissement ; Dans tout établissement ; Limites connues · Objets d’occasion |
| E19.10 | `images-module-1d/images-module-19-E19.10-carte-cedee`, `images-module-1d/images-module-19-E19.10-carte-cession-en-cours` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| E19.9 | `images-module-1d/images-module-19-E19.9-ceder-dernier-etablissement`, `images-module-1d/images-module-19-E19.9-ceder-etablissement` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| E24.5 | `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation`, `images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation`, `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois`, `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre`, `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre` | Créer un établissement ; Établissement ; Activités ; Numéros ; Établissements ; Lyon · Les Halles ; Fort-de-France · Martinique ; Marigot · Boutique et location de voitures |
| E25.7 | `images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu`, `images-module-1d/images-module-25-E25.7-etablissements-suspendu-par-l-editeur` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Établissements ; Lyon · Les Halles ; Fort-de-France · Martinique |
| E8.8 | `images-module-08/E8.8-creation-code-68-20-logements`, `images-module-08/E8.8-creation-limites-connues`, `images-module-08/E8.8-creation-premier-hebergement` | Créer un établissement ; Activités de l’établissement ; Dans tout établissement ; Limites connues ; Premier hébergement |
| E9.12 | `images-module-1d/images-module-09-E9.12-etablissements-adresse-de-reception`, `images-module-1d/images-module-09-E9.12-etablissements-ceder-adresse-retiree` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| F1.4 | `images-module-1b/F1.4-a-modification` | Lyon Â· Les Halles ; RÃ©pertoire Sirene ; Ãtablissement ; ActivitÃ©s de lâÃ©tablissement |
| F19.1 | `images-module-1d/images-module-19-F19.1-ceder-etablissement-champs` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| F8.2 | `images-module-08/F8.2-creation-code-55-restauration` | Créer un établissement ; Activités de l’établissement ; Dans tout établissement |
| N1.1 | `images-module-1b/N1.1-etablissements-indiquer-comme-principal`, `images-module-1b/N1.1-liste-etablissements-apres-changement-etablissem` | Établissements ; Lyon · Les Halles ; Fort-de-France · Martinique ; Marigot · Boutique et location de voitures ; Gustavia · Hôtel ; Saint-Pierre · Gîte |
| N1.2 | `images-module-1b/N1.2-etablissements-changer-de-siret`, `images-module-1b/N1.2-liste-etablissements-apres-changement-siret-lyon` | Établissements ; Lyon · Les Halles ; Fort-de-France · Martinique ; Marigot · Boutique et location de voitures ; Gustavia · Hôtel ; Saint-Pierre · Gîte |
| N1.3 | `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c`, `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres` | Lyon Â· Les Halles ; RÃ©pertoire Sirene ; Ãtablissement ; Exploitation du fonds ; ActivitÃ©s de lâÃ©tablissement |
| N19.10 | `images-module-1d/images-module-19-N19.10-documents-de-la-cession`, `images-module-1d/images-module-19-N19.10-documents-de-la-cession-en-cours`, `images-module-1d/images-module-19-N19.10-documents-de-la-cession-sans-stock` | Établissements ; Paris 11e · Oberkampf ; Montreuil · Croix-de-Chavaux ; Vincennes · Château |
| N24.5 | `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-fermet`, `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-reouve`, `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel`, `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2` | Établissements ; Lyon · Les Halles ; Fort-de-France · Martinique ; Marigot · Boutique et location de voitures ; Gustavia · Hôtel ; Saint-Pierre · Gîte ; Cave Ferrand · Terreaux |
| N26.2 | `images-module-26/N26.2-ecran-coordonnees-menu-pl-p-lucien-responsable-e`, `images-module-26/N26.2-ecran-coordonnees-menu-pl-p-lucien-responsable-e-apres` | Coordonnées ; Établissement ; Contact imprimé sur les documents |
| N26.20 | `images-module-26/N26.20-coordonnees-panneau-etablissement-vue-fontaine-a`, `images-module-26/N26.20-coordonnees-panneau-etablissement-vue-s-haddad-p` | Coordonnées ; L’établissement |
| N26.4 | `images-module-26/N26.4-bouton-enregistrement` | Coordonnées ; L’établissement |
| N26.8 | `images-module-26/N26.8-ecran-coordonnees-menu-mj-m-joseph-responsable-e` | Coordonnées ; L’établissement |
| N9.12 | `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer`, `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer-apres` | Paris 11e · Oberkampf ; Répertoire Sirene ; Établissement ; Activités de l’établissement |
| R13.5 | `images-module-13/R13.5-etablissements-societe-du-cabinet` | Établissements ; Cabinet Exemple · Lyon 2e ; Cabinet Exemple · Lyon 7e |

## Boutons qui ouvrent

- « Établissements » (A) : A · Établissements
- « i » (A)
- « Tout 5 » (A)
- « Ouverts 4 » (A)
- « Fermés 1 » (A)
- « Métropole 1 » (A)
- « Martinique 1 » (A)
- « Saint-Martin 1 » (A)
- « Saint-Barthélemy 1 » (A)
- « Saint-Pierre-et-Miquelon 1 » (A)
- « Gérer » (A) : A · Lyon · Les Halles
- « Autres gestes : Lyon · Les Halles » (A)
- « Autres gestes : Fort-de-France · Martinique » (A)
- « Autres gestes : Marigot · Boutique et location de voitures » (A)
- « Autres gestes : Gustavia · Hôtel » (A)
- « Autres gestes : Saint-Pierre · Gîte » (A)
- « Autres gestes : Vincennes · Château » (A)
- « Tout 3 » (C19.12)
- « Ouverts 3 » (C19.12)
- « Fermés 0 » (C19.12)
- « Métropole 3 » (C19.12)
- « Autres gestes : Paris 11e · Oberkampf » (C19.12)
- « Autres gestes : Montreuil · Croix-de-Chavaux » (C19.12)
- « Ne plus l’indiquer comme établissement principal » (E1.3) : N1.3 · Ne plus indiquer comme établissement principal · PILIQI
- « Documents de la cession » (E19.10) : N19.10 · Documents de la cession
- « Ne plus l’indiquer comme principal » (N1.3) : N1.3 · Établissement principal retiré · PILIQI
- « Fermés 2 » (N24.5)
- « Autres gestes : Cave Ferrand · Terreaux » (N24.5)
- « Tout 2 » (R13.5)
- « Ouverts 2 » (R13.5)
- « Métropole 2 » (R13.5)
- « Autres gestes : Cabinet Exemple · Lyon 2e » (R13.5)

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/paiement-en-ligne` : « Ouvrir »
- `societe/abonnement` : « Ajouter un moyen de paiement », « Changer la carte »
- `societe/banque` : « Affecter »
- `societe/charges` : « Corriger »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/credit-de-tva-et-prorata` : « Modifier »
- `societe/donnees-personnelles` : « Lire l’annonce », « Lire l’avis », « Ouvrir », « Voir »
- `societe/fournisseurs` : « Confirmer »
- `societe/journal-d-audit` : « Voir »
- `societe/tableau-de-bord` : « Voir la liste », « Vérifié après appel »

## Tables

- `etablissements` : un établissement d'une société (un SIRET), avec son adresse, ses activités et ses paramètres locaux ; la ligne naît par `creer_une_societe` ou `creer_un_etablissement`, qui la rendent : son identifiant ne peut figurer d'avance parmi les établissements où écrire du contexte.
- `periodes_activite` : chaque période où un établissement est ouvert, de sa création ou d'une réouverture à sa fermeture ; elle compte les établissements de l'abonnement et suit une cession.
- `sirets_etablissements` : chaque SIRET réservé par un établissement d'une société validée, l'actuel et ceux d'avant un déménagement.

## Lot

- L11, L09, L33, L106, L03

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/lecture-seule-et-fermeture`, `commun/stock`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:89
achats-et-stock.md:90
achats-et-stock.md:91
achats-et-stock.md:92
achats-et-stock.md:93
activites-et-limites.md:18
activites-et-limites.md:19
activites-et-limites.md:20
activites-et-limites.md:21
activites-et-limites.md:22
activites-et-limites.md:23
activites-et-limites.md:24
activites-et-limites.md:25
activites-et-limites.md:26
activites-et-limites.md:27
activites-et-limites.md:28
activites-et-limites.md:29
activites-et-limites.md:30
activites-et-limites.md:31
activites-et-limites.md:32
activites-et-limites.md:33
activites-et-limites.md:34
activites-et-limites.md:35
activites-et-limites.md:36
activites-et-limites.md:37
activites-et-limites.md:38
activites-et-limites.md:39
activites-et-limites.md:40
activites-et-limites.md:41
activites-et-limites.md:42
activites-et-limites.md:43
activites-et-limites.md:44
activites-et-limites.md:46
activites-et-limites.md:47
activites-et-limites.md:48
activites-et-limites.md:49
activites-et-limites.md:50
activites-et-limites.md:51
activites-et-limites.md:52
activites-et-limites.md:53
activites-et-limites.md:54
activites-et-limites.md:55
activites-et-limites.md:56
activites-et-limites.md:57
activites-et-limites.md:58
activites-et-limites.md:59
activites-et-limites.md:60
activites-et-limites.md:61
activites-et-limites.md:62
activites-et-limites.md:63
inscription-et-verification.md:76
inscription-et-verification.md:77
inscription-et-verification.md:78
societe-et-etablissements.md:30
societe-et-etablissements.md:31
societe-et-etablissements.md:32
societe-et-etablissements.md:33
societe-et-etablissements.md:34
societe-et-etablissements.md:36
societe-et-etablissements.md:37
societe-et-etablissements.md:38
societe-et-etablissements.md:39
societe-et-etablissements.md:40
societe-et-etablissements.md:41
societe-et-etablissements.md:42
societe-et-etablissements.md:43
societe-et-etablissements.md:44
societe-et-etablissements.md:45
societe-et-etablissements.md:46
societe-et-etablissements.md:47
societe-et-etablissements.md:48
societe-et-etablissements.md:49
societe-et-etablissements.md:50
societe-et-etablissements.md:51
societe-et-etablissements.md:52
societe-et-etablissements.md:53
societe-et-etablissements.md:54
societe-et-etablissements.md:55
societe-et-etablissements.md:95
societe-et-etablissements.md:96
societe-et-etablissements.md:97
societe-et-etablissements.md:98
societe-et-etablissements.md:105
societe-et-etablissements.md:106
societe-et-etablissements.md:107
societe-et-etablissements.md:108
societe-et-etablissements.md:110
