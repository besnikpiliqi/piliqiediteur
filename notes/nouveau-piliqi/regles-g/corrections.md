# Corrections de la maquette et du cahier qui suivent ces règles

Liste seulement : rien n'a été corrigé. Établie le 09/12/2026 sur la copie de `maquette-et-cahier` de `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/` (branche `claude/sauvegarde-maquette-cahier`, commit `9151436b` du 09/12/2026 à 17 h 06 UTC). Les numéros de ligne du rapport du 08/12 venaient d'une copie plus ancienne (`integration/`) ; ceux-ci sont relus dans la copie de ce jour, et certains ont bougé (le contrôle mort de `app-etab.js` est passé de 439 à 446, le refus d'envoi de 462 à 469).

Abréviations : `demo/` = `maquette/demo/` ; `PLAN-BASE` = `PLAN-BASE-DANS-LE-NAVIGATEUR.md` ; `cahier/2` = `cahier/2-base-de-donnees/` ; `cahier/5` = `cahier/5-plan-de-construction.md` ; `cahier/6` = `cahier/6-correspondance-base-maquette.md`.

## Points de départ de la consigne

1. **Retirer `CRT-PSN` (G3).** `demo/app-etab.js:25`, tableau `CAT_MULTIMEDIA` : retirer l'élément `['CRT-PSN', 'Carte cadeau jeux 25 €', 2500]`. Aucune autre ligne de `demo/` ne cite `CRT-PSN` ni « Carte cadeau » ; puis reconstruire, tester, republier la démonstration.
2. **La carte cadeau de `app-etab.js:25` (G3).** Même ligne que le point 1 : c'est la seule carte cadeau de la maquette. Dans le code existant (hors maquette), deux tests nomment un produit « Carte cadeau » (`tests/Feature/Stock/VenteSansStockTest.php:168`, `tests/Feature/Filament/SelecteurDeProduitsTest.php:146`) : le nom de la donnée de départ se change dans le lot qui reprend ces tests, sans toucher à une assertion ; `cahier/7-tests-de-piliqi/tests-existants/` le note à leur ligne.
3. **Le contrôle des dates du devis (G8).**
   - `demo/app-vente.js:457-471`, `validerLaVente(B, M, d, kind)` : pour `kind === 'devis'`, refuser `B.val` antérieure à `TODAY` (« La date de validité ne peut pas être passée. ») et `B.dfin`, ou `B.ddeb`, antérieure à `TODAY` (« La date prévue de la livraison ou de la prestation ne peut pas être passée. »), dans `e.val`, `e.dfin`, `e.ddeb`, au calendrier de l'établissement.
   - `demo/app-etab.js:446` : `if (val < TODAY) return fiRefuse('La date de validité est déjà passée.');` est dans `pgDevisForm` de `app-etab.js:436`, que `demo/app-vente.js:491` remplace : code mort, à retirer quand le module 7 rebranche `pgDevisForm` (`PLAN-BASE:1778-1779`).
   - `demo/app-etab.js:469` (`F.dvenv` refuse un devis dont la validité est dépassée) : reste, c'est `documents-de-vente.md:86`.
4. **Le contrôle de saisie de G8 dans `app-vente.js:86`.** `demo/app-vente.js:86` (`fx.text('val', 'Valide jusqu’au', { type: 'date', … })`) et `:90` (`fx.text('dfin', … 'Date prévue de la livraison ou de la prestation' …)`) : pour un devis, ajouter l'attribut `min` égal au jour de l'établissement, qui ne change que l'affichage, sans appel au serveur ; le refus de `validerLaVente` (point 3) et celui du serveur restent, le navigateur ne garantissant rien. `PLAN-BASE` module 7 (`:1736`) et `cahier/5` L25 (`:1191`) : ajouter les tests (date d'hier refusée, date du jour acceptée, à la saisie et par requête forgée, en navigateur).
5. **`b2bint_invoices` au module 9 et en L41 (G7).**
   - `PLAN-BASE:1933-1938` (gestes du module 9) : ajouter la conversion en Factur-X par SUPER PDP et la lecture du rapport de validation dans `pdp.deposer` (`:1935`), et un geste `ereporting.international.deposer` (`b2bint_invoices`, sens « out » et « in »).
   - `PLAN-BASE:1952` (« **Règles à réécrire** : aucune ») : nommer les deux puces nouvelles de `facture-electronique.md` (« Émission », « E-reporting des opérations internationales entre professionnels »).
   - `PLAN-BASE:1954-1965` (tests du module 9) : un client professionnel non établi en France ne reçoit pas de facture électronique et entre dans le sens « out » ; une acquisition intracommunautaire et un service autoliquidé entrent dans le sens « in » ; une importation n'y entre jamais.
   - `cahier/5:1621` (L39, « en Factur-X ») et `:1636` (test « le PDF porte le XML ») : dire que SUPER PDP convertit et que PILIQI lit le rapport de validation ; le test reste vrai sur le fichier converti.
   - `cahier/5:1666` (L41, « But » : « déclarer les ventes aux particuliers et les encaissements des services ») : ajouter l'e-reporting des opérations internationales, ses deux sens et ses tests ; `:1676` (« Règles appliquées ») : ajouter les deux puces nouvelles.
   - Code existant : `Facture::relevantDeLeInvoicing()` (« simplification provisoire » qui envoie tout professionnel en facture électronique) suit le circuit en L39 ; `cahier/8-reprise-du-code-existant/` le dit à sa ligne.
6. **`preuve.annuler` et `detaxe.annulation` au module 7 (G4, G10).**
   - `PLAN-BASE:1772-1774` (gestes « Preuves ») : ajouter `preuve.annuler` (motif obligatoire, ajout seul, par qui note les preuves) et `detaxe.annulation` (date, auteur, n° du nouveau bordereau, ajout seul, par qui note les bordereaux) ; `preuve.noter` exige « Établie par ».
   - `PLAN-BASE` module 6, avoirs (`:1674-1676`) : l'avertissement à l'émission d'un avoir sur un ticket qui porte un bordereau (L23).
   - Tests du module 7 : une preuve annulée ne compte plus ; deux « Établie par » égaux, ou égaux à la société ou au client, laissent la preuve incomplète, sans bloquer la vente ; un bordereau annulé ne reçoit plus de visa ; après le visa, l'avoir rend le prix sans TVA ; concurrence : deux annulations de la même preuve n'en gardent qu'une.
   - La maquette n'a encore aucun écran pour noter une preuve (`demo/base/schema.js:4714`, table `preuves_operation`, sans geste) : l'écran de la preuve et de son annulation est à concevoir au module 7.
7. **`tva-exigible-et-regimes.md:28` et `:69` (G6).** Les deux phrases sont réécrites dans `textes.md` (G6). Dans la maquette, ce qui les suit :
   - `demo/app-fin3.js:412`, `:417`, `:477`, `:485`, `:496` (lignes de la CA3 « TVA autoliquidée (achats dans l’Union, importations) », « Importations », tirées de données fictives `V.auto`, `f.aic`, `f.imp`, `c.A4`, `c.imp`) : les tirer des achats validés de l'établissement (acquisitions et importations), au module 10 (L35).
   - `demo/app-real2.js:378` (tuile « TVA collectée » de la page des charges) : compter l'autoliquidation des achats de marchandises.
   - `demo/app-fin3.js:471` (« chiffre d’affaires, acquisitions taxables comprises ») : le message du seuil dit qu'il ne voit que les acquisitions entrées par les achats.
8. **La catégorie O (Q427 contre `facture-electronique.md:45`).** En attente de la réponse de l'éditeur (`rapport.md`) ; selon elle :
   - si E revient : `facture-electronique.md:43` et `:45` (règles, par le coordinateur), `PLAN-BASE:1922` (« la prestation à un professionnel qui y est établi en O »), `cahier/5:1633` (test « chaque catégorie de 0 % (G, K, O, E) »), `cahier/4:1113` et `LOIS-COLLECTIVITES-D-OUTRE-MER.md:75` passent de O à E ;
   - si O reste : `cahier/4` reçoit une entrée qui dit que O remplace Q427 pour une raison de norme (règle G2.33), à confirmer au bac à sable de SUPER PDP.
   - Dans les deux cas, `demo/app-vente.js:22` (`prestation_hors_ue`, mention « TVA non applicable – article 259-1° du CGI ») doit citer « art. L. 211-92 du CIBS » pour une facture émise dès le 01/01/2027.

## Autres corrections

### G1 · Ticket transformé en facture
- `demo/app-etab.js:503` (`pgFacture`, fiche d'une facture ou d'un ticket) : bouton « Transformer en facture » sur un ticket entièrement payé, pour qui peut créer un avoir et émettre une facture ; refus clair pour un ticket dû, déjà transformé, repris par un avoir ou qui porte un bordereau.
- `demo/app-etab.js:330` (`pgCaisse`) : retrouver un ticket par son numéro et le transformer.
- `PLAN-BASE:1659-1680` (gestes du module 6) : ajouter `ticket.transformer_en_facture`, avec jeton.
- `cahier/2/avoirs.md` : une nature d'avoir « annulation d'un ticket », la référence du ticket annulé et de la facture née du geste (clés composées `(etablissement_id, …)` vers `factures (etablissement_id, id)`), une unicité qui garantit une seule transformation par ticket.
- `cahier/2/mouvements_stock.md:51-54` (`mouvements_stock_justifies`) : refuser tout mouvement pour cet avoir et cette facture.
- `cahier/5` L21 (`:1028`), L23 (`:1122`), L24 (`:1153`) : le geste, ses refus, la concurrence (deux transformations du même ticket en même temps) ; L41 : l'e-reporting du jour (avoir dans les ventes aux particuliers, facture selon son client).
- `cahier/6:371` (« Ce que les règles disent que la base refuse ») : une ligne pour « la base refuse tout mouvement pour eux ».

### G2 et réponses du 09/12 · Paiement en ligne
- `cahier/5:2424` (L82, « Entrée » : « la règle qui dit au nom de qui s'enregistre un paiement reçu en ligne, tranchée dans la maquette avant le lot (aucune règle ne le dit aujourd'hui …) ») : la règle existe (`paiements-et-avoirs.md`, « Paiement en ligne », décision du 09/12/2026) ; l'entrée devient l'écran de la maquette.
- `cahier/5:2428` (L82, tests) : ajouter le devis qui ne se paie jamais en ligne, le lien retiré quand la facture est soldée, le paiement enregistré sans vendeur, les frais jamais déduits, la contestation en contre-passation ; le test de concurrence existant attend la réponse de l'éditeur sur le trop-perçu.
- `cahier/2/paiements.md:24` (`mode_paiement`) : ajouter la valeur « paiement en ligne » ; `:29` (`cree_par`, déjà nullable) : une contrainte qui ne le permet vide que pour un paiement de ce mode et pour la contre-passation que PILIQI en fait à sa contestation ; `:74` (contrôle de la nuit « paiements (hors contre-passation) », qui veut un vendeur, `u.id is null`) : en exclure le mode « paiement en ligne » ; une colonne pour l'identifiant de l'événement du prestataire, unique dans l'établissement.
- `PLAN-BASE` module 19 (`:2763`) : l'écran du lien de paiement, à concevoir et à faire accepter par l'éditeur (protocole, point 8) ; module 6 : le mode « Paiement en ligne » dans la clôture du jour et les grands totaux.
- `demo/app-etab.js:36` (`MODES_PAIEMENT`, cinq modes) : ajouter « Paiement en ligne », que lit le tableau « Encaissé par mode » du ticket Z (`demo/app-compta.js:340`) ; `cahier/2/clotures_caisse_personnelles_paiements.md` : un paiement de ce mode et sa contre-passation n'y ont jamais de ligne (règle ajoutée après `caisse-et-clotures.md:27`), contrôle de la nuit à ajouter.

### G4 · Preuves
- `cahier/2/preuves_operation.md:26` (`emetteur`, nul « oui ») : non nul.
- `cahier/2/preuves_operation.md:31` (« Unicités : aucune autre que la clé primaire ») : ajouter `(etablissement_id, id)`, nécessaire à la clé composée d'une annulation.
- `cahier/2` : une table nouvelle en ajout seul, `annulations_preuve_operation` (`etablissement_id`, clé composée vers la preuve, auteur, instant, motif), unique par preuve ; `app:verifier-isolation` la contrôle.

### G5 · Faux ticket Z
- `cahier/2/clotures_caisse.md:49` (`clotures_caisse_ajout_seul_delete`) : dire sa seule exception, la fonction de l'éditeur qui efface un ticket Z dont la signature manque ou ne se vérifie pas, inscrite au journal d'audit et au journal des événements.
- `cahier/6:371` : la ligne de cette règle.

### G6 · Achats hors de France
- `demo/app-etab2.js:306` (`pgAchatForm`) et `:334` (`pgAchat`) : nature de l'achat (France, acquisition intracommunautaire, importation, fournisseur non établi), date de la livraison, monnaie, taux de change et sa source, déclaration en douane, coût provisoire, frais d'approche rattachés, liste « Dédouanement à compléter », TVA étrangère à régulariser (Q191).
- `PLAN-BASE:1515-1528` (gestes du module 5) : `achat.saisir_declaration_douane`, `achat.rattacher_frais`, `achat.noter_regularisation_tva_etrangere`, `achat.saisir_tva_a_la_main` (Q187, autorisation « Achats : saisir la TVA à la main »).
- `cahier/2/factures_achat.md:45` (`devise varchar(3) EUR`) : ajouter `nature_achat`, `date_livraison`, `taux_change numeric(18,8)`, `source_taux_change` (liste fermée), pour l'importation le n°, la date, les droits et la TVA de la déclaration, `cout_provisoire`, la TVA étrangère et l'état de sa régularisation ; `:56` (unicités) inchangées.
- `cahier/2` : une table des frais d'approche, clé composée vers la facture d'achat de l'établissement.
- `cahier/2/mouvements_stock.md:54` : la liste des documents qui justifient un mouvement reçoit la déclaration en douane et la facture de frais, pour la seule correction du coût.
- `cahier/5` L17 (`:882`), L18 (`:930`, gel de la correction du coût après un avoir fournisseur), L35 (`:1507`, lignes de la CA3 tirées des achats).
- `cahier/6:371` : la ligne de `achats-et-stock.md:44` se recite mot pour mot avec sa nouvelle liste.

### G9 · Avoir d'un fournisseur sur une charge
- `cahier/2/charges.md:58` (`nature_correction`, « extourne ou remplacement ») et `:89` (`charges_nature_de_correction_connue`) : une nature « avoir du fournisseur », ou une table à part, au choix du module 10 ; `:86` (`charges_montants_positifs`) interdit un montant négatif : l'avoir garde des montants positifs, son signe venant de sa nature.
- `PLAN-BASE:2046-2053` (gestes du module 10) : `charge.avoir_fournisseur.deposer`, `charge.avoir_fournisseur.valider`.
- `demo/app-fin3.js:33` et `demo/app-real2.js:294` (`pgCharges`, celui que le module 10 rebranche) : l'avoir rattaché, en moins au mois de sa note.
- `cahier/5` L34 (`:1470`), L35 (`:1507`).

### G10 · Détaxe
- `cahier/2/bordereaux_detaxe.md:28-29` : l'unicité `(etablissement_id, id)` existe ; ajouter une table en ajout seul des annulations de bordereau (clé composée vers `bordereaux_detaxe`, auteur, date, n° du nouveau bordereau), unique par bordereau.
- `cahier/2/visas_detaxe.md` : refuser le visa d'un bordereau annulé par l'établissement.
- `cahier/4:1821` et `:2084` (R2) : voir `cahier4.md`.

### Q202 et réponses du 09/12 · Société suspendue ou résiliée
- Module 10 (`PLAN-BASE:1973`) : une société suspendue, résiliée, révoquée ou close ne dépose, ne valide ni ne corrige plus aucune charge ; aucune CA3 ne s'y prépare, ne s'y accepte, ne s'y télétransmet ni ne s'y note ; la page TVA, en lecture seule, dit de déclarer hors de PILIQI ; une charge peut désigner un établissement fermé ou cédé, depuis l'espace de la société. Tests : chaque refus, et la reprise au mois en cours après la levée d'une suspension.
- `cahier/5` L34 et L35 : les mêmes cas.
- Module 7 : le visa d'un bordereau se note encore dans une société suspendue, avec le message de report (R18).

### cahier/4 et cahier/6
- `cahier/4` : les entrées R10 à R18 et l'état de R2, textes dans `cahier4.md`.
- `cahier/6:371` : une ligne pour chaque phrase nouvelle qui dit que la base refuse ou garde quelque chose (G1, G4, G5, G6, G10).
