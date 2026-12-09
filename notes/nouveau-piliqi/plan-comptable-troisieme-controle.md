# Troisième contrôle du plan comptable : relecture de la « seconde correction »

Changement relu : `git diff 6dd2eb84 0a441796` dans la copie, branche `travail-modules-etapes`, soit 26 fichiers sous `maquette-et-cahier/`. Copie relue à `0a441796`, sans aucune modification.

## Verdict

**Le changement n'est pas prêt à coder.**

- Défauts : 2 bloquants, 10 à corriger, 6 mineurs.
- Ce qui est juste :
  - les calculs des cas de référence, refaits en centimes : tous équilibrés et justes ;
  - les défauts D1 à D22, traités sur le fond ;
  - `verifier.py`, relancé : il passe (code 0).
- Deux points empêchent pourtant de coder le lot tel qu'il est écrit :
  1. **B1** : l'écriture de liquidation de la CA3, qui ramène les comptes de TVA à zéro et qui corrige D1, se calcule depuis une « CA3 notée » qu'aucune table ne garde. Le plan la range dans `credits_de_tva`, qui ne peut pas la tenir.
  2. **B2** : LP-66 se contredit sur les établissements copiés vers le cabinet. Deux règles de `cabinets.md` s'opposent, et l'éditeur doit trancher.
- Défauts à corriger en priorité :
  - des comptes absents du PCG 2026 dans trois contraintes de la base (A1) : c'est une régression du défaut C5 de la première revue ;
  - la provision du dossier du cabinet comptée deux fois (A2) ;
  - le stock jamais soldé quand aucune ligne de stock n'est proposée (A3) ;
  - les matières premières et les produits finis absents du stock (A4) ;
  - la TVA non déductible oubliée dans les charges constatées d'avance et les factures non parvenues (A5) ;
  - la clôture permise sans à-nouveaux (A6) ;
  - un ordre de lots faux (A8) ;
  - une course entre la remise du FEC et la reprise (A9).

## Vérifications faites

- Lus :
  - CLAUDE.md ;
  - les sept règles demandées, en entier ;
  - `consigne-correction-2.md` et `second-controle.md` ;
  - tout le diff : `troisieme-controle/plan.diff` et `troisieme-controle/cahier.diff` ;
  - les tables de `cahier/2` qu'il touche ou qu'il cite : `credits_de_tva`, `declarations_fiscales`, `documents_remis`, `liens_cabinet`, `cabinets`, `exercices_comptables`, `fec_generes`, `ecritures`, `pieces_dossier`.
- Le droit :
  - le PCG est la version consolidée au 1er janvier 2026 de l'ANC, téléchargée le 09/12/2026 dans `troisieme-controle/sources/pcg2026.pdf` (183 pages) et lue en texte ;
  - les pages citées sont celles imprimées en pied de page ;
  - Légifrance a répondu 403 à toute requête : le Code de commerce n'a pas pu être relu dans son texte, et je cite à sa place l'article du PCG qui le reprend.
- `python3 -B outils/verifier.py`, lancé dans la copie :
  - code 0, aucun échec : C2 à 230 tables, C10 à 66 lectures ;
  - `git status --porcelain --ignored` est identique avant et après (`troisieme-controle/status-avant.txt` et `status-apres.txt`).
- Je n'ai pas relancé les tests Node. Le journal de la correction (`node-2.log`) indique 0 échec.

---

## Défauts bloquants

### B1. La « CA3 notée » n'a aucune table ; le plan la range dans `credits_de_tva`, qui ne peut pas la tenir

**Où**
- Plan, ligne 2234 (reprise) : « le propriétaire note chacune (CA3 notée, `credits_de_tva`, module 10) ».
- Plan, ligne 2298 : la ligne « CA3 déposée ou notée » et son blocage au-delà de la borne.
- Plan, ligne 2874, et module 17, ligne 2979 : « CA3 notées et remboursements de crédit (`credits_de_tva`, `remboursements_credit_tva`) → `declarations_fiscales` ».
- `cahier/5`, L64 (ligne 2167) : « une CA3 notée au-delà de sa borne » bloque la clôture.
- `cahier/4`, CS1, point 9 et sa question.

**Ce qui est faux**

La règle (`charges-et-tva.md`, « CA3 notée ») fait noter à la société, pour chaque CA3 déposée hors de PILIQI :
- sa période ;
- sa ligne 27 ;
- sa TVA nette due ;
- sa date de dépôt ;
- l'accusé de la DGFiP en pièce jointe.

Une erreur s'y corrige « par une nouvelle note de la même période, avec un motif, la dernière valant ». La même règle dit : « rien n'étant gardé d'autre que les déclarations du crédit de départ et les CA3 déposées ou notées ». Ce sont donc deux choses distinctes.

`credits_de_tva` (`cahier/2`) est la table du crédit de départ. Elle ne peut pas porter une CA3 notée :
- son unicité `(societe_id, cadence, periode)` interdit une seconde note de la même période ;
- `credits_de_tva_solde_jamais_positif` (`solde <= 0`) interdit une TVA nette due ;
- elle n'a ni date de dépôt, ni accusé, ni motif.

Aucune autre table ne la porte : grep de `ca3`, `ligne_27`, `depose_le`, `tva_nette` et `accuse` dans les 236 fichiers de tables de `cahier/2`. Aucun geste qui note une CA3 n'est nommé dans le plan : grep de `ca3.`. LP-64 (« les CA3 notées … période, ligne 27 …, date de dépôt, accusé ») lit donc une table qui n'existe pas. Ce trou date du module 10, mais ce changement en fait la source de quatre mécanismes nouveaux :
1. l'écriture de liquidation du journal `TV`, qui corrige D1 et qui est « datée de son dépôt » ;
2. le blocage de la clôture au-delà de la borne, qui suppose de garder le montant déclaré pour le comparer à `TvaDeLaPeriode` ;
3. la reprise, point « déclarations de TVA » ;
4. la copie LP-66.

La CA3 « déposée » par le cabinet lié pose le même problème. Une société en tenue PILIQI qui a un cabinet lié voit sa CA3 préparée, accordée et télétransmise dans le dossier du cabinet (`declarations_fiscales`, table du cabinet). Or les écritures générées se recalculent à chaque fois depuis des données gardées 10 ans (D20 ; plan, ligne 2208), et :
- le module 11, seconde partie, ne cite aucune lecture permise qui lise la CA3 du cabinet ;
- après la fin du lien, rien ne la lit plus (LP-49 ne vaut que « tant que le lien est actif ») ;
- l'écriture `TV` d'un mois figé disparaîtrait alors du FEC, ce qui contredit le test « deux exports … identiques octet pour octet ».

**Preuve**
- Les colonnes et les contraintes de `credits_de_tva.md`.
- `charges-et-tva.md`, « CA3 notée » et « La chaîne part de la période … ».
- Les greps ci-dessus, qui ne rendent rien.

**Correction proposée**

Créer dans la partie 10 de `cahier/2` une table de la société, par exemple `ca3_societe` (`BelongsToSociete`). Une ligne par CA3 déposée ou notée, en ajout seul, la dernière de la période valant, avec :
- `societe_id`, `periode`, `cadence` ;
- `origine`, qui vaut `notee` ou `deposee_par_le_cabinet` ;
- `ligne_27`, `tva_nette_due` et les montants déclarés par ligne qui servent à la borne ;
- `depose_le` ;
- l'accusé en pièce ;
- `motif`, l'auteur et son nom figé ;
- une clé composée `(societe_id, …)`.

La CA3 télétransmise par le cabinet s'y copie à l'accusé, dans la transaction qui le reçoit (« l'accusé de la DGFiP revient dans les deux espaces », `charges-et-tva.md`).

Ce serait toutefois un geste du cabinet qui écrit dans la société, ce que le plan interdit pour les tables de la comptabilité (ligne 2214). Le précédent est la remise d'un document, copiée dans `documents_remis`. Il faut donc une phrase de règle, soumise à l'éditeur, qui permette cette copie au même titre (question Q2). Ensuite :
- LP-64 lit cette table ;
- la liquidation, la borne, la reprise et la copie LP-66 la citent à la place de `credits_de_tva` ;
- `TABLES_ATTENDUES` passe à 231 ;
- `0-controle-verifier-isolation.md` et `0-index.md` sont tenus à jour ;
- la table se crée dans le lot de la TVA de la société (L35).

### B2. LP-66 copie au cabinet les écritures « de tous les établissements », et dit aussitôt qu'elle ne copie jamais « une donnée d'un établissement hors de la déclaration »

**Où**
- Plan, ligne 418 (LP-66) : « écritures validées, générées comprises, de tous les établissements, comme LP-18 », puis « jamais … une donnée d'un établissement hors de la déclaration ».
- Plan, lignes 2872 à 2875 (module 16) : copie de « toutes celles d'un exercice clos, telles que son FEC archivé », puis « jamais copiés : … une donnée d'un établissement hors de la déclaration ».
- Le test, ligne 2901 : seule une charge d'un établissement hors de la déclaration est vérifiée comme non copiée.

**Ce qui est faux**

Une écriture générée se calcule depuis les documents d'un établissement (D20). Elle porte :
- le journal de cet établissement (« journaux par établissement », `comptabilite.md`) ;
- le numéro de la pièce ;
- le libellé ;
- l'auxiliaire du client (`C` et son uuid court) et le nom du client dans `CompAuxLib` ;
- `CodeEtbt` dans le FEC d'une société de plusieurs établissements.

Copier « les écritures de tous les établissements » revient donc à lire les documents de chaque établissement et à les remettre au cabinet, même quand la déclaration, puis le lien qui en naît, n'en ouvrent qu'une sélection. Les deux phrases ne peuvent pas être vraies ensemble. Le code devra en choisir une, ce que le protocole interdit à Claude (`nouveau-piliqi.md` : une contradiction se soumet à l'éditeur).

La contradiction vient des règles elles-mêmes :
- `cabinets.md`, ligne 65 : « Un établissement non choisi n'est ni listé, ni lu, ni compté » ;
- `cabinets.md`, ligne 83, et `isolation-et-lectures.md`, ligne 109 : la copie de « la comptabilité générale de chaque exercice (écritures, lettrages, … FEC) » ;
- LP-18, de son côté, laisse l'expert-comptable déclaré lire l'export de tous les établissements.

**Correction proposée**

Poser la question Q1 (ci-dessous) à l'éditeur, puis réécrire LP-66 et la ligne 2875 dans un seul sens. Quel que soit le sens choisi, ajouter au test de la ligne 2901 :
- une écriture générée d'un établissement hors de la déclaration ;
- un lettrage d'un établissement hors de la déclaration ;
- la colonne `CodeEtbt` d'un FEC archivé.

Chacun est vérifié copié ou non copié, selon la réponse.

---

## Défauts à corriger

### A1. Comptes absents du PCG 2026 dans les listes fermées : les bons comptes sont refusés (régression du défaut C5 de la première revue)

**Où**
- `cahier/2-base-de-donnees/travaux_inventaire_societe.md`, ligne 80 (`travaux_inventaire_societe_comptes_de_son_type`).
- `cahier/2-base-de-donnees/travaux_inventaire.md`, ligne 62 (`travaux_inventaire_comptes_de_son_type`).
- `cahier/2-base-de-donnees/ecritures_societe.md`, ligne 78 (`ecritures_societe_equilibree_a_la_validation`, liste des comptes de rattachement).
- Plan, ligne 2269 (liste des comptes d'inventaire) et ligne 2352 (« Ouverture d'un exercice »).
- `maquette/demo/base/schema.js`, lignes 7945 et 8022, générées.
- Source déjà fausse, hors du diff : `cahier/1`, ligne 762 (« 4286, 4386, 4486, 4687 »).

**Ce qui est faux**

Charges à payer : `IN ('4282', '4286', '4382', '4386', '4486', '1688')`. Produits à recevoir : `IN ('2768', '4287', '4387', '4487', '4687')`. Le PCG du 1er janvier 2026 ne compte ni 4287, ni 4387, ni 4486, ni 4487, ni 4687. Liste des comptes, pages 139 et 140 :
- « 428 Personnel - Charges à payer » : 4282, 4284, 4286 seulement ;
- « 438 Organismes sociaux - Charges à payer » : 4382, 4386 ;
- « 439 Organismes sociaux - Produits à recevoir » ;
- « 448 État - Charges à payer et produits à recevoir » : « 4481 État - Charges à payer » (« 44811 Charges fiscales sur congés à payer », « 44812 Charges à payer ») et « 4482 État - Produits à recevoir » ;
- « 467 Divers comptes débiteurs et produits à recevoir » et « 468 Divers comptes créditeurs et charges à payer », sans subdivision.

4287 et 4387 rangent en outre une créance sous un compte de dette (428 et 438). Le PCG (art. 1131-3, II, page 149) réserve dans la classe 4 « la terminaison 8 … [aux] produits à recevoir et [aux] charges à payer rattachés aux comptes qu'ils concernent », et la terminaison 9 aux opérations de sens contraire (art. 1131-4, II, page 150).

Ce que la base ferait, une fois codée :
- elle refuserait 439, 4482, 44811, 44812, 467, 468 et 4284 (la participation des salariés), et accepterait cinq comptes hors du plan ;
- une charge à payer juste, sur 44812, ne peut alors se passer que par une écriture saisie au journal `IN`, qui ne peut pas être « à extourner » (`ecritures_societe_extourne_d_inventaire` exige l'origine `inventaire`) ;
- à l'ouverture d'un exercice qui suit un FEC remis ou une balance portant 4482, 44812 ou 468, l'extourne d'ouverture n'est ni proposée ni contrôlée, puisque ces comptes sont hors de la liste.

Exemple : une taxe de 1 000,00 € due au 31/12/2026, payée en 2027.
- Au 31/12/2026 : `63…` débit 1 000,00, `44812` crédit 1 000,00. Ce compte est refusé, et une écriture saisie n'est pas extournée.
- En 2027, le paiement passe : `63…` débit 1 000,00, `512` crédit 1 000,00.
- La charge de 2027 compte ainsi 1 000,00 € de trop, faute d'extourne manuelle.

La première revue (`revue.md`, C5) avait déjà relevé « 4686 n'est pas un compte du PCG de 2026 ». La correction l'a retiré (`second-controle.md`, ligne 262), mais en a réintroduit cinq de la même famille.

**Correction proposée**
- Charges à payer : `IN ('4282', '4284', '4286', '4382', '4386', '44811', '44812', '4681', '1688')`.
  - `4681` « Charges à payer diverses » est une subdivision de PILIQI de `468`. `467` et `468` entiers portent aussi des débiteurs et créditeurs ordinaires, qui ne reviennent pas à zéro à l'ouverture : ils ne doivent donc entrer ni dans la liste fermée, ni dans le contrôle de `ecritures_societe_equilibree_a_la_validation`.
  - La participation se dote en `691` (PCG, page 167 : « par le débit … du compte 691 « Participation des salariés aux résultats » »). Le contrôle du compte de résultat doit donc admettre `691` quand `compte_bilan = '4284'`, sinon `4284` reste refusé.
- Produits à recevoir : `IN ('2768', '439', '4482', '4672')`, avec `4672` « Produits à recevoir divers », subdivision de PILIQI de `467` (`4671` sert déjà aux débours, plan, ligne 2259). Le PCG 2026 n'a pas de compte « Personnel - Produits à recevoir », et `425` porte de vraies avances au personnel : c'est une question pour le professionnel, pas une entrée de la liste.
- Le contrôle de l'extourne d'ouverture (`ecritures_societe_equilibree_a_la_validation`) ne vise que ces comptes de rattachement et `408`, `44586`, `418`, `44587`, `486`, `487`, `416`, `462`, jamais un compte général à soldes ordinaires.
- Appliquer les mêmes listes aux deux tables, au plan (lignes 2269 et 2352) et à `cahier/1`, ligne 762.
- Ajouter au test Node de la ligne 2394 : « chaque compte des listes fermées de `travaux_inventaire_societe_comptes_de_son_type` est un compte du PCG 2026 ou une subdivision de PILIQI de même sens ».

### A2. Le dossier du cabinet redote une provision reprise d'ailleurs : `travaux_inventaire` n'a pas de `montant_ouverture`

**Où**
- `cahier/2-base-de-donnees/travaux_inventaire.md`, ligne 71 : « refuse une `variation` différente de `montant` moins celui de la suite, ou de `montant` sans suite ».
- Plan, ligne 2931 (nettoyage du module 17 : « avec les mêmes contraintes »).

**Ce qui est faux**

La correction a ajouté `montant_ouverture` à la seule table de la société, pour le cas 42. Le dossier, lui, ouvre souvent un exercice sans travail de l'exercice précédent :
- après la copie LP-66, qui copie les écritures mais pas `travaux_inventaire_societe` ;
- après un FEC importé (`import.ecritures`) ;
- au premier exercice d'un client.

Une provision venue de ces à-nouveaux n'a donc pas de suite, et sa variation vaut `montant`.

Exemple, le cas 42 vu du dossier :
- à-nouveaux : `1511` crédit 5 000,00 ;
- au 31/12/2027, la provision est réestimée à 3 000,00 ;
- sans suite, la variation vaut +3 000,00 : `6815` débit 3 000,00, `1511` crédit 3 000,00 ;
- `1511` monte à 8 000,00 € au lieu de 3 000,00 €, et le résultat baisse de 5 000,00 € (3 000,00 de dotation au lieu de 2 000,00 de reprise).

Le dossier pourrait contourner le problème par une écriture saisie de reprise, mais le travail validé resterait faux.

**Correction proposée**
- Ajouter `montant_ouverture` à `travaux_inventaire`, avec le même contrôle que la société et la même branche du déclencheur `travaux_inventaire_suite_de_l_exercice_precedent` : solde au plus égal à celui des à-nouveaux du dossier pour ce compte.
- Ajouter au module 17 un cas de référence miroir du cas 42.

### A3. Aucune ligne de stock proposée : `37` garde son solde d'ouverture et la clôture passe

**Où**
- Plan, ligne 2345 : « une ligne de stock par établissement qui suit un stock ».
- Plan, ligne 2344 : `inventaire_societe.valider_stock`, « toutes les lignes de stock de l'exercice ».
- Plan, ligne 2351, et `cahier/5`, L64 (ligne 2167) : la liste des blocages de la clôture.
- `travaux_inventaire_societe.md`, ligne 102 (la variation des stocks).

**Ce qui est faux**

L'écriture de variation débite `6037` de tout le solde de `37` avant elle. Un établissement fermé sans ligne est donc couvert, dès que l'étape « stock » a lieu. Mais rien ne la fait avoir lieu quand aucune ligne n'est proposée, et aucun blocage de la clôture ne vise `37`. Le cas arrive quand plus aucun établissement ne « suit un stock » à la clôture :
- l'établissement est cédé (son stock sort, `societe-et-etablissements.md`, ligne 95) ou fermé ;
- ou « Revente d'articles » a été décochée.

Exemple :
- `37` ouvre 2027 à 3 100,00 € (cas 21) ;
- le seul établissement qui suit un stock est cédé le 30/06/2027 ;
- au 31/12/2027, aucune ligne de stock, donc aucune écriture ;
- `37` reste à 3 100,00 € au bilan pour un stock nul, et le résultat de 2027 est surévalué de 3 100,00 € (le `6037` débit manque).

**Correction proposée**
- PILIQI propose une ligne de stock pour chaque établissement qui a eu un stock dans l'exercice, fermé ou cédé compris : un stock à l'ouverture ou un mouvement dans l'exercice. Sa valeur est « Stock à une date » au dernier jour, souvent 0.
- La clôture est refusée tant que `37` a un solde et que l'étape « stock » n'est pas validée.
- Ajouter un test : « exercice sans établissement qui suit un stock, `37` ouvert à 3 100,00 : la clôture refusée, puis permise après la variation `6037` débit 3 100,00 ».

### A4. Le stock ne connaît que les marchandises (`37`/`6037`) : ni matières premières, ni produits

**Où**
- `travaux_inventaire_societe.md`, ligne 80 : `(type <> 'stock' OR (compte_bilan = '37' AND compte_resultat = '6037'))`.
- Même texte dans `travaux_inventaire.md`, ligne 62.
- Unicité `travaux_inventaire_societe_un_stock_par_etablissement`.
- Plan, ligne 2269 : « `37` et `6037` (stocks de marchandises et leur variation) ».

**Ce qui est faux**

Le PCG (art. 1213, page 162) traite de même :
- les comptes 31 « Matières premières et fournitures » et 32 « Autres approvisionnements », avec 6031 et 6032 ;
- les comptes 33, 34 et 35 (en-cours et produits), avec 7133, 7134 et 7135.

Tout établissement vend des « articles fabriqués ou préparés par l'entreprise » (`achats-et-stock.md`, ligne 21), et la règle renvoie les matières premières à la comptabilité de l'étape 5 (ligne 23). Ce lot est l'étape 5. Un restaurant, une boulangerie ou un artisan doit pourtant inscrire son stock de matières et de produits : « Toute entité contrôle au moins une fois tous les douze mois les données d'inventaire » (PCG, art. 1021-3, page 129, qui reprend C. com., art. L. 123-12). Il ne le peut que par une écriture saisie, sans suite d'un exercice à l'autre.

La source même du lot écrit le stock en `31` : `cahier/1`, ligne 765, « Stocks … 603 / 31 ; 31 / 603 ».

**Correction proposée**
- Le type `stock` admet les paires (`31`, `6031`), (`32`, `6032`), (`33`, `7133`), (`34`, `7134`), (`35`, `7135`) et (`37`, `6037`).
- L'unicité devient `(societe_id, exercice_id, etablissement_id, compte_bilan)`.
- La variation s'écrit compte par compte.
- Seul `37` se propose depuis « Stock à une date ». Les autres comptes se saisissent avec leur pièce (l'état d'inventaire) : voir la question Q5.

### A5. La base d'une charge constatée d'avance et d'une facture non parvenue oublie la TVA non déductible

**Où**
- `travaux_inventaire_societe.md` :
  - ligne 37 : `montant`, « hors taxe d'une facture non parvenue », « part constatée d'avance, hors taxe » ;
  - ligne 38 : `montant_tva` en `44586` ;
  - ligne 42 : `base_prorata`, « hors taxe de la pièce ».
- Plan, ligne 2347 (part constatée d'avance) et ligne 2346 (« compte de charge débit du hors-taxe, `44586` débit de la TVA »).

**Ce qui est faux**

Le plan débite la charge validée de « HT et TVA non déductible » (ligne 2297). Le PCG (art. 1214-48, page 171) écrit, pour le compte 486 : « Il est débité, en fin d'exercice, par le crédit des comptes de charges intéressés ». La quote-part se prend donc sur le montant porté au compte de charge, pas sur le hors-taxe.

Exemple 1, une société en franchise en base :
- abonnement de 1 200,00 € TTC (1 000,00 HT + 200,00 de TVA, non déductible), payé le 01/10/2026 pour 12 mois ;
- la charge porte 1 200,00 ;
- la charge constatée d'avance juste vaut 1 200,00 × 9 ÷ 12 = 900,00 ;
- sur la base hors taxe, elle vaut 1 000,00 × 9 ÷ 12 = 750,00 ;
- la charge de 2026 est surévaluée de 150,00, et celle de 2027 sous-évaluée d'autant.

Exemple 2, la même société, avec la facture non parvenue du cas 35 :
- `6061` débit 250,00 et `44586` débit 50,00 au 31/12/2026 ;
- en 2027, l'extourne crédite `6061` de 250,00, puis la facture débite `6061` de 300,00 TTC, sans déduction ;
- `6061` de 2026 vaut 250,00 au lieu de 300,00 ;
- `44586` porte une TVA que la société ne déduira jamais.

**Correction proposée**
- `base_prorata` et `montant` (fnp, cca) : « montant porté au compte de charge », soit le hors-taxe plus la TVA non déductible.
- `montant_tva` : la seule TVA déductible ; 0 pour une société en franchise en base, en activité exonérée, ou pour une ligne exclue du droit à déduction ; au prorata pour une société mixte.
- Pour une charge constatée d'avance liée à `charge_id`, PILIQI propose la base depuis les lignes de la charge.

### A6. La clôture passe sans à-nouveaux quand l'exercice précédent n'a pas été clos dans PILIQI

**Où**
- Plan, ligne 2351 (contrôles bloquants de la clôture).
- `cahier/5`, L64 (ligne 2167) : « bloquée par un brouillard, une période non figée, … un travail d'inventaire encore proposé ».

**Ce qui est faux**

Les à-nouveaux venus d'ailleurs ne s'écrivent que par `a_nouveaux_societe.valider` (FEC remis, balance), qui est un geste du propriétaire. Aucun blocage ne refuse la clôture d'un exercice en tenue PILIQI dont l'exercice précédent existe dans `exercices_comptables` (tenu par le cabinet ou hors de PILIQI) et qui n'a aucune écriture `AN`. Un tel exercice se clôt alors :
- avec un bilan sans capitaux propres ni soldes d'ouverture ;
- avec un FEC sans à-nouveaux.

Exemple : 2026 est tenu hors de PILIQI, 2027 dans PILIQI, et le propriétaire ne saisit jamais la balance. `512` ne porte que les mouvements de 2027, ce qu'aucun contrôle de la clôture ne relève (« toutes les opérations bancaires affectées » ne compare aucun solde).

**Correction proposée**
- Ajouter un blocage : « un exercice dont l'exercice précédent n'a pas été clos dans PILIQI n'a pas d'à-nouveaux validés ».
- L'exception est le premier exercice d'une société sans comptabilité antérieure, déclarée comme telle.
- Ajouter le test correspondant en L64.

### A7. Les à-nouveaux venus d'une balance ne sont pas rapprochés des comptes que PILIQI continue de mouvementer

**Où**
- Plan, ligne 2354 : « depuis une balance, le compte qui valide en saisit les lignes ».
- Plan, ligne 2233 : à-nouveaux de l'exercice repris, « tenu hors de PILIQI, saisis par le propriétaire depuis la balance ».

**Ce qui est faux**

Les écritures générées de l'exercice suivant continuent de mouvementer les comptes et auxiliaires que PILIQI calcule (plan, lignes 2254 à 2269) :
- `4457111` et les autres comptes par territoire et par taux ;
- `4458511` ;
- `411` par client (`C` et son uuid court), `4117`, `4191` ;
- `401` par fournisseur, `F` ;
- `44567`, `5115` à `5118`, `530`.

Une balance saisie à la main n'a ni ces subdivisions ni ces auxiliaires, et rien ne la rapproche des soldes que PILIQI tire de ses documents.

Exemple :
- la balance de l'expert-comptable porte, au 31/12/2026, `44571` crédit 1 000,00 (TVA de décembre) ;
- en janvier 2027, la liquidation de la CA3 de décembre débite `4457111` de 1 000,00, lus de `TvaDeLaPeriode` ;
- `44571` reste créditeur de 1 000,00 et `4457111` débiteur de 1 000,00, pour toujours ;
- la classe 445 est juste au total, mais aucun compte ne revient à zéro, et le test « chaque `44571…` revient à zéro » échoue ;
- de même, le solde de `411` saisi en un seul compte laisse chaque auxiliaire client négatif dès son premier encaissement, et le lettrage casse.

**Correction proposée**
- Pour un exercice ouvert depuis une balance, PILIQI propose lui-même les soldes des comptes qu'il tient, calculés depuis ses documents au premier jour : clients non soldés par auxiliaire, TVA en attente d'encaissement par taux, acomptes non imputés, factures d'achat non payées, caisse.
- La validation est refusée tant que la balance saisie diffère de ces soldes, compte par compte. Une différence se porte en `471` avec son motif, et `4711` doit être soldé à la clôture.
- Le même rapprochement s'applique au FEC remis, si ses auxiliaires ne sont pas ceux de PILIQI : voir la question Q8.

### A8. Ordre des lots : L64 utilise `documents_remis`, que crée L67

**Où**
- `cahier/5`, L64 (ligne 2167) : « tests : un par chemin (… FEC remis …) (cas 42) » et `a_nouveaux_societe.valider` depuis un FEC remis.
- Plan, ligne 2354 : « depuis un FEC remis, PILIQI propose l'inverse de chacune de ses écritures ».
- `cahier/5`, ligne 333 : « L67 (`documents_remis`) ».

**Ce qui est faux**

Le chemin « FEC remis » des à-nouveaux et son test lisent le FEC de `documents_remis` (nature `fec`). Cette table naît en L67, trois lots plus tard. L64 ne renvoie à L67 que la branche de `exercices_comptables_cloture_dans_l_ordre`. Le point 7 de la consigne est donc enfreint : une table est utilisée avant le lot qui la crée.

**Correction proposée**

Au choix :
- déplacer en L67 le chemin « FEC remis » de `a_nouveaux_societe.valider`, ainsi que le cas 42 et son test, en les inscrivant dans « Part de la société » de L67 ;
- ou créer `documents_remis` avant L64.

### A9. Rien ne refuse en base un FEC remis pour un exercice repris : la course entre la remise et la reprise donne deux FEC

**Où**
- `cahier/2-base-de-donnees/documents_remis.md` : ses seuls déclencheurs sont `documents_remis_seule_la_lecture` et les deux `sans_suppression`, et elle n'a aucune contrainte.
- Plan, ligne 2236 : « refus de `documents_remis` de nature `fec` pour un exercice repris ».
- Le test de L67 : « une remise pour un exercice repris refusée ».

**Ce qui est faux**

Le refus n'existe que dans le geste. Le sens inverse est tenu par la base (`exercices_comptables_tenue_avant_la_premiere_saisie` refuse un changement de tenue quand le FEC est remis), mais pas celui-ci. Deux transactions en lecture validée peuvent donc s'entrecroiser :
1. la sixième étape du dossier (la remise) lit « exercice en `cabinet_lie` » ;
2. `lien.terminer` ou `partage.retirer` du propriétaire fait la reprise ;
3. les deux valident.

L'exercice repris aurait alors un FEC remis et le FEC de la société, deux FEC pour un exercice (BOI-CF-IOR-60-40-20, § 40, cité au plan ligne 2210). CLAUDE.md, point 3, exige ce test de concurrence.

**Correction proposée**
- Ajouter un déclencheur nommé, `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet`. Il refuse une ligne de nature `fec` dont la `periode` n'est pas celle d'un exercice de la société en `cabinet_lie` de ce `lien_id`, sans `reprise_le`. Il prend un verrou sur la ligne de `exercices_comptables`, verrou que la reprise prend aussi.
- Ajouter un test du groupe `concurrence` : la reprise et la remise lancées ensemble, une seule passe.

### A10. Annuler une ligne de stock annule le stock de tous les établissements, puis bloque toute nouvelle validation

**Où**
- Plan, ligne 2344 : `inventaire_societe.annuler`, « son écriture extournée le même jour ».
- `travaux_inventaire_societe.md` :
  - ligne 98 : « pour un stock, toutes les lignes de stock validées de l'exercice portent la même écriture » ;
  - ligne 102 : une seule écriture de variation.
- `ecritures_societe.md` : unicité `ecritures_societe_une_extourne`.

**Ce qui est faux**

Les lignes de stock A et B partagent une écriture de variation. Annuler A :
- extourne l'écriture commune, et donc aussi le stock de B, alors que B reste « validé » sur une écriture extournée ;
- une nouvelle ligne A ne peut plus se valider, car sa nouvelle écriture diffère de celle de B, ce que le déclencheur refuse ;
- l'écriture commune ne s'extourne qu'une fois, par `ecritures_societe_une_extourne`.

Même trou pour tout travail « à extourner » annulé avant la clôture. Son écriture a déjà son extourne, et l'extourne automatique de la clôture, que le texte ne restreint pas, serait refusée par la même unicité : la clôture échouerait.

**Correction proposée**
- `inventaire_societe.annuler` d'une ligne de stock annule toutes les lignes de stock de l'exercice, extourne l'écriture de variation et repropose les lignes.
- Les extournes de la clôture excluent les écritures déjà extournées.
- Ajouter les deux tests.

---

## Défauts mineurs

### M1. Une provision ou une dépréciation reprise à zéro se repropose chaque année

**Où** : plan, ligne 2345 (« la suite de chaque provision et de chaque dépréciation validée de l'exercice précédent, au même montant ») ; cas 38 (2028, suite à 0) ; cas 39 (2027, suite à 0).

**Ce qui est faux** : en 2029, une suite à 0 est reproposée. Comme « un travail d'inventaire encore proposé » bloque la clôture (`cahier/5`, L64), il faut l'écarter chaque année, sans fin.

**Correction** : ne pas proposer la suite d'un travail dont `montant` vaut 0.

### M2. « Le contrôle ne lit aucune autre société » est faux

**Où** : plan, ligne 2213 ; `exercices_comptables.md` (déclencheur `exercices_comptables_cabinet_lie_avec_les_acces_exiges`, « un cabinet vérifié et actif ») ; `cahier/5`, L53.

**Ce qui est faux** : l'état de vérification et d'activité du cabinet est une donnée de la société du cabinet (`cabinets.ordre_verifie_le`, `ordre_retire_le`, statut de sa société), pas une table du lien. La lecture est permise par « Mon cabinet » (`isolation-et-lectures.md`, ligne 100 : « du cabinet lié, son identité, son état de vérification »), mais la phrase du plan est fausse.

**Correction** : écrire « le contrôle lit, en plus des tables du lien, le seul état de vérification et d'activité du cabinet lié (lecture « Mon cabinet ») ».

### M3. LP-66 renvoie à LP-35 pour les CA3 notées

**Où** : plan, ligne 418.

**Ce qui est faux** : LP-35 est la lecture des déclarations du crédit de départ par l'expert-comptable déclaré. La lecture des CA3 notées est LP-64, « par qui y voit la TVA de la société », expert-comptable déclaré compris.

**Correction** : citer LP-64 (et LP-35 pour le crédit de départ), une fois B1 réglé.

### M4. Les listes fermées sont trop étroites pour des écritures courantes

**Où** : `travaux_inventaire_societe.md`, ligne 80.

**Ce qui est faux**
- Une facture non parvenue d'immobilisation (`2…` débit, `4084` crédit ; PCG, page 139 : « 4084 Fournisseurs d'immobilisations ») est refusée : fnp exige `408` et `^6[0-5]`.
- Un avoir à recevoir ou à établir (`4098` « Rabais, remises, ristournes à obtenir et autres avoirs non encore reçus », `4198` « … à accorder et autres avoirs à établir », PCG, page 139) n'a aucun type.
- Une charge ou un produit constaté d'avance financier (`66…`, `76…`) est refusé.

Une écriture saisie au journal `IN` ne peut pas être « à extourner » et ne remplace donc pas ces cas.

**Correction** : admettre `4084` avec `^2`, `66` et `76`, et ajouter deux types, `avoir_a_recevoir` (`4098`, `44586` crédit) et `avoir_a_etablir` (`4198`, `44587` débit), à extourner. Ou dire que ces cas sont hors de PILIQI.

### M5. La case de la ligne de cession ne porte pas le nom de la règle, et deux textes gardent l'ancien

**Où**
- `lignes_facture.md`, ligne 40 : « Cession d'une immobilisation de la société ».
- `cahier/5`, ligne 1562 (L37) : « Cession d'un bien d'investissement de la société ».
- `cahier/4`, ligne 814 (prorata), même nom ancien.

**Ce qui est faux** : la règle nomme la case « Cession d'un bien d'investissement de la société, case de la ligne de vente » (`societe-et-etablissements.md`, ligne 73). Elle l'exclut des cumuls de la franchise (L. 233-15 et L. 233-16) et, par `cahier/4`, du prorata. D10 de la seconde revue la nommait ainsi. La colonne nouvelle doit être cette case, une seule colonne pour les trois usages, et elle doit porter son nom.

**Correction** : renommer le libellé selon la règle et dire dans `lignes_facture.md` que la même colonne sert aux cumuls de la franchise et au prorata.

### M6. La table EF-M10 de `cahier/1` contredit les choix du changement

**Où** : `cahier/1`, lignes 757 à 766.

**Ce qui est faux**
- Créance douteuse : « Extourne au 01/01 : Non, reprise plus tard », alors que le plan extourne le reclassement en `416` (ligne 2348).
- Stocks : « 603 / 31 » (voir A4).
- Comptes 4486 et 4687 (voir A1).

Le cahier prime sur `.claude/rules/` mais pas sur le plan. La contradiction reste ouverte.

**Correction** : aligner la table de `cahier/1` sur le plan, ou soumettre le choix de l'extourne de `416` (point de droit P1).

---

## Points vérifiés sans défaut

- **`travaux_inventaire_societe`**
  - Clés : toutes composées, vers `(societe_id, id)` (exercice, établissement, fournisseur, charge, suite, écriture, comptes) ou `(etablissement_id, id)` (client, facture).
  - Une clé composée ne joue pas quand `etablissement_id` est nul (MATCH SIMPLE). Ici, `travaux_inventaire_societe_tiers_de_son_type` le rend non nul dès qu'un client ou une facture est renseigné.
  - Unicités partielles : limitées à la société.
  - Requêtes de la nuit : une par clé et par compte cité, plus la chaîne « validé sans écriture ».
- **Déclencheurs comptés** dans `0-controle-verifier-isolation.md` (6, 2, 8, 7, 7, 1, 2, 4) : ils égalent ceux des tables, et C4 passe.
- **Journal `IN`**
  - Inventaire daté du dernier jour.
  - Extournes de la clôture et extourne d'ouverture datées du premier jour, une seule par exercice (`ecritures_societe_une_extourne_d_ouverture`).
  - Ordre face aux extournes et exceptions de la période figée nommées : conformes à la consigne.
- **Trois tenues**
  - Refus en base sans tous les accès exigés.
  - Les trois déclencheurs de retrait d'un accès, sauf reprise dans la même transaction.
  - La reprise point par point.
  - Le FEC remis copié dans `documents_remis`, un par exercice.
  - `hors_piliqi` sans FEC ni nom légal.
  - Le tout est conforme à `comptabilite.md` et `cabinets.md`, hormis A9.
- **C10** : 66 lectures, et `LECTURES_PERMISES_DE_LA_REGLE` vaut 66.
- **D10** : la clé composée `(etablissement_id, cession_ligne_facture_id)`, dont l'`etablissement_id` peut être nul, est tenue par `immobilisations_societe_cession_par_sa_ligne`, qui l'exige non nul dès que la ligne de cession est renseignée.

## Les défauts D1 à D22 du second contrôle

| Défaut | État | Remarque |
|---|---|---|
| D1 Liquidation de la CA3 | Calcul réglé : cas 17, 17 bis, 17 ter et 17 quater justes, borne de 0,50 € par ligne | Sa source, la CA3 notée ou déposée, n'existe pas en base (B1) |
| D2 Reprise par le cabinet | Remplacé par la décision de l'éditeur (trois tenues, reprise par la société) | — |
| D3 Acompte d'une prestation | Réglé, cas 6 bis | — |
| D4 Détaxe, reçu d'acompte | Réglé, cas 29 et 30 | — |
| D5 Régime simplifié agricole, dernière CA12 | Réglé, cas 31 et 32, choix dans CS1 | Même source manquante que B1 (« notée ») |
| D6, D7 | Remplacés par les décisions de l'éditeur | — |
| D8 `ValidDate` | Question posée dans CS1 | — |
| D9 Ordre de numérotation | Réglé | — |
| D10 Ligne de cession en base | Réglé : colonne, contrôle, clé composée `(etablissement_id, cession_ligne_facture_id)`, déclencheur, QE14 | Nom de la case : M5 |
| D11 L53 et L55 | Réglé : L53 dépend de L48, L49 et L51 ; déclencheurs en L55 et L67 | — |
| D12 Cas 3 | Réglé | — |
| D13 `6256` | Réglé | — |
| D14 `VP` et `DV` | Réglé | — |
| D15 Dépendance de L57 | Réglé | — |
| D16 Taux des factures de l'éditeur | Réglé (déclencheur `lignes_facture_editeur_taux_du_territoire_du_siege`) | Une doctrine ancienne laisse le prestataire de métropole redevable de la TVA au taux du DOM (rescrit RES n° 2007/03, cité par une recherche). La version en vigueur du BOFiP n'a pas été relue : à confirmer |
| D17 Taux d'ouverture | Réglé | — |
| D18 Démarque inconnue | Réglé (ST1) | — |
| D19 `657` pour une mise au rebut | Réglé (CS1) | — |
| D20 TVA à reverser | Réglé (ST1) | — |
| D21 TGCA | Réglé, cas 33 : 11,54 + 0,46 = 12,00 | — |
| D22 Globalisation | Réglé, cas 34 | — |
| D23 | Remplacé par la décision de l'éditeur | — |

## Cas de référence recalculés en centimes

Tous sont équilibrés, avec des comptes du PCG 2026, pages 136 à 147.

- **6 bis** :
  - facture finale : 83 333 + 16 667 = 100 000 ;
  - imputation : 25 000 + 5 000 = 30 000 ;
  - solde : 70 000 ; TVA virée 16 667 − 5 000 = 11 667 ;
  - `4458511`, `4191` et `411` reviennent à 0, et `4457111` reste créditeur de 16 667.
- **17** :
  - débits 123 456 + 100 + 11 = 123 567, égaux aux crédits 34 567 + 20 000 + 69 000 ;
  - écart 11, sous la borne de 200 (quatre lignes arrondies).
- **17 bis, ter et quater** : `4452`, `44566`, `44567` et `4457111` reviennent à 0.
- **29** : `411` et `4457111` reviennent à 0 après la CA3 d'avril (50 000 − 20 000 = 30 000).
- **30** : 12 000 = 10 000 + 2 000.
- **31** : 1 000 000 = 400 000 + 480 000 + 120 000, et `44581` est soldé.
- **32** : équilibré.
- **33** : 1 154 + 46 = 1 200.
- **35** : `408` et `44586` reviennent à 0, et 25 000 sont comptés une seule fois en 2027.
- **36** : `418` et `44587` reviennent à 0.
- **37** :
  - en mois : 120 000 × 8 ÷ 12 = 80 000 ;
  - en jours : 120 000 × 243 ÷ 365 = 79 890,41, arrondi à 79 890 (243 jours du 01/01 au 31/08/2027, période de 365 jours).
- **20** : en jours, 120 000 × 273 ÷ 365 = 89 753,4, arrondi à 89 753.
- **38** : 500 000 − 200 000 − 300 000 = 0.
- **39** :
  - 248 333 + 49 667 = 298 000 ;
  - la moitié, 124 166,5, s'arrondit à 124 167 ;
  - `416`, `491` et `411` reviennent à 0.
- **40** :
  - 180 000 + 165 050 = 345 050 ;
  - `37` passe de 310 000 à 345 050 ;
  - `397` crédit 20 000.
- **41** : `444` créditeur de 150 000 − 120 000 = 30 000.
- **42** :
  - extourne d'ouverture : 30 000 + 90 000 = 25 000 + 5 000 + 90 000 ;
  - `408`, `44586` et `486` reviennent à 0 ;
  - `1511` passe de 500 000 à 300 000.

## Les cas que la correction n'a pas vus

| Cas | Résultat |
|---|---|
| Exercice de plus ou de moins de 12 mois | Aucune erreur de calcul trouvée : les prorata se comptent sur la période de la pièce, et les extournes et à-nouveaux sur les dates de l'exercice. Point de droit P4 pour un premier exercice de plus de 12 mois. |
| Changement de tenue en cours de lien | La sortie de `cabinet_lie` ne se fait que par la reprise (règle respectée) ; la remise et la reprise peuvent se croiser (A9) ; voir les questions Q3 et Q4. |
| Établissement fermé pendant l'exercice | Couvert par la variation sur tout le solde de `37`, sauf quand plus aucune ligne n'est proposée (A3). |
| Provision reprise à zéro | Écriture juste (cas 38) ; reproposée sans fin (M1) ; redotée dans le dossier (A2). |
| Exercice sans stock | A3. Matières et produits finis : A4. |

## Points de droit à soumettre à un professionnel

- **P1.** Le reclassement d'une créance douteuse en `416` peut-il s'extourner chaque 1er janvier (choix du plan, ligne 2348, pour que les encaissements générés créditent toujours `411`) plutôt que rester en `416` jusqu'au règlement ou à la perte (`cahier/1`, ligne 764) ? Le PCG (liste des comptes) ne tranche pas. La question est déjà posée dans CS1 (`cahier/4`, ligne 2337) ; je la maintiens, et M6 demande d'aligner `cahier/1` sur la réponse.
- **P2.** Charges à payer de congés payés (`4282`, `4382`, `44811`) : extourne à l'ouverture et nouvelle dotation, ou ajustement de la différence (`cahier/1` : « Oui, ou ajustement ») ?
- **P3.** La cession d'un bien mobilier d'investissement qui n'a pas ouvert droit à déduction est exonérée (BOI-TVA-SECT-90-20-10, ancien CGI, art. 261, 3, 1°, a ; référence actuelle à relire). La contrainte `lignes_facture_cession_d_une_immobilisation` (`regime_tva = 'normal'`) admet-elle une ligne exonérée avec son motif ? Exemple : la cession d'un véhicule de tourisme.
- **P4.** Premier exercice de 18 mois : le PCG (art. 1021-3, page 129) exige un contrôle des données d'inventaire « au moins une fois tous les douze mois ». PILIQI doit-il demander un état du stock à 12 mois ?
- **P5.** TVA d'une facture non parvenue pour une société au prorata : `44586` ne porte-t-elle que la part déductible (A5) ?
- **P6.** CA3 notée au-delà de la borne : la question est déjà dans CS1 (clôture bloquée, ou écart en `658`/`758`). Je la maintiens.

## Choix de produit pour l'éditeur

- **Q1 (B2).** La copie au rattachement remet au cabinet la comptabilité générale de la société. Quand la déclaration n'ouvre qu'une sélection d'établissements, faut-il copier les écritures de tous les établissements (`cabinets.md`, ligne 83), ou seulement celles des établissements de la déclaration (`cabinets.md`, ligne 65) ?
  - Ma proposition : copier seulement les écritures, lettrages et lignes du FEC des établissements de la déclaration, plus celles de la société sans établissement, et ne pas copier un FEC archivé qui en contient d'autres.
- **Q2 (B1).** Où garder la CA3 notée et la CA3 déposée par le cabinet ?
  - Ma proposition : une table `ca3_societe` en ajout seul, la dernière note de la période valant. La CA3 du cabinet s'y copie à l'accusé, ce qui demande une phrase de règle qui le permette, comme la copie dans `documents_remis` à la remise (le plan, ligne 2214, interdit sinon à un geste du cabinet d'écrire dans la comptabilité de la société).
- **Q3.** Un cabinet suspendu (« suspend seulement l'accès », `cabinets.md`, ligne 43) laisse l'exercice en `cabinet_lie` sans personne pour le tenir.
  - Ma proposition : une alerte dans l'« À faire » du propriétaire, qui propose la reprise (retrait d'un accès ou fin du lien), sans reprise d'office.
- **Q4.** Le propriétaire qui veut reprendre la tenue sans rien retirer à son cabinet (qui garde la paie ou la liasse) ne le peut aujourd'hui qu'en retirant un accès.
  - Ma proposition : un geste « Reprendre cet exercice dans PILIQI » (`reprise_motif` = `choix_du_proprietaire`), à faire trancher puisque la règle ne prévoit que deux causes.
- **Q5 (A4).** Comment se saisit le stock de matières premières et de produits finis d'un établissement qui n'a pas coché « Revente d'articles » ?
  - Ma proposition : par une ligne de stock saisie, avec son état d'inventaire en pièce, comptes `31` à `35`, par le propriétaire ou l'expert-comptable déclaré.
- **Q6 (M1).** Faut-il garder une provision à zéro comme suite possible ?
  - Ma proposition : non, elle sort de la liste dès qu'elle vaut 0.
- **Q7 (A10).** L'annulation du stock annule-t-elle tout le stock de l'exercice ?
  - Ma proposition : oui.
- **Q8 (A7).** Les auxiliaires du dossier du cabinet sont-ils ceux de PILIQI (`C`, `F` et l'uuid court), pour que le FEC remis rouvre l'exercice suivant de la société sans rapprochement ?
  - Ma proposition : oui. LP-39 rend alors l'uuid court du client et du fournisseur de chaque pièce.

## Comparaison avec le rapport de la correction (`rapport-2.md`, lu après ma relecture)

- **Points d'accord**
  - Les contrôles automatiques : `verifier.py` en code 0, que j'obtiens aussi.
  - Les cas recalculés, que je retrouve au centime.
  - Le traitement de D1 à D22.
  - La règle d'ordre du journal `IN`, et les questions QE14 à QE16.
- **Points que le rapport a vus en partie**
  - Il note, dans « Ce qui reste à faire », que le dossier du cabinet n'a pas encore « l'extourne d'ouverture de ses à-nouveaux importés ». Le cas de la provision sans suite (A2) en est la conséquence chiffrée. Il n'est pas signalé.
  - Le reclassement en `416` est bien posé dans CS1 (P1), mais `cahier/1` le contredit toujours (M6).
- **Points que le rapport ne voit pas**
  - B1 : la CA3 notée sans table. Le rapport cite « CA3 notée » comme une donnée acquise, aux § 1.1 et 2.
  - B2 : la contradiction de LP-66. Le rapport (§ 1.2) reprend les deux phrases contraires sans les relever.
  - A1 : les comptes hors du PCG 2026, alors que C5 de la première revue portait déjà sur 4686.
  - A3, A4 et A5 : le stock et la base hors taxe.
  - A6, A7, A8, A9 et A10.
  - M1 à M6.
- **Écart sur les contrôles**
  - Le rapport annonce 2 844 tests Node passés. Je ne les ai pas relancés.
  - Aucun test ne compare les listes fermées des comptes d'inventaire au PCG 2026.

## Sources

- ANC, Plan comptable général, version consolidée au 1er janvier 2026 : https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Plans%20comptables/2026/PCG--1er-janvier-2026.pdf. Cités :
  - art. 211-8 (page 13) ;
  - art. 1021-3 (page 129) ;
  - liste des comptes (pages 136 à 147, dont 139 et 140 pour les classes 42 à 46) ;
  - art. 1131-3 et 1131-4 (pages 149 et 150) ;
  - art. 1213 (page 162) ;
  - art. 1214-48 (page 171).
- BOFiP, BOI-TVA-SECT-90-20-10 (cession de biens mobiliers d'investissement) : https://bofip.impots.gouv.fr/doctrine/BOI-TVA-SECT-90-20-10.
- BOFiP, TVA – Champ géographique, DOM (BOI-TVA-GEO-20-40, versions successives) : https://bofip.impots.gouv.fr/doctrine/pgp/792-PGP.
- Légifrance (C. com., art. L. 123-12) : inaccessible ce jour (HTTP 403). L'obligation est citée par le PCG, art. 1021-3, et sa section sur les articles L. 123-12 à L. 123-15.
