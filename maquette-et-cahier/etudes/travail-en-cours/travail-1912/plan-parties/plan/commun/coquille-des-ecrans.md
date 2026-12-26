---
paths:
  - "app/Providers/Filament/**"
  - "app/Filament/Concerns/**"
  - "resources/views/errors/**"
  - "resources/css/**"
  - "bootstrap/app.php"
  - "tests/Browser/Coquille/**"
  - "**/*{Coquille,PageDuServeur,Impression}*"
  - "**/*{Coquille,PageDuServeur,Impression}*/**"
---

# Coquille des écrans : menu de côté, pages du serveur, impression

Les trois panneaux, leur menu de côté selon le rôle (menus de référence REF-1 à REF-14), pages du serveur (N23.7, N26.1, N26.3, N26.4) et impression (N26.6). Règles : ecrans.md, dans commun/ecrans-et-gestes (l. 30, 70-73, 80-87, 92-105).

## Boutons qui l’ouvrent

- « Ouvrir le menu (menu de côté selon le rôle) » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet, opérateurs de l’éditeur
- « Pages du serveur : page introuvable, erreur du serveur, trop de demandes, connexion perdue » (sans bouton) : tous
- « Imprimer une fiche ou une liste » (sans bouton) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la nomination | N26.3, N26.4 | Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`). | `affectations`, `autorisations_affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Garder | N26.3, N26.4 | Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`). | `affectations` | comptes-et-equipe.md:43, comptes-et-equipe.md:44 |
| Descendre | N26.3, N26.4 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | N26.3, N26.4 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | N26.3, N26.4 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |

### Sans effet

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
| N23.7 | `images-module-1d/images-module-23-N23.7-page-introuvable` | Page introuvable. |
| N26.1 | `images-module-26/N26.1-erreur-du-serveur-cabinet`, `images-module-26/N26.1-erreur-du-serveur-editeur`, `images-module-26/N26.1-erreur-du-serveur-etab`, `images-module-26/N26.1-erreur-du-serveur-hors-session`, `images-module-26/N26.1-erreur-du-serveur-societe` | Une erreur est survenue |
| N26.3 | `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet`, `images-module-26/N26.3-trop-de-demandes-etab`, `images-module-26/N26.3-trop-de-demandes-societe` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |
| N26.4 | `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue`, `images-module-26/N26.4-connexion-etablissement-perdue`, `images-module-26/N26.4-connexion-etablissement-revenue`, `images-module-26/N26.4-connexion-societe-perdue` | Accueil ; Votre société ; À faireiCalculé à l’affichage à partir de l’état des dossiers : une action faite disparaît de la liste.Chaque ligne d’éc ; Mes signatures ; Échéances à venir ; Activité réce… |
| N26.6 | `images-module-26/N26.6-impression-fiche-d-une-facture`, `images-module-26/N26.6-impression-liste-des-factures` | Facture FAC-MTR-2027-000391 ; Lignes ; TVA par taux ; Totaux et règlement ; Factures |

## Boutons qui ouvrent

- « i » (N26.3)
- « Tout 45 » (N26.3)
- « Urgent 9 » (N26.3)
- « En attente 22 » (N26.3)
- « Pour information 14 » (N26.3)
- « Tous 8 » (N26.3)
- « Liés 7 » (N26.3)
- « Liens terminés 1 » (N26.3)
- « En savoir plus : aujourd’hui » (N26.3)
- « En savoir plus : le chiffre d’affaires » (N26.3)

## Mène à

- `acces/connexion` : « Déconnexion », « P PILIQI », « Revenir à la page de connexion »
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
- `commun/menu-du-compte` : « Revenir au tableau de bord »
- `editeur/connexion` : « Revenir au tableau de bord »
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
- `societe/tableau-de-bord` : « Ouvrir l’administration de la société », « Revenir au tableau de bord »
- `societe/tva` : « Crédit de TVA de départ à vérifier », « Ouvrir »

## Tables

- Aucune à elle.

## Lot

- L06, L86

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
