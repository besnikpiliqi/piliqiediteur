---
paths:
  - "app/Domain/Facturation/**/ConnexionStripe*"
  - "app/Domain/Facturation/**/CompteStripeSociete*"
  - "app/Filament/Societe/**/Integrations*"
  - "tests/**/Integrations*"
  - "database/migrations/*_create_comptes_paiement_en_ligne_table.php"
  - "database/migrations/*_create_connexions_stripe_en_cours_table.php"
---

# Intégrations

Compte Stripe de la société connecté par Stripe Connect et son état, au niveau de la société ; le lien de paiement, le passage, les contestations et les remboursements signalés sont dans commun/lien-de-paiement.

## Boutons qui l’ouvrent

- « Intégrations » (entrée de menu) : Propriétaire ; administrateur de tous les établissements en lecture

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Confirmer (compte Stripe) | E23.10, N23.11, N23.8 | Le propriétaire confirme que le compte Stripe lu est celui de sa société. | `comptes_paiement_en_ligne` | integrations-et-paiement-en-ligne.md:25 |
| Confirmer (double authentification) | E23.10, N23.11, N23.8 | Le code juste, PILIQI envoie le propriétaire chez Stripe choisir le compte. | `connexions_stripe_en_cours` | integrations-et-paiement-en-ligne.md:23, integrations-et-paiement-en-ligne.md:24 |
| Confirmer (compte bancaire d’un fournisseur) | E23.10, N23.11, N23.8 | Carte de la page du fond : le propriétaire confirme le compte à confirmer, qui devient le compte en cours, avec la double authentification. | `rib_fournisseurs` | catalogue.md:105, comptes-et-equipe.md:100 |
| Annuler la nomination | E23.10 | Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | E23.10 | Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | E23.10 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | E23.10 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | E23.10 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Couper | N23.12, N23.8 | Confirmé avec la double authentification, coupe le compte et ferme les liens ouverts qui s’en servent. | `comptes_paiement_en_ligne`, `liens_paiement` | integrations-et-paiement-en-ligne.md:28 |
| Reconnecter le compte | N23.12, N23.8 | Après la double authentification, envoie le propriétaire chez Stripe reconnecter le compte. | `connexions_stripe_en_cours` | integrations-et-paiement-en-ligne.md:24, integrations-et-paiement-en-ligne.md:27 |
| Ce n’est pas le bon compte | N23.11 | Abandonne le compte qui attendait sa confirmation. | `comptes_paiement_en_ligne` | integrations-et-paiement-en-ligne.md:25 |

### Sans effet

- Corriger
- Connecter votre compte Stripe
- Couper le compte
- Connecter un autre compte
- Continuer vers Stripe

## Tâches

- `comptes_paiement_en_ligne` : la ligne naît au retour de Stripe ; les notifications de Stripe et la tâche quotidienne changent son état. (integrations-et-paiement-en-ligne.md:27)
- `connexions_stripe_en_cours` : le retour de Stripe marque la connexion utilisée. (integrations-et-paiement-en-ligne.md:24)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E23.10 | `images-module-1d/images-module-23-E23.10-menu-societe-integrations` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; À confirmer ; Factures avec un autre compte ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement |
| N23.11 | `images-module-23/N23.11-compte-stripe-refuse`, `images-module-23/N23.11-confirmer-le-compte-stripe`, `images-module-23/N23.11-confirmer-le-compte-stripe-nom-different`, `images-module-23/N23.11-connexion-n-a-pas-abouti` | Compte Stripe de la société ; Établissements ; Confirmer votre compte Stripe ; Compte Stripe revenu de Stripe |
| N23.12 | `images-module-23/N23.12-compte-d-un-etablissement`, `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen`, `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` | Compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux |
| N23.5 | `images-module-23/N23.5-integrations-administrateur`, `images-module-23/N23.5-integrations-proprietaire`, `images-module-1c/images-module-23-N23.5-integrations-administrateur` | Intégrations ; Paiement en ligne ; Plateforme agréée ; Banque |
| N23.8 | `images-module-23/N23.8-compte-de-la-societe-branche`, `images-module-23/N23.8-compte-de-la-societe-non-branche`, `images-module-23/N23.8-compte-de-la-societe-poste-reconnu`, `images-module-23/N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m`, `images-module-23/N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre`, `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe`, `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe`, `images-module-23/N23.8-fenetre-double-authentification` | Compte Stripe de la société ; Établissements ; Compte Stripe de Mobile Express · Créteil · Soleil |

## Boutons qui ouvrent

- « i » (E23.10)
- « Ce n’est pas le bon compte » (N23.11) : N23.8 · Compte Stripe de la société : non branché

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… »
- `societe/banque` : « Ouvrir »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « Corriger »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/donnees-personnelles` : « Lire l’annonce », « Lire l’avis », « Ouvrir », « Voir »
- `societe/facture-electronique` : « Ouvrir »
- `societe/fournisseurs` : « Confirmer »
- `societe/tableau-de-bord` : « Voir la liste », « Voir les chiffres », « Vérifié après appel »
- `societe/ventes` : « 10 »

## Tables

- `comptes_paiement_en_ligne` : compte Stripe que la société connecte à PILIQI ; celui de la société, dont se servent ses établissements, ou celui d'un seul établissement quand la ligne en porte un.
- `connexions_stripe_en_cours` : connexion d'un compte Stripe commencée par le propriétaire et attendue au retour de Stripe, pour la société ou, quand la ligne en porte un, pour un seul établissement ; elle sert une seule fois.

## Lot

- L82

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/lien-de-paiement`, `commun/double-authentification`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/commission-du-paiement-en-ligne`

## Règles

<!-- RÈGLES -->
integrations-et-paiement-en-ligne.md:23
integrations-et-paiement-en-ligne.md:24
integrations-et-paiement-en-ligne.md:25
integrations-et-paiement-en-ligne.md:26
integrations-et-paiement-en-ligne.md:27
integrations-et-paiement-en-ligne.md:28
integrations-et-paiement-en-ligne.md:29
integrations-et-paiement-en-ligne.md:30
integrations-et-paiement-en-ligne.md:31
integrations-et-paiement-en-ligne.md:54
integrations-et-paiement-en-ligne.md:55
integrations-et-paiement-en-ligne.md:67
integrations-et-paiement-en-ligne.md:69
