# RP6 · Comptabilité de la société : texte de règle pour `comptabilite.md`

Où l'écrire : dans `.claude/rules/comptabilite.md`, après ses trois décisions, sans les répéter. Le texte entre les deux lignes `---` se colle tel quel. Il fait 19 219 caractères (`LC_ALL=C.UTF-8 wc -m` ; 19 924 octets, ce que compte `wc -m` sans locale UTF-8) : le fichier, avec une ligne vide avant le texte, passe de 2 562 à 21 782 caractères (de 2 649 à 22 574 octets), sous 40 000 dans les deux comptes.

Mis à jour le 09/12/2026 : le texte dit ce que dit maintenant le plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, module 11, seconde partie), après la troisième correction du plan comptable, les réponses à QE18 et QE25, puis le quatrième contrôle (D1 à D7, et Q1 à Q5 tranchées par le coordinateur).

Ce qui attend la réponse de l'éditeur (QE8, QE14, QE15, QE16 et QE19 à QE24 du plan, partie 5) n'y est pas : c'est la dernière partie de ce fichier, à écrire après sa réponse.

---

## Tenue de chaque exercice

- « Tenue par mon cabinet » se refuse, dans le geste et en base, tant que le lien actif avec un cabinet vérifié et actif n'ouvre pas tous les accès exigés (tous les établissements, présents et futurs : une sélection de tous ceux d'aujourd'hui ne suffit pas), avec le message : « La tenue par votre cabinet demande que votre lien lui ouvre tous vos établissements, présents et futurs, les factures, les paiements, les avoirs, les clôtures de caisse, les factures d'achat, les avoirs fournisseur et les charges, et votre banque en lecture seule. »
- Changer de tenue :
  - de « Tenue dans PILIQI » vers une autre tenue : tant que l'exercice n'a ni écriture enregistrée validée autre que ses à-nouveaux et leurs extournes, ni étape de clôture ; seule exception, vers « Tenue par mon cabinet », l'exercice en cours copié au rattachement de l'expert-comptable déclaré à son cabinet (`cabinets.md`), tant qu'aucune écriture n'y a été validée après le rattachement ;
  - de « Tenue hors de PILIQI » : tant que l'exercice est ouvert ;
  - de « Tenue par mon cabinet » : seulement par la reprise, jamais une fois le FEC remis ;
  - un exercice clos, ou dont le cabinet a remis le FEC, ne change plus de tenue.
- Du client, le cabinet lié apprend les dates et la tenue des exercices qu'il lui confie, rien d'autre.
- Stock d'un exercice tenu par le cabinet : son dossier lit, sans case, le stock de chaque établissement que le lien ouvre, à la date de clôture, au coût moyen pondéré, et en tire la variation des stocks de clôture ; le cabinet ne compte ni ne change jamais le stock, et le propriétaire ne dépose aucun état du stock.
- Le cabinet remet le FEC d'un exercice qu'il tient à la dernière étape de la clôture de son dossier : un seul par exercice, jamais pour un exercice repris, ce que la base refuse aussi, la remise et la reprise ne pouvant se croiser ; l'exercice compte alors comme clos pour l'ordre des clôtures de la société ; chaque téléchargement s'inscrit au journal d'audit de la société.
- La reprise :
  - retirer un accès exigé demande la confirmation « Cet exercice est tenu par votre cabinet : retirer cet accès vous fait reprendre tout l'exercice dans PILIQI, où vous saisirez vous-même ce que le cabinet y avait fait. » ; la reprise se fait dans la même transaction, avant le retrait ;
  - tous les exercices du lien dont le FEC n'est pas remis sont repris ensemble ;
  - un lien que le cabinet termine, ou qui prend fin par sa révocation ou sa radiation, laisse l'exercice « à reprendre » : la saisie reste fermée jusqu'à ce que le propriétaire fasse la reprise ;
  - l'exercice repris reçoit les écritures générées de tout l'exercice, avec les numéros qu'elles auraient eus s'il avait toujours été tenu dans PILIQI ; rien du dossier du cabinet ne se copie dans la société ;
  - la société saisit elle-même l'affectation de ses opérations bancaires, les opérations diverses, les immobilisations, l'inventaire et la clôture ;
  - les CA3 que le cabinet a télétransmises sont déjà dans la société, copiées à chaque accusé de la DGFiP, et leur écriture de liquidation se génère avec l'exercice repris ; après le retrait d'un accès, le lien continuant, le cabinet télétransmet toujours la CA3, copiée de même, et la société ne la note pas ; une période sans CA3 déposée ou notée bloque la clôture ;
  - ses à-nouveaux : générés si l'exercice précédent est clos dans PILIQI ; lus du FEC remis de l'exercice précédent et validés par le propriétaire, s'il a été tenu par le cabinet ; saisis depuis la balance de l'expert-comptable, s'il a été tenu hors de PILIQI ; avec, dans chaque cas, leurs extournes ;
  - le cabinet garde son dossier de l'exercice en lecture.

## Écritures

- Écritures générées : une par document émis ou validé et par événement (encaissement, contre-passation, utilisation d'un crédit, visa de détaxe, affectation bancaire, déclaration de TVA notée ou copiée, fiche de stock, régularisation du prorata, cadeau au-delà du seuil). Elles se calculent à chaque lecture depuis les montants enregistrés, ne se gardent dans aucune table, et n'ont aucune écriture de centralisation. Un mouvement de stock n'en donne aucune.
- Écritures enregistrées (saisies, inventaire, à-nouveaux, sortie d'une immobilisation) : en brouillard, puis validées (équilibre au centime, comptes connus, période non figée, date au moins égale à celle de la dernière écriture validée de son journal). Une écriture validée ne se modifie ni ne s'efface ; une erreur se corrige par une extourne. Un brouillard n'entre ni dans un état ni dans le FEC.
- Journaux : par établissement, ventes `VT`, achats `AC`, caisse par mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG`, `CA-EL`), suffixés du code de l'établissement ; pour la société, charges `CH`, banque `BQ01`… (un par compte bancaire), TVA `TV`, opérations diverses `OD`, inventaire `IN`, à-nouveaux `AN`.
- Dates : `EcritureDate` est la date de l'événement ; `ValidDate`, celle de l'inscription du document ou de l'événement, ou de la validation d'une écriture enregistrée.
- Période figée : chaque mois se fige de lui-même à la fin du mois suivant, au calendrier du siège, et l'exercice à sa clôture.
  - Un événement dont le mois est figé s'inscrit au premier jour de la première période non figée, avec « survenu le … » dans son libellé et sa date dans `PieceDate`.
  - Une écriture saisie n'est jamais datée d'un mois figé.
  - Une écriture d'inventaire est datée du dernier jour de l'exercice tant qu'il n'est pas clos, même si ce mois est figé ; son extourne et les à-nouveaux sont datés du premier jour de l'exercice suivant, même s'il est figé.
  - Un reclassement de l'exercice après le figement de son mois passe par une écriture d'inventaire.
- Numéros : par journal et par exercice, dans l'ordre de `EcritureDate`, puis de `ValidDate`, puis de l'identifiant, sans rupture ni inversion.
  - Les écritures générées d'un mois reçoivent leurs numéros définitifs quand il se fige ; avant, ils sont provisoires, et l'export le dit.
  - Une écriture enregistrée prend le numéro suivant de son journal à sa validation.
  - Les à-nouveaux portent les premiers numéros de l'exercice ; le journal `IN` d'un exercice ne reçoit rien avant la clôture de l'exercice précédent tenu dans PILIQI, dont les extournes y prennent les premiers numéros.

## Comptes

- Le plan comptable général (règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 publiée par l'ANC) et la liste écrite des subdivisions de PILIQI, chacune avec son compte parent et son intitulé ; une subdivision seulement quand le PCG n'a pas de compte qui convienne ; aucune subdivision de la classe 4 ne finit par 8 ni par 9 ; jamais un compte absent du PCG 2026 (ni `4287`, ni `4387`, ni `4486`, ni `4487`, ni `4687`).
- TVA :
  - collectée, un compte par territoire et par taux sous `44571` (`445711` métropole, `445712` Corse, `445713` Guadeloupe, Martinique et La Réunion), subdivisions de PILIQI ;
  - d'une prestation en attente de son encaissement, en `44585` (subdivision de PILIQI de `4458`), mêmes territoires et taux ; chaque événement de la répartition des encaissements en vire vers `44571…`, ou en ramène, la TVA exigible qu'il a gardée ; la facture finale qui déduit un acompte débite la TVA de l'acompte au compte où elle a mis la sienne ;
  - TGCA en `44582` (subdivision de PILIQI de `4458`), puis `44572` (de `4457`) à l'encaissement ;
  - TVA due intracommunautaire en `4452`, autre TVA autoliquidée en `44573`, TVA antérieurement déduite à reverser en `44574` (subdivisions de PILIQI de `4457`) ; remboursement de crédit de TVA demandé en `44583`.
- Autres subdivisions de PILIQI, avec les précédentes dans la liste écrite : `530` caisse ; `5115` cartes, `5116` virements et prélèvements, `5117` titres-restaurant et chèques-vacances, `5118` paiements en ligne, à encaisser ; `4216` notes de frais ; `4471` taxe de séjour ; `4671` débours ; `4672` produits à recevoir divers ; `4673` TVA étrangère à régulariser ; `4681` charges à payer diverses ; `4711` opérations bancaires à classer ; `6097` remises obtenues sur achats de marchandises.
- Achats : `608` frais d'approche rattachés à une facture de marchandises, dans le coût du stock ; `447` droits de douane dus, les droits entrant dans le coût d'acquisition ; `656` et `756` écart de change, au règlement qui solde une dette en devise.
- Comptes auxiliaires : un par client (client comptoir compris), par fournisseur, par fournisseur nommé d'une charge, par vendeur et par déposant du livre de police, par compte qui dépose une note de frais ; `CompAuxLib` est le nom figé sur le document, jamais celui de la fiche.
- Immobilisation cédée : son prix se facture sur une ligne marquée « Cession d'un bien d'investissement de la société », dont le hors-taxe va en `757` et devient le prix de cession ; une ligne ne sert qu'à une sortie ; un avoir de cette ligne débite `757` ; sa créance reste en `411` et se reclasse en `462` à la clôture pour ce qui reste dû ; la sortie s'écrit en `657`, `28…` et `2…` ; la clôture se refuse tant qu'une ligne de cession émise dans l'exercice n'a pas de sortie.
- Une indemnité gardée sur un dépôt de garantie va en `758` ; la TVA à reverser d'une fiche de stock, en `607` débit et `44574` crédit ; le visa de détaxe, en `44571…` débit et `411` du client comptoir crédit, et le remboursement au voyageur en `411` débit (décisions de Claude, `cahier/4`, CS1 et ST1).

## TVA et banque

- Aucune écriture saisie ou d'inventaire ne mouvemente un compte de TVA de `4452` à `4458`, sauf `44586` et `44587` dans une écriture d'inventaire : la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA.
- Chaque déclaration de TVA notée ou copiée (CA3, déclaration annuelle du régime simplifié agricole, dernière CA12 ou CA12E) a son écriture générée de liquidation, au journal `TV`, datée de son dépôt, ses montants lus de la déclaration, jamais des soldes des comptes : chaque compte de TVA collectée, `44574`, `4452` et `44573` débit de ce qu'elle déclare, la TVA déductible crédit, le crédit reporté et les acomptes imputés crédit, la TVA nette à payer crédit ou le crédit de la période débit ; quand la déclaration demande le remboursement d'une partie du crédit (sa ligne 26, notée ou copiée comme sa ligne 27), `44583` débit et `44567` crédit de ce montant, `44567` gardant le crédit à reporter ; le remboursement reçu solde `44583` par l'opération bancaire affectée.
  - L'écart d'arrondi va en `658` ou `758`, borné à 0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux.
  - Une déclaration dont l'écart dépasse la borne ne génère aucune écriture : alerte dans l'« À faire » du propriétaire, clôture bloquée.
  - Une déclaration qui en remplace une autre génère, à sa propre date, l'extourne de l'écriture remplacée et sa propre écriture.
- La CA3 que le cabinet lié télétransmet pour la société se copie dans la société à l'accusé de la DGFiP, par PILIQI, jamais par un geste du cabinet (« Charges et TVA ») : son écriture se génère comme celle d'une note, dans un exercice que tient la société ; aucune dans un exercice tenu par le cabinet, dont le FEC remis porte la liquidation, sauf après sa reprise.
- Chaque opération bancaire s'affecte, en une ou plusieurs parts dont la somme égale l'opération, à un document ou à un compte ; une affectation se contre-passe, jamais ne s'efface ; une opération non affectée reste hors du FEC ; une opération sans document va en `4711`, que la société classe ; le paiement d'une déclaration arrondie à l'euro porte son écart d'au plus 0,50 € en `658` ou `758`.

## Inventaire et clôture

- Chaque travail d'inventaire validé (facture non parvenue ou à établir, avoir à recevoir ou à établir, charge ou produit constaté d'avance, charge à payer, produit à recevoir, provision, dépréciation, reclassement d'une créance, stock, impôt sur les bénéfices) écrit et valide son écriture au journal `IN`, datée du dernier jour de l'exercice, avec les seuls comptes de son type, ceux du PCG 2026 :
  - factures non parvenues `408` et `44586`, factures à établir `418` et `44587`, avoirs à recevoir `4098`, avoirs à établir `4198`, charges et produits constatés d'avance `486` et `487` ;
  - charges à payer `4282`, `4284` (avec `691` seulement), `4286`, `4382`, `4386`, `44811`, `44812`, `4681` et `1688` ; produits à recevoir `2768`, `439`, `4482` et `4672` ;
  - provisions `15…`, dépréciations `39…` et `491…`, reclassement `416` ou `462`, impôt `444` et `695`.
- Facture non parvenue, avoir à recevoir et charge constatée d'avance : leur montant est le hors-taxe plus la TVA non déductible (toute la TVA en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée, la part hors du prorata de déduction sinon) ; seule la TVA déductible va en `44586` ; sous ces trois régimes, aucune TVA ne va en `44586` ni en `44587`, ce que la base refuse, le régime étant celui en vigueur au dernier jour de l'exercice ; la part constatée d'avance se calcule sur ce montant et s'arrondit une fois au centime.
- Factures non parvenues et à établir, avoirs à recevoir et à établir, charges et produits constatés d'avance, charges à payer, produits à recevoir et reclassements s'extournent d'eux-mêmes à la dernière étape de la clôture, au premier jour de l'exercice suivant, quand celui-ci est tenu dans PILIQI ; une écriture déjà extournée ne l'est pas une seconde fois.
- Une provision ou une dépréciation ne s'extourne pas : à chaque clôture, sa suite donne une dotation ou une reprise de la différence avec la clôture précédente.
- Le stock : PILIQI propose une ligne `37` pour chaque établissement qui a suivi un stock pendant l'exercice, fermé ou cédé compris, à la valeur de « Stock à une date » au dernier jour de l'exercice, au coût moyen pondéré (zéro sans stock) ; sans établissement qui a suivi un stock, la ligne d'un compte `37` qui a un solde se saisit sur l'établissement que choisit le compte qui tient la comptabilité, avec l'état du stock en pièce ; une écriture de variation par exercice, au journal `IN`.
- Un travail validé ne change ni ne s'efface ; il s'annule avant la clôture par une extourne du même jour.
- La clôture suit six étapes ; elle se refuse :
  - tant qu'il reste un brouillard, un mois non figé, un journal déséquilibré, un numéro sauté, `4711` non soldé ou une opération bancaire non affectée ;
  - tant qu'il reste une déclaration de TVA au-delà de sa borne, une ligne de cession émise sans sortie ou un travail d'inventaire encore proposé, ou, pour une société qui déclare sa TVA, une période de TVA sans CA3 déposée ou notée ;
  - tant qu'un compte de stock a un solde sans ligne de stock validée, ou qu'un établissement qui a suivi un stock, fermé ou cédé compris, n'a pas de ligne `37` validée ;
  - sans à-nouveaux validés, sauf quand l'exercice précédent a été clos dans PILIQI, ou pour le premier exercice que le propriétaire a déclaré sans comptabilité antérieure, avant la première étape de sa clôture et tant qu'il n'a pas d'à-nouveaux validés.
- Aucune étape de clôture dans une société suspendue, résiliée, révoquée ou close, ce que la base refuse aussi : une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI ; après la levée d'une suspension, la société note, même avec un cabinet lié, chaque CA3 qu'elle a déposée hors de PILIQI pour une période finie avant la levée et qui n'a dans PILIQI ni CA3 télétransmise ni copie (« Charges et TVA »), et l'exercice qui couvre la suspension ne se clôture qu'ensuite.
- Un exercice clos ne se rouvre jamais. Les à-nouveaux du suivant reprennent les comptes de bilan (classes 1 à 5, résultat en `120` ou `129`) ; l'affectation du résultat est une écriture saisie après la décision des associés.
- Tout exercice tenu dans PILIQI s'ouvre par ses à-nouveaux et l'extourne, au journal `IN` et au premier jour, des soldes de rattachement de l'exercice précédent (comptes des travaux qui s'extournent) :
  - après une clôture dans PILIQI, à-nouveaux générés et extournes de ses écritures, à la clôture ou au geste qui fait entrer l'exercice dans PILIQI (reprise, sortie de la tenue hors de PILIQI) ;
  - après un exercice tenu ailleurs (FEC remis, balance de l'expert-comptable, premier exercice d'une société qui tenait déjà une comptabilité), les à-nouveaux se valident avec leur extourne d'ouverture, refusée tant qu'un compte de rattachement ne revient pas à zéro ; depuis un FEC remis, PILIQI propose l'inverse de chacune de ses écritures du dernier jour de l'exercice précédent qui mouvemente un compte de rattachement ;
  - depuis une balance, PILIQI propose, calculé au premier jour depuis ses documents, ses déclarations de TVA notées ou copiées et ses affectations bancaires, le solde de chaque compte que ses écritures générées mouvementent, à la maille où elles le mouvementent : `411` et `4117` par client, `4191`, `401`, `404` et `4216` par fournisseur ou par compte, `165`, `4671`, `4471`, `4673` ; `44571…` et `44585…` par territoire et par taux, `44572`, `44582`, `4452`, `44573`, `44574`, `44562`, `44566`, `44567`, `44551`, `44581`, `44583` ; `530`, `5112` et `5115` à `5118` par établissement, `58` ; jamais `512…`, `4711`, `447` ni les comptes d'immobilisations, que la banque ou des écritures saisies ou enregistrées soldent ; il refuse la validation tant que l'un d'eux diffère du solde proposé, ne serait-ce que d'un centime ; une différence avec la balance va en `471`, avec son motif, et `4711` se solde avant la clôture ;
  - le journal `IN` d'un exercice ne reçoit rien avant ces extournes, et des à-nouveaux se refusent dans un exercice dont le journal `IN` a déjà une autre écriture validée ;
  - une provision ou une dépréciation venue d'à-nouveaux extérieurs varie, la première fois, depuis son solde d'ouverture, la somme des soldes d'ouverture d'un compte ne dépassant jamais son solde dans les à-nouveaux.
- Les comptes annuels et la liasse se produisent depuis la balance, puis se figent.

## FEC

- Tenue dans PILIQI : `<SIREN>FEC<AAAAMMJJ>.txt`, à la date de clôture, à-nouveaux en tête, puis écritures générées, saisies et d'inventaire, sans écriture de centralisation ni de solde des comptes de gestion. Autres tenues : `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt`, les écritures de gestion seules, ni à-nouveaux ni inventaire, qui n'est pas le FEC.
- Les 18 colonnes de l'article A. 47 A-1, et une 19e, `CodeEtbt`, pour une société de plusieurs établissements ; `Debit` et `Credit` toujours remplis, `0,00` du côté sans mouvement ; tout autre champ sans valeur reste vide, jamais `0`.
- Un descriptif en PDF l'accompagne dans le même ZIP : journaux, numérotation, sens des dates et période figée, subdivisions de PILIQI, forme des comptes auxiliaires, codes d'établissement.
- Il se contrôle avant tout téléchargement (colonnes, dates, équilibre, suite des numéros, à-nouveaux en tête, totaux égaux à la balance), par le même code que le FEC du dossier d'un cabinet ; un fichier qui échoue ne se télécharge pas ; le FEC définitif s'archive à la clôture avec son empreinte.
- Les écritures enregistrées, les FEC archivés ou remis et les états annuels se gardent dix ans, jamais effacés.

---

## À écrire après la réponse de l'éditeur (plan, partie 5)

Le plan applique déjà, en attendant la réponse, les propositions de QE8, QE14, QE15, QE16, QE21, QE22 et QE23 ; pas celle de QE24 (LP-39 ne change qu'avec la réponse), et le texte des modules ne reprend pas encore celles de QE19 et QE20.

- QE8, plan de comptes personnalisable. Si la proposition est retenue : « Aucun plan de comptes personnalisable : les écritures saisies de la société ne prennent que les comptes du PCG 2026, les subdivisions écrites de PILIQI et les comptes auxiliaires. »
- QE15, qui tient la comptabilité générale de la société en « Tenue dans PILIQI ». Si la proposition est retenue : « Seuls le propriétaire et l'expert-comptable déclaré saisissent et valident les écritures, les immobilisations et leur sortie, les travaux d'inventaire et les à-nouveaux, affectent les opérations bancaires et clôturent l'exercice ; jamais un administrateur, un comptable, un vendeur, un observateur ni un compte du cabinet lié. »
- QE14, qui marque une ligne « Cession d'un bien d'investissement de la société ». Si la proposition est retenue : « Tout compte qui prépare la facture dans l'établissement marque la ligne sur le brouillon ; la sortie qui la désigne est faite par ceux de QE15. »
- QE16, prorata d'une charge ou d'un produit constaté d'avance. Si la proposition est retenue : « Chaque travail choisit les jours ou les mois entiers ; les mois sont proposés quand la période commence un premier jour et finit un dernier jour de mois, les jours sinon ; la part s'arrondit une fois au centime. »
- QE19, exercice tenu par un cabinet suspendu. Si la proposition est retenue : « Quand le cabinet lié est suspendu, l'exercice qu'il tient lui reste, sans reprise d'office : une alerte dans l'« À faire » du propriétaire lui propose la reprise, par le retrait d'un accès ou la fin du lien. »
- QE20, reprise sans rien retirer au cabinet. Si la proposition est retenue : « Le propriétaire reprend un exercice tenu par son cabinet, sans rien lui retirer, par « Reprendre cet exercice dans PILIQI » ; la reprise est la même que les deux autres. »
- QE21, stocks de matières, d'approvisionnements, d'en-cours et de produits. Si la proposition est retenue : « Les stocks `31`, `32`, `33`, `34` et `35` (variation en `6031`, `6032`, `7133`, `7134` et `7135`) se saisissent en une ligne par établissement et par compte, avec leur état d'inventaire en pièce, par ceux qui tiennent la comptabilité, le cabinet dans son dossier ; seule la ligne `37` (variation en `6037`) se propose depuis « Stock à une date » ; la variation s'écrit compte par compte : le compte de variation débit et le compte de stock crédit du solde avant elle, puis l'inverse de la somme de ses lignes. »
- QE22, provision ou dépréciation à zéro. Si la proposition est retenue : « Une provision ou une dépréciation validée à zéro n'a plus de suite proposée. »
- QE23, annulation d'une ligne de stock. Si la proposition est retenue : « Une ligne de stock ne s'annule pas seule : toutes les lignes de stock de l'exercice s'annulent ensemble, leur écriture de variation s'extourne une fois, et PILIQI repropose les lignes. »
- QE24, auxiliaires du dossier d'un cabinet. Si la proposition est retenue : « Le dossier du cabinet prend les comptes auxiliaires de PILIQI (`C`, `F` et l'uuid court), pour que le FEC remis rouvre l'exercice suivant de la société sans rapprochement. » D'ici la réponse, le plan rapproche les à-nouveaux d'un FEC remis comme ceux d'une balance.

QE17, la copie au rattachement d'une déclaration qui n'ouvre qu'une sélection d'établissements, ne va pas dans ce fichier : sa phrase va dans `cabinets.md` et `isolation-et-lectures.md` (`rapport-3.md`, partie 3).
