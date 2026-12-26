---
paths:
  - "app/Domain/TableauDeBord/**"
  - "app/Filament/App/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Policies/*{TableauDeBord,Widget,AFaire}*"
  - "tests/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Filament/App/**/Widgets/**"
  - "app/Domain/Facturation/**/*ChiffreDAffaires*"
  - "**/*{TableDeTotaux,RegistreDesTotaux,VerifierTotaux,CompteursDesListes}*"
  - "database/migrations/*_create_reprises_totaux_table.php"
  - "database/migrations/*_create_reprises_totaux_societe_table.php"
---

# Tableau de bord de l’établissement

Page d’accueil du panneau de l’établissement (route `/app/{uuid}`) : tuiles, « À faire », graphiques et chiffres lus dans les tables de totaux, vue d’un vendeur limitée à ses propres ventes (« Mes ventes »). Elle lit les tables de totaux et n’en tient aucune : chacune est à la partie qui porte le lot de son premier écrivain (ventes, ventes par taux, produits et clients à etablissement/factures ; encaissements et factures à encaisser à etablissement/paiements ; achats à etablissement/factures-d-achat ; stock à etablissement/produits).

## Boutons qui l’ouvrent

- « Tableau de bord » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : tout compte de l’établissement ; chacun n’y voit que ce que ses autorisations ouvrent (`tableau-de-bord.md`).
- « Mes établissements (menu du compte) » (entrée de menu) : Comptes de l’espace de la société (propriétaire, administrateurs), chacun pour les seuls établissements de sa portée ; la session passe dans le panneau de l’établissement choisi

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Anonymiser les fiches cochées | N4.6 | Confirmé, remplace l’identité de chaque fiche cochée par des valeurs neutres, sans la supprimer. | `clients` | catalogue.md:33, catalogue.md:34 |
| Type du graphique | E11.1, E11.2 | Montre le graphique en barres ou en lignes et retient ce choix. | `users` | tableau-de-bord.md:88 |
| Descendre | E11.1 | Descend une carte de graphique et garde le choix du compte. | `users` | tableau-de-bord.md:79 |
| Monter | E11.1 | Monte une carte de graphique et garde le choix du compte. | `users` | tableau-de-bord.md:79 |
| Retirer | E11.1 | Retire une carte de graphique du tableau de bord du compte. | `users` | tableau-de-bord.md:79 |

### Sans effet

- Ouvrir la caisse
- Reprendre l’inventaire
- Émettre
- Facturer
- Valider
- Reprendre
- Relancer
- Fermer ma caisse
- Compter
- Noter
- Répondre
- Garder

## Tâches

- `reprises_totaux` : écrite par le contrôle de chaque nuit quand un total de l’établissement s’écarte de ses documents (`vitesse-et-tables-de-totaux.md:19`).
- `reprises_totaux_societe` : écrite de même pour un total de la société (`vitesse-et-tables-de-totaux.md:19`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11b | `images-module-1d/images-module-24-C11b-etablissement-au-forfait-seul` | Atelier Lemoine · Lyon 3e ; À faire |
| C21b.1 | `images-module-22/C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E11.1 | `images-module-1d/images-module-11-E11.1-ajouter-un-graphique`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-d-un-etablissement`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-de-lyon`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-du-proprietaire`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-graphiques` | Tableau de bord ; Bonjour S. Haddad ; Aujourd’hui ; Chiffre d’affaires ; À faire ; À surveiller ; Dernières ventes ; Factures à encaisser |
| E11.2 | `images-module-1d/images-module-11-E11.2-tableau-de-bord-d-un-vendeur` | Tableau de bord ; Bonjour T. Girard ; Aujourd’hui ; Mes ventes ; À faire ; À surveiller ; Mes dernières ventes |
| E12.6 | `images-module-1d/images-module-12-E12.6-a-faire-depots` | Tableau de bord ; Bonjour J. Masson ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E15.6 | `images-module-1d/images-module-15-E15.6-001-a-faire-question-du-comptable` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E19.5 | `images-module-1d/images-module-19-E19.5-a-faire`, `images-module-1d/images-module-19-E19.5-a-faire-inventaire-douze-mois`, `images-module-1d/images-module-19-E19.5-a-faire-inventaire-onze-mois` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; Stock à surveiller ; À faire ; Dernières ventes ; Factures à encaisser |
| E23.9 | `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire`, `images-module-1d/images-module-23-E23.9-a-faire-etablissement-responsable` | Tableau de bord ; Bonjour S. Haddad ; Aujourd’hui ; Chiffre d’affaires ; À faire ; À surveiller ; Dernières ventes ; Factures à encaisser |
| E3.8 | `images-module-1d/images-module-03-E3.8-tableau-de-bord-etablissement-regime-non-choisi` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E4.1 | `images-module-1d/images-module-04-E4.1-a-faire-fiches-a-anonymiser` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E5.11 | `images-module-1d/images-module-05-E5.11-tableau-de-bord-stock-a-surveiller` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; Stock à surveiller ; À faire ; Dernières ventes ; Factures à encaisser |
| E7.9 | `images-module-1d/images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu`, `images-module-1d/images-module-07-E7.9-tableau-de-bord-a-faire` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E8.10 | `images-module-1d/images-module-08-E8.10-tableau-de-bord-chantiers`, `images-module-1d/images-module-08-E8.10-tableau-de-bord-hebergement`, `images-module-1d/images-module-08-E8.10-tableau-de-bord-location` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Retenues à encaisser ; Factures à encaisser |
| E9.8 | `images-module-1d/images-module-09-E9.8-a-faire-de-l-etablissement` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| F11.1 | `images-module-11/F11.1-deconnexion-hors-des-raccourcis-lyon`, `images-module-11/F11.1-deconnexion-hors-des-raccourcis-montreuil`, `images-module-11/F11.1-deconnexion-hors-des-raccourcis-vendeur` | Tableau de bord ; Bonjour M. Joseph ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| F11.10 | `images-module-11/F11.10-sans-vue-du-cabinet-dans-un-etablissement` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| F11.2 | `images-module-11/F11.2-a-faire-et-a-surveiller-montreuil`, `images-module-11/F11.2-a-faire-et-a-surveiller-vendeur` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; À surveiller ; Dernières ventes ; Factures à encaisser |
| F11.3 | `images-module-11/F11.3-chiffres-lus-des-totaux-du-jour` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| F12.14 | `images-module-12/F12.14-menu-etablissement` | Tableau de bord ; Bonjour M. Joseph ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N15.5 | `images-module-15/N15.5-questions-de-votre-comptable` | Questions de votre comptable |
| N26.1 | `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses` | Tableau de bord ; Bonjour Claire D. ; Aujourd’hui ; Chiffre d’affaires ; À faire |
| N4.6 | `images-module-04/N4.6-fiches-a-anonymiser`, `images-module-04/N4.6-fiches-a-anonymiser-vide` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| N6.15 | `images-module-06/N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` | Tableau de bord ; Bonjour Y. Bernard ; Aujourd’hui ; Chiffre d’affaires ; À faire ; À surveiller ; Dernières ventes ; Factures à encaisser |
| N7.5 | `images-module-07/N7.5-preuves-et-visas-a-suivre`, `images-module-07/N7.5-preuves-et-visas-a-suivre-lecture-seule`, `images-module-07/N7.5-preuves-et-visas-a-suivre-rien-a-suivre`, `images-module-07/N7.5-tableau-bord-etablissement-vu-observateur-etabli`, `images-module-07/N7.5-tableau-bord-vu-observateur-etablissement-c-more` | Preuves et visas à suivre ; Preuves à fournir ; Déclarations de l’acquéreur attendues ; Bordereaux en attente du visa ; Ventes à régulariser ; Tableau de bord ; Bonjour C. Morel ; Aujourd’hui |
| N9.8 | `images-module-09-exemples/N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` | Tableau de bord ; Bonjour S. Haddad ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Retenues à encaisser ; Factures à encaisser |
| WC1 | `images-module-1d/images-module-26-WC1-etablissement-du-cabinet-vu-par-un-membre-qui-facture` | Factures |

## Boutons qui ouvrent

- « En savoir plus : aujourd’hui » (C21b.1)
- « En savoir plus : le chiffre d’affaires » (C21b.1)
- « Tout 9 » (C21b.1)
- « Urgent 1 » (C21b.1)
- « En attente 5 » (C21b.1)
- « Pour information 3 » (C21b.1)
- « Ouvrir la fiche » (C21b.1) : N4.6 · Fiches à anonymiser · fenêtre de l’« À faire »
- « Voir les chiffres » (E11.1)
- « Tout 4 » (E11.2)
- « En attente 3 » (E11.2)
- « Pour information 1 » (E11.2)
- « Tout 11 » (E12.6)
- « En attente 7 » (E12.6)
- « Tout 10 » (E15.6)
- « En attente 6 » (E15.6)
- « Produits en stock bas » (E15.6) : E5.11 · Tableau de bord
- « Tout 12 » (E19.5)
- « En attente 8 » (E19.5)
- « Urgent 2 » (E23.9)
- « Tout 13 » (E9.8)
- « Urgent 3 » (E9.8)
- « Tout 3 » (N26.1)
- « En attente 1 » (N26.1)
- « Tout cocher » (N4.6)
- « Factures 7 7 factures affichées » (WC1)
- « À émettre 1 1 brouillon pas encore émis » (WC1)
- « À encaisser 6 516,00 € 7 factures ouvertes » (WC1)
- « En retard 936,00 € 1 facture échue » (WC1)
- « Colonnes » (WC1)
- « Numéro ↕ » (WC1)
- « Client ↕ » (WC1)
- « Statut ↕ » (WC1)
- « TTC ↕ » (WC1)
- « Reste dû ↕ » (WC1)
- « Échéance ↕ » (WC1)
- « Créée par ↕ » (WC1)
- « 1 » (WC1)

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/attestations-d-assurance` : « Voir »
- `etablissement/avoirs` : « Voir », « Voir les avoirs »
- `etablissement/caisse` : « Caisse », « TK-LYO-2027-008065 », « TK-MTR-2027-008192 », « TK-NTE-2027-008139 », « TK-VIN-2027-006979 »
- `etablissement/contrats-de-location` : « Voir »
- `etablissement/devis` : « Facturer », « Nouveau devis », « Relancer », « Voir »
- `etablissement/factures` : « FAC-LYO-2027-000385 », « FAC-MTR-2027-000391 », « FAC-NTE-2027-000401 », « FAC-RRN-2027-000391 », « Facturer », « Noter », « Nouvelle facture », « Reprendre » …
- `etablissement/factures-d-achat` : « Facture d’achat », « Répondre », « Valider », « Voir »
- `etablissement/les-caisses` : « Fermer ma caisse », « Les caisses », « Ma caisse », « Voir »
- `etablissement/livre-de-police` : « Voir »
- `etablissement/paiement-en-ligne` : « Toutes les factures »
- `etablissement/produits` : « Carte microSD 128 Go », « Compter », « Fleur de sel 125 g », « Huile d’olive vierge extra 50 cl », « Produits en stock bas », « Tablette de chocolat noir 70 % », « Thé vert 100 g », « Voir »
- `etablissement/retenues-a-encaisser` : « Voir les retenues »
- `etablissement/taxe-de-sejour` : « Voir »
- `societe/donnees-personnelles` : « Ouvrir la demande »
- `societe/stock-et-occasions` : « Voir »
- `societe/tableau-de-bord` : « Voir les chiffres »

## Tables

- `reprises_totaux` : écart trouvé par le contrôle de la nuit dans un total de l'établissement, et sa reprise, que dit pendant 30 jours la page qui montre ce total.
- `reprises_totaux_societe` : écart trouvé par le contrôle de la nuit dans un total de la société, et sa reprise, que dit pendant 30 jours la page qui montre ce total.

## Lot

- L29, L91, L92

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/a-faire`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/isolation-espace-de-la-societe`

## Règles

<!-- RÈGLES -->
lois-a-relire.md:93
lois-a-relire.md:95
lois-a-relire.md:96
tableau-de-bord.md:68
tableau-de-bord.md:69
tableau-de-bord.md:70
tableau-de-bord.md:71
tableau-de-bord.md:72
tableau-de-bord.md:73
tableau-de-bord.md:74
tableau-de-bord.md:75
tableau-de-bord.md:76
tableau-de-bord.md:77
tableau-de-bord.md:78
tableau-de-bord.md:79
tableau-de-bord.md:80
tableau-de-bord.md:81
tableau-de-bord.md:82
tableau-de-bord.md:83
tableau-de-bord.md:84
tableau-de-bord.md:85
tableau-de-bord.md:86
tableau-de-bord.md:87
tableau-de-bord.md:88
tableau-de-bord.md:89
