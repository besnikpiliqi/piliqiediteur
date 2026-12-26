---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Notifications/**"
  - "app/Filament/Concerns/**"
  - "tests/Feature/Notifications/**"
  - "tests/Browser/Cloche/**"
  - "**/*{Cloche,Notification}*"
  - "**/*{Cloche,Notification}*/**"
  - "database/migrations/*_create_notifications_table.php"
---

# Cloche et cartes de notification

La cloche des trois espaces et de l’espace de l’éditeur, ses cartes (N26.2, N26.5, N26.8, N26.20, N26.21, R26.2). Règles : ecrans.md:48-54, dans commun/ecrans-et-gestes. Table : notifications.

## Boutons qui l’ouvrent

- « Notifications (cloche de l’en-tête) » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, opérateurs de l’éditeur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la nomination | N26.5 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | N26.5 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | N26.5 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | N26.5 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | N26.5 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |

### Sans effet

- Fermer la notification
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

## Tâches

- `notifications` : écrite par le geste ou la tâche de la partie qui prévient un compte ; le bouton d’une carte, comme l’ouverture de la notification dans la cloche, la marque lue (`ecrans.md:53`), et le compte retient les cartes déjà montrées (`ecrans.md:51`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N26.2 | `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-ines-b-membre-c`, `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-p-lucien-respon`, `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c` | SARL Troc Multimédia ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ; Fiscalité ; Mission et équipe ; So… |
| N26.20 | `images-module-26/N26.20-cloche-ouverte-avec-sa-carte-vue-fontaine-admini` | Tableau de bord ; Bonjour L. Fontaine ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N26.21 | `images-module-26/N26.21-cloche-ouverte-avec-sa-carte-vue-operateur-edite` | Tableau de bord ; À traiter ; Alertes ; Aujourd’hui |
| N26.5 | `images-module-26/N26.5-carte-de-notification-etablissement-ouverture-de-session`, `images-module-26/N26.5-carte-de-notification-etablissement-trois-cartes`, `images-module-26/N26.5-carte-de-notification-etablissement-une-carte`, `images-module-26/N26.5-carte-de-notification-societe-une-carte` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N26.8 | `images-module-26/N26.8-cloche-ouverte-avec-sa-carte-vue-m-joseph-respon`, `images-module-26/N26.8-cloche-ouverte-avec-sa-carte-vue-t-girard-vendeu` | La société ; Identité et réglages fiscaux |
| R26.2 | `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session`, `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes`, `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |

## Boutons qui ouvrent

- « Fiche » (N26.2)
- « Charges » (N26.2)
- « TVA » (N26.2)
- « Contrôles » (N26.2)
- « Mission » (N26.2)
- « Échanges » (N26.2)
- « i » (N26.2)
- « En savoir plus : aujourd’hui » (N26.20)
- « En savoir plus : le chiffre d’affaires » (N26.20)
- « Tout 9 » (N26.20)
- « Urgent 1 » (N26.20)
- « En attente 5 » (N26.20)
- « Pour information 3 » (N26.20)
- « Tout 45 » (R26.2)
- « Urgent 9 » (R26.2)
- « En attente 22 » (R26.2)
- « Pour information 14 » (R26.2)
- « Tous 8 » (R26.2)
- « Liés 7 » (R26.2)
- « Liens terminés 1 » (R26.2)

## Mène à

- `acces/connexion` : « Déconnexion »
- `cabinet/accueil` : « Afficher », « Fermer l’accès », « Voir »
- `cabinet/banque` : « Banque », « Ouvrir »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles », « Ouvrir »
- `cabinet/dossiers` : « Dossiers », « Invitations et demandes », « Ouvrir »
- `cabinet/echanges` : « Ouvrir les échanges », « Voir », « Échanges »
- `cabinet/echeancier` : « Échéancier »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Composer l’équipe », « Fermer la notification », « Ouvrir »
- `cabinet/identification-du-client` : « Ouvrir »
- `cabinet/inviter-le-client` : « Inviter un client »
- `cabinet/juridique` : « Ouvrir »
- `cabinet/membres-et-equipes` : « Voir la fiche »
- `cabinet/mission` : « Mission », « Ouvrir »
- `cabinet/paie-et-dsn` : « Noter la date », « Ouvrir »
- `cabinet/pieces` : « Ouvrir », « Pièces », « Voir »
- `cabinet/synthese` : « Ouvrir », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `editeur/a-traiter` : « Ouvrir « À traiter » »
- `editeur/connexion` : « Déconnexion », « Fermer la notification »
- `editeur/journal-de-l-editeur` : « Ouvrir le journal »
- `editeur/ouvertures` : « Voir »
- `editeur/recuperations` : « Je m’oppose »
- `editeur/societes` : « Ouvrir la société »
- `editeur/statistiques` : « Ouvrir les statistiques »
- `etablissement/avoirs` : « Voir »
- `etablissement/caisse` : « Caisse »
- `etablissement/devis` : « Nouveau devis », « Voir »
- `etablissement/factures` : « FAC-MTR-2027-000391 », « Nouvelle facture », « TK-MTR-2027-008192 », « Toutes les factures », « Voir », « Voir les factures à encaisser »
- `etablissement/factures-d-achat` : « Facture d’achat », « Voir »
- `etablissement/la-societe` : « Fermer la notification »
- `etablissement/les-caisses` : « Les caisses », « Voir »
- `etablissement/produits` : « Carte microSD 128 Go », « Produits en stock bas », « Voir »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir les chiffres »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « 2 charges à valider », « Charges », « Corriger », « Ouvrir », « Voir »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/tableau-de-bord` : « Ouvrir l’administration de la société »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « Ouvrir », « TVA »

## Tables

- `notifications` : une notification d'un compte, montrée par sa cloche et en carte dans l'espace où elle se lit.

## Lot

- L08, L06

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
