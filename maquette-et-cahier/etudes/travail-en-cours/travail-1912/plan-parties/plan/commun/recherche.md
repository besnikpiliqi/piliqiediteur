---
paths:
  - "app/Domain/Recherche/**"
  - "app/Filament/Concerns/**"
  - "tests/Browser/Palette/**"
  - "**/*{Palette,Recherche}*"
  - "**/*{Palette,Recherche}*/**"
---

# Recherche Ctrl K

La palette Ctrl K des trois espaces et de l’espace de l’éditeur (E26.11, N26.2, N26.8, N26.20, N26.21), qui ne propose que les pages du menu du compte connecté. Règles : ecrans.md:69-70, dans commun/ecrans-et-gestes.

## Boutons qui l’ouvrent

- « Rechercher · Ctrl K » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, opérateurs de l’éditeur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la nomination | N26.2 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | N26.2 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | N26.2 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | N26.2 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | N26.2 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |

### Sans effet

- Mettre fin au lien
- Corriger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.11 | `images-module-1d/images-module-26-E26.11-palette-aucun-resultat`, `images-module-1d/images-module-26-E26.11-palette-ouverte`, `images-module-1d/images-module-26-E26.11-palette-saisie` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N26.2 | `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c`, `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-ines-b-membre-cabinet`, `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-p-lucien-responsable`, `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet`, `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-s-haddad-proprietaire` | SAS Maison Ferrand ; Fiche du dossier ; Identité ; Fiscalité ; Mission et équipe ; Social ; Lien avec le client ; Dossier permanent |
| N26.20 | `images-module-26/N26.20-palette-ctrl-k-ouverte-vue-fontaine-administrate` | Tableau de bord ; Bonjour L. Fontaine ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N26.21 | `images-module-26/N26.21-palette-ctrl-k-ouverte-vue-operateur-editeur` | Tableau de bord ; À traiter ; Alertes ; Aujourd’hui |
| N26.8 | `images-module-26/N26.8-palette-ctrl-k-ouverte-vue-m-joseph-responsable`, `images-module-26/N26.8-palette-ctrl-k-ouverte-vue-t-girard-vendeur-vinc` | La société ; Identité et réglages fiscaux |

## Boutons qui ouvrent

- « En savoir plus : aujourd’hui » (E26.11)
- « En savoir plus : le chiffre d’affaires » (E26.11)
- « Tout 9 » (E26.11)
- « Urgent 1 » (E26.11)
- « En attente 5 » (E26.11)
- « Pour information 3 » (E26.11)
- « Rechercher, aller à… Aucun résultat » (E26.11)
- « Rechercher, aller à… Tableau de bord Montreuil · Croix-de-Chavaux Charges de l’établissem… » (E26.11)
- « Rechercher, aller à… Factures Ventes · Montreuil · Croix-de-Chavaux Factures d’achat Acha… » (E26.11)
- « Fiche » (N26.2)
- « i » (N26.2)
- « 7 autorisations accordées à votre cabinet » (N26.2)
- « Rechercher, aller à… Accueil Cabinet Exemple Dossiers Cabinet Exemple Invitations et dema… » (N26.2)
- « Ventes et achats » (N26.2)
- « Charges » (N26.2)
- « TVA » (N26.2)
- « Contrôles » (N26.2)
- « Mission » (N26.2)
- « Échanges » (N26.2)
- « Rechercher, aller à… Accueil Cabinet Exemple Dossiers Cabinet Exemple Portefeuille Cabine… » (N26.2)
- « Rechercher, aller à… Tableau de bord Fort-de-France · Martinique La société Fort-de-Franc… » (N26.2)
- « Dossiers » (N26.2)
- « Cabinet Exemple » (N26.2)
- « Rechercher, aller à… Tableau de bord MOBILE EXPRESS Mon expert-comptable MOBILE EXPRESS C… » (N26.2)
- « Nouveau devis » (N26.20)
- « Les caisses » (N26.20)
- « Toutes les factures » (N26.20)
- « Voir les factures à encaisser » (N26.20)
- « Rechercher, aller à… Tableau de bord Montreuil · Croix-de-Chavaux La société Montreuil ·… » (N26.20)
- « Rechercher, aller à… Tableau de bord Espace de l’éditeur Sociétés Espace de l’éditeur À t… » (N26.21)
- « Rechercher, aller à… Tableau de bord Lyon · Les Halles Charges de l’établissement Lyon ·… » (N26.8)
- « Rechercher, aller à… Tableau de bord Vincennes · Château La société Vincennes · Château C… » (N26.8)

## Mène à

- `acces/connexion` : « Déconnexion »
- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Mettre fin au lien »
- `cabinet/juridique` : « Juridique »
- `cabinet/membres-et-equipes` : « Gérer l’équipe »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `editeur/a-traiter` : « Ouvrir « À traiter » »
- `editeur/connexion` : « Déconnexion »
- `editeur/journal-de-l-editeur` : « Ouvrir le journal »
- `editeur/societes` : « Ouvrir la société »
- `editeur/statistiques` : « Ouvrir les statistiques »
- `etablissement/avoirs` : « Voir »
- `etablissement/caisse` : « Caisse »
- `etablissement/devis` : « Nouveau devis », « Voir »
- `etablissement/factures` : « FAC-MTR-2027-000391 », « Nouvelle facture », « TK-MTR-2027-008192 », « Toutes les factures », « Voir », « Voir les factures à encaisser »
- `etablissement/factures-d-achat` : « Facture d’achat », « Voir »
- `etablissement/les-caisses` : « Les caisses », « Voir »
- `etablissement/produits` : « Carte microSD 128 Go », « Produits en stock bas », « Voir »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir les chiffres »
- `societe/charges` : « Charges », « Corriger »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L06, L86

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
