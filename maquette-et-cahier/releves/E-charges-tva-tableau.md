# E · Charges, TVA, crédit de TVA, finances, tableau de bord

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Relevé des écarts entre les règles actuelles de PILIQI et la maquette « Version 31 » avec son cahier des charges.

Sources comparées :
- règles : `.claude/rules/charges-et-tva.md`, `.claude/rules/tableau-de-bord.md`, les rappels de `CLAUDE.md`, les étapes 5 et 6 de `.claude/feuille-de-route.md`, et quelques lignes de `societe-et-magasins.md`, `cabinets.md`, `comptes-et-equipe.md`, `facture-electronique.md` ;
- référence : `maquette-et-cahier/` (`cahier/*.md`, `README.md`, `ETAT.md`, `COMPTES.md`, `maquette/demo/app-*.js`).

Repères :
- « recopié » : écran du haut des menus, censé reprendre PILIQI ; un écart y est souvent une erreur de la maquette.
- « proposé » : écran neuf, sous « Proposé ».
- La page TVA révisée (#62, point 4 d'`ETAT.md`) n'est pas décidée : les points qui en dépendent restent des questions.
- Les numéros de ligne sont ceux du jour du relevé.

Le « refait, sans rien retirer » du tableau de bord (`ETAT.md` l.34) ne tient pas : le panneau du magasin perd les chiffres clés et les graphiques (FIN-01), des entrées de l'« À faire » (FIN-06) et les factures à encaisser du vendeur (FIN-07). Côté cabinet, les graphiques du client (FIN-03) et la page de l'expert-comptable déclaré (FIN-04) disparaissent aussi.

---

## Tableau de bord, graphiques, « À faire »

### FIN-01 · Le panneau du magasin perd les chiffres clés et les dix-neuf graphiques
- Règle actuelle : `tableau-de-bord.md` l.30-31 — « Graphiques du tableau de bord : modèle « G1 + chiffres de G2 ». » puis « En haut, quatre chiffres clés du mois en cours : » ; l.40 — « parmi dix-neuf graphiques » ; l.44 — « Les graphiques se montrent au propriétaire (espace de la société et panneau de chaque magasin) ». `feuille-de-route.md` étape 6 — « Fait par le lot GRAPH : les chiffres clés et les dix-neuf graphiques du tableau de bord ».
- Maquette / cahier : `ETAT.md` l.34 — « Il est refait, sans rien retirer. » ; `app-dash.js` l.3 — « Rien n'est retiré de l'écran d'avant » ; mais `app-dash.js` l.102 — `if (D.graph) h += graphiquesDuMagasin(d, g);` : un seul graphique, « Chiffre d’affaires HT par mois » (l.160), avec un choix Barres ou Lignes. Ni les quatre chiffres clés, ni les filtres, ni « Ajouter un graphique ». La grille des dix-neuf (`grilleDesGraphiques`, `app-real3.js` l.257) n'existe que dans l'espace de la société. Écran recopié.
- Nature : Fonction de PILIQI retirée (très probablement un écart de la maquette, qui dit ne rien retirer).
- Proposition : garder la règle. Le panneau du magasin garde les quatre chiffres clés et la grille des dix-neuf graphiques. Les nouveautés de la maquette (« Aujourd'hui », raccourcis, dernières ventes, stock à surveiller) s'ajoutent au-dessus. La maquette se corrige.

### FIN-02 · La case « Tableau de bord : voir les graphiques » n'est pas lue
- Règle actuelle : `tableau-de-bord.md` l.44 — « à l'administrateur et au responsable à qui il coche la case » ; `comptes-et-equipe.md` l.59 — « « Tableau de bord : voir les graphiques », autorisation de la famille « commune » du référentiel : jamais précochée ; seul le propriétaire la coche ».
- Maquette / cahier : `README.md` l.132 — « Les graphiques ne s'affichent que pour le propriétaire, ou pour un administrateur ou un responsable autorisé. » La case existe (`app-auts.js` l.80). Mais le code l'ignore :
  - `app-real3.js` l.221 — `return sc.role === 'prop' || (sc.role === 'admin');` (espace de la société) ;
  - `app-mag.js` l.180 — `graph: prop || role === 'admin'` (panneau du magasin) ;
  - le commentaire de `app-dash.js` dit pourtant « le graphique (propriétaire, administrateur, ou responsable dont la case est cochée) ».
  - Effet : l'administrateur de tous les magasins voit les graphiques sans case ; le responsable et l'administrateur d'une partie des magasins ne les voient jamais.
- Nature : Écart probable de la maquette (son README et son code se contredisent).
- Proposition : garder la règle. La case décide pour l'administrateur et le responsable ; le propriétaire les voit toujours.

### FIN-03 · Le cabinet lié n'a plus les graphiques de son client
- Règle actuelle : `cabinets.md` l.47 — « Les chiffres clés et les graphiques du tableau de bord du client s'ouvrent, sans case à eux, au cabinet lié (son propriétaire et le collaborateur à qui le client est confié, sur la page « Graphiques » de ce client dans l'espace du cabinet ». `tableau-de-bord.md` l.46 — « (espace de la société, panneau des magasins, espace du cabinet, page de l'expert-comptable) ».
- Maquette / cahier : `app-cabcli.js` l.140-142 — « les anciennes adresses (fiche, graphiques, charges, TVA d'un client) mènent au dossier » et `const t = { graph: 'syn', charges: 'charges', tva: 'tva' }[r.s]` : le lien « Graphiques » mène à la Synthèse du dossier, tirée de la comptabilité. `pgGraphiquesClient` (`app-cabr2.js` l.52) existe encore mais plus rien n'y mène. Cahier, EF-M18-08 : « Tableau de bord comptable alimenté par la comptabilité du cabinet. » (P2).
- Nature : Fonction de PILIQI retirée (peut-être voulue : la Synthèse dépend d'une comptabilité qui n'existe pas encore).
- Proposition : question.
  - A. Le cabinet garde les chiffres clés et les dix-neuf graphiques, et la Synthèse s'y ajoute avec la comptabilité. (Recommandé : rien ne se perd.)
  - B. La Synthèse remplace les graphiques dès maintenant.

### FIN-04 · La page « Tableau de bord de la société » de l'expert-comptable déclaré est absente
- Règle actuelle : `charges-et-tva.md` l.12 — « et pour l'expert-comptable déclaré (à côté de son « Tableau de bord de la société ») » ; l.76 — « sur « Tableau de bord de la société » de l'expert-comptable déclaré » ; `feuille-de-route.md` étape 6 — « et la page de l'expert-comptable déclaré ».
- Maquette / cahier : aucune page de ce nom dans la maquette (recherche de « Tableau de bord de la société » : aucun résultat dans `maquette/demo/` ni dans le cahier). Je ne suis pas sûr que la maquette ait voulu la retirer : elle ne montre peut-être pas ce cas.
- Nature : Fonction de PILIQI retirée (ou cas que la maquette ne montre pas).
- Proposition : question.
  - A. Garder la page de l'expert-comptable déclaré telle que la règle la décrit. (Recommandé.)
  - B. L'expert-comptable déclaré passe par l'espace du cabinet, comme un cabinet lié.

### FIN-05 · « À faire » et « À surveiller » deviennent une seule liste filtrable
- Règle actuelle : `tableau-de-bord.md` l.17 — « « À faire » : ce qu'elle peut faire elle-même, avec le bouton du geste ; » ; l.18 — « « À surveiller » : ce que son équipe doit faire, pour le propriétaire, les responsables du magasin et les administrateurs qui voient ces documents, avec « Voir » pour seul bouton ; » ; l.21 — « ce qui se fera tout seul y est en gris ; tout se range par urgence puis par date, et rien ne se masque. »
- Maquette / cahier : `app-mag.js` l.196, titre — « « À faire » et « À surveiller » du magasin (AFaireApercu) », mais `chosesDuMagasin` rend une seule liste, chaque bouton étant « Voir » (`D.vente ? 'Voir' : 'Voir'`). `app-dash.js` l.106 — « « À faire », avec ses filtres (Tout, Urgent, En attente, Pour information) ». Étiquettes : `app-real3.js` l.97 — `const URGENCE = { rouge: ['Urgent', 'danger'], orange: ['En attente', 'warning'], gris: ['Pour information', 'gray'] };`. Écran recopié.
- Nature : Écart probable de la maquette (le titre du code annonce encore les deux parties).
- Proposition : garder les deux parties, le bouton du geste dans « À faire » et « Voir » dans « À surveiller ». Les filtres d'urgence peuvent s'ajouter : « Tout » par défaut, sans appel au serveur, rien de masqué tant qu'on ne filtre pas.

### FIN-06 · L'« À faire » du magasin oublie des entrées
- Règle actuelle : `tableau-de-bord.md` l.20 — « un brouillon (facture, devis, facture d'achat, avoir fournisseur, inventaire d'ouverture) y entre dès sa création, un devis envoyé 7 jours avant la fin de sa validité, un devis accepté aussitôt ; ». `prix-et-tva.md` — « Une vente hors de l'Union européenne sans sa preuve de douane (MRN ou CN23) est en orange dans l'« À faire » jusqu'au 30e jour après la date de la facture, puis en rouge à partir du 31e » et « Jusque-là, le ticket attend son visa dans l'« À faire ». ». `charges-et-tva.md` l.41 — « et le responsable coché, dans son magasin, ont « N charges renvoyées par votre comptable ». »
- Maquette / cahier : `chosesDuMagasin` (`app-mag.js` l.197-219) ne compte que : brouillons de facture, factures en retard, devis qui expirent, devis acceptés, factures d'achat brouillons, pièces du fournisseur manquantes, stock bas, avoirs non utilisés, caisses ouvertes. Il manque : brouillons de devis, d'avoir fournisseur et d'inventaire d'ouverture, preuves d'export, visas de détaxe, charges renvoyées. Écran recopié, peut-être seulement faute de données de démonstration.
- Nature : Écart probable de la maquette.
- Proposition : garder la règle. Toutes les entrées des règles restent dans l'« À faire » du magasin.

### FIN-07 · Les factures à encaisser disparaissent pour le vendeur
- Règle actuelle : `tableau-de-bord.md` l.24 — « Les factures à encaisser y figurent avec leur nombre, leur restant dû, celles en retard et celles dont un paiement a été contre-passé : » ; l.26 — « pour tout compte qui peut encaisser, même sans pouvoir contre-passer, toutes les siennes, ou toutes avec « voir celles de toute l'équipe » ; ».
- Maquette / cahier : `app-dash.js` l.97 — `if (D.toutes) droite += dbAEncaisser(D, M);` : la carte ne s'affiche qu'à qui voit toute l'équipe. `dbAEncaisser` ne compte pas les factures dont un paiement a été contre-passé (aucun « contre-pass » dans `app-dash.js`). Écran recopié.
- Nature : Écart probable de la maquette.
- Proposition : garder la règle. Le vendeur qui encaisse voit ses factures à encaisser ; la carte dit aussi celles dont un paiement a été contre-passé.

### FIN-08 · « Aujourd'hui » met le TTC en premier
- Règle actuelle : `tableau-de-bord.md` l.14 — « Le chiffre d'affaires est net des avoirs, en HT avec le TTC à côté. »
- Maquette / cahier : `app-dash.js` l.74, tuile « Ventes du jour » — `enEuros(J.ttc) + ' <small>TTC</small>'`, le HT dessous. Le bloc « Chiffre d’affaires » garde le HT en premier. « Aujourd'hui » est une nouveauté.
- Nature : Point non tranché.
- Proposition : question.
  - A. « Aujourd'hui » suit la règle : HT en grand, TTC à côté. (Recommandé : un seul usage partout.)
  - B. Le TTC en premier pour la journée, ce que la caisse encaisse ; la règle se complète.

### FIN-09 · Les listes ont des compteurs
- Règle actuelle : `tableau-de-bord.md` l.22 — « Le tableau de bord est le seul endroit où se voit ce qui reste à faire : aucun menu n'affiche de nombre, et les listes n'ont pas d'onglets avec des nombres. »
- Maquette / cahier : `ETAT.md` l.36 — « Liste à compteurs, fiche à 360°, création avec contrôles en direct. » ; `app-listes.js` l.3 — « des compteurs qui filtrent, la recherche, le tri d'un clic sur l'en-tête, les colonnes au choix » ; l.133 — « n’existent pas encore dans PILIQI ». Les menus restent sans nombre (`README.md` l.128 — « Aucun menu n'affiche de nombre. »). Écrans proposés.
- Nature : Changement voulu (la liste « Clients » est faite ; je suppose ses compteurs acceptés, sans certitude).
- Proposition : réécrire la règle. Aucun menu n'affiche de nombre. Une liste peut montrer des compteurs par état qui la filtrent, sans appel au serveur pour filtrer ce qui est déjà chargé. Ce qui reste à faire ne se rassemble qu'au tableau de bord.

---

## Charges

### FIN-10 · Le vendeur et ses propres charges
- Règle actuelle : `charges-et-tva.md` l.19 — « Les vendeurs et les observateurs n'ont rien ; » ; `comptes-et-equipe.md` l.60 — « jamais à un vendeur ni à un observateur (la base le refuse). »
- Maquette / cahier : cahier EF-M18-16 — « Chacun ne voit que les ventes, caisses et charges de ses magasins (le vendeur : ses propres charges). » Panneau proposé : `app-fin.js` l.64, rôle vendeur, `chg: 'own'` ; `app-fin2.js` l.365-366 — « Déposer une dépense » et « Vos propres dépôts de charges, et leur état au cabinet. ». Mais l'écran recopié des autorisations, `app-auts.js` l.81 — « Déposer les pièces et écrire les chiffres, jamais valider. Jamais à un vendeur ni à un observateur. »
- Nature : Maquette contre cahier (le panneau proposé suit le cahier, l'écran des autorisations suit la règle).
- Proposition : question.
  - A. Le vendeur dépose ses notes de frais et ne voit que les siennes, sans TVA ni validation ; la case « Charges : ajouter » reste interdite au vendeur, ce dépôt étant un droit à part. (Recommandé : le cahier fait foi.)
  - B. Le vendeur n'a rien, comme aujourd'hui ; le cahier se corrige.

### FIN-11 · La case « Charges : ajouter » n'est pas lue
- Règle actuelle : `charges-et-tva.md` l.17 — « L'administrateur et le responsable à qui le propriétaire coche « Charges : ajouter » déposent et saisissent dans leur portée, sans jamais valider. » ; l.26 — « par son propriétaire ou l'administrateur coché ».
- Maquette / cahier : `app-real2.js` l.122-127, `accesCh` :
  - panneau du magasin : `ajoute: true, saisit: true` sans lire la case ;
  - espace de la société : `ajoute: act` pour tout rôle, et `types: act && ['prop', 'admin', 'adminp'].includes(sc.role)` (types gérés sans case) ;
  - `app-mag.js` l.180 — `charges: resp` : tout responsable a « Charges du magasin ».
  - La case reste pourtant à l'écran des autorisations (`app-auts.js` l.81). Écran recopié.
- Nature : Écart probable de la maquette.
- Proposition : garder la règle. Sans la case, ni dépôt, ni page « Charges du magasin », ni gestion des types.

### FIN-12 · Le comptable gère les types de charge
- Règle actuelle : `charges-et-tva.md` l.26 — « jamais par le comptable, qui ne touche pas non plus aux types « habituels », réglages de la société ».
- Maquette / cahier : `app-real2.js` l.120, accès du cabinet — `types: act`. Écran recopié.
- Nature : Écart probable de la maquette.
- Proposition : garder la règle.

### FIN-13 · Le propriétaire supprime une charge qu'il n'a pas déposée
- Règle actuelle : `charges-et-tva.md` l.36 — « avant, qui l'a déposée ou qui valide la supprime. »
- Maquette / cahier : `app-real2.js` l.745 — `if (!(x.by === PER[S.per].n || A_.valide || A_.prop)) return fiRefuse(TX_CH.REFUS_SUPPR_DROIT);`. Le message de refus, l.53 — « Seuls la personne qui a déposé cette charge et votre comptable la suppriment. » Le code laisse donc le propriétaire supprimer, même quand un comptable valide. Écran recopié.
- Nature : Écart probable de la maquette (son code contredit son propre message).
- Proposition : garder la règle.

### FIN-14 · Correction d'une charge validée : une extourne
- Règle actuelle : `charges-et-tva.md` l.36 — « Validée, elle ne s'efface jamais, ni sa pièce, et ne change que par « Corriger », avec un motif, par qui valide (la base le garantit) ; ».
- Maquette / cahier : cahier EF-M18-14 — « Une charge validée ne se modifie plus : elle se corrige par une extourne, visible par la société. » Code, `app-real2.js` l.724 — `const dt = declared(d, e.dt) ? TODAY : e.dt;` : l'extourne et la nouvelle charge prennent la date du jour si la période est déjà déclarée. Fenêtre, l.715 — « La charge et sa pièce restent ; la correction et son motif s’inscrivent au journal d’audit. »
- Nature : Changement voulu (il précise « Corriger »).
- Proposition : « Corriger » garde la charge et sa pièce, crée une extourne et une charge nouvelle liées à elle, avec le motif. Si le mois de TVA de la charge est déjà déclaré, les deux prennent le mois en cours ; sinon, le mois de la charge. Avant la comptabilité, « déclaré » reste à définir (voir FIN-23).

### FIN-15 · La page des charges change de forme
- Règle actuelle : `charges-et-tva.md` l.21 — « un clic filtre la liste. » ; l.23 — « Puis la liste, triée par mois puis par type, 50 par page. »
- Maquette / cahier : `ETAT.md` l.24 — « une case du tableau ouvre une grande fenêtre compacte, avec plusieurs charges sur une ligne chacune ; » ; l.26 — « la liste « Charges de <mois> » est remise, et les totaux de l'année sont en haut de la page. ». La maquette ajoute aussi les totaux « Charges validées en », « TVA récupérée », « À valider », « Renvoyées », et un point « · » qui ajoute une charge dans une case vide.
- Nature : Changement voulu.
- Proposition : nouvelle règle. En tête, les totaux de l'année. Puis le tableau « type × mois » : un clic sur une case ouvre la fenêtre de ses charges ; un clic sur une case vide ajoute une charge de ce type et de ce mois. Puis la liste « Charges de <mois> », avec le choix du mois. Question : la liste garde-t-elle une pagination (50 par page) ? Je recommande oui, au-delà de 50 charges dans le mois.

### FIN-16 · Une activité exonérée, sans TVA, et un dossier BNC sans page Charges
- Règle actuelle : `charges-et-tva.md` l.12 — « dans les sociétés « Commerce ou atelier » et « Services, sans vente d'articles », jamais un cabinet. » ; l.52 — « Aucune TVA ne s'affiche en franchise en base (ni carte, ni graphique, ni tableau, ni message, pas même zéro) ni avant le choix du régime. » ; `societe-et-magasins.md` l.40 — régimes « réel normal, déclaration mensuelle ou trimestrielle (CA3), ou franchise en base ».
- Maquette / cahier : `app-core.js` l.46 — « TVA : exonération des soins médicaux (CIBS, art. L. 213-98 ; ancien art. 261, 4, 1° du CGI) » ; `app-real2.js` l.216 — « sans TVA à déclarer : la franchise en base, ou une activité exonérée (soins médicaux) : ni TVA affichée, ni crédit de TVA ». Panneau proposé, `app-fin2.js` l.333 — `case 'charges': return D.kind === 'is' ? pgCharges(d, r, 'soc') : socLock();` : le dossier BNC n'a pas de page Charges.
- Nature : Point non tranché.
- Proposition : question.
  - A. PILIQI ajoute un régime « activité exonérée de TVA », traité comme la franchise (aucune TVA affichée), et garde la page Charges pour toute société de services. (Recommandé.)
  - B. Ces activités restent hors de PILIQI côté société ; seul le cabinet les suit.

### FIN-17 · Le cabinet « ne saisit rien » mais ajoute des charges
- Règle actuelle : `charges-et-tva.md` l.18 — « ils voient, ajoutent, valident, corrigent et renvoient au client les charges de « Toute la société » et des magasins qu'il leur ouvre ; une charge qu'ils ajoutent avec ses chiffres et sa pièce naît validée. »
- Maquette / cahier : cahier RG-M18-07 — « Il ne saisit rien dans un magasin : la société saisit ses factures d'achat, le cabinet les lit. » La maquette garde l'ajout par le comptable (`app-real2.js` l.120, `ajoute: act`).
- Nature : Point non tranché (je pense que RG-M18-07 vise les achats du magasin, pas les charges, qui sont des données de la société ; je n'en suis pas sûr).
- Proposition : garder la règle, et préciser RG-M18-07 : « dans un magasin » vise ses écrans et ses achats ; les charges restent ajoutées et validées par le comptable.

### FIN-18 · Le cahier se contredit sur le niveau des charges
- Règle actuelle : `charges-et-tva.md` l.14 — « Les charges sont des données de la société (`BelongsToSociete`), de « Toute la société » ou d'un magasin (clé composée). »
- Maquette / cahier : `2-base-de-donnees.md` l.119 — « 6 · Charges et TVA | charges du magasin, catégories, validation par le cabinet, déclarations de TVA | Magasin et lien » ; `3-realisation.md` l.30 — « `BelongsToSociete` + `SocieteScope` | charges, journal d'audit, liens\_cabinet ».
- Nature : Point non tranché (le cahier contre lui-même).
- Proposition : garder la règle, que suit `3-realisation.md`. Corriger le niveau de la partie 6 de `2-base-de-donnees.md`. Texte proposé : *Société, magasin facultatif, et lien*.

### FIN-19 · TVA non récupérable sur les charges
- Règle actuelle : `charges-et-tva.md` l.45 — « La TVA déductible proposée est toute la TVA de la ligne, sauf 0 € pour un véhicule de tourisme (achat, location, entretien), l'hébergement du dirigeant ou du personnel, le transport de personnes et les cadeaux (déductibles seulement jusqu'à 73 € TTC par bénéficiaire et par an), et 80 % pour le carburant d'un véhicule de tourisme (100 % d'un véhicule utilitaire) ».
- Maquette / cahier : cahier EF-M08-21 — « TVA non récupérable sur le logement fourni gratuitement aux dirigeants ou au personnel, nuits d'hôtel comprises (sauf personnel de gardiennage ou de sécurité logé sur place) ; sur les véhicules conçus pour transporter des personnes ou à usage mixte, leurs pièces, leur location et leur entretien ; sur les cadeaux de plus de 73 € TTC par objet, par an et par bénéficiaire (art. 206, IV de l'annexe II et art. 28-00 A de l'annexe IV du CGI). Gazole, essence et superéthanol E85 de ces véhicules : récupérables à 80 % ; GPL : 50 %. » Carte proposée, `app-fin3.js` l.477 — « Cadeaux : TVA récupérable jusqu’à 73 € TTC par objet, par an et par bénéficiaire. »
  - Écarts :
    - le GPL à 50 % et le superéthanol E85 manquent à la règle ;
    - l'exception du gardiennage manque à la règle ;
    - le transport de personnes manque au cahier ;
    - la règle dit « par bénéficiaire et par an », le cahier « par objet, par an et par bénéficiaire » ;
    - « récupérable jusqu’à 73 € » peut se lire comme une récupération partielle, alors que le seuil joue en tout ou rien.
  - Vérifications faites : le BOFiP (BOI-TVA-DED-30-30-40, version du 24/02/2021, § 210) fixe bien la limite à 50 % pour le GPL des véhicules exclus. Des sources secondaires disent que les 73 € TTC valent par objet, par an et par bénéficiaire, cadeaux d'une même personne additionnés, en tout ou rien. Je n'ai pas vérifié sur Légifrance si un arrêté change le seuil pour 2027.
- Nature : Point non tranché.
- Proposition : réunir les deux listes : garder le transport de personnes ; ajouter l'exception du gardiennage ; ajouter le GPL à 50 % et l'E85 à 80 %. Texte proposé pour les cadeaux : *0 € pour un cadeau de plus de 73 € TTC (par objet, par an et par bénéficiaire)*. Vérifier le seuil de 2027 sur Légifrance avant de coder. L'électricité d'un véhicule de tourisme n'est traitée ni par la règle ni par le cahier : à trancher.

---

## TVA et crédit de TVA

### FIN-20 · Qui voit la TVA
- Règle actuelle : `charges-et-tva.md` l.85 — « telle que le tableau de bord de la personne la compte, ou, pour qui ne voit pas les graphiques, la TVA déductible de ses seules charges. » ; l.60 — « jamais dans le panneau d'un magasin ni sur un seul magasin choisi, qui disent « sans le report du crédit de TVA ». » ; `tableau-de-bord.md` l.34 — « TVA à payer, toujours dite « estimation » et calculée depuis les documents ». Un responsable coché pour les graphiques voit donc la TVA de son magasin.
- Maquette / cahier : cahier EF-M18-16 — « TVA et « Mon cabinet » sont réservés au propriétaire et à l'administrateur de tous les magasins. » ; `app-fin2.js` l.334 — « La TVA est réservée au propriétaire et aux administrateurs de toute la société. » ; `app-real2.js` l.128 — `complete: toute` (la TVA du mois complète sur la page des charges, seulement pour le propriétaire et l'administrateur de tous les magasins).
- Nature : Changement voulu.
- Proposition : la TVA (page TVA, TVA du mois de la page des charges, chiffre clé de la TVA) ne se montre qu'au propriétaire et à l'administrateur de tous les magasins. Les autres voient la TVA déductible de leurs seules charges. Question : le chiffre clé « TVA à payer (estimation) » d'un seul magasin disparaît-il pour un responsable coché ? Je recommande oui, pour suivre EF-M18-16.

### FIN-21 · Phrase fausse pour un responsable sur la page des charges
- Règle actuelle : `charges-et-tva.md` l.85 — « ou, pour qui ne voit pas les graphiques, la TVA déductible de ses seules charges. »
- Maquette / cahier : `app-real2.js` l.374 — « Les seules charges que vous voyez, sans les ventes ni les achats, que vous ne voyez pas. » Un responsable voit pourtant les ventes et les achats de son magasin. Écran recopié.
- Nature : Écart probable de la maquette.
- Proposition : texte proposé : *La TVA déductible de vos seules charges. La TVA à payer de la société est réservée au propriétaire et aux administrateurs de toute la société.*

### FIN-22 · Le bloc du crédit de TVA passe sur la page TVA
- Règle actuelle : `charges-et-tva.md` l.79 — « Le bloc du crédit, avec ses déclarations, leurs gestes, leurs auteurs et leurs dates, est sur la page des charges, jamais dans un magasin. » ; l.76 — « et sous la TVA de la page des charges. »
- Maquette / cahier : `ETAT.md` l.29 — « le crédit de TVA a une seule place, dans TVA, sur toute la largeur ; » ; `app-real2.js` l.322 — « la TVA du mois (le crédit de TVA, lui, est sur la page TVA) ». La page TVA est un écran proposé. Sans cabinet lié, elle ne montre que le bloc du crédit (`pgTva`, `app-fin3.js`).
- Nature : Changement voulu.
- Proposition : le bloc du crédit est sur la page TVA, visible du propriétaire et de l'administrateur de tous les magasins, et du comptable. Le message de la TVA ne se lit plus sous la TVA de la page des charges ; un lien y mène à la page TVA. La page TVA existe donc même sans cabinet lié.

### FIN-23 · Deux sources différentes pour la même TVA
- Règle actuelle : `charges-et-tva.md` l.49 — « `TvaDeLaPeriode` : chaque vente et chaque achat dans le mois de son magasin, chaque charge dans son mois de TVA, en centimes additionnés dans le code. » ; `feuille-de-route.md` étape 5 — « l'état de TVA reprend les charges validées de la page des charges ».
- Maquette / cahier :
  - cahier EF-M08-01 — « calcul des cases depuis les comptes et codes TVA » ;
  - cahier EF-M08-20 — « TVA estimée à date : pendant la période, la TVA due est estimée depuis les ventes et les charges déjà saisies ; une fois la déclaration déposée, le montant déclaré la remplace ; le même chiffre dans l'espace société et dans l'espace cabinet. » ;
  - cahier, section 4.6 — « Le même chiffre des deux côtés : estimé à date, préparé, accord de la société, déposé. » ;
  - `ETAT.md` l.28 — « le cabinet est relié aux charges et à la TVA qui existent déjà dans PILIQI ; » ;
  - la page TVA proposée calcule la CA3 depuis les écritures (`app-fin3.js` l.434, « Selon la comptabilité » et « Avec les pièces en attente ») ;
  - le chiffre clé recopié dit, `app-real3.js` l.252 — « Calculée depuis vos documents et vos charges validées, avec le crédit de TVA reporté de la période d’avant. L’état de TVA officiel, avec l’exigibilité des services et les règles de la déclaration, viendra avec la comptabilité. » ;
  - la TVA du mois de la page des charges (`tvaDuMoisCh`, `app-real2.js` l.205) part pourtant de `ca3(d, ym)`, la comptabilité de la maquette.
  - Deux chiffres peuvent donc différer pour la même période : celui des documents et celui des écritures.
- Nature : Point non tranché.
- Proposition : question.
  - A. Une seule fonction donne la TVA d'une période à tous les écrans : `TvaDeLaPeriode` tant que la période n'est pas déclarée ; le montant de la déclaration déposée ensuite. La CA3 de la comptabilité devra retomber sur le même chiffre, sinon un écart s'affiche. (Recommandé.)
  - B. La CA3 de la comptabilité remplace `TvaDeLaPeriode` partout dès qu'elle existe.

### FIN-24 · Des calculs de la maquette recalculent la TVA d'un total
- Règle actuelle : `CLAUDE.md` — « une clôture, un relevé, un tableau de bord ou une déclaration additionne les montants enregistrés, sans jamais recalculer la TVA d'un total » ; `charges-et-tva.md` l.56 — « La réelle et l'estimation ont chacune leur chaîne, en centimes, sans jamais recalculer la TVA d'un total. »
- Maquette / cahier :
  - `app-real2.js` l.208 — `c = { L16: Math.round(v * 0.2), L19: 0, L20: Math.round(v * 0.2 * 0.58) };` : la TVA du mois en cours est 20 % du chiffre d'affaires, et la déductible un ratio fixe de 0,58 ;
  - `app-real3.js` l.244 — `achats = Math.round(ca * 0.58)` : les achats du chiffre clé sont un ratio fixe ;
  - `app-fin.js` l.125 — `coll += tvr(b10, 10) + tvr(b20, 20);` : la TVA d'un Z est recalculée sur le total HT de chaque taux, alors que la règle part du TTC de chaque ligne ;
  - `app-core.js` — `const tvr = (ht, r) => rnd(ht * r / 100);` : TVA = HT × taux.
- Nature : Écart probable de la maquette (données de démonstration).
- Proposition : garder la règle. Ces chiffres de la maquette ne font pas foi ; le code additionne les TVA enregistrées de chaque document.

### FIN-25 · Ligne 22 de la CA3 : d'où vient le crédit reporté
- Règle actuelle : `feuille-de-route.md` étape 5 — « il reprend le crédit reporté de la période d'avant (ligne 22 de la CA3), calculé comme le report du lot TVA27 depuis la déclaration qui sert de point de départ » ; `charges-et-tva.md` l.58 — « La chaîne part de la période de l'arrivée de la société dans PILIQI (le jour de sa création), quelle que soit la période affichée, et se calcule à chaque affichage, rien n'étant gardé d'autre que les déclarations. »
- Maquette / cahier : cahier EF-M08-06 — « crédit reporté égal à la ligne 27 précédente » ; EF-M08-19 — « le montant retenu est reporté en ligne 22 de la déclaration suivante. » La CA3 de la maquette (`ca3()`, `app-fin.js`) prend la ligne 22 au solde du compte 445670 avant la période.
- Nature : Point non tranché.
- Proposition : la ligne 22 d'une CA3 est la ligne 27 de la déclaration déposée juste avant (ou le crédit de départ retenu). La chaîne calculée sert seulement tant qu'aucune déclaration n'est déposée, et un écart entre les deux s'affiche. Une fois les déclarations gardées, « rien n'étant gardé d'autre que les déclarations » reste vrai.

### FIN-26 · Crédit de TVA de départ : contrôle et période de l'arrivée
- Règle actuelle : `charges-et-tva.md` l.63 — « La société indique le crédit de TVA de l'une de ses déclarations déposées, pour une période de son choix depuis celle de son arrivée, une fois cette période terminée : son solde, négatif pour un crédit, 0 € sans crédit. » ; l.68 — « Le comptable le confirme ou le corrige avec un motif obligatoire, et ce qu'il saisit naît vérifié. » ; l.73 — « Le sort de la période de l'arrivée, commencée avant PILIQI, attend la décision de l'éditeur (`CreditsDeTva::premierePeriode()`, son seul point d'entrée). »
- Maquette / cahier : cahier EF-M08-19 — « Crédit de TVA de départ, pour un dossier repris ou déjà tenu dans Piliqi : le montant saisi par la société est comparé à la ligne 27 de la dernière déclaration déposée ; le cabinet le confirme, ou le corrige avec un motif visible par la société ; le montant retenu est reporté en ligne 22 de la déclaration suivante. »
- Nature : Point non tranché (le circuit concorde ; la comparaison automatique à la ligne 27 est neuve ; la période de l'arrivée reste ouverte).
- Proposition : ajouter. Texte proposé : *Quand la comptabilité a la déclaration, PILIQI compare le montant saisi à sa ligne 27 et montre l'écart au comptable.* Le motif du comptable est visible de la société. La période de l'arrivée attend toujours la décision de l'éditeur : ni la maquette ni le cahier ne la tranchent.

### FIN-27 · TVA des prestations : exigible à l'encaissement
- Règle actuelle : `charges-et-tva.md` l.49 — « chaque vente et chaque achat dans le mois de son magasin ». Pourtant `facture-electronique.md` l.24 — « le statut « encaissée » d'une facture de services part à chaque paiement, avec le montant et la date, sauf option pour les débits ; » et `feuille-de-route.md` étape 5 — « la répartition d'un encaissement entre les taux reprend le calcul de l'e-reporting (T9.3) ».
- Maquette / cahier : cahier EF-M01-04 — « Paramétrer l'exigibilité de la TVA (débits ou encaissements) et les options du dossier. » ; EF-M08-02 — « TVA sur les encaissements : base calculée depuis les règlements lettrés des prestations, ventilée par taux. » ; R09 — « CA3 d'octobre 2027 | Encaissements de 71 500 HT ». `ETAT.md` l.112 — « la TVA des services à l'encaissement ; » (page TVA révisée, non décidée).
- Nature : Point non tranché.
- Proposition : suivre la loi : la TVA des prestations de services est exigible à l'encaissement, sauf option pour les débits. La référence reste à vérifier sur Légifrance : c'était le CGI, art. 269, 2, c ; la maquette cite le CIBS pour la TVA, donc l'article en vigueur en 2027 peut être un autre. Si la loi le confirme, la règle actuelle n'est déjà pas conforme, maquette ou non. `TvaDeLaPeriode` compte un service dans le mois de chaque paiement, réparti entre les taux comme l'e-reporting, sauf option pour les débits ; un bien reste dans le mois de sa vente. Je recommande de le décider avant de coder l'étape 5.

### FIN-28 · CA3 en euros ronds
- Règle actuelle : `CLAUDE.md` — « Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale ».
- Maquette / cahier : cahier RG-M08-01 — « montants déclarés arrondis à l'euro ; l'écart d'arrondi va sur un compte paramétrable. » `ETAT.md` l.116 — « l'arrondi de la CA3. » (non décidé). Le tableau des déclarations de la maquette est en euros ronds (`eur0`).
- Nature : Point non tranché.
- Proposition : tout se calcule en centimes. Seules les lignes de la CA3 déposée s'arrondissent à l'euro, une fois, au dépôt. La ligne 22 suivante reprend la ligne 27 déposée, en euros. Question : l'écart d'arrondi s'écrit-il seulement en comptabilité (compte paramétrable) ? Je recommande oui.

### FIN-29 · Remboursement d'un crédit de TVA
- Règle actuelle : `charges-et-tva.md` l.61 — « Les remboursements de crédit demandés n'y sont pas, ce que dit une phrase grise. » ; `feuille-de-route.md` étape 5 — « note les remboursements de crédit demandés (formulaire 3519, ligne 26) ».
- Maquette / cahier : cahier EF-M08-14 — « Demande de remboursement de crédit de TVA (3519). » (P3) ; `ETAT.md` l.113-114 — « le crédit de TVA traité comme une créance ; » et « les états d'une demande de remboursement ; » (non décidés).
- Nature : Point non tranché.
- Proposition : garder la règle jusqu'à la décision sur la page TVA révisée. Ensuite : une demande notée (ligne 26) sort le montant de la chaîne du report, avec ses états (demandée, accordée, refusée).

### FIN-30 · Accord du propriétaire sur chaque CA3
- Règle actuelle : `charges-et-tva.md` l.92 — « L'état de TVA officiel reste à l'étape 5. » Aucune règle sur l'accord ni sur le dépôt.
- Maquette / cahier : cahier EF-M18-15 — « Accord de la société sur chaque déclaration de TVA préparée par le cabinet : seul le rôle qui a ce droit le donne (le propriétaire), ou pose une question à la place ; le cabinet télétransmet dès l'accord ; l'accusé de la DGFiP revient dans les deux espaces. » La page TVA proposée suit ces étapes ; sans cabinet lié, elle ne montre que le bloc du crédit.
- Nature : Point non tranché.
- Proposition : nouvelle règle d'après EF-M18-15. Question : une société sans cabinet lié prépare-t-elle sa CA3 dans PILIQI ?
  - A. Non : elle voit l'estimation et son crédit, et déclare hors de PILIQI. (Recommandé, comme la maquette.)
  - B. Oui : PILIQI prépare une CA3 à recopier sur impots.gouv.fr.

---

## Régimes de TVA

### FIN-31 · Le régime simplifié en 2027 : la dernière CA12 et l'exercice décalé
- Règle actuelle : `societe-et-magasins.md` l.40 — « le régime simplifié n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et est retiré de PILIQI sans transition ».
- Maquette / cahier : cahier EF-M01-03 — « Seule exception : un exercice décalé ouvert en 2026 reste au régime simplifié jusqu'à sa clôture en 2027. » ; EF-M08-03 — « Transition en 2027 : dernière CA12 (3517-S), celle de l'exercice 2026, à déposer avant le 04/05/2027 ; elle solde les acomptes versés en 2026. » ; cahier l.144 — « dernière CA12, celle de 2026, déposée en 2027 ». Les régimes de la maquette (`app-real3.js` l.32, `REGIMES`) sont ceux de PILIQI : mensuel, trimestriel, franchise.
- Nature : Changement voulu (à vérifier sur Légifrance : la date d'effet de l'art. 38 pour un exercice décalé).
- Proposition : question.
  - A. Côté société, PILIQI garde ses trois régimes ; la dernière CA12 et l'exercice décalé ne se traitent que dans la comptabilité du cabinet. (Recommandé.)
  - B. PILIQI ajoute un régime simplifié de transition, jusqu'à la clôture d'un exercice décalé ouvert en 2026.

### FIN-32 · Rythme de la CA3 : défaut, seuils, passage d'office
- Règle actuelle : `societe-et-magasins.md` l.37 — « Au trimestriel, quand le chiffre d'affaires HT de l'année civile en cours de tous ses magasins, ventes nettes des avoirs, dépasse 1 100 000 €, l'« À faire » de l'espace de la société le dit une fois par année » et « rien ne se bloque. » ; l.34 — « Tant que le régime de TVA de la société n'est pas choisi, PILIQI refuse de même toute opération commerciale réelle ».
- Maquette / cahier : cahier l.144 — « CA3 pour tous les dossiers dès janvier 2027, trimestrielle par défaut » ; RG-M01-03 — « rythme de la CA3 à partir de 2027 : trimestrielle si le chiffre d'affaires (acquisitions taxables comprises) ne dépasse pas 1 000 000 € l'année précédente et 1 100 000 € l'année en cours ; mensuelle sinon, ou sur option. » ; RG-M01-05 — « dépassement des seuils en cours d'année : passage d'office à la CA3 mensuelle. »
- Nature : Point non tranché (le cahier parle des dossiers du cabinet ; il contredit la règle si on l'applique au régime de la société).
- Proposition : côté société, garder le choix obligatoire, sans défaut, et l'alerte sans blocage, en y ajoutant le seuil de 1 000 000 € de l'année précédente. Le « passage d'office » se fait par l'administration : PILIQI le rappelle et ne change rien seul. Le défaut « trimestriel » ne vaut que pour un nouveau dossier du cabinet.

### FIN-33 · Un régime de TVA daté
- Règle actuelle : `societe-et-magasins.md` l.36 — « Une fois choisi, il ne redevient jamais vide. » Rien sur une date d'effet.
- Maquette / cahier : cahier EF-M01-12 — « Historiser chaque paramètre fiscal avec sa date d'effet, pour appliquer le bon régime à chaque période. » ; RG-M01-06 — « un changement de régime crée un paramètre daté ; il ne réécrit jamais les périodes passées. »
- Nature : Point non tranché.
- Proposition : le régime, sa cadence et l'option pour les débits s'enregistrent avec une date d'effet, en ajout seul. `TvaDeLaPeriode`, la chaîne du report et le crédit de départ lisent le régime en vigueur pour chaque période.

---

## Nouveautés du thème sans règle

- Trésorerie de la société : banque, caisses, cartes, sorties prévues (proposé, `pgTreso`).
- Impôts et taxes : IS estimé, acomptes, CFE, CVAE (proposé, `pgImpots` ; cahier EF-M08-08, EF-M08-10, EF-M08-13).
- Rémunérations : brut, cotisations, coût (proposé, `pgRemu`).
- Associés et dividendes (proposé, `pgAssoc`).
- Accès aux finances réservé au propriétaire et à l'administrateur de tous les magasins (`CROLE`, `fin: 1`).
- Page TVA : CA3 du mois, étapes du circuit, accord, EDI-TVA, accusé de la DGFiP (EF-M08-01, EF-M08-07, EF-M18-15).
- Historique des déclarations de TVA de l'année.
- Carte « Règles appliquées » avec la version des règles fiscales.
- TVA sur la marge, recharges, dépôt-vente, DOM, ventes à distance dans la CA3 (EF-M08-15 à EF-M08-18).
- Écriture de liquidation de la TVA (EF-M08-05).
- Contrôles avant envoi de la CA3 (EF-M08-06).
- Déclaration rectificative tracée (RG-M08-02).
- Échéancier fiscal (échéance entre le 15 et le 24, RG-M08-03).
- Tableau de bord comptable côté société : trésorerie, créances, dettes, chiffre d'affaires et N-1 (E-M18-04, EF-M18-08).
- Totaux de l'année en tête de la page des charges.
- « Aujourd'hui » du magasin : ventes, encaissé par mode, panier moyen, état des caisses.
- Écart avec la période précédente sur le chiffre d'affaires du magasin.
- Dernières ventes du magasin.
- Stock à surveiller au tableau de bord du magasin.
- Raccourcis selon les droits au tableau de bord du magasin.
- Filtres d'urgence de l'« À faire » (Tout, Urgent, En attente, Pour information).
- Graphique du magasin en Barres ou en Lignes.
- Prévisionnel et simulations, dont rémunération du dirigeant et dividendes (M21, P3).
