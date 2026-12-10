---
paths:
  - "app/Filament/**/Widgets/**"
  - "**/*{TableauDeBord,Dashboard,Graphique,Widget,AFaire,ASurveiller,ChiffresCles,Vendeur}*"
  - "**/*{TableauDeBord,Dashboard,Graphique,Widget,AFaire,ASurveiller,ChiffresCles,Vendeur}*/**"
---
# Vendeurs et tableau de bord

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes y comptant comme celles de tout vendeur (décision du 08/12/2026).
  - Un vendeur ne voit et n'encaisse que ses factures, sauf autorisation « voir celles de toute l'équipe » ; son tableau de bord montre « Mes ventes ». Le chiffre d'affaires est net des avoirs, sans les débours, la taxe de séjour ni les dépôts de garantie, qui ne sont pas des ventes, en HT avec le TTC à côté, partout sauf dans le bloc « Aujourd'hui » d'un établissement, où les ventes du jour montrent le TTC en premier et le HT dessous.
  - Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
  - Le tableau de bord dit le rôle de la personne après « Bonjour », puis réunit, calculé à chaque affichage, tout ce qui reste en attente :
    - « À faire » : ce qu'elle peut faire elle-même, avec le bouton du geste ;
    - « À surveiller » : ce que son équipe doit faire, pour le propriétaire, les responsables de l'établissement et les administrateurs qui voient ces documents, avec « Voir » pour seul bouton ;
    - chaque ligne donne un nombre et une phrase claire, et mène d'un clic à la fiche quand il n'y a qu'un document, sinon à la liste filtrée qui montre exactement ces documents, avec la raison écrite sur chaque ligne ;
    - un brouillon (facture, devis, facture d'achat, avoir fournisseur, inventaire d'ouverture) y entre dès sa création, un devis envoyé 7 jours avant la fin de sa validité, un devis accepté aussitôt ;
    - ce qui se fera tout seul y est en gris ; tout se range par urgence puis par date, et rien ne se masque ;
    - « À faire » et « À surveiller » restent deux parties, avec toutes leurs entrées ; des filtres d'urgence, « Tout » par défaut, « Urgent », « En attente » et « Pour information », n'en montrent qu'une partie, sans appeler le serveur.
  - Le tableau de bord d'un établissement garde ses quatre chiffres clés et ses dix-neuf graphiques ; au-dessus s'ajoutent :
    - les raccourcis que permettent les droits de la personne (« Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat ») ;
    - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de factures ; l'encaissé du jour par mode, les dépôts de garantie reçus et rendus à part ; le panier moyen TTC ; l'état des caisses ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ;
    - le chiffre d'affaires, ou « Mes ventes », de la semaine, du mois et de l'année, avec l'écart avec la semaine ou le mois précédent arrêté au même jour (le 31 devenant le dernier jour d'un mois plus court) ;
    - les dernières ventes, pour qui voit les factures ;
    - le stock à surveiller (les produits suivis à leur seuil ou dessous), pour qui voit les achats.
  - Le tableau de bord est le seul endroit où se rassemble ce qui reste à faire, et aucun menu n'affiche de nombre ; une liste peut montrer, sur ses filtres rapides, combien de fiches chacun garde, et filtrer ce qui est déjà chargé n'appelle pas le serveur.
  - Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire, comme tout vendeur ; un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société n'en voient rien.
  - Les factures à encaisser y figurent avec leur nombre, leur restant dû, celles en retard et celles dont un paiement a été contre-passé, la retenue de garantie d'une facture de situation pas encore échue comptée à part, jamais en retard :
    - toutes celles de l'établissement pour le propriétaire, un responsable et un administrateur qui voit celles de toute l'équipe ;
    - pour tout compte qui peut encaisser, même sans pouvoir contre-passer, toutes les siennes, ou toutes avec « voir celles de toute l'équipe » ; de même pour un vendeur ou un observateur autorisé à contre-passer.
  - Dans l'espace d'administration, le propriétaire et chaque administrateur voient ces totaux établissement par établissement, sans nom de client, et ce qui reste à faire dans chaque établissement, en nombres par groupe.
  - Dans l'« À faire » de l'espace de la société, la carte « Achats à vérifier » montre au propriétaire et à l'administrateur de tous les établissements chaque paire de pièces du même fournisseur et du même numéro du fournisseur, dans sa forme compacte (voir « Achats et stock »), saisies dans deux établissements de la société, ou en facture d'achat et en charge ; PILIQI les cherche chaque nuit et à chaque validation ; chaque paire ne se montre qu'à qui voit ses deux pièces, jamais dans un établissement ; « C'est vérifié », inscrit au journal d'audit, retire un doublon voulu (décision de Claude du 10/12/2026).
  - Le tableau de bord montre aussi, à qui voit les avoirs de l'établissement, les avoirs non utilisés (bons d'avoir du client comptoir et crédits des clients) ; dans l'espace d'administration, leur nombre et leur montant établissement par établissement, sans nom de client ni numéro.

- Graphiques du tableau de bord : modèle « G1 + chiffres de G2 ».
  - En tête des graphiques, quatre chiffres clés du mois en cours :
    - CA HT net des avoirs et sa variation sur un an ;
    - achats HT nets, quand le tableau compte au moins un établissement qui a coché « Revente d'articles » ;
    - TVA à payer, pour le propriétaire et l'administrateur de tous les établissements seulement, toujours dite « estimation » et calculée depuis les documents (collectée moins déductible) ; sur une TVA qui compte toute la société, elle donne aussi la période, le report du crédit de TVA et ses pastilles (voir « Charges et TVA ») ; rien en franchise en base, au remboursement forfaitaire agricole, en activité exonérée de TVA, ni pour une vue qui ne compte que des établissements hors des territoires de la TVA (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon), qui n'entrent jamais dans la TVA à payer, pas même zéro, ni avant le choix du régime ;
    - restant dû des clients, avec sa part en retard.
  - Puis les filtres :
    - la période : 12 derniers mois par défaut, année civile en cours ou précédente, exercice en cours ou précédent ; quand l'exercice finit en décembre, le menu n'a pas de choix « Exercice » et dit « Année 2026 (exercice en cours) » et « Année 2025 (exercice précédent) », une préférence d'exercice se lisant comme l'année de la même période, et le chiffre d'affaires par an dit « (exercice) » dans sa légende ;
    - l'établissement : « Tous mes établissements » ou un seul, jamais dans le panneau d'un établissement ;
    - « Comparer avec l'année précédente » et le menu « Ajouter un graphique ».
  - Puis les cartes, deux colonnes sur grand écran, chacune avec son type, « Monter », « Descendre », sa croix, sa ligne grise et « Voir les chiffres » au centime, parmi dix-neuf graphiques : ventes, achats, TVA, marge brute des articles suivis au coût moyen rejoué du grand livre, chiffre d'affaires par an ou par exercice, par établissement, par taux, particuliers et professionnels, encaissements par mode, meilleurs produits, clients et fournisseurs, factures à encaisser par ancienneté, valeur du stock, nombre de ventes et panier moyen, avoirs, jours de la semaine, articles et services, écart des prix d'achat.
  - Le dix-neuvième, « Écart des prix d'achat », n'existe que pour les établissements qui ont coché « Revente d'articles » : il ne compte qu'eux, ne se propose que quand le tableau en compte au moins un et ne se montre qu'à qui voit les achats :
    - pour chaque produit de chaque établissement, il compare chaque achat validé au premier achat du mois, ou, sur les 12 mois, au premier achat de la période, en centimes entiers (le coût net de la ligne, remise et escompte déduits, arrondi une seule fois au centime), sans jamais mélanger les prix de deux établissements ;
    - son seul réglage retenu est l'affichage (un total par mois, ou un seul total pour les 12 mois), le mois choisi ne se retenant pas.
  - Les graphiques se montrent au propriétaire (espace de la société et panneau de chaque établissement), à l'administrateur et au responsable à qui il coche la case, jamais à un vendeur, à un observateur, à un compte d'un cabinet ni à l'expert-comptable déclaré, qui ne voient pas non plus les chiffres clés de leur client (voir « Cabinets d'expertise comptable ») ; un graphique ne compte que les établissements où la personne voit tous ses documents, une phrase grise dit les autres sans les nommer.
  - Le graphique de la TVA, comme son chiffre clé, ne se montre qu'au propriétaire et à l'administrateur de tous les établissements ; sa TVA est celle que donne `TvaDeLaPeriode` (voir « TVA exigible et régimes de TVA ») : les livraisons de biens au mois de leur livraison, les services au mois de leurs encaissements, sauf sous l'option pour les débits, une période déclarée au montant de sa CA3 déposée.
  - Les montants sont ceux des documents émis ou validés, en centimes, chaque opération dans le jour, le mois et l'année de son établissement ; les graphiques et les chiffres clés les lisent dans les tables de totaux, pour la seule période affichée, jamais en relisant tous les documents (voir « Développement », « Vitesse »).
  - À l'ouverture, le navigateur reçoit en une seule lecture les totaux de tout ce que les graphiques proposent sans changer d'écran : chaque graphique qu'on peut ajouter, chaque période du menu, la comparaison avec l'année précédente, chaque établissement du filtre et le détail d'une barre ; cliquer sur une barre, changer le type, la période, l'établissement ou la comparaison, « Voir les chiffres », monter, descendre, retirer ou ajouter une carte se fait dans le navigateur, sans appel au serveur ; les préférences retenues s'enregistrent en arrière-plan, sans que l'écran les attende (décision de l'éditeur du 09/12/2026).
  - Les graphiques affichés, leur ordre, leur type et les filtres se retiennent en base, par compte et par écran (espace de la société, panneau des établissements), dans la société du compte ; une valeur inconnue est refusée, ou reprend le défaut quand elle se lit en base.
