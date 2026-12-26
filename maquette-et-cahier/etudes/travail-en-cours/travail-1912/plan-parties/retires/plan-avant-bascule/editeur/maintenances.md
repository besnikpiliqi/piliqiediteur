---
paths:
  - "app/Filament/Editeur/Resources/Maintenance*/**"
  - "app/Http/Middleware/*Maintenance*"
  - "tests/Feature/Editeur/Maintenances/**"
  - "tests/Browser/Editeur/Maintenances/**"
  - "**/*Maintenance*"
  - "**/*Maintenance*/**"
  - "database/migrations/*_create_maintenances_table.php"
---

# Maintenances

Annonce (48 heures avant, jamais en journée ouvrée), annulation, intervention urgente, bandeau dans les trois espaces et sur les pages de connexion, page pendant la maintenance. Table : maintenances.

## Boutons qui l’ouvrent

- « Maintenances » (entrée de menu) : administrateur de l’éditeur
- « Bandeau d’une maintenance annoncée et page « PILIQI est en maintenance » » (sans bouton) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, visiteurs des pages de connexion

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Se connecter | N26.2 | Bouton de la page du fond (connexion sous le bandeau) : ouvre la session du compte (action de `acces/connexion`). | `sessions`, `users`, `postes_reconnus`, `notifications` | connexion-et-securite.md:21, connexion-et-securite.md:26, connexion-et-securite.md:31 |
| Annuler la nomination | N26.2 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | N26.2 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | N26.2 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | N26.2 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | N26.2 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Annoncer | N26.8 | Enregistre la maintenance annoncée : début, fin et texte ; le bandeau la dit pendant les 48 heures qui précèdent. | `maintenances` | administration-de-l-editeur.md:77, administration-de-l-editeur.md:78, administration-de-l-editeur.md:79 |
| Annuler la maintenance | N26.8 | La fenêtre enregistre l’annulation d’une maintenance qui n’a pas commencé ; le bandeau disparaît. | `maintenances` | administration-de-l-editeur.md:77, administration-de-l-editeur.md:78 |
| Terminer maintenant | N26.8 | Avance la fin d’une maintenance en cours : le bandeau et la page de maintenance disparaissent. | `maintenances` | administration-de-l-editeur.md:81 |

### Sans effet

- Je m’oppose
- Fermer l’accès
- Ajouter un moyen de paiement
- Composer l’équipe
- Accepter
- Refuser
- Noter la date
- Inscrire ma société
- Corriger
- Annoncer une maintenance
- Garder la maintenance
- Annuler
- Inviter un client

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N26.2 | `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet`, `images-module-26/N26.2-maintenance-bandeau-connexion`, `images-module-26/N26.2-maintenance-bandeau-etablissement-metropole`, `images-module-26/N26.2-maintenance-bandeau-etablissement-outre-mer`, `images-module-26/N26.2-maintenance-bandeau-societe`, `images-module-26/N26.2-maintenance-page-pendant` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |
| N26.8 | `images-module-26/N26.8-annoncer-une-maintenance`, `images-module-26/N26.8-annulation-confirmation`, `images-module-1d/images-module-26-N26.8-fenetre-intervention-urgente`, `images-module-1d/images-module-26-N26.8-maintenance-terminer-maintenant`, `images-module-26/N26.8-maintenances-annoncee`, `images-module-26/N26.8-maintenances-en-cours`, `images-module-26/N26.8-maintenances-liste-vide`, `images-module-26/N26.8-maintenances-terminee`, `images-module-26/N26.8-refus-48-heures`, `images-module-26/N26.8-refus-journee-ouvree` | Annoncer une maintenance ; Ce que vous saisissez ; Ce que verront les sociétés ; Maintenances |

## Boutons qui ouvrent

- « i » (N26.2)
- « Tout 45 » (N26.2)
- « Urgent 9 » (N26.2)
- « En attente 22 » (N26.2)
- « Pour information 14 » (N26.2)
- « Tous 8 » (N26.2)
- « Liés 7 » (N26.2)
- « Liens terminés 1 » (N26.2)
- « Afficher le mot de passe » (N26.2)
- « En savoir plus : aujourd’hui » (N26.2)
- « En savoir plus : le chiffre d’affaires » (N26.2)
- « Intervention urgente » (N26.8)
- « Commencer l’intervention » (N26.8) : N26.8 · Maintenances · Terminer maintenant

## Mène à

- `acces/connexion` : « Déconnexion », « P PILIQI », « Se connecter »
- `acces/inscription` : « Inscrire ma société »
- `cabinet/accueil` : « Afficher », « Fermer l’accès »
- `cabinet/banque` : « Ouvrir »
- `cabinet/controles` : « Ouvrir »
- `cabinet/dossiers` : « Invitations et demandes », « Ouvrir »
- `cabinet/echanges` : « Ouvrir les échanges »
- `cabinet/echeancier` : « Échéancier »
- `cabinet/fiche` : « Composer l’équipe », « Ouvrir »
- `cabinet/identification-du-client` : « Ouvrir »
- `cabinet/inviter-le-client` : « Inviter un client »
- `cabinet/juridique` : « Ouvrir »
- `cabinet/membres-et-equipes` : « Voir la fiche »
- `cabinet/mission` : « Ouvrir »
- `cabinet/paie-et-dsn` : « Noter la date », « Ouvrir »
- `cabinet/pieces` : « Ouvrir »
- `cabinet/synthese` : « Ouvrir »
- `editeur/connexion` : « Déconnexion »
- `editeur/recuperations` : « Je m’oppose »
- `etablissement/avoirs` : « Voir »
- `etablissement/caisse` : « Caisse »
- `etablissement/devis` : « Nouveau devis », « Voir »
- `etablissement/factures` : « FAC-MTR-2027-000391 », « Nouvelle facture », « TK-MTR-2027-008192 », « Toutes les factures », « Voir », « Voir les factures à encaisser »
- `etablissement/factures-d-achat` : « Facture d’achat », « Voir »
- `etablissement/les-caisses` : « Les caisses », « Voir »
- `etablissement/produits` : « Carte microSD 128 Go », « Produits en stock bas », « Voir »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir les chiffres »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « 2 charges à valider », « Corriger », « Ouvrir »
- `societe/comptes` : « Annuler la nomination », « Garder », « Voir »
- `societe/tableau-de-bord` : « Ouvrir l’administration de la société »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « Ouvrir »

## Tables

- `maintenances` : une maintenance annoncée par un administrateur de l'éditeur, ou une intervention urgente ; les trois espaces, les pages de connexion et les liens reçus par e-mail lisent le début et la fin de la prochaine, ou de celle en cours, par une fonction de la base ouverte sans contexte.

## Lot

- L84, L87

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
administration-de-l-editeur.md:76
administration-de-l-editeur.md:77
administration-de-l-editeur.md:78
administration-de-l-editeur.md:79
administration-de-l-editeur.md:80
administration-de-l-editeur.md:81
