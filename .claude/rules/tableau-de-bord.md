---
paths:
  - "app/Filament/**/Widgets/**"
  - "**/*{TableauDeBord,Dashboard,Graphique,Widget,AFaire,ASurveiller,ChiffresCles,Vendeur}*"
  - "**/*{TableauDeBord,Dashboard,Graphique,Widget,AFaire,ASurveiller,ChiffresCles,Vendeur}*/**"
---
# Vendeurs et tableau de bord

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Vendeurs : les ventes sont faites par les responsables et les vendeurs, et par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, jamais par le propriétaire.
  - Un vendeur ne voit et n'encaisse que ses factures, sauf autorisation « voir celles de toute l'équipe » ; son tableau de bord montre « Mes ventes ». Le chiffre d'affaires est net des avoirs, en HT avec le TTC à côté.
  - Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
  - Le tableau de bord dit le rôle de la personne après « Bonjour », puis réunit, calculé à chaque affichage, tout ce qui reste en attente :
    - « À faire » : ce qu'elle peut faire elle-même, avec le bouton du geste ;
    - « À surveiller » : ce que son équipe doit faire, pour le propriétaire, les responsables de l'établissement et les administrateurs qui voient ces documents, avec « Voir » pour seul bouton ;
    - chaque ligne donne un nombre et une phrase claire, et mène d'un clic à la fiche quand il n'y a qu'un document, sinon à la liste filtrée qui montre exactement ces documents, avec la raison écrite sur chaque ligne ;
    - un brouillon (facture, devis, facture d'achat, avoir fournisseur, inventaire d'ouverture) y entre dès sa création, un devis envoyé 7 jours avant la fin de sa validité, un devis accepté aussitôt ;
    - ce qui se fera tout seul y est en gris ; tout se range par urgence puis par date, et rien ne se masque.
  - Le tableau de bord est le seul endroit où se voit ce qui reste à faire : aucun menu n'affiche de nombre, et les listes n'ont pas d'onglets avec des nombres.
  - Le propriétaire, qui ne vend pas, n'y a les ventes et les encaissements qu'à surveiller ; un compte d'un cabinet lié et un expert-comptable de la société n'en voient rien.
  - Les factures à encaisser y figurent avec leur nombre, leur restant dû, celles en retard et celles dont un paiement a été contre-passé :
    - toutes celles de l'établissement pour le propriétaire, un responsable et un administrateur qui voit celles de toute l'équipe ;
    - pour tout compte qui peut encaisser, même sans pouvoir contre-passer, toutes les siennes, ou toutes avec « voir celles de toute l'équipe » ; de même pour un vendeur ou un observateur autorisé à contre-passer.
  - Dans l'espace d'administration, le propriétaire et chaque administrateur voient ces totaux établissement par établissement, sans nom de client, et ce qui reste à faire dans chaque établissement, en nombres par groupe.
  - Le tableau de bord montre aussi, à qui voit les avoirs de l'établissement, les avoirs non utilisés (bons d'avoir du client comptoir et crédits des clients) ; dans l'espace d'administration, leur nombre et leur montant établissement par établissement, sans nom de client ni numéro.

- Graphiques du tableau de bord : modèle « G1 + chiffres de G2 ».
  - En haut, quatre chiffres clés du mois en cours :
    - CA HT net des avoirs et sa variation sur un an ;
    - achats HT nets, dans une société qui a des articles ;
    - TVA à payer, toujours dite « estimation » et calculée depuis les documents (collectée moins déductible) ; sur une TVA qui compte toute la société, elle donne aussi la période, le report du crédit de TVA et ses pastilles (voir « Charges et TVA ») ; rien en franchise en base, pas même zéro, ni avant le choix du régime ;
    - restant dû des clients, avec sa part en retard.
  - Puis les filtres :
    - la période : 12 derniers mois par défaut, année civile en cours ou précédente, exercice en cours ou précédent ; quand l'exercice finit en décembre, le menu n'a pas de choix « Exercice » et dit « Année 2026 (exercice en cours) » et « Année 2025 (exercice précédent) », une préférence d'exercice se lisant comme l'année de la même période, et le chiffre d'affaires par an dit « (exercice) » dans sa légende ;
    - l'établissement : « Tous mes établissements » ou un seul, jamais dans le panneau d'un établissement ;
    - « Comparer avec l'année précédente » et le menu « Ajouter un graphique ».
  - Puis les cartes, deux colonnes sur grand écran, chacune avec son type, « Monter », « Descendre », sa croix, sa ligne grise et « Voir les chiffres » au centime, parmi dix-neuf graphiques : ventes, achats, TVA, marge brute des articles suivis au coût moyen rejoué du grand livre, chiffre d'affaires par an ou par exercice, par établissement, par taux, particuliers et professionnels, encaissements par mode, meilleurs produits, clients et fournisseurs, factures à encaisser par ancienneté, valeur du stock, nombre de ventes et panier moyen, avoirs, jours de la semaine, articles et services, écart des prix d'achat.
  - Le dix-neuvième, « Écart des prix d'achat », n'existe que dans une société « Commerce ou atelier » et ne se montre qu'à qui voit les achats :
    - pour chaque produit de chaque établissement, il compare chaque achat validé au premier achat du mois, ou, sur les 12 mois, au premier achat de la période, en centimes entiers (le coût net de la ligne, remise et escompte déduits, arrondi une seule fois au centime), sans jamais mélanger les prix de deux établissements ;
    - son seul réglage retenu est l'affichage (un total par mois, ou un seul total pour les 12 mois), le mois choisi ne se retenant pas.
  - Les graphiques se montrent au propriétaire (espace de la société et panneau de chaque établissement), à l'administrateur et au responsable à qui il coche la case, jamais à un vendeur, à un observateur, à un compte d'un cabinet ni à l'expert-comptable déclaré ; un graphique ne compte que les établissements où la personne voit tous ses documents, une phrase grise dit les autres sans les nommer.
  - Les montants sont ceux des documents émis ou validés, additionnés en centimes dans le code, chaque opération dans le jour, le mois et l'année de son établissement.
  - Les graphiques affichés, leur ordre, leur type et les filtres se retiennent en base, par compte et par écran (espace de la société, panneau des établissements), dans la société du compte ; une valeur inconnue est refusée, ou reprend le défaut quand elle se lit en base.
