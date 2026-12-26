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

- « Tableau de bord » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : tout compte de l’établissement ; chacun n’y voit que ce que ses autorisations ouvrent (« Vendeurs et tableau de bord »).
- « Mes établissements (menu du compte) » (entrée de menu) : Comptes de l’espace de la société (propriétaire, administrateurs), chacun pour les seuls établissements de sa portée ; la session passe dans le panneau de l’établissement choisi

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Anonymiser les fiches cochées | N4.6 | Confirmé, remplace l’identité de chaque fiche cochée par des valeurs neutres, sans la supprimer. | `clients` | CAT33, CAT34 |
| Garder | N4.6 | Garde les fiches cochées : chacune compte comme modifiée et ne revient que 3 ans plus tard. | `clients` | CAT33 |
| Type du graphique | E11.1, E11.2 | Montre le graphique en barres ou en lignes et retient ce choix. | `users` | TDB88 |
| Descendre | E11.1 | Descend une carte de graphique et garde le choix du compte. | `users` | TDB79 |
| Monter | E11.1 | Monte une carte de graphique et garde le choix du compte. | `users` | TDB79 |
| Retirer | E11.1 | Retire une carte de graphique du tableau de bord du compte. | `users` | TDB79 |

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

## Tâches

- `reprises_totaux` : écrite par le contrôle de chaque nuit quand un total de l’établissement s’écarte de ses documents (`VIT19`).
- `reprises_totaux_societe` : écrite de même pour un total de la société (`VIT19`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11b | `images-module-1d/images-module-24-C11b-etablissement-au-forfait-seul` | Atelier Lemoine · Lyon 3e ; À faire |
| C21b.1 | `images-module-22/C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser` | Tableau de bord ; Bonjour H. Perrin ; Aujourd’hui ; Chiffre d’affaires ; À faire ; Dernières ventes ; Factures à encaisser ; Stock à surveiller |
| E11.1 | `images-module-1d/images-module-11-E11.1-ajouter-un-graphique`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-d-un-etablissement`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-de-lyon`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-du-proprietaire`, `images-module-1d/images-module-11-E11.1-tableau-de-bord-graphiques`, `images-module-1d/images-module-11-E11.1-graphiques-par-trimestre`, `images-module-1d/images-module-11-E11.1-graphiques-par-annee`, `images-module-1d/images-module-11-E11.1-graphiques-ecart-et-tendance`, `images-module-1d/images-module-11-E11.1-graphiques-detail-d-un-mois` | Tableau de bord ; Bonjour S. Haddad ; Aujourd’hui ; Chiffre d’affaires ; À faire ; À surveiller ; Dernières ventes ; Factures à encaisser |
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

### Vendeurs et tableau de bord

- [TDB68] Graphiques du tableau de bord : modèle « G1 + chiffres de G2 ».
  - [TDB69] En tête des graphiques, quatre chiffres clés du mois en cours :
    - [TDB70] CA HT net des avoirs et sa variation sur un an ;
    - [TDB71] achats HT nets, quand le tableau compte au moins un établissement qui a coché « Revente d'articles » ;
    - [TDB72] TVA à payer, pour le propriétaire et l'administrateur de tous les établissements seulement, toujours dite « estimation » et calculée depuis les documents (collectée moins déductible) ; la carte ne montre que son titre (« TVA à payer », ou « Crédit de TVA » quand la période en laisse un), le montant et « [période] · estimation », et sa bulle « i », sans appel au serveur, donne le calcul : collectée − déductible = TVA de la période, puis, sur une TVA qui compte toute la société, − crédit reporté = à payer, avec « Crédit de départ : à indiquer » ou « à vérifier » tant qu'il l'est, enfin l'estimation avec les charges à valider (voir « Charges et TVA » et « Prorata et crédit de TVA ») (décision de l'éditeur ; contenu de la bulle : décision de Claude) ; rien en franchise en base, au remboursement forfaitaire agricole, en activité exonérée de TVA, ni pour une vue qui ne compte que des établissements hors des territoires de la TVA (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon), qui n'entrent jamais dans la TVA à payer, pas même zéro, ni avant le choix du régime ;
    - [TDB73] restant dû des clients, avec sa part en retard.
  - [TDB74] Puis les filtres :
    - [TDB75] la période : 12 derniers mois par défaut, année civile en cours ou précédente, exercice en cours ou précédent ; quand l'exercice finit en décembre, le menu n'a pas de choix « Exercice » et dit « Année 2026 (exercice en cours) » et « Année 2025 (exercice précédent) », une préférence d'exercice se lisant comme l'année de la même période, et le chiffre d'affaires par an dit « (exercice) » dans sa légende ;
      - [TDB76] l'exercice en cours ou précédent se borne par la date de fin de l'exercice en cours que garde la société (voir « Caisse et clôtures », « Exercice »), jamais par le seul mois (décision de Claude) ;
    - [TDB92] « Découper par » : mois par défaut, trimestre, ou année ; par année, une barre pour chacune des dix dernières années, sans les années vides d'avant la première donnée, une année vide au milieu restant à 0 ; quand l'exercice ne finit pas en décembre, les trimestres et les années sont ceux de l'exercice (décision de l'éditeur) ; par année, « Période », « Comparer avec l'année précédente » et le cumul se grisent (décision de Claude) ;
    - [TDB93] « Cumul depuis le début de l'année », ou de l'exercice : chaque point ajoute les précédents, l'année précédente cumulée en pointillés quand on compare (décision de l'éditeur) ;
    - [TDB77] l'établissement : « Tous mes établissements » ou un seul, jamais dans le panneau d'un établissement ;
    - [TDB78] « Comparer avec l'année précédente » et le menu « Ajouter un graphique ».
  - [TDB79] Puis les cartes, deux colonnes sur grand écran, chacune avec son type, « Monter », « Descendre », sa croix, sa ligne grise et « Voir les chiffres » au centime, parmi vingt graphiques : ventes, ventes par vendeur, achats, TVA, marge brute des articles suivis au coût de sortie que chaque mouvement du grand livre a gardé (lu dans `totaux_ventes_jour`), chiffre d'affaires par an ou par exercice, par établissement, par taux, particuliers et professionnels, encaissements par mode, meilleurs produits, clients et fournisseurs, factures à encaisser par ancienneté, valeur du stock, nombre de ventes et panier moyen, avoirs, jours de la semaine, articles et services, écart des prix d'achat (décision de Claude, option recommandée).
    - [TDB94] Le menu du type d'une carte par période offre aussi « Écart en % sur un an », une barre par période, verte au-dessus de 0, rouge en dessous, « – » quand l'année précédente vaut 0, et « Ajouter la tendance », une ligne par-dessus les barres : moyenne de la période et des deux précédentes, en centimes, sans point pour les deux premières ni pour la période en cours (décision de l'éditeur ; période en cours laissée hors de la tendance : décision de Claude).
    - [TDB95] « Ventes par vendeur » : barres couchées, chiffre d'affaires HT net des avoirs de chaque vendeur sur la période, lu dans `totaux_ventes_jour`, avec son nom (décision de l'éditeur).
    - [TDB96] Cliquer sur une barre d'un graphique par période montre son détail dans la même carte : une année ou un trimestre par mois, un mois par jours, « Revenir » ramenant au graphique ; cliquer sur un jour ouvre la liste des documents de ce jour, à qui peut les voir (décision de l'éditeur). Les jours se montrent pour les mois de l'année en cours et de la précédente (décision de Claude).
    - [TDB97] Cartes ouvertes au départ, tant que le compte n'a rien choisi : ventes et achats, TVA à payer, chiffre d'affaires par mois, factures à encaisser par ancienneté et, avec plusieurs établissements comptés, chiffre d'affaires par établissement, chacune à qui peut la voir ; dans la démonstration, toutes les cartes permises au compte (décision de l'éditeur).
    - [TDB80] La marge brute d'une ligne sur la marge est son chiffre d'affaires (TTC moins la TVA de sa marge) moins le prix d'achat de l'objet, négative quand la marge l'est (voir « Prix et TVA des ventes », « TVA sur la marge ») (décision de Claude).
  - [TDB81] « Écart des prix d'achat » n'existe que pour les établissements qui ont coché « Revente d'articles » : il ne compte qu'eux, ne se propose que quand le tableau en compte au moins un et ne se montre qu'à qui voit les achats :
    - [TDB82] pour chaque produit de chaque établissement, il compare chaque achat validé au premier achat du mois, ou, sur les 12 mois, au premier achat de la période, en centimes entiers (le coût net de la ligne, remise et escompte déduits, arrondi une seule fois au centime), sans jamais mélanger les prix de deux établissements ;
    - [TDB83] son seul réglage retenu est l'affichage (un total par mois, ou un seul total pour les 12 mois), le mois choisi ne se retenant pas.
  - [TDB84] Avec la fonction « Chiffres clés » (voir « Abonnements, forfait et fonctions »), les graphiques se montrent au propriétaire (espace de la société et panneau de chaque établissement), à l'administrateur et au responsable à qui le propriétaire coche « Tableau de bord : voir les graphiques » (voir « Comptes et équipe »), jamais à un vendeur, à un observateur, à un compte d'un cabinet ni à l'expert-comptable déclaré, qui ne voient pas non plus les chiffres clés de leur client (voir « Cabinets d'expertise comptable ») ; un graphique ne compte que les établissements où la personne voit tous ses documents, une phrase grise dit les autres sans les nommer (décision de Claude, option recommandée).
  - [TDB85] Le graphique de la TVA, comme son chiffre clé, ne se montre qu'au propriétaire et à l'administrateur de tous les établissements ; sa TVA est celle que donne `TvaDeLaPeriode` (voir « TVA exigible et régimes de TVA ») : les livraisons de biens au mois de leur livraison, les services au mois de leurs encaissements, sauf sous l'option pour les débits, une période déclarée au montant de sa CA3 déposée.
  - [TDB86] Les montants sont ceux des documents émis ou validés, en centimes, chaque opération dans le jour, le mois et l'année de son établissement ; les graphiques et les chiffres clés les lisent dans les tables de totaux, jamais en relisant tous les documents (voir « Vitesse et tables de totaux »).
  - [TDB87] À l'ouverture, le navigateur reçoit en une seule lecture les totaux de tout ce que les graphiques proposent sans changer d'écran : chaque graphique qu'on peut ajouter, chaque période et chaque découpage du menu, le cumul, la comparaison avec l'année précédente, chaque établissement du filtre et le détail d'une barre ; cliquer sur une barre, changer le type, la période, le découpage, le cumul, la tendance, l'établissement ou la comparaison, « Voir les chiffres », monter, descendre, retirer ou ajouter une carte se fait dans le navigateur, sans appel au serveur (décision de l'éditeur) ; les meilleurs produits, clients et fournisseurs arrivent déjà classés, pour chaque période du menu et chaque choix du filtre, jamais avec les totaux de tous les autres (décision de Claude) ; les préférences retenues s'enregistrent en arrière-plan, sans que l'écran les attende. Les dix années se lisent dans une seconde lecture, une fois l'écran affiché, qui ne le retarde pas (décision de Claude).
  - [TDB88] Les graphiques affichés, leur ordre, leur type et les filtres se retiennent en base, par compte et par écran (espace de la société, panneau des établissements), dans la société du compte ; une valeur inconnue est refusée, ou reprend le défaut quand elle se lit en base.
  - [TDB89] Rapports exportables : aucun ; « Voir les chiffres » de chaque graphique se lit à l'écran, sans export CSV ni XLSX ni bouton d'export, et aucun rapport ne se construit à la demande ; les éditions et les listes gardent leurs exports (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Exports »).

### Lois à relire avant leur lot · [LOI93] L29 · Tableau de bord de l'établissement

- [LOI95] **S086** · CGI, art. 1727 et 1728 : intérêt de retard de 0,20 % par mois et majoration de 10 %. Règles : « Vendeurs et tableau de bord », « au réel normal, qui y voit » ; « TVA exigible et régimes de TVA », « Pour une TVA due, le message ». Aussi L35.
- [LOI96] **S281** · Code de commerce, L. 123-12 : inventaire au moins une fois tous les douze mois. Règle : « Vendeurs et tableau de bord », « l'inventaire onze mois après ».
