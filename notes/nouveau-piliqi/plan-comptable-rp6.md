# RP6 · Comptabilité de la société : texte de règle pour `comptabilite.md`

Où l'écrire : dans `.claude/rules/comptabilite.md`, après ses trois décisions, sans les répéter. Le texte entre les deux lignes `---` se colle tel quel. Le texte fait 13 432 caractères (`wc -m`) : le fichier passe de 2 649 à environ 16 080, sous 40 000.

Ce qui attend la réponse de l'éditeur (QE14, QE15, QE16 du plan, partie 5) n'y est pas : c'est la dernière partie de ce fichier, à écrire après sa réponse.

---

## Tenue de chaque exercice

- « Tenue par mon cabinet » se refuse, dans le geste et en base, tant que le lien actif avec un cabinet vérifié n'ouvre pas tous les accès exigés, avec le message : « La tenue par votre cabinet demande que votre lien lui ouvre tous vos établissements, présents et futurs, les factures, les paiements, les avoirs, les clôtures de caisse, les factures d'achat, les avoirs fournisseur et les charges, et votre banque en lecture seule. »
- Changer de tenue :
  - de « Tenue dans PILIQI » vers une autre tenue : tant que l'exercice n'a ni écriture validée autre que ses à-nouveaux, ni étape de clôture ; seule exception, l'exercice en cours copié au rattachement de l'expert-comptable déclaré à son cabinet (`cabinets.md`), confié à ce cabinet avant toute nouvelle écriture validée ;
  - de « Tenue hors de PILIQI » : tant que l'exercice est ouvert ;
  - de « Tenue par mon cabinet » : seulement par la reprise ;
  - un exercice clos, ou dont le cabinet a remis le FEC, ne change plus de tenue.
- Du client, le cabinet lié apprend les dates et la tenue des exercices qu'il lui confie, rien d'autre.
- Le cabinet remet le FEC d'un exercice qu'il tient à la dernière étape de la clôture de son dossier : un seul par exercice ; l'exercice compte alors comme clos pour l'ordre des clôtures de la société ; chaque téléchargement s'inscrit au journal d'audit de la société.
- La reprise :
  - retirer un accès exigé demande la confirmation « Cet exercice est tenu par votre cabinet : retirer cet accès vous fait reprendre tout l'exercice dans PILIQI, où vous saisirez vous-même ce que le cabinet y avait fait. » ; la reprise se fait dans la même transaction, avant le retrait ;
  - tous les exercices du lien dont le FEC n'est pas remis sont repris ensemble ;
  - un lien que le cabinet termine, ou qui prend fin par sa révocation ou sa radiation, laisse l'exercice « à reprendre » : la saisie reste fermée jusqu'à ce que le propriétaire fasse la reprise ;
  - l'exercice repris reçoit les écritures générées de tout l'exercice, avec les numéros qu'elles auraient eus s'il avait toujours été tenu dans PILIQI ; rien du dossier du cabinet ne se copie dans la société ;
  - la société saisit elle-même l'affectation de ses opérations bancaires, les opérations diverses, les immobilisations, l'inventaire et la clôture ; le propriétaire note chaque déclaration de TVA que le cabinet a déposée ; une période sans déclaration notée bloque la clôture ;
  - ses à-nouveaux : générés si l'exercice précédent est clos dans PILIQI ; lus du FEC remis de l'exercice précédent et validés par le propriétaire, s'il a été tenu par le cabinet ; saisis depuis la balance de l'expert-comptable, s'il a été tenu hors de PILIQI ;
  - le cabinet garde son dossier de l'exercice en lecture ; il ne remet plus de FEC pour un exercice repris.

## Écritures

- Écritures générées : une par document émis ou validé et par événement (encaissement, contre-passation, utilisation d'un crédit, visa de détaxe, affectation bancaire, déclaration de TVA notée ou déposée, fiche de stock, régularisation du prorata, cadeau au-delà du seuil). Elles se calculent à chaque lecture depuis les montants enregistrés, ne se gardent dans aucune table, et n'ont aucune écriture de centralisation. Un mouvement de stock n'en donne aucune.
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

- Le plan comptable général (règlement ANC n° 2014-03, version consolidée publiée par l'ANC) et la liste écrite des subdivisions de PILIQI, chacune avec son compte parent et son intitulé ; aucune subdivision de la classe 4 ne finit par 8 ni par 9 ; aucun autre compte.
- TVA :
  - collectée, un compte par territoire et par taux sous `44571` (`445711` métropole, `445712` Corse, `445713` Guadeloupe, Martinique et La Réunion) ;
  - d'une prestation en attente de son encaissement, en `44585`, mêmes territoires et taux ; chaque événement de la répartition des encaissements en vire vers `44571…`, ou en ramène, la TVA exigible qu'il a gardée ; la facture finale qui déduit un acompte débite la TVA de l'acompte au compte où elle a mis la sienne ;
  - TGCA en `44582`, puis `44572` à l'encaissement ;
  - TVA due intracommunautaire en `4452`, autre TVA autoliquidée en `44573`, TVA antérieurement déduite à reverser en `44574`.
- Autres subdivisions : `530` caisse ; `5115` cartes, `5116` virements et prélèvements, `5117` titres-restaurant et chèques-vacances, `5118` paiements en ligne, à encaisser ; `4216` notes de frais ; `4471` taxe de séjour ; `4671` débours ; `4711` opérations bancaires à classer ; `6097` remises obtenues sur achats de marchandises.
- Comptes auxiliaires : un par client (client comptoir compris), par fournisseur, par fournisseur nommé d'une charge, par vendeur et par déposant du livre de police, par compte qui dépose une note de frais ; `CompAuxLib` est le nom figé sur le document, jamais celui de la fiche.
- Immobilisation cédée : son prix se facture sur une ligne marquée « Cession d'une immobilisation de la société », dont le hors-taxe va en `757` et devient le prix de cession ; sa créance reste en `411` et se reclasse en `462` à la clôture pour ce qui reste dû ; la sortie s'écrit en `657`, `28…` et `2…` ; la clôture se refuse tant qu'une ligne de cession émise dans l'exercice n'a pas de sortie.
- Une indemnité gardée sur un dépôt de garantie va en `758` ; la TVA à reverser d'une fiche de stock, en `607` débit et `44574` crédit ; le visa de détaxe, en `44571…` débit et `411` du client comptoir crédit, et le remboursement au voyageur en `411` débit (décisions de Claude, `cahier/4`, CS1 et ST1).

## TVA et banque

- Aucune écriture saisie ou d'inventaire ne mouvemente un compte de TVA de `4452` à `4458`, sauf `44586` et `44587` dans une écriture d'inventaire : la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA.
- Chaque déclaration de TVA déposée ou notée (CA3, déclaration annuelle du régime simplifié agricole, dernière CA12 ou CA12E) a son écriture générée de liquidation, au journal `TV`, ses montants lus de la déclaration, jamais des soldes des comptes : chaque compte de TVA collectée, `44574`, `4452` et `44573` débit de ce qu'elle déclare, la TVA déductible crédit, le crédit reporté et les acomptes imputés crédit, la TVA nette à payer crédit ou le nouveau crédit débit.
  - L'écart d'arrondi va en `658` ou `758`, borné à 0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux.
  - Une déclaration notée dont l'écart dépasse la borne ne génère aucune écriture : alerte dans l'« À faire » du propriétaire, clôture bloquée.
- Chaque opération bancaire s'affecte, en une ou plusieurs parts dont la somme égale l'opération, à un document ou à un compte ; une affectation se contre-passe, jamais ne s'efface ; une opération non affectée reste hors du FEC ; une opération sans document va en `4711`, que la société classe ; le paiement d'une déclaration arrondie à l'euro porte son écart d'au plus 0,50 € en `658` ou `758`.

## Inventaire et clôture

- Chaque travail d'inventaire validé (facture non parvenue ou à établir, charge ou produit constaté d'avance, charge à payer, produit à recevoir, provision, dépréciation, reclassement d'une créance, stock, impôt sur les bénéfices) écrit et valide son écriture au journal `IN`, datée du dernier jour de l'exercice, avec les seuls comptes de son type.
  - Factures non parvenues et à établir, charges et produits constatés d'avance, charges à payer, produits à recevoir et reclassements s'extournent d'eux-mêmes à la dernière étape de la clôture, au premier jour de l'exercice suivant, quand celui-ci est tenu dans PILIQI.
  - Une provision ou une dépréciation ne s'extourne pas : à chaque clôture, sa suite donne une dotation ou une reprise de la différence avec la clôture précédente.
  - Le stock : une écriture de variation par exercice, depuis la valeur de « Stock à une date » au dernier jour de l'exercice, au coût moyen pondéré, de chaque établissement qui suit un stock.
  - Un travail validé ne change ni ne s'efface ; il s'annule avant la clôture par une extourne du même jour.
- La clôture suit six étapes ; elle se refuse tant qu'il reste un brouillard, un mois non figé, un journal déséquilibré, un numéro sauté, `4711` non soldé, une opération bancaire non affectée, une déclaration de TVA notée au-delà de sa borne ou un travail d'inventaire encore proposé.
- Un exercice clos ne se rouvre jamais. Les à-nouveaux du suivant reprennent les comptes de bilan (classes 1 à 5, résultat en `120` ou `129`) ; l'affectation du résultat est une écriture saisie après la décision des associés.
- Tout exercice tenu dans PILIQI s'ouvre par ses à-nouveaux et l'extourne, au journal `IN` et au premier jour, des soldes de rattachement de l'exercice précédent (factures non parvenues et à établir, charges et produits constatés d'avance, charges à payer, produits à recevoir, créances reclassées) :
  - après une clôture dans PILIQI, à-nouveaux générés et extournes de ses écritures, à la clôture ou au geste qui fait entrer l'exercice dans PILIQI (reprise, sortie de la tenue hors de PILIQI) ;
  - après un exercice tenu ailleurs (FEC remis, balance de l'expert-comptable, premier exercice), les à-nouveaux se valident avec leur extourne d'ouverture, refusée tant qu'un compte de rattachement ne revient pas à zéro ;
  - le journal `IN` d'un exercice ne reçoit rien avant ces extournes ;
  - une provision ou une dépréciation venue d'à-nouveaux extérieurs varie, la première fois, depuis son solde d'ouverture.
- Les comptes annuels et la liasse se produisent depuis la balance, puis se figent.

## FEC

- Tenue dans PILIQI : `<SIREN>FEC<AAAAMMJJ>.txt`, à la date de clôture, à-nouveaux en tête, puis écritures générées, saisies et d'inventaire, sans écriture de centralisation ni de solde des comptes de gestion. Autres tenues : `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt`, les écritures de gestion seules, ni à-nouveaux ni inventaire, qui n'est pas le FEC.
- Les 18 colonnes de l'article A. 47 A-1, et une 19e, `CodeEtbt`, pour une société de plusieurs établissements ; `Debit` et `Credit` toujours remplis, `0,00` du côté sans mouvement ; tout autre champ sans valeur reste vide, jamais `0`.
- Un descriptif en PDF l'accompagne dans le même ZIP : journaux, numérotation, sens des dates et période figée, subdivisions de PILIQI, forme des comptes auxiliaires, codes d'établissement.
- Il se contrôle avant tout téléchargement (colonnes, dates, équilibre, suite des numéros, à-nouveaux en tête, totaux égaux à la balance), par le même code que le FEC du dossier d'un cabinet ; un fichier qui échoue ne se télécharge pas ; le FEC définitif s'archive à la clôture avec son empreinte.
- Les écritures enregistrées, les FEC archivés ou remis et les états annuels se gardent dix ans, jamais effacés.

---

## À écrire après la réponse de l'éditeur (plan, partie 5)

- QE15, qui tient la comptabilité générale de la société en « Tenue dans PILIQI ». Si la proposition est retenue : « Seuls le propriétaire et l'expert-comptable déclaré saisissent et valident les écritures, les immobilisations et leur sortie, les travaux d'inventaire et les à-nouveaux, affectent les opérations bancaires et clôturent l'exercice ; jamais un administrateur, un comptable, un vendeur, un observateur ni un compte du cabinet lié. »
- QE14, qui marque une ligne « Cession d'une immobilisation de la société ». Si la proposition est retenue : « Tout compte qui prépare la facture dans l'établissement marque la ligne sur le brouillon ; la sortie qui la désigne est faite par ceux de QE15. »
- QE16, prorata d'une charge ou d'un produit constaté d'avance. Si la proposition est retenue : « Chaque travail choisit les jours ou les mois entiers ; les mois sont proposés quand la période commence un premier jour et finit un dernier jour de mois, les jours sinon ; la part s'arrondit une fois au centime. »

## Autres phrases de règle

- `isolation-et-lectures.md`, ligne 86 (LP-37) : après « et les autorisations qu'il accorde au cabinet », ajouter « , dont les dates et la tenue de chaque exercice qu'il lui confie ». C'est la phrase que le plan (module 11, « Qui tient la comptabilité ») demande au coordinateur, sans entrée nouvelle : C10 reste à 66.
