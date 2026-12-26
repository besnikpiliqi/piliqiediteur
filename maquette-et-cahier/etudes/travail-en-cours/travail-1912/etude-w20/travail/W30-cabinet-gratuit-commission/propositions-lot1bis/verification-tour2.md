# W30 · lot 1 bis · vérification indépendante, tour 2

## Verdict

**Pas prêt : trois défauts bloquants, cinq défauts non bloquants.**

Ce qui tient :
- Le calcul de la facture du mois : la société paie exactement ce que Stripe a retenu, et l'éditeur prend le centime.
- La forme : 50 entrées, 0 erreur, chaque fichier sous 40 000 caractères.
- La recherche de restes : aucun reste de l'ancienne commission.

Ce qui bloque :
1. Le montant d'une ligne de la facture s'écarte de quantité × prix unitaire, même à 20 %, en métropole, et rien ne le signale ni ne le soumet à un contrôle avant le code. L'affirmation « aucune règle ne lie le montant de la ligne au prix unitaire » n'est pas prouvée : la norme XP Z12-012 en cite une dans sa colonne CIUS, et l'annexe 7 prévoit un motif de refus « pour les lignes ».
2. La TVA des avoirs manque BR-CO-17 strict d'un centime, même à 20 %, et sort elle aussi du contrôle prévu.
3. `comptabilite-cloture-banque-et-tresorerie.md` l. 40 contredit la nouvelle écriture « Commission de PILIQI remboursée, avoir attendu ».

Mes essais sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-2/` :
- `outils/` : `argent_v2.py`, `avoirs_v2.py`, `tol_schematron.py`, `lignes_mixtes.py`, `lignes_mixtes2.py`, `appliquer_v2.py`, `marques.py`, `xl.py`, `xlrow.py` ;
- les résultats : `argent-v2.txt`, `avoirs-v2.txt`, `calculs-relance.txt` ;
- les sources téléchargées, dans `sources/`.

## 1. Droit (relu sur les sources)

Sources téléchargées et lues :
- BOFiP BOI-TVA-DECLA-30-20-20-10 (§ 210 à 330), « version en vigueur du 18/10/2013 à aujourd'hui », et BOI-TVA-BASE-10-20-20, « version en vigueur du 12/09/2012 à aujourd'hui » : ce sont les versions en vigueur selon le BOFiP ;
- les articles du CGI (ann. II, art. 242 nonies A ; art. 283, 3) lus à travers le BOFiP, non sur Légifrance ;
- le paquet v3.3 de impots.gouv.fr, annexe 1 V1.3 (flux 1) et annexe 7 V2.0 (même empreinte que la copie de la proposition) ;
- le dépôt FNFE-MPE `France_RFE` : XP Z12-012 annexe A V1.4, XP Z12-014 annexe A V1.4, schematrons EN 16931 et EXTENDED-CTC-FR.

| Point | Ce que disent les sources | Verdict |
|---|---|---|
| Prix convenu TTC | BOI-TVA-BASE-10-20-20 : le prix est présumé TTC ; la base est le prix diminué de la taxe. | Juste |
| Prix unitaire HT | § 210 : mention obligatoire (CGI, ann. II, art. 242 nonies A, I, 8°). § 220 : c'est le prix retenu pour la base. | Juste |
| Total HT et TVA par taux, TVA mentionnée due | § 300 (11°), § 310 (CGI, art. 283, 3) et § 320. | Juste |
| § 330 | « appliquer les taux légaux de la taxe au prix « hors taxe » ». Le paragraphe ne dit **rien** de l'arrondi. | Cité au-delà du texte (défaut 5) |
| BR-CO-17, flux 2 | Annexe A : « - » en EXTENDED-CTC-FR. Schematrons FNFE : règle mise en commentaire (UBL l. 411-413, CII l. 938-940). BR-FREXT-S-09 est active, avec une tolérance de 0,01 € × lignes, comparée à arrondi(BT-116 × taux). | Juste. L'annexe 7 met « N/A » en extension sans dire « ne s'applique pas » : à signaler, sans plus |
| BR-CO-17, flux 1 | Contradiction entre l'annexe 7 et l'annexe A, que la proposition signale déjà et soumet à un contrôle. | Juste |
| Schematron officiel EN 16931 de BR-CO-17 | Tolérance de ± 1 unité de monnaie (`abs(BT-117) - 1 < arrondi(BT-116 × taux)`). | Fait nouveau, favorable : le risque au flux 1 baisse, sans preuve de ce que fait le portail public |
| BR-CO-16 | Annexe 7 : « ne s'applique pas » en extended ; annexe A : « - ». Mais les schematrons FNFE EXTENDED-CTC-FR la gardent, bloquante (UBL l. 124, CII l. 94). | Phrase de la proposition vraie selon les deux tableaux, mais le schematron FNFE garde la règle. Sans effet sur l'option a, où BT-115 = BT-112 − BT-113 = 0 (défaut 6) |
| BT-114 et son signe | G1.14 : signe « - » permis. L'option c est écartée. BR-FR-CO-09 (bloquante, schematrons flux 2) impose BT-113 = BT-112 en S2/B2/M2. XP Z12-014, cas n° 2 : BT-113 = BT-112, BT-115 = 0, BT-9 = date du paiement. | Juste (le cas n° 2 admet aussi le cadre S1, où le schematron ne vérifie pas BR-FR-CO-09 ; l'option c tombe déjà pour ses deux autres raisons) |
| TVA d'un arrondi en faveur de l'acheteur | Pas utilisée. Avec l'option c, `calculs.py` (relancé, non recalculé par mes outils) donne une TVA écrite d'un centime de plus que la TVA contenue dans 4 147 cas sur 7 834 (8,5 %), due par CGI, art. 283, 3 (BOFiP § 310). | Juste |
| Décimales | G1.14 : montants à 2 décimales. G1.15 : quantités à 4. G1.16 : prix à 6 au plus, jamais négatifs. BR-DEC-23 : BT-131 à 2. | Juste |
| **Calcul d'une ligne** | Voir ci-dessous. | **Non prouvé (défaut 1)** |

**Calcul d'une ligne.** XP Z12-012, annexe A V1.4 (normative), feuilles « Flux 2 UBL EXT-CTC-FR » (ligne 476), « Flux 2 UBL EN16931 FR » et « Flux 1 UBL », ligne BT-131 :
- **colonne « CIUS (CORE INVOICE USAGE SPECIFICATION) »**, mot pour mot : « PEPPOL-EN16931-R120: Invoice line net amount (BT-131) MUST equal (Invoiced quantity (BT-129) * (Item net price (BT-146) /item price base quantity (BT-149)) + Sum of invoice line charge amount (BT-142) - sum of invoice line allowance amount (BT-136), rounded 2 digits ».
  - Statut : c'est une colonne de note, informative. La colonne « Règle Flux 2, 8 sortant, 9 » de cette ligne ne cite que BR-FR-DEC-01 et BR-FR-MV-10.
  - Aucun schematron FNFE ne lie quantité × prix au montant de la ligne, ni ne contient R120.
  - Une éventuelle tolérance de R120 n'est pas vérifiée.
- **BT-131 au flux 1** : l'annexe A marque « Flux 1 DEMARRAGE » « - » et « FLUX 1 CIBLE » « X ». L'annexe 1 V1.3 de la DGFiP (flux 1) n'a pas de BT-131. C'est donc le seul point de vue de l'AFNOR qui l'y met à la cible.

L'annexe 7 (« Tableau des motifs de refus ») ajoute deux motifs :
- **CALCUL_ERR** « Erreur de calcul de la facture — Soit détecté au schematron, soit après (**pour les lignes, ou arrondi non accepté**) » ;
- **PU_ERR** « Prix Unitaires incorrects — Un prix Unitaire n'est pas celui attendu ».

`recherche-droit.md` conclut « aucune règle […] ne lie BT-131 à BT-129 × BT-146 ». Il note pourtant, honnêtement, que les règles Peppol n'ont pas été examinées et que « la plateforme peut avoir ses propres contrôles (non vérifié) ». Le tour 1 l'a repris (« Aucune règle ne l'interdit »). Le défaut tient à ce que ce doute n'est arrivé ni dans W30-3, ni dans la l. 24, ni dans QW30-6 bis.

## 2. Argent (relancé et recalculé seul)

- **`calculs.py` relancé** : sortie identique, octet pour octet, à `calculs.txt`, avec « ERREURS : 0 ».
- **Mon propre calcul** (`argent_v2.py`, fractions exactes, autre méthode de recherche du HT exact) donne 0 erreur sur :
  - 0,22 € de 1 à 20 000 paiements ;
  - les prix de 0,01 € à 0,99 € de 1 à 1 500 paiements ;
  - les taux de 20 %, 8,5 %, 0 %, 21 %, 9 %, 10 %, 2,1 %, 19,6 % et 13 %.
- **TTC = HT + TVA = somme retenue** pour chaque total. Le montant à payer est nul : la société ne paie jamais plus que la facture, et PILIQI ne garde aucune somme non facturée.
- **HT exact.** Quand un HT exact existe, il est unique, et la manière retenue le trouve toujours.
- **Totaux sans HT exact** (0,22 €) :

  | Taux | Totaux sans HT exact |
  |---|---|
  | 20 % | 0 |
  | 0 % | 0 |
  | 10 % | 0 |
  | 8,5 % | 1 567 sur 20 000 (7,8 %) |
  | 9 % | 1 652 sur 20 000 (8,3 %) |
  | 21 % | 3 636 sur 20 000 (18 %) |

  Avec un forfait propre, il y en a **aussi à 20 %**. Par exemple, avec 0,15 € et tout multiple impair de 0,03 €, la moitié des totaux n'en ont pas (défaut 7).
- **Écart |TVA − HT × taux|** : au plus 0,40 c à 20 %, 0,54 c à 8,5 % et 0,596 c à 19,6 %, toujours sous un centime. L'écart |TVA − arrondi(HT × taux)| vaut toujours 0 ou 1 centime, dans la tolérance BR-FREXT-S-09 avec une ligne ou plus.
- **Mois à deux taux** (hausse en cours de mois, lignes avec et sans TVA) : TTC total = retenu total (2 200 = 2 200, 4 400 = 4 400, 352 = 352).
- **Lignes.** La somme des lignes vaut toujours le HT (BR-CO-10). Mais le montant d'une ligne s'écarte de quantité × prix unitaire :
  - même à 20 % : 2 paiements donnent 0,44 €, HT 0,37 €, lignes de 0,19 € et 0,18 € pour le même prix unitaire de 0,183333 € (arrondi(1 × 0,183333) = 0,18) ;
  - l'écart atteint 0,67 c à 20 % et 0,72 c à 8,5 % ;
  - un mois à deux prix (changement de prix ou de forfait en cours de mois) : `calculs.py` n'essaie que 0,22 € puis 0,15 € (0,82 c au plus), et `recherche-droit.md` l. 262 en conclut « sous 0,87 centime dans tous les cas essayés ». D'autres couples vont plus loin : 0,96 c (0,22 € puis 0,25 € à 8,5 %) et 1,18 c (0,05 € puis 0,22 € à 9 %).
- **Tests prévus.** Ceux de `commission-paiement-en-ligne.md` l. 37 vérifient la somme des lignes et les avoirs tirés du cumul, mais aucun ne dit ni ne vérifie l'écart entre une ligne et son prix unitaire, ni l'écart de la TVA d'un avoir à BR-CO-17 strict.
- **Avoirs tirés du cumul.** Un essai exhaustif de 1 239 000 cas sur 7 taux, par `tol_schematron.py`, avec la formule exacte du schematron, donne : HT ≥ 0, TVA ≥ 0, |TVA − arrondi(HT × taux)| ≤ 1 centime, dans la tolérance. Une facture remboursée en entier est rendue exactement : 18,33 + 3,67 à 20 % et 20,28 + 1,72 à 8,5 %, contre 4,00 € et 2,00 € de TVA si on additionnait chaque `fr_`.

  En revanche, BR-CO-17 strict est manqué dans **33 % des avoirs d'une commission à 20 %**. Exemple : deux commissions de 0,22 € à 20 %, remboursées une par une, donnent un premier avoir de 0,18 + 0,04 et un second de 0,19 + 0,03 ; strictement, 0,19 × 20 % donne 0,04. À 8,5 %, le taux est de 28 % (défaut 2).

## 3. Complétude

- **Restes.** Aucun reste trouvé dans la copie appliquée, sur `.claude/` et `CLAUDE.md` entiers : « trop retenu », « vous seront rendus », « somme rendue », « 0,24 € », « somme retenue par territoire », « prix HT figé », « taux figé », `application_fees/{id}/refunds`, QW30-1, QW30-3 et QW30-5 comme questions ouvertes.
  - « 0,22 € » n'apparaît que dans `commission-paiement-en-ligne.md` l. 22 ;
  - « 0,20 € HT » n'apparaît qu'à `abonnements-formules.md` l. 33 (factures en plus, autre prix) ;
  - `CLAUDE.md` l. 85 ne donne aucun montant.
- **Code.** Aucun montant de commission dans le code de la copie (`config`, `.env.example`, `app`, `database`, `tests`, `routes`).
- **Bulle.** Elle dit, « dans tous les territoires », « [prix] TTC pour PILIQI, en plus des frais de Stripe », seulement dans `commission-paiement-en-ligne.md` l. 28 ; les autres fichiers renvoient à ce fichier.
- **P4.** La l. 26 « Remboursement et contestation » est inchangée.
- **Remboursement fait hors de PILIQI.** La l. 30 couvre la détection (notification et rapprochement), l'écriture unique, l'entrée unique dans « À traiter », l'avoir à deux opérateurs et sa suite (QW30-7 bis).
- **Autres fichiers.** Tables, contraintes, index, lectures, journaux, e-mails, isolation, effacements et lois à relire sont cohérents entre fichiers, **hors** `comptabilite-cloture-banque-et-tresorerie.md` l. 40 (défaut 3).
- **Écart non signalé.** L'écart ligne / prix unitaire et l'écart de TVA des avoirs ne sont ni dans `lois-a-relire-suite.md` W30-3, ni dans QW30-6 bis ni QW30-7 bis (défauts 1 et 2).
- **Documents de travail.** L'en-tête de `releve-lignes.md`, son tableau des tailles et les premières sections de `recherche-droit.md` décrivent encore l'ancienne décision (0,22 € TTC dans les DOM seulement). Les sections « Complément » les remplacent (défaut 8).

## 4. Forme

- **`outils/controle.py`**, lancé à sa place (il n'écrit rien) contre `regles-w30` : « AUCUNE ERREUR ». Une copie lancée hors de son dossier ne trouve pas les fichiers de questions ; ce n'est pas un défaut de la proposition.
- **`appliquer_v2.py`, mon outil, sur une copie** :
  - 50 entrées, 0 erreur ;
  - chaque « avant » est la ligne de `regles-w30` mot pour mot ;
  - aucun retour à la ligne dans les entrées ;
  - aucune ligne insérée ni retirée ;
  - même nombre de lignes avant et après ;
  - copie identique, octet pour octet, à `sortie/` pour les 16 fichiers.
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`), toutes sous 40 000 :

  | Fichier | Caractères |
  |---|---|
  | `commission-paiement-en-ligne.md` | 39 793 |
  | `tables-de-la-base.md` | 38 816 |
  | `administration-de-l-editeur.md` | 38 790 |
  | `integrations-et-paiement-en-ligne.md` | 38 764 |
  | `abonnements.md` | 38 383 |
  | `abonnements-formules.md` | 37 391 |

  Les autres sont plus petits. `commission-paiement-en-ligne.md` n'a plus que 207 caractères de marge : toute correction de ce fichier doit rester très courte et porter son détail ailleurs (W30-3, QW30-6 bis).
- **Marques.**
  - « 0,22 € TTC, la même somme dans tous les territoires », « TVA comprise » et « rien à rendre » portent « décision de l'éditeur ». Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon sont compris dans « partout ».
  - Forfait propre TTC, calcul, lignes, profil, cadre, détection et avoir portent « décision de Claude, option recommandée » (QW30-6 bis, QW30-7 bis).
- **Questions.** Elles sont en mots simples, avec leur fait, leur risque et des options a, b et c. La phrase « En métropole […] tout tombe toujours juste » est inexacte pour les lignes (défaut 1).

## 5. Défauts

### Bloquants

**1. Lignes : écart au prix unitaire non prouvé permis, non signalé, hors du contrôle prévu**

Fichiers : `commission-paiement-en-ligne.md` l. 24, `lois-a-relire-suite.md` l. 18 (W30-3), `questions-lot1bis.md` (QW30-6 bis), `recherche-droit.md`.

Le défaut. Chaque mois, même à 20 %, le montant HT d'une ligne (BT-131, par différence de cumuls) diffère de quantité × prix unitaire (BT-146). Exemple : 0,19 € pour 1 × 0,183333 €. L'écart va jusqu'à 0,67 c, et 1,18 c dans un mois à deux prix.

Les sources le laissent ouvert, sans le permettre :
- XP Z12-012, annexe A, cite pour BT-131, dans sa colonne CIUS (informative), au flux 2 EXTENDED-CTC-FR et au flux 1 cible, PEPPOL-EN16931-R120 : BT-131 doit égaler quantité × prix net, arrondi à 2 décimales. Aucun schematron FNFE ne la contrôle, et sa tolérance n'est pas vérifiée.
- L'annexe 7 donne les motifs de refus CALCUL_ERR (« soit après (pour les lignes, ou arrondi non accepté) ») et PU_ERR.
- Aucune source lue ne permet expressément cet écart.

Pourtant, la l. 24 et W30-3 ne soumettent au contrôle avant le code que la TVA d'un mois sans HT exact, et QW30-6 bis dit à l'éditeur qu'à 20 % « tout tombe toujours juste ».

Correction :
1. Ajouter à W30-3, sans rien ajouter de long à la l. 24 (207 caractères de marge) : établir avant le code si le portail public, SUPER PDP et la plateforme de réception d'une société qui a quitté SUPER PDP acceptent une ligne dont le montant diffère de quantité × prix unitaire, et ce que vaut la règle R120 citée par l'annexe A.
2. À la l. 24, ajouter seulement un court renvoi : « montant de ligne et prix unitaire : W30-3 ».
3. Dans QW30-6 bis :
   - corriger « tout tombe toujours juste » : c'est vrai pour la TVA du total, pas pour les lignes ;
   - décrire l'écart entre une ligne et son prix (exemple : 0,19 € pour 0,183333 €) ;
   - chercher une option qui le supprime en gardant « une ligne par paiement », vérifiée avant d'être proposée. Arrondir chaque ligne ne convient pas : 100 × 0,18 € = 18,00 € contre 18,33 € de HT. Un prix unitaire égal au montant de chaque ligne, à 2 décimales, reste à vérifier : le même service aurait alors deux prix unitaires (0,18 € et 0,19 €), ce que PU_ERR pourrait viser.
4. Dans `recherche-droit.md`, remplacer « aucune règle ne lie BT-131 à BT-129 × BT-146 » par les faits ci-dessus, et le seuil « sous 0,87 centime » par les écarts trouvés avec d'autres couples de prix (jusqu'à 1,18 c).

**2. Avoirs : TVA hors BR-CO-17 strict à 20 %, non signalée, hors du contrôle prévu**

Fichiers : `commission-paiement-en-ligne.md` l. 30, `lois-a-relire-suite.md` l. 18 (W30-3), `questions-lot1bis.md` (QW30-7 bis).

Le défaut. La TVA d'un avoir tirée du cumul est exacte au total, mais un avoir sur trois d'une commission à 20 % ne suit pas BR-CO-17 strict. Exemple : 0,19 € HT + 0,03 € ; strictement, 0,19 × 20 % = 0,04 €. L'avoir reste dans la tolérance BR-FREXT-S-09 au flux 2, mais le contrôle prévu (« si le portail public ou SUPER PDP refuse cet écart, la facture d'un tel mois… ») ne couvre que la facture d'un mois sans HT exact.

Correction. Écrire dans W30-3 que le même contrôle vaut pour les avoirs tirés du cumul, à tout taux, et que, s'ils sont refusés, l'avoir suit lui aussi la réponse de l'éditeur. Dire ce fait dans QW30-7 bis, avec l'exemple 0,19 + 0,03. Dans la l. 30, au plus un renvoi de quelques mots à W30-3.

**3. `comptabilite-cloture-banque-et-tresorerie.md` l. 40 (et l. 37) contredit la nouvelle écriture `4711`**

Fichiers : `comptabilite-cloture-banque-et-tresorerie.md` l. 40 et l. 37, `releve-lignes.md`.

Le défaut. La l. 40 dit qu'une opération ne va en `4711` que par « Mettre en attente », hors les parts d'un versement de Stripe « qui attendent leur facture (frais du prestataire, commission de PILIQI) » et « en sortent par le paiement de leur facture ». Or la proposition ajoute, dans `commission-paiement-en-ligne.md` l. 35 et `integrations-et-paiement-en-ligne.md` l. 48, un crédit de `4711` « Commission de PILIQI remboursée, avoir attendu », qui sort par un **avoir**. Un code qui suit la l. 40 le refuserait.

De plus, la clôture de l'exercice est refusée tant que `4711` n'est pas soldé : la clôture de la société reste bloquée tant que les opérateurs de l'éditeur n'ont pas fait l'avoir. Avec l'option c de QW30-7 bis, aucun avoir ne la solderait : qui tient la comptabilité devrait la classer à la main. `releve-lignes.md` marque ces lignes « inchangé ».

Correction. Ajouter une entrée pour la l. 40 (le fichier fait 24 995 caractères) :
- la commission remboursée par l'éditeur entre en `4711` à l'affectation du versement, avec son motif, et en sort par son avoir de PILIQI ;
- tant qu'elle y attend, elle compte dans le refus de la clôture.

Puis le dire dans QW30-7 bis (option c : aucun avoir ne solde `4711`, à classer à la main), ajouter si besoin un renvoi à la l. 37, et corriger le verdict de ces lignes dans `releve-lignes.md`.

### Non bloquants

**4. Contrôle avant le code trop étroit pour la réception**

Fichiers : `commission-paiement-en-ligne.md` l. 24, W30-3.

Le défaut. Le contrôle nomme « le portail public ou SUPER PDP ». Mais une société peut quitter SUPER PDP pour une autre plateforme agréée (`facture-electronique.md` l. 26), et l'acheteur peut refuser (statut 210) pour CALCUL_ERR.

Correction. Nommer dans W30-3 la plateforme de réception de la société et le refus 210, et noter que XP Z12-014 oblige toute plateforme à traiter EXTENDED-CTC-FR.

**5. § 330 cité au-delà de son texte**

Fichiers : `commission-paiement-en-ligne.md` l. 24, `questions-lot1bis.md` (QW30-6 bis), `lois-a-relire-suite.md` W30-3.

Le défaut. Le § 330 dit d'appliquer le taux légal au prix hors taxe. Il ne dit pas « avant son arrondi », et « comme le veut l'administration » prête au BOFiP plus qu'il n'écrit. La méthode tient par BOI-TVA-BASE-10-20-20 (prix présumé TTC, base égale au prix moins la taxe qu'il contient).

Correction. Écrire « lecture de Claude du § 330 » ou s'appuyer sur BOI-TVA-BASE-10-20-20 et la tolérance du profil, sans attribuer l'arrondi au § 330.

**6. BR-CO-16 : le schematron FNFE du profil étendu la garde**

Fichiers : `questions-lot1bis.md` (parenthèse finale de QW30-6 bis), `lois-a-relire-suite.md` W30-3.

Le défaut. La phrase « ni le profil étendu ni le flux 1 ne l'appliquent » est vraie selon l'annexe 7 et l'annexe A. Mais les schematrons FNFE EXTENDED-CTC-FR gardent BR-CO-16, bloquante (UBL l. 124, CII l. 94). C'est sans effet sur l'option a.

Correction. Ajouter « l'option a satisfait de toute façon BR-CO-16 (BT-115 = BT-112 − BT-113 = 0) » et noter que le schematron FNFE garde la règle.

**7. « Aucun [total sans HT exact] à 20 % » faux avec un forfait propre**

Fichier : `commission-paiement-en-ligne.md` l. 24.

Le défaut. R comprend le prix d'un forfait propre. À 20 %, 0,15 € ou tout multiple impair de 0,03 € laisse la moitié des totaux sans HT exact.

Correction. Écrire « avec 0,22 €, aucun à 20 % » (quelques caractères).

**8. Documents de travail périmés**

Fichiers : `releve-lignes.md`, `recherche-droit.md`.

Le défaut. L'en-tête de `releve-lignes.md` décrit 0,20 € HT en métropole, 0,24 € et QW30-14, et son tableau des tailles est faux : il donne 35 663 caractères pour le fichier de la commission, qui en fait 39 793. Les premières sections de `recherche-droit.md` (tableau à 24,00 €, TTC dans les DOM seulement) précèdent la décision « partout ».

Correction. Mettre l'en-tête et le tableau à jour, et marquer les anciennes sections comme remplacées par les « Compléments », ou les retirer.
