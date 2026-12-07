# D · Catalogue, achats, stock, livre de police, occasion : contradictions avec la Version 31

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Sources lues en entier :
- règles : `.claude/rules/catalogue.md`, `.claude/rules/achats-et-stock.md` ;
- passages cités : `prix-et-tva.md`, `cabinets.md`, `caisse-et-clotures.md`, `societe-et-magasins.md` ;
- `CLAUDE.md` et `.claude/feuille-de-route.md`.

Référence : `maquette-et-cahier/` (cahier en quatre onglets, `ETAT.md`, `ECRANS.md`, `COMPTES.md`, `README.md`). Les fichiers JS de la maquette sont dans `maquette/demo/`, cités `demo/app-x.js:ligne`.

Conventions :
- Les citations du cahier gardent ses `\_`.
- Celles des fichiers JS gardent leur apostrophe typographique (’).
- Les écrans du haut des menus copient PILIQI : un écart y est d'abord une erreur probable de la maquette.

## A · Naissance du produit

### ACH-01 · Le produit naît aussi du livre de police
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Un produit y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture »
- Règle actuelle : `CLAUDE.md` — « Un produit naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture »
- Maquette / cahier : « Chaque objet inscrit devient un produit en stock 1 : référence = n° de l'objet, code-barres = IMEI ou n° de série, prix de vente à fixer avant la vente. » (cahier/4-a-faire-verifier-par-un-professionnel.md l.49)
- Maquette / cahier : « Le livre la référence ensuite, en une ou plusieurs fois. » (cahier/2-base-de-donnees.md l.95 : la facture d'un professionnel est validée d'abord, ses produits naissent plus tard)
- Maquette / cahier : « Ni la ligne lot\_occasion ni la ligne objet\_occasion ne font entrer de stock : l'entrée vient de l'objet inscrit, une fois » (cahier/2-base-de-donnees.md l.106, RG-OCC-01)
- Nature : Changement voulu
- Proposition :
  - Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture, ou de l'inscription d'un objet au livre de police.
  - L'inscription crée un produit d'occasion par objet, lié à son objet racheté et à sa ligne d'achat.
  - Le rappel de `CLAUDE.md` se réécrit de même.

### ACH-02 · Écran « Nouveau produit » (070)
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « aucun écran ni aucun autre code ne crée un produit autrement »
- Maquette / cahier : « Nouveau produit · magasin MTR » (ECRANS.md, écran 070 ; PILIQI n'a pas cette page : `ProduitResource` n'a que la liste et la modification)
- Maquette / cahier : « Créez vos produits : ils seront proposés dans la caisse, les devis et les factures. » (demo/app-listes.js:328)
- Maquette / cahier : « fiBtn('Nouveau produit', 'go', { r: RM('produits', { x: 'new' }) }, { icon: 'plus' }) » (demo/app-listes.js:331 : le produit naît à stock 0, hors de tout achat)
- Nature : Écart probable de la maquette
- Proposition :
  - Retirer l'écran 070 et son bouton.
  - Le texte de la liste vide dit que les produits naissent des factures d'achat, de l'inventaire d'ouverture et du livre.

### ACH-03 · La facture d'achat ne crée plus de produit (073)
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « seul le prix de vente TTC est un prix arrondi, une seule fois, quand la facture d'achat ou l'inventaire d'ouverture enregistre le produit. »
- Maquette / cahier : « M.produits.filter(p => !p.arch).map(p => » (demo/app-mag2.js:310 : la ligne ne propose que des produits qui existent, sans l'option de PILIQI `AjouteDesLignesDAchat::NOUVEAU_PRODUIT`)
- Maquette / cahier : « const p = M.produits.find(y => y.id === l.k); if (!p) return; » (demo/app-mag2.js:365)
- Maquette / cahier : « le prix de vente d’un nouveau produit est proposé d’après son prix d’achat » (demo/app-mag2.js:442 : la maquette dit elle-même qu'un achat crée des produits)
- Nature : Fonction de PILIQI retirée
- Proposition : garder la création du produit depuis une ligne d'achat, à la validation, avec le barème. C'est probablement un oubli de l'écran 073.

### ACH-04 · Inventaire d'ouverture : impossible à créer, et unique
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Un inventaire d'ouverture se saisit et se valide jusqu'à la première vente du magasin, par une personne autorisée à valider les achats et à créer des produits ; »
- Maquette / cahier : « A.invnew = () => fiRefuse('Un magasin n’a qu’un inventaire d’ouverture.', 'warning'); » (demo/app-mag2.js:408 : le bouton refuse toujours, même sans inventaire ; PILIQI en accepte plusieurs jusqu'à la première vente)
- Nature : Fonction de PILIQI retirée
- Proposition : question à l'éditeur ; dans les deux cas, la saisie revient dans la maquette.
  - a) Plusieurs inventaires jusqu'à la première vente (recommandé : la règle et le code actuels).
  - b) Un seul inventaire par magasin, saisissable tant qu'il n'est pas validé.

### ACH-05 · Le vendeur qui inscrit un rachat crée un achat validé
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « qui exige aussi le droit de créer des produits »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Modifier une facture d'achat validée exige l'autorisation de valider. »
- Maquette / cahier : « Particulier : l'inscription au livre crée une facture d'achat validée » (cahier/4-a-faire-verifier-par-un-professionnel.md l.47)
- Maquette / cahier : « Les vendeurs qui peuvent inscrire un rachat n'ont pas de table : c'est une nouvelle clé » (cahier/2-base-de-donnees.md l.91)
- Maquette / cahier : « achats: !vend, valideAchats: !vend » (demo/app-mag.js:178 : le vendeur n'a ni les achats ni leur validation)
- Maquette / cahier : « pas d'achats, de fournisseurs, de paramètres » (COMPTES.md l.38)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) La clé du livre suffit : l'achat naît validé au nom de qui inscrit et s'inscrit au journal d'audit (recommandé : la loi veut l'inscription au moment du rachat).
  - b) Exiger aussi la validation des achats et la création des produits.

## B · Fournisseurs

### ACH-06 · Fournisseurs rangés dans le magasin
- Règle actuelle : `.claude/rules/catalogue.md` — « il appartient donc à la société (`BelongsToSociete`), jamais à un magasin, et se propose de lui-même dans chacun de ses magasins. »
- Règle actuelle : `CLAUDE.md` — « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id) »
- Règle actuelle : `CLAUDE.md` — « Le protocole de rigueur prime sur eux : semis arrêté, une seule migration de création par table, fournisseurs de la société, montants en centimes. »
- Maquette / cahier : « Les tables des données d'un magasin (clients, fournisseurs, produits, » (cahier/2-base-de-donnees.md l.43)
- Maquette / cahier : « (magasin\_id, fournisseur\_id) → fournisseurs » (cahier/2-base-de-donnees.md l.84, table rachats)
- Maquette / cahier : « $table->foreign(['magasin_id', 'fournisseur_id'])->references(['magasin_id', 'id'])->on('fournisseurs')->restrictOnDelete(); » (cahier/3-realisation.md l.107)
- Maquette / cahier : « la base refuse un livre, un fournisseur ou une facture d'achat d'un autre magasin, même si le code se trompe » (cahier/3-realisation.md l.133)
- Maquette / cahier : « un fournisseur d'un autre magasin ne se lit pas » (cahier/3-realisation.md l.340)
- Maquette / cahier : « M.fours = Object.entries((SEED.TI || {})[d] || {}) » (demo/app-mag.js:73, dans `genMag(d, g)`, une liste par magasin ; la base de la maquette, commit e5db4e81 du 06/12/2026, contenait déjà le lot FOURNISSEURS-SOCIETE)
- Nature : Écart probable de la maquette
- Proposition :
  - Le protocole prime : `rachats` porte `societe_id`, et son fournisseur se vise par (societe_id, fournisseur_id) → fournisseurs (societe_id, id).
  - Réécrire 2-base l.43 et l.84, et 3-real l.107, l.133 et l.340.
  - La maquette tient une seule liste par société.

### ACH-07 · Archiver un fournisseur depuis un magasin, SIRET sans contrôle
- Règle actuelle : `.claude/rules/catalogue.md` — « elle ne l'archive ni ne la restaure jamais »
- Règle actuelle : `.claude/rules/catalogue.md` — « Seule elle archive et restaure. »
- Règle actuelle : `.claude/rules/catalogue.md` — « Le SIRET d'un fournisseur est unique dans la société. »
- Règle actuelle : `.claude/rules/catalogue.md` — « Un fournisseur archivé n'est plus proposé dans aucun magasin ni montré dans leur panneau »
- Maquette / cahier : « fiBtn(x.arch ? 'Restaurer' : 'Archiver', 'foarch', { id: x.id }, » (demo/app-mag2.js:296, fiche dans un magasin)
- Maquette / cahier : « 'fournisseur.archiver': 'Fournisseurs : archiver et restaurer' » (demo/app-auts.js:11, autorisation d'un magasin)
- Maquette / cahier : « { k: 'arch', val: '1', l: 'Archivés', icon: 'archive' » (demo/app-listes.js:380 : le magasin voit les archivés)
- Maquette / cahier : « if (siret && !/^\d{14}$/.test(siret)) return fiRefuse('Un SIRET a 14 chiffres.'); » (demo/app-mag2.js:284 : seul contrôle ; ni l'unicité dans la société et ses deux messages, ni le refus du SIRET de sa propre entreprise du code actuel)
- Nature : Écart probable de la maquette
- Proposition :
  - Retirer du magasin l'archivage, la tuile des archivés et la case d'autorisation.
  - Garder l'unicité du SIRET dans la société, ses messages et le refus du SIRET de l'entreprise.

### ACH-08 · Page des fournisseurs de la société absente
- Règle actuelle : `.claude/rules/catalogue.md` — « crée, modifie, archive et restaure les fiches ; elle montre les achats et avoirs de chaque magasin »
- Maquette / cahier : « ## Espace société (panneau `societe` de PILIQI) · 35 écrans » (ECRANS.md l.114 : aucun des écrans 075 à 109 ne montre les fournisseurs ; PILIQI a `FournisseurDeLaSocieteResource` et sa case de l'administrateur)
- Nature : Fonction de PILIQI retirée
- Proposition : ajouter la page à la maquette, copiée de PILIQI, avec la case de l'administrateur. C'est un oubli probable : la maquette a copié les écrans avant le lot.

### ACH-09 · Créer un fournisseur à la saisie d'un achat
- Règle actuelle : `.claude/rules/catalogue.md` — « crée la fiche, y compris à la saisie d'un achat »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « un fournisseur nouveau créé à la saisie devient celui de la société »
- Maquette / cahier : « fx.sel('four', 'Fournisseur', M.fours.filter(x => !x.arch).map(x => [x.id, x.nom]) » (demo/app-mag2.js:308 : un choix seul, sans création)
- Maquette / cahier : « Un fournisseur se crée ici ou depuis une facture d’achat. » (demo/app-listes.js:394 : la maquette annonce pourtant la création)
- Nature : Écart probable de la maquette
- Proposition : garder la création dans une fenêtre de l'achat. La fiche naît dans la société.

### ACH-10 · Le fournisseur d'un produit se change à la main
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « sauf son fournisseur et ses données d'achat (coût moyen, quantités reçues), que seuls les achats, les retours et les inventaires font évoluer. »
- Maquette / cahier : « Celui de sa dernière facture d’achat validée ; vous pouvez le changer. » (demo/app-mag2.js:228)
- Maquette / cahier : « fx.sel('four', 'Fournisseur', M.fours.map(x => [x.id, x.nom]) » (demo/app-mag2.js:228 : le choix propose aussi les fournisseurs archivés)
- Nature : Écart probable de la maquette
- Proposition : le fournisseur s'affiche en lecture seule sur la fiche du produit.

### ACH-11 · Droit de voir exigé pour modifier un fournisseur et pour créer un achat
- Règle actuelle : `.claude/rules/catalogue.md` — « Dans un magasin, modifier une fiche de fournisseur exige aussi »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Créer une facture d'achat exige aussi »
- Maquette / cahier : « 'fournisseur.view': 'Fournisseurs : voir', 'fournisseur.create': 'Fournisseurs : créer', 'fournisseur.update': 'Fournisseurs : modifier' » (demo/app-auts.js:11 : cases indépendantes ; je n'ai trouvé ni la dépendance ni son contraire, et je ne suis pas sûr qu'il s'agisse d'un choix)
- Nature : Point non tranché
- Proposition : garder la règle. Question sur la manière :
  - a) La maquette coche d'elle-même le droit de voir avec celui de modifier ou de créer (recommandé).
  - b) L'enregistrement refuse la case seule, avec un message clair.

### ACH-12 · Un fournisseur de Monaco compté hors de France
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Un achat auprès d'un fournisseur établi à Monaco suit la TVA française, sans autoliquidation ; »
- Maquette / cahier : « etr = actifs.filter(x => (x.pays || 'FR') !== 'FR') » (demo/app-listes.js:373)
- Maquette / cahier : « Leurs factures n’ont pas de TVA française » (demo/app-listes.js:379)
- Nature : Écart probable de la maquette
- Proposition : la tuile des fournisseurs hors de France compte Monaco avec la France.

## C · Montants des achats

### ACH-13 · Montants de l'achat calculés, jamais repris de la facture
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture. »
- Règle actuelle : `CLAUDE.md` — « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible »
- Maquette / cahier : « tva = L.reduce((s, l) => s + Math.round(l.q * l.puHt * l.t / 100), 0) » (demo/app-mag2.js:304 : TVA arrondie ligne par ligne, sans champ pour celle de la facture)
- Maquette / cahier : « p.cmup = Math.round((st * p.cmup + l.q * l.puHt) / (st + l.q)); » (demo/app-mag2.js:365 : coût moyen au centime ; le code le garde au dix-millième, `cmup_ht` decimal(14,4))
- Maquette / cahier : « 'Escompte obtenu', { mode: 'decimal', sfx: '€', » (demo/app-mag2.js:308 : en euros ; le code a `escompte_pourcentage`, et aucune règle ne tranche)
- Nature : Écart probable de la maquette
- Proposition : garder la règle : HT par ligne et TVA par taux, proposés puis remplaçables, et le coût moyen au dix-millième. L'escompte reste en pourcentage, comme le code (recommandé).

### ACH-14 · Avoir fournisseur : numéro exigé, sans pièce, coût moyen figé
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « il garde le n° de l'avoir du fournisseur, que l'écran demande, avec un avertissement sans refus quand il manque ; »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Une facture d'achat ou un avoir fournisseur saisi à la main porte la pièce du fournisseur (PDF ou photo), jointe à la saisie »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Un retour au fournisseur sort au coût de la ligne d'achat retournée et recalcule le coût moyen ; »
- Maquette / cahier : « if (!numF) return fiRefuse('Saisissez le numéro de l’avoir du fournisseur.'); » (demo/app-mag2.js:381 ; la fenêtre, l.377, n'a que le numéro et le motif, sans pièce)
- Maquette / cahier : « L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (p) p.stock -= l.q; }); » (demo/app-mag2.js:388)
- Nature : Écart probable de la maquette
- Proposition : garder la règle : un avertissement sans refus pour le numéro, la pièce jointe, et le coût moyen recalculé.

### ACH-15 · Une troisième sorte de facture d'achat : celle du livre
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Le fournisseur d'un achat est un fournisseur de la société ; »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Une facture d'achat porte le numéro de la séquence du magasin, donné à sa validation, et le numéro d'origine du fournisseur. »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Une facture d'achat fige à sa validation l'identité de son fournisseur (nom, SIRET, n° de TVA, adresse et pays) »
- Maquette / cahier : « source : manuelle, api ou livre\_de\_police ; fournisseur\_id devient facultatif, vide seulement quand la source est livre\_de\_police (CHECK) » (cahier/2-base-de-donnees.md l.99)
- Maquette / cahier : « créée validée, avec le bon de rachat signé en pièce » (cahier/2-base-de-donnees.md l.99)
- Maquette / cahier : « Son n° de facture est le n° de police » (cahier/4-a-faire-verifier-par-un-professionnel.md l.47)
- Maquette / cahier : « pour un particulier, la facture d'achat créée a pour numéro le n° de police » (ETAT.md l.54)
- Maquette / cahier : « num: 'ACH-' + g + '-2027-' » (demo/app-occasion.js:57 : la maquette garde le numéro de la séquence et range le n° de police en n° du fournisseur, comme 2-base l.99)
- Nature : Changement voulu
- Proposition :
  - Une facture d'achat a trois sources : la saisie, l'API, le livre. Celle du livre naît validée du rachat à un particulier, sans fiche de fournisseur, avec le bon signé en pièce et sans TVA déductible ; elle ne se modifie ni ne se retourne.
  - Elle prend le numéro de la séquence du magasin et le n° de police en n° d'origine (recommandé, comme 2-base l.99 et la maquette) ; 4 l.47 et ETAT l.54 se réécrivent.

## D · Du livre de police au stock

### ACH-16 · Grand livre du stock : l'objet inscrit justifie l'entrée
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « chaque mouvement désigne le document de son magasin qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession), dans la limite de ses lignes, »
- Maquette / cahier : « objet\_rachete\_id facultatif : (magasin\_id, objet\_rachete\_id) → objets\_rachetes, unique, pour l'entrée de l'objet » (cahier/2-base-de-donnees.md l.102)
- Maquette / cahier : « Ni la ligne lot\_occasion ni la ligne objet\_occasion ne font entrer de stock : l'entrée vient de l'objet inscrit, une fois » (cahier/2-base-de-donnees.md l.106)
- Nature : Changement voulu
- Proposition :
  - Ajouter à la liste l'objet inscrit au livre de police, une seule entrée par objet, unique en base.
  - Une ligne de lot d'une facture validée n'entre aucun stock. Le grand livre reste en ajout seul.

### ACH-17 · Objet d'occasion : stock 0 ou 1, jamais de vente sans stock
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Une vente au-delà du stock disponible est refusée, sauf pour une personne autorisée à »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « les responsables du magasin le sont toujours ; »
- Maquette / cahier : « stock\_quantite 0 ou 1 (CHECK) » (cahier/2-base-de-donnees.md l.101)
- Maquette / cahier : « Sa vente passe stock\_quantite à 0 et le retire des produits à vendre ; un avoir de vente le remet à 1. » (cahier/2-base-de-donnees.md l.110)
- Maquette / cahier : « est déjà vendu : un objet d’occasion est unique. » (demo/app-occasion.js:131)
- Maquette / cahier : « !(p.occ && p.stock <= 0) » (demo/app-listes.js:295)
- Nature : Changement voulu
- Proposition :
  - Un produit d'occasion ne se vend jamais sans stock, même par une personne autorisée.
  - À 0, il quitte la liste à vendre sans s'archiver ; un avoir le remet à 1.
  - Entre deux ventes simultanées du même objet, une seule passe.

### ACH-18 · Prix de vente vide jusqu'à sa saisie, et barème
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « seul le prix de vente TTC est un prix arrondi, une seule fois, quand la facture d'achat ou l'inventaire d'ouverture enregistre le produit. »
- Maquette / cahier : « prix\_vente\_ttc vide tant qu'il n'est pas fixé, et la vente le refuse » (cahier/2-base-de-donnees.md l.101 ; aujourd'hui, `produits.prix_vente_ttc` vaut 0 par défaut)
- Maquette / cahier : « Un objet d’occasion est unique : son prix de vente se fixe ici. » (demo/app-occasion.js:26)
- Maquette / cahier : « Fixez d’abord le prix de vente de l’objet n° » (demo/app-occasion.js:132)
- Nature : Changement voulu
- Proposition : le prix d'un produit d'occasion reste vide jusqu'à sa saisie, et la vente le refuse avant. Question : le barème le propose-t-il ?
  - a) Non, ce prix se saisit toujours à la main (recommandé, comme la maquette).
  - b) Oui, d'après le coût de l'objet.

### ACH-19 · Montants d'un lot de professionnel : HT ou TTC
- Règle actuelle : `CLAUDE.md` — « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible »
- Maquette / cahier : « Total du lot hors TVA » (demo/app-occasion.js:68)
- Maquette / cahier : « const ttcDuLot = l => l.puHt + Math.round(l.puHt * l.t / 100); » (demo/app-occasion.js:14 : le TTC du lot se recalcule)
- Maquette / cahier : « Math.round(prix * 100 / (100 + l.t)) » (demo/app-occasion.js:40 : le HT de chaque part se recalcule)
- Maquette / cahier : « part du prix du rachat (prix payé TTC, coût HT) » (cahier/2-base-de-donnees.md l.85)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Le lot garde le HT, la TVA et le TTC de la facture, saisis et jamais recalculés ; chaque part donne son TTC et son HT, dont la somme égale ceux du lot (recommandé).
  - b) Le HT seul se saisit, et PILIQI calcule le reste, comme la maquette.

### ACH-20 · Avoir fournisseur sur un lot
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « il ne porte que des lignes d'une facture d'achat validée du magasin, chacune liée à sa ligne d'achat, dans la limite de ce qui reste retournable et en stock ; »
- Maquette / cahier : « une erreur se corrige par une mention datée au livre et, pour la facture d'un professionnel, par un avoir fournisseur. » (cahier/2-base-de-donnees.md l.109, RG-OCC-04)
- Maquette / cahier : « if (estLot(l)) return 0; » (demo/app-mag2.js:358 : rien ne se retourne sur une ligne de lot)
- Maquette / cahier : « a.src !== 'livre' » (demo/app-mag2.js:337)
- Nature : Maquette contre cahier
- Proposition : question à l'éditeur.
  - a) Un avoir sur une ligne de lot rend la part pas encore inscrite, sans mouvement, ou un objet inscrit désigné, avec une sortie de stock et une mention au livre (recommandé).
  - b) Aucun avoir sur un lot, comme la maquette : la correction passe par une mention seule.

### ACH-21 · Corriger le prix ou l'objet d'un rachat
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Modifier une facture d'achat validée exige l'autorisation de valider. »
- Maquette / cahier : « La facture créée par le livre suit le rachat (RG-BD-07) ; » (cahier/2-base-de-donnees.md l.109)
- Maquette / cahier : « une mention de correction est ajoutée sur une ligne qu'il a déjà traitée (prix ou objet). » (cahier/4-a-faire-verifier-par-un-professionnel.md l.20 ; rien ne dit ce que la mention change au coût de l'objet, au coût moyen, à la marge et à la TVA déjà déclarée)
- Nature : Point non tranché
- Proposition : question à l'éditeur. Une facture qu'un rachat vise ne se modifie plus.
  - a) La mention ne change que le livre, et le coût reste.
  - b) La mention crée une pièce de correction liée, qui corrige le coût sans toucher la facture (recommandé).

### ACH-22 · Prix des rachats en décimales, somme faite par la base
- Règle actuelle : `CLAUDE.md` — « Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale »
- Règle actuelle : `CLAUDE.md` — « Le protocole de rigueur prime sur eux : semis arrêté, une seule migration de création par table, fournisseurs de la société, montants en centimes. »
- Maquette / cahier : « la somme des prix des rachats d'une ligne ne dépasse pas son total (déclencheur) » (cahier/2-base-de-donnees.md l.84)
- Maquette / cahier : « $table->decimal('prix', 12, 2); » (cahier/3-realisation.md l.97)
- Nature : Écart probable de la maquette
- Proposition : le protocole prime. Les prix et les parts sont en centimes entiers, et le déclencheur additionne des entiers.

### ACH-23 · Lien entre rachat et achat : deux schémas dans le cahier
- Règle actuelle : `CLAUDE.md` — « Clés : en base, toute référence d'une table d'un magasin vers une autre table d'un magasin est une clé composée (magasin_id, …) vers une unicité (magasin_id, id) »
- Maquette / cahier : « (magasin\_id, ligne\_achat\_id) → lignes\_achat » (cahier/2-base-de-donnees.md l.84, table rachats)
- Maquette / cahier : « (magasin\_id, rachat\_id) → rachats, unique » (cahier/2-base-de-donnees.md l.99, table factures\_achat)
- Maquette / cahier : « $table->foreignId('facture_achat_id')->nullable(); » (cahier/3-realisation.md l.95, table rachats : l'onglet 3 diffère de l'onglet 2 et forme une référence circulaire)
- Nature : Point non tranché
- Proposition :
  - Garder l'onglet 2 (recommandé) : le rachat d'un professionnel vise (magasin_id, ligne_achat_id), et la facture du livre vise (magasin_id, rachat_id), unique.
  - Retirer `rachats.facture_achat_id`.

## E · Livre de police

### ACH-24 · Un même IMEI : portée, message, rachat répété
- Règle actuelle : `CLAUDE.md` — « Aucun écran ni aucun message du panneau d'un magasin ne laisse deviner qu'il existe d'autres magasins de la société »
- Règle actuelle : `CLAUDE.md` — « Règles `unique`/`exists` : limitées au magasin ou à la société »
- Maquette / cahier : « Un même IMEI ne s'inscrit pas deux fois. » (cahier/1-cahier-des-charges.md l.396)
- Maquette / cahier : « deja = (S.lpx || {})[d] || []; » (demo/app-livre.js:246 : les lignes de tous les magasins de la société)
- Maquette / cahier : « objet est déjà inscrit au livre (n° ' + y0.n + ') » (demo/app-livre.js:255 : le refus cite le n° d'un autre magasin ; un appareil revendu puis racheté ne s'inscrit plus)
- Maquette / cahier : « if (!L.length) return mg + '-001'; » (demo/app-livre.js:61 : le n° commence par le code du magasin)
- Nature : Écart probable de la maquette
- Proposition : le message ne cite jamais une ligne d'un autre magasin. Question sur la portée :
  - a) Unique parmi les objets encore en stock du magasin (recommandé).
  - b) Unique dans la société, pour toujours, avec un message muet.
  - c) Un avertissement sans refus, comme le suggère « vérifiez qu’il ne s’agit pas du même appareil » (demo/app-livre.js:255).

### ACH-25 · Rachat sans pièce d'identité
- Règle actuelle : aucune (le livre est l'étape 14 de `.claude/feuille-de-route.md`).
- Maquette / cahier : « Complète une pièce oubliée par une mention datée. » (cahier/1-cahier-des-charges.md l.362)
- Maquette / cahier : « Quand la pièce manquait et qu'on la complète après le rachat, la copie est obligatoire » (cahier/4-a-faire-verifier-par-un-professionnel.md l.77)
- Maquette / cahier : « une copie de la pièce est obligatoire pour une pièce complétée après coup » (cahier/2-base-de-donnees.md l.87)
- Maquette / cahier : « piece_identite_numero is not null » (cahier/3-realisation.md l.112, CHECK `rachats_vendeur_identifie`)
- Maquette / cahier : « le numéro de sa pièce d’identité » (demo/app-livre.js:240 : le formulaire refuse un rachat sans pièce ; seules les lignes du semis de la maquette n'en ont pas)
- Nature : Maquette contre cahier
- Proposition : question à l'éditeur.
  - a) Refuser tout rachat sans pièce d'identité ; une pièce oubliée n'est qu'une photo ou le bon signé (recommandé : la loi la demande au rachat).
  - b) Permettre l'inscription sans pièce, marquée, et retirer ces colonnes du CHECK.

### ACH-26 · Effacer la pièce d'identité au bout de dix ans
- Règle actuelle : `CLAUDE.md` — « documents, registres et journaux se conservent 10 ans, sans aucune purge, hors les effacements listés »
- Règle actuelle : `.claude/rules/caisse-et-clotures.md` — « Seules s'effacent, à leur échéance : »
- Maquette / cahier : « Elle s'efface au bout des dix ans. » (cahier/1-cahier-des-charges.md l.398 ; l'effacement manque à la liste)
- Maquette / cahier : « et elle s'efface avec la ligne du livre. » (cahier/4-a-faire-verifier-par-un-professionnel.md l.83)
- Maquette / cahier : « Une pièce, un rachat ou un livre ne se supprime pas » (cahier/2-base-de-donnees.md l.25)
- Maquette / cahier : « type_vendeur = 'particulier' and vendeur_prenom is not null » (cahier/3-realisation.md l.112 : le CHECK, comme le refus de toute mise à jour, empêche l'effacement)
- Nature : Point non tranché
- Proposition :
  - Ajouter à la liste : dix ans après le rachat, l'identité du vendeur, sa pièce et sa copie s'effacent ; la ligne reste (recommandé, contre 4 l.83).
  - Le nom du vendeur sur la facture du livre s'efface de même. Le CHECK et le déclencheur permettent ce seul effacement.

### ACH-27 · Le cabinet lit le livre et le registre
- Règle actuelle : aucune (le livre est l'étape 14 de `.claude/feuille-de-route.md`).
- Maquette / cahier : « Espace cabinet, dossier, Stock, Livre de police, en lecture ; aucun bouton d'écriture » (cahier/1-cahier-des-charges.md l.364)
- Maquette / cahier : « registre des téléphones avec IMEI, registre des dépôts » (cahier/1-cahier-des-charges.md l.1068)
- Maquette / cahier : « Il n'ouvre ni leurs écrans, ni la liste de leurs clients, ni celle de leurs fournisseurs » (cahier/1-cahier-des-charges.md l.1079, RG-M18-07)
- Maquette / cahier : « huit lignes : factures (toutes celles du magasin), paiements, avoirs, clôtures de caisse (toutes), factures d'achat, avoirs fournisseur, charges, téléchargement par période » (cahier/2-base-de-donnees.md l.54 : aucune case pour le livre)
- Maquette / cahier : « { k: 'stock', l: 'Stock et occasions', n: stockAlerts(d, 'cab') } » (demo/app-fin2.js:204)
- Maquette / cahier : « btn('Marquer contrôlé', 'lpchk', { d, n: y.n }, 'q s') » (demo/app-livre.js:111 et demo/app-fin3.js:607)
- Maquette / cahier : « un seul endroit, et un mot qui ne laisse pas croire que le cabinet garantit le livre. » (cahier/4-a-faire-verifier-par-un-professionnel.md l.21)
- Maquette / cahier : « controle\_le, controle\_par → users du cabinet » (cahier/2-base-de-donnees.md l.89)
- Nature : Maquette contre cahier
- Proposition : question à l'éditeur. Dans tous les cas, l'état Traitée de LP1 remplace le bouton de contrôle.
  - a) Une neuvième case, en lecture, que la société coche, pour le livre et le registre des objets ; ces lectures s'ajoutent à `isolation-et-lectures.md` (recommandé).
  - b) Le cabinet ne voit que les factures d'achat du livre (RG-M18-07).
  - c) La lecture est toujours ouverte.

### ACH-28 · Le cabinet ne saisit plus d'achats ni d'inventaires
- Règle actuelle : `.claude/rules/cabinets.md` — « en ajoute parmi celles des achats et du stock (factures d'achat, avoirs fournisseur, fournisseurs, inventaires, et la création des produits qu'ils font naître ; jamais celle d'un service) »
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « un compte du cabinet lié seulement pour un inventaire de comptage, si le client lui accorde les inventaires. »
- Règle actuelle : `.claude/feuille-de-route.md` — « un compte du cabinet lié seulement pour un inventaire de comptage, si le client lui accorde les inventaires. » (étape 7)
- Maquette / cahier : « Il ne saisit rien dans un magasin : la société saisit ses factures d'achat, le cabinet les lit. » (cahier/1-cahier-des-charges.md l.1079)
- Maquette / cahier : « la saisie d'achats par le cabinet est retirée » (ETAT.md l.68)
- Nature : Fonction de PILIQI retirée
- Proposition :
  - Faire confirmer le retrait par l'éditeur.
  - Réécrire ensuite `cabinets.md`, `achats-et-stock.md` et l'étape 7, et retirer du code les autorisations d'achat et de stock du cabinet.

### ACH-29 · Quelles sociétés tiennent un livre
- Règle actuelle : `.claude/rules/societe-et-magasins.md` — « Une société de services n'a ni produits, ni stock, ni achats de marchandises »
- Maquette / cahier : « Toute entreprise dont l'activité comporte la vente d'objets usagés ou achetés à d'autres que leur fabricant ou un commerçant (code pénal, art. 321-7). » (cahier/1-cahier-des-charges.md l.355)
- Maquette / cahier : « const rachete = d => ['tel', 'occ'].includes((DOS[d] || {}).shop); » (demo/app-livre.js:48 : un sous-type de commerce que PILIQI n'a pas)
- Nature : Point non tranché
- Proposition : question à l'éditeur ; jamais une société de services.
  - a) Toute société Commerce ou atelier peut ouvrir un livre, après sa déclaration à la préfecture (recommandé).
  - b) Un sous-type d'activité choisi à l'inscription.
  - c) Une option de chaque magasin.

### ACH-30 · Rachat payé en espèces et caisse
- Règle actuelle : aucune (les règles de la caisse ne connaissent aucune sortie d'espèces).
- Maquette / cahier : « Piliqi refuse un rachat de plus de 1 000 € réglé en espèces ; 1 000 € tout rond reste permis. » (cahier/1-cahier-des-charges.md l.395)
- Maquette / cahier : « prix, mode de paiement ; espèces au plus 1 000 € (CHECK) » (cahier/2-base-de-donnees.md l.84)
- Maquette / cahier : « pay: v('pay') » (demo/app-livre.js:280 : le mode est noté, sans lien avec une caisse)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Un rachat payé en espèces sort de la caisse de qui l'inscrit, par une sortie justifiée par le rachat et comptée à la fermeture (recommandé).
  - b) Les espèces viennent d'ailleurs, et PILIQI ne note que le mode.

## F · TVA sur la marge

### ACH-31 · TVA sur la marge : formule et taux
- Règle actuelle : `CLAUDE.md` — « la TVA d'une ligne est son TTC × taux ÷ (1 + taux), arrondie une fois au centime le plus proche »
- Règle actuelle : `CLAUDE.md` — « aucune TVA ne s'affiche en franchise en base (pas même zéro) »
- Maquette / cahier : « TVA = marge TTC × 20/120 ; une marge négative ne se compense pas. » (cahier/1-cahier-des-charges.md l.696, EF-M08-15 : taux écrit en dur)
- Maquette / cahier : « La TVA due se calcule sur la marge : (prix de vente − prix d'achat de l'objet) × taux ÷ (100 + taux). » (cahier/4-a-faire-verifier-par-un-professionnel.md l.50)
- Maquette / cahier : « const t0 = tauxNormalDuMag(d, g), m = c.ttc - o.pa - (o.fr || 0); » (demo/app-occasion.js:117 : taux normal du magasin)
- Maquette / cahier : « Marge TTC × 20/120 » (demo/app-fin3.js:591)
- Nature : Changement voulu
- Proposition :
  - La TVA d'une ligne d'occasion vaut sa marge TTC × taux ÷ (100 + taux), au taux normal du territoire du magasin (`prix-et-tva.md`) ; un territoire sans TVA n'en a pas.
  - Elle s'arrondit une fois, à la vente, vaut 0 si la marge est négative, et ne s'affiche pas sur la facture.
  - En franchise en base, il n'y a ni marge taxée ni colonne Marge.

### ACH-32 · Frais de remise en état dans la marge
- Règle actuelle : aucune.
- Maquette / cahier : « m = c.ttc - o.pa - (o.fr || 0) » (demo/app-occasion.js:117)
- Maquette / cahier : « s + o.pa + (o.fr || 0) » (demo/app-fin3.js:567)
- Maquette / cahier : « prix de vente moins prix d'achat facturé » (cahier/1-cahier-des-charges.md l.696)
- Maquette / cahier : « (prix de vente − prix d'achat de l'objet) » (cahier/4-a-faire-verifier-par-un-professionnel.md l.50)
- Nature : Maquette contre cahier
- Proposition :
  - Suivre le cahier : la marge ne retire que le prix d'achat.
  - À ma connaissance, la loi n'y ajoute pas les frais de remise en état, dont la TVA se déduit à part. Je n'en suis pas sûr : à vérifier sur le BOFiP avant le code.

### ACH-33 · Globalisation et option pour le régime général
- Règle actuelle : `CLAUDE.md` — « sans jamais recalculer la TVA d'un total »
- Règle actuelle : `CLAUDE.md` — « Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, à son enregistrement »
- Maquette / cahier : « Globalisation facultative par période de déclaration (art. L. 252-14) : un excédent d'achats se reporte, sans remboursement. » (cahier/1-cahier-des-charges.md l.696, P1 ; la maquette n'a ni l'une ni l'autre : aucun `globalis` dans demo/app-*.js)
- Maquette / cahier : « Option pour le régime général, opération par opération (art. L. 252-8). » (cahier/1-cahier-des-charges.md l.696)
- Nature : Maquette contre cahier
- Proposition : question à l'éditeur. La globalisation calcule la TVA sur la marge d'une période, donc sur un total.
  - a) D'abord objet par objet ; la globalisation et l'option viennent avec la partie 7 (recommandé).
  - b) Tout dès le premier lot, avec une exception écrite à la règle du total.

## G · Registre, dépôt-vente, ouverture

### ACH-34 · Registre des objets : statuts et origines
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base »
- Maquette / cahier : « o.st === 'atelier' ? 'En atelier' : o.st === 'reserve' ? 'Réservé' » (demo/app-fin3.js:595 : le registre est une liste à part, `SEED.REG`, avec ses statuts)
- Maquette / cahier : « o.orig === 'reco' ? esc(o.four || 'Reconditionneur') » (demo/app-fin3.js:592)
- Maquette / cahier : « 7 · Registre des objets, dépôt-vente, TVA sur la marge » (cahier/2-base-de-donnees.md l.120 : partie pas encore écrite)
- Nature : Point non tranché
- Proposition : le registre est une vue des produits d'occasion, de leurs lignes du livre et de leurs mouvements, pas un second stock (recommandé). Les statuts En atelier et Réservé ne bougent pas le stock.

### ACH-35 · Dépôt-vente
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Un produit y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture »
- Maquette / cahier : « Le livre vaut aussi pour les objets reçus en dépôt-vente. » (cahier/1-cahier-des-charges.md l.355)
- Maquette / cahier : « Dépôt-vente au nom du magasin : régime de la marge, la marge étant le prix facturé moins la somme nette reversée au déposant. » (cahier/1-cahier-des-charges.md l.697)
- Maquette / cahier : « card('Registre des dépôts' » (demo/app-fin3.js:647 : un registre à part ; le livre de la maquette n'a aucun dépôt, aucun `dépôt` dans demo/app-livre.js)
- Nature : Maquette contre cahier
- Proposition : question à l'éditeur.
  - a) Un contrat de dépôt devient une nouvelle source de produit d'occasion, inscrit au livre et vendu sur la marge au nom du magasin, dans la partie 7 (recommandé).
  - b) Le dépôt-vente reste hors de PILIQI pour l'instant.

### ACH-36 · Objets d'occasion déjà en stock à l'ouverture
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « sa validation crée ses produits, entre leur stock au coût saisi, sans TVA ni fournisseur, et s'inscrit au journal d'audit. »
- Maquette / cahier : « Il n’entre pas dans PILIQI » (demo/app-livre.js:376, l'ancien livre papier ; rien ne dit comment un objet racheté avant PILIQI se revend sur la marge)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Une ligne d'inventaire d'ouverture peut être un objet d'occasion au régime de la marge, avec son prix d'achat et son n° dans l'ancien livre, en stock 1 (recommandé).
  - b) Ces objets se revendent en TVA normale.

### ACH-37 · Objet d'occasion acheté à un commerçant hors d'un lot
- Règle actuelle : aucune.
- Maquette / cahier : « achetés à d'autres que leur fabricant ou un commerçant » (cahier/1-cahier-des-charges.md l.355 : la loi n'exige pas le livre pour un achat à un commerçant)
- Maquette / cahier : « Le livre la référence ensuite, en une ou plusieurs fois. » (cahier/2-base-de-donnees.md l.95 : le cahier y fait pourtant passer les lots de professionnels)
- Maquette / cahier : « o.orig === 'reco' » (demo/app-fin3.js:592 : objets de reconditionneur, sans dire comment ils entrent)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Tout objet d'occasion vendu sur la marge passe par le livre, même acheté à un commerçant (recommandé : un seul chemin, plus prudent que la loi).
  - b) Une ligne d'achat ordinaire peut se marquer au régime de la marge, sans le livre.

### ACH-38 · Référence du produit = n° de l'objet
- Règle actuelle : `.claude/rules/catalogue.md` — « Une référence produit est unique dans le magasin sans tenir compte de la casse »
- Règle actuelle : `.claude/rules/catalogue.md` — « elle se génère comme une séquence du magasin, sans code de magasin ni année. »
- Maquette / cahier : « reference = n° de l'objet, déjà unique dans le magasin » (cahier/2-base-de-donnees.md l.101 : unique parmi les rachats, pas parmi les références saisies à la main)
- Maquette / cahier : « if (!L.length) return mg + '-001'; » (demo/app-livre.js:61)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Une forme de référence réservée aux objets, refusée à la saisie manuelle (recommandé).
  - b) Le n° du livre seul, avec un refus à l'inscription en cas de collision.

## H · Catalogue

### ACH-39 · Fiche produit : majuscules, code-barres unique, taux fermés
- Règle actuelle : `.claude/rules/catalogue.md` — « et s'enregistre telle que saisie »
- Règle actuelle : `.claude/rules/catalogue.md` — « Un produit se cherche aussi par son code-barres scanné. »
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « Le taux de TVA se saisit librement, 20 % par défaut »
- Maquette / cahier : « .toUpperCase(); if (M.produits.some » (demo/app-mag2.js:239)
- Maquette / cahier : « Ce code-barres est déjà celui d’un autre produit du magasin. » (demo/app-mag2.js:237 ; le code actuel n'a qu'un index simple)
- Maquette / cahier : « [20, 10, 5.5, 2.1, 0] » (demo/app-mag2.js:231)
- Nature : Écart probable de la maquette
- Proposition :
  - Garder la règle : référence telle que saisie, taux libre.
  - Pas d'unicité du code-barres (recommandé) : un IMEI revient sur un appareil racheté après sa vente (ACH-24).

### ACH-40 · Produits : ni archivage ni restauration
- Règle actuelle : `.claude/rules/catalogue.md` — « Une fiche ne se supprime pas : elle s'archive, n'est plus proposée, reste lisible sur les anciens documents et se restaure. »
- Maquette / cahier : « 'produit.archiver': 'Produits : archiver et restaurer' » (demo/app-auts.js:12 : la case existe)
- Maquette / cahier : « M.produits.filter(p => !p.arch && » (demo/app-listes.js:295 : aucun bouton n'archive un produit, aucune vue ne montre les archivés ; seuls les clients et les fournisseurs ont ce bouton)
- Nature : Fonction de PILIQI retirée
- Proposition : garder l'archivage et la restauration (oubli probable). Un objet d'occasion vendu ne s'archive pas : son stock 0 le sort de la liste (ACH-17).

### ACH-41 · Services : retirés de la caisse, jamais archivés
- Règle actuelle : `.claude/rules/catalogue.md` — « Une fiche ne se supprime pas : elle s'archive »
- Maquette / cahier : « Éteint, le service n’est plus proposé aux ventes ; il reste sur ses anciens documents. » (demo/app-mag2.js:264 ; le code actuel fait de même, `ServicePolicy`)
- Maquette / cahier : « 'Retirés de la caisse' » (demo/app-listes.js:343)
- Nature : Point non tranché
- Proposition : écrire la règle : un service ne s'archive pas. Il se retire de la caisse et des ventes, reste sur ses documents et s'y remet ; il n'a ni stock ni achat.

### ACH-42 · Barème : formules d'arrondi
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « un prix en 9 (la dizaine d'euros la plus proche, moins 1 €), l'euro le plus proche ou le multiple de 5 € le plus proche. »
- Règle actuelle : `.claude/rules/prix-et-tva.md` — « La formule se calcule sur le prix exact (le prix d'achat au dix-millième plus le bénéfice, fois 1 + TVA), jamais sur le prix déjà arrondi au centime ; le milieu monte. »
- Maquette / cahier : « const FORMULES = [['neuf', 'Finir par ,90 (ex. 24,90 €)'], ['nn', 'Finir par ,99 (ex. 24,99 €)'], ['euro', 'À l’euro supérieur (ex. 25,00 €)']]; » (demo/app-mag2.js:433, écrans 026 et 064)
- Maquette / cahier : « let ttc = Math.round(ht * (1 + t / 100)); » (demo/app-mag2.js:436 : la formule part du prix arrondi au centime)
- Nature : Écart probable de la maquette
- Proposition : garder la règle, ses trois formules et le calcul sur le prix exact. Corriger les écrans 026 et 064.

### ACH-43 · L'étape 14 avance
- Règle actuelle : `.claude/feuille-de-route.md` — « 14. [ ] Achats auprès de particuliers, pour les sociétés qui ont des articles (registre des objets achetés, régime de TVA sur marge). »
- Maquette / cahier : « ## Partie 4 · Livre de police » (cahier/2-base-de-donnees.md l.75 : le livre passe avant les parties 5 à 7)
- Maquette / cahier : « 7 · Registre des objets, dépôt-vente, TVA sur la marge » (cahier/2-base-de-donnees.md l.120 ; la revente sur la marge objet par objet, 4 l.50, est déjà dans la maquette)
- Nature : Changement voulu
- Proposition : l'étape 14 se partage en deux.
  - Avec la partie 4 : le livre de police, les objets d'occasion et la vente sur la marge objet par objet.
  - Avec la partie 7 : le registre, le dépôt-vente et la globalisation.

## I · Compléments

### ACH-44 · Partage du prix d'un lot entre ses objets
- Règle actuelle : aucune.
- Maquette / cahier : « Comment répartir le prix d'un lot entre ses objets : au prorata des prix de revente prévus, à parts égales, ou librement par le magasin comme aujourd'hui ? » (cahier/4-a-faire-verifier-par-un-professionnel.md l.34)
- Maquette / cahier : « Le prix total se répartit entre les objets : la somme des parts doit égaler le prix, et la marge de chaque objet se calcule sur sa part. » (cahier/1-cahier-des-charges.md l.401)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Librement par le magasin, la somme des parts égale au centime près (recommandé, comme la maquette).
  - b) Au prorata des prix de revente prévus.
  - c) À parts égales.

### ACH-45 · Plafond des espèces d'un lot de professionnel inscrit en plusieurs fois
- Règle actuelle : aucune.
- Maquette / cahier : « Le plafond des espèces porte sur le prix total du lot » (cahier/1-cahier-des-charges.md l.401)
- Maquette / cahier : « prix, mode de paiement ; espèces au plus 1 000 € (CHECK) » (cahier/2-base-de-donnees.md l.84 : le contrôle porte sur chaque rachat, alors qu'un lot de professionnel peut s'inscrire en plusieurs fois)
- Nature : Point non tranché
- Proposition : question à l'éditeur.
  - a) Le plafond porte sur le total de la facture d'achat du professionnel (recommandé : sinon, chaque inscription le contourne).
  - b) Le plafond porte sur chaque rachat inscrit.

### ACH-46 · Modifier une facture d'achat validée
- Règle actuelle : `.claude/rules/achats-et-stock.md` — « Modifier une facture d'achat validée exige l'autorisation de valider. »
- Maquette / cahier : « if (retourPossible) acts.push(fiBtn('Créer un avoir fournisseur', 'avfnew', { id: a.id }, { c: 'gray' })); » (demo/app-mag2.js:340 : une facture validée n'offre que l'avoir et la pièce, aucun bouton de modification)
- Maquette / cahier : « La facture créée par le livre suit le rachat (RG-BD-07) ; » (cahier/2-base-de-donnees.md l.109)
- Nature : Fonction de PILIQI retirée
- Proposition : question à l'éditeur.
  - a) Garder la modification d'un achat saisi à la main, avec le droit de valider, mais la refuser dès qu'un rachat ou un avoir le vise (recommandé).
  - b) Plus aucune modification après la validation, comme la maquette : la correction passe par un avoir fournisseur.

## Nouveautés du thème sans règle
- Un livre de police par magasin : déclaration préalable, récépissé, ouverture et clôture, ancien livre papier noté.
- Rachat à un particulier ou à un professionnel, en lot de vingt objets au plus. Le bon de rachat s'imprime et se signe.
- Mentions datées au livre ; copie de la pièce pour une pièce complétée.
- PDF « Présenter le livre ».
- Contrôle de l'IMEI (15 chiffres, clé de Luhn) ; état Hors service sans numéro.
- Plafond des espèces de 1 000 € sur un rachat.
- Autorisation « Livre de police : inscrire un rachat », cochée par affectation.
- Ligne « Lot d'occasion » d'une facture d'achat et reste à inscrire.
- Produit d'occasion : stock 1, régime normal ou marge, tuile « Prix à fixer ».
- Mention « Régime particulier – Biens d'occasion » et colonne TVA « Marge » sur la facture et le ticket.
- Page « Stock et occasions » de la société. Ses lectures entre magasins s'ajoutent à `isolation-et-lectures.md`.
- Contrôles automatiques du livre pour le cabinet : bon manquant, mention sur une ligne traitée.
- Bon de rachat signé dans le ZIP des achats du cabinet.
- Clients : alerte de doublon et compteurs qui filtrent.
- Produits : colonnes « Marge HT » et « Valeur du stock ».
- Fournisseurs : achats de l'année et date du dernier achat.
- Facture d'achat : tableau des objets inscrits au livre.
- Effacement de l'identité du vendeur au bout de dix ans.
