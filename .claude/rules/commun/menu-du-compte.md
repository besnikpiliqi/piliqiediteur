---
paths:
  - "app/Filament/Concerns/**"
  - "tests/Browser/MenuDuCompte/**"
  - "**/*{MenuDuCompte,EcrireALEditeur}*"
  - "**/*{MenuDuCompte,EcrireALEditeur}*/**"
---

# Menu du compte

Le menu du compte des trois espaces et de l’espace de l’éditeur (E14.1, E26.1, E26.2, F26.20, N26.2, N26.8, N26.21, R26.1) : changement d’espace, d’établissement, profil, « Aide et contact » (nouvel onglet : commun/aide-du-logiciel dans l’espace de la société et le panneau d’un établissement, site-public/aide-et-contact dans l’espace du cabinet), informations légales, « Écrire à l’éditeur » (messagerie de l’appareil vers l’adresse de la page publique « Aide et contact », sujet réduit au nom de la société, sans appel au serveur, absente du menu de l’éditeur), thème, déconnexion. Règles : ECR74-79, dans commun/ecrans-et-gestes ; chaque entrée mène à sa partie.

## Boutons qui l’ouvrent

- « Bouton du compte (initiales, nom et rôle) dans l’en-tête » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, opérateurs de l’éditeur
- « Informations légales » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Écrire à l’éditeur » (entrée de menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Thème clair ou sombre » (sans bouton) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la nomination | E26.2 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | CEQ43, CEQ44 |
| Garder | E26.2 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | CEQ43, CEQ44 |
| Descendre | E26.2 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Retirer | E26.2 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | TDB79 |
| Monter | E26.2 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Thème clair ou sombre | E26.1, E26.2, N26.2, N26.8, R26.1 | Garde dans le compte le thème choisi. | `users` | ECR77 |
| Déconnexion | E26.1, E26.2, N26.2, N26.8, R26.1 | Ferme la session du compte. | `sessions` | ECR79, CNX31 |

### Sans effet

- Écrire à l’éditeur
- Mettre fin au lien
- Corriger
- Je m’oppose
- Fermer l’accès
- Ajouter un moyen de paiement
- Composer l’équipe
- Accepter
- Refuser
- Noter la date
- Inviter un client

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.1 | `images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-ferme`, `images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-informations-legales`, `images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-ouvert` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E26.2 | `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-informations-legales`, `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| F26.20 | `images-module-26/F26.20-menu-du-compte-panneau-administrateur`, `images-module-26/F26.20-menu-du-compte-panneau-proprietaire` | Tableau de bord ; Bonjour L. Fontaine ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N26.2 | `images-module-26/N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet`, `images-module-26/N26.2-menu-compte-ouvert-vu-p-lucien-responsable-fort`, `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet` | SARL Troc Multimédia ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ; Fiscalité ; Mission et équipe ; So… |
| N26.21 | `images-module-26/N26.21-menu-compte-ouvert-vu-operateur-editeur` | Tableau de bord ; À traiter ; Alertes ; Aujourd’hui |
| N26.8 | `images-module-26/N26.8-menu-compte-ouvert-vu-m-joseph-responsable-lyon`, `images-module-26/N26.8-menu-compte-ouvert-vu-t-girard-vendeur-vincennes` | La société ; Identité et réglages fiscaux |
| R26.1 | `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales`, `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |

## Boutons qui ouvrent

- « En savoir plus : aujourd’hui » (E26.1)
- « En savoir plus : le chiffre d’affaires » (E26.1)
- « Tout 9 » (E26.1)
- « Urgent 1 » (E26.1)
- « En attente 5 » (E26.1)
- « Pour information 3 » (E26.1)
- « Thème clair ou sombre » (E26.1)
- « Informations légales » (E26.1) : E26.1 · Menu du compte du panneau d’un établissement : ouvert
- « i » (E26.2)
- « Fiche » (N26.2)
- « Charges » (N26.2)
- « TVA » (N26.2)
- « Contrôles » (N26.2)
- « Mission » (N26.2)
- « Échanges » (N26.2)
- « Tout 45 » (R26.1)
- « Urgent 9 » (R26.1)
- « En attente 22 » (R26.1)
- « Pour information 14 » (R26.1)
- « Tous 8 » (R26.1)
- « Liés 7 » (R26.1)
- « Liens terminés 1 » (R26.1)

## Mène à

- `acces/connexion` : « Déconnexion »
- `acces/profil` : « Votre profil »
- `cabinet/accueil` : « Afficher », « Fermer l’accès »
- `cabinet/banque` : « Banque », « Ouvrir »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles », « Ouvrir »
- `cabinet/dossiers` : « Dossiers », « Invitations et demandes », « Ouvrir »
- `cabinet/echanges` : « Ouvrir les échanges », « Échanges »
- `cabinet/echeancier` : « Échéancier »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Composer l’équipe », « Ouvrir »
- `cabinet/identification-du-client` : « Ouvrir »
- `cabinet/inviter-le-client` : « Inviter un client »
- `cabinet/juridique` : « Ouvrir »
- `cabinet/membres-et-equipes` : « Voir la fiche »
- `cabinet/mission` : « Mission », « Ouvrir »
- `cabinet/paie-et-dsn` : « Noter la date », « Ouvrir »
- `cabinet/pieces` : « Ouvrir », « Pièces »
- `cabinet/synthese` : « Ouvrir », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `editeur/a-traiter` : « Ouvrir « À traiter » »
- `editeur/connexion` : « Déconnexion »
- `editeur/journal-de-l-editeur` : « Ouvrir le journal »
- `editeur/profil` : « Votre profil »
- `editeur/recuperations` : « Je m’oppose »
- `editeur/societes` : « Ouvrir la société »
- `editeur/statistiques` : « Ouvrir les statistiques »
- `etablissement/avoirs` : « Voir »
- `etablissement/caisse` : « Caisse »
- `etablissement/devis` : « Nouveau devis », « Voir »
- `etablissement/factures` : « FAC-MTR-2027-000391 », « Nouvelle facture », « TK-MTR-2027-008192 », « Toutes les factures », « Voir », « Voir les factures à encaisser »
- `etablissement/factures-d-achat` : « Facture d’achat », « Voir »
- `etablissement/les-caisses` : « Les caisses », « Voir »
- `etablissement/produits` : « Carte microSD 128 Go », « Produits en stock bas », « Voir »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Cabinet Exemple · Lyon 2e », « Vincennes · Château (VIN) », « Voir les chiffres »
- `site-public/aide-et-contact` : « Aide et contact », « Écrire à l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « 2 charges à valider », « Charges », « Corriger », « Ouvrir »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/tableau-de-bord` : « Administration de la société », « Ouvrir l’administration de la société »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « Ouvrir », « TVA »

## Tables

- Aucune à elle.

## Lot

- L06, L07, L108, L86

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/aide-du-logiciel`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
