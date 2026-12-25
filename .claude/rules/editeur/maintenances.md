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
| Se connecter | N26.2 | Bouton de la page du fond (connexion sous le bandeau) : ouvre la session du compte (action de `acces/connexion`). | `sessions`, `users`, `postes_reconnus`, `notifications` | CNX21, CNX26, CNX31 |
| Annuler la nomination | N26.2 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | CEQ43, CEQ44 |
| Garder | N26.2 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | CEQ43, CEQ44 |
| Descendre | N26.2 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Retirer | N26.2 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | TDB79 |
| Monter | N26.2 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Annoncer | N26.8 | Enregistre la maintenance annoncée : début, fin et texte ; le bandeau la dit pendant les 48 heures qui précèdent. | `maintenances` | ADM77, ADM78, ADM79 |
| Annuler la maintenance | N26.8 | La fenêtre enregistre l’annulation d’une maintenance qui n’a pas commencé ; le bandeau disparaît. | `maintenances` | ADM77, ADM78 |
| Terminer maintenant | N26.8 | Avance la fin d’une maintenance en cours : le bandeau et la page de maintenance disparaissent. | `maintenances` | ADM81 |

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

### Administration de l'éditeur

- [ADM76] Maintenance (décision de Claude, option recommandée) :
  - [ADM77] Un administrateur de l'éditeur annonce chaque maintenance planifiée dans son espace, seul, au moins 48 heures avant son début, avec son début, sa fin et son texte, jamais en journée ouvrée (du lundi au vendredi, jours fériés compris, de 7 h à 22 h, heure de Paris), seulement la nuit ou le week-end, ni du 1er avril au 20 mai (campagne de la liasse) ; refus : « Une maintenance s'annonce au moins 48 heures avant. » ; « Pas de maintenance en journée ouvrée (la nuit ou le week-end seulement), ni du 1er avril au 20 mai. » ; elle s'annule de même tant qu'elle n'a pas commencé, un décalage étant une annulation suivie d'une nouvelle annonce ; ses états : « Annoncée », « En cours », « Terminée » (décision de Claude, option recommandée).
  - [ADM78] Chaque annonce ou annulation porte son jeton unique et s'inscrit au journal de l'éditeur, dix ans ; la table des maintenances est une table du site, sans donnée d'une société ni donnée personnelle, et ses lignes restent.
  - [ADM79] Pendant les 48 heures qui précèdent, un bandeau d'information le dit dans les trois espaces et sur les pages de connexion, à l'heure de Paris, et dans le panneau d'un établissement d'outre-mer, aussi à l'heure de son territoire, nommée (voir « Outillage », « Heure des territoires ») ; dans les 15 minutes qui précèdent, la caisse dit « Maintenance dans 15 minutes : terminez la vente en cours. », sans rien bloquer.
  - [ADM80] Pendant la maintenance, toute page des trois espaces, des pages de connexion et des liens reçus par e-mail affiche « PILIQI est en maintenance jusqu'à HH:MM. », sans aucun geste ; un geste envoyé d'une page déjà ouverte n'enregistre rien, et la caisse le prend comme une perte de la connexion, son panier restant à l'écran (voir « Caisse et clôtures »).
  - [ADM81] Une intervention urgente (faille, panne) se fait sans délai ni plage, avec la même page ; elle s'inscrit au journal de l'éditeur avec son motif. « Terminer maintenant » avance la fin d'une maintenance en cours (décision de Claude).
