# W30 · lot 1 bis · vérification du tour 3

Vérification indépendante et adverse de la proposition du lot 1 bis : commission de 0,22 € TTC partout, rien à rendre.

Rien n'a été corrigé. Les essais sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-3/` :

- `outils/appliquer3.py` : application de la proposition ;
- `outils/argent3.py` : calcul indépendant ;
- `outils/avoirs3.py` : tolérance des avoirs ;
- `outils/xlsx.py` : lecture des tableurs ;
- `sources/` : pages et fichiers officiels téléchargés.

Copie lue : `/tmp/claude-0/s/776445562285/scratchpad/regles-w30`, au commit 348f0bf0.

## Verdict

**Aucun défaut bloquant.** Il y a cinq défauts non bloquants et une remarque de forme.

- La méthode tient en droit. Chaque point dont elle dépend a sa source officielle. J'ai relu moi-même la norme, les spécifications, les schematrons et le BOFiP ; le CGI (Légifrance refuse l'accès), la directive et l'arrêt de la CJCE ne sont connus que par `recherche-droit.md`.
- Les points qui restent à établir sont nommés, renvoyés au contrôle d'avant le code (W30-3) et à l'éditeur (QW30-6 bis, QW30-7 bis), et le code les attend.
- L'argent tombe juste dans tous les cas essayés. La société paie toujours exactement ce que Stripe a retenu, et PILIQI ne garde jamais de l'argent qu'il n'a pas facturé.
- Il ne reste rien du trop retenu.
- La forme est conforme :
  - le contrôle donne 0 erreur ;
  - chaque « avant » est la ligne de la copie ;
  - aucune ligne n'est ajoutée ni retirée au milieu ;
  - chaque fichier fait moins de 40 000 caractères.

Le défaut le plus important (D1) n'est pas une erreur de règle. QW30-6 bis ne dit pas à l'éditeur dans quel sens tombe le centime avec l'option a. La consigne « l'éditeur prenant toujours le centime à sa charge » vient de « Ce que Claude en tire », point 3, et non de la décision de l'éditeur. L'option a ne la tient pas toujours (D1).

## 1. Droit

Les sources des deux tableaux ont été relues sur leur fichier officiel, hors celles que la dernière ligne dit citées par `recherche-droit.md`.

### Facture électronique

Sources : paquet v3.3 de impots.gouv.fr, archive France_RFE de la FNFE, Peppol BIS 3, BOFiP.

| Point | Ce que j'ai lu | Verdict |
|---|---|---|
| BT-114 (montant de l'arrondi) et son signe | XP Z12-012, annexe A V1.4 : BT-114, 0..1, règle BR-FR-DEC-01. Le schematron BR-FR-DEC-01 admet deux décimales et le signe « − ». Feuille « Flux 2 UBL EXT-CTC-FR », ligne 465, colonne « CIUS » : « This mechanism is not applied in France. » Colonnes flux 1 démarrage et cible : « - ». Même texte en ligne 269 de la feuille EN16931. | La piste −0,01 € est bien écartée, d'abord par BR-FR-CO-09, bloquante (schematrons `BR-FR-Flux2-Schematron-UBL.sch` et CII) : en cadre S2, B2 ou M2, montant payé = TTC et montant à payer = 0. La note de la colonne CIUS l'appuie, mais elle n'est pas citée (D2). |
| BR-CO-16 | Annexe A, feuille « BR EN16931 + EXT FR et FX » : « - » en EXT-CTC-FR et au flux 1, note « Replaced by BR-FXEXT-CO-16 ». Annexe 7 V2.0 : « En profil extended, la règle BR-CO-16 ne s'applique pas ». Schematron FNFE `EXTENDED-CTC-FR-UBL.sch` l. 124 et CII l. 94 : active, `fatal`. | Conforme : la proposition dit la contradiction et tient la règle de toute façon (BT-115 = BT-112 − BT-113 = 0). |
| BR-CO-17 | Annexe A : X en EN16931, « - » en EXT-CTC-FR, X au flux 1 démarrage et cible. Schematron EXTENDED-CTC-FR (UBL l. 412) : en commentaire, « Règle désactivée ». Annexe 7 : BR-CO-17 cochée F1. | Conforme. L'écart possible au flux 1 démarrage est dit, renvoyé à W30-3 et à QW30-6 bis, et le code l'attend. |
| Tolérance de la TVA | BR-FREXT-S-09, active et `fatal` : écart ≤ 0,01 × (lignes + remises et charges). Annexe A : X en EXT-CTC-FR et au flux 1 cible. Annexe 7 : EXTCTCFR-BR-S-9 cochée F1. | Conforme. Mon calcul tient la tolérance dans tous les cas, même pour une facture d'une seule ligne et pour chaque avoir, compté en lignes de l'avoir. |
| Lignes et décimales | BR-FR-DEC-03 : prix unitaire positif, six décimales au plus. BR-CO-10 : somme des lignes = total HT. Annexe A, BT-131 : PEPPOL-EN16931-R120 dans la seule colonne CIUS. Peppol 3.1.0 : R120 bloquante, avec 0,02 € de tolérance. | Conforme : prix unitaire à six décimales, lignes tirées par cumul, écart d'une ligne ≤ 1,5 c sur une facture et ≤ 2 c sur un avoir. L'acceptation par le portail et les plateformes est renvoyée à W30-3. |
| Lignes avec et sans TVA | Annexe 7, EXTCTCFR-BR-O-11 : BR-O-11 n'est pas appliquée en EXTENDED. Schematron : en commentaire. | Conforme. |
| Facture déjà payée | XP Z12-014, cas n° 2 (p. 40-41) : cadres B2, S2 ou M2, ou B1, S1 ou M1, BT-113 = BT-112, BT-115 = 0, BT-9 = date du paiement, statut « Encaissée » si la TVA est due à l'encaissement, avoir fait après remboursement lui aussi « déjà payé ». | Conforme. |
| Motifs | Annexe 7 : CALCUL_ERR « Soit détecté au schematron, soit après (pour les lignes, ou arrondi non accepté) » ; PU_ERR « Un prix Unitaire n'est pas celui attendu ». | Conforme à ce qu'en dit QW30-6 bis. |

### TVA

| Point | Ce que j'ai lu | Verdict |
|---|---|---|
| Prix convenu TTC et base | BOI-TVA-BASE-10-20-20, § 30, version du 12/09/2012 : prix présumé TTC, base = prix moins la taxe. | Conforme. |
| Prix unitaire HT et taux | BOI-TVA-DECLA-30-20-20-10, version du 18/10/2013 : § 210 et 220 (prix unitaire HT, 242 nonies A, I, 8°) ; § 300 (11°) ; § 310 (art. 283, 3 : la TVA mentionnée est due) ; § 330 (taux appliqué au prix HT, rien sur l'arrondi). | Conforme. Lire le § 330 comme le prix HT avant son arrondi est dit « lecture de Claude », à juste titre. |
| TVA d'un arrondi en faveur de l'acheteur | BOI-ANNX-000514 (glossaire du CIBS), relu le 24/12 : « La réduction de prix s'entend de toute forme de minoration des contreparties […] » (CIBS, art. L. 213-70). | Conforme. La règle ne s'en sert pas : avec l'option a, il n'y a aucun arrondi en faveur de l'acheteur. |
| Cités par `recherche-droit.md`, non relus par moi | Directive 2006/112/CE, art. 90 et 203 ; CJCE, C-342/87, Genius Holding ; CGI, art. 266, 267, 271 et 283, 3 (Légifrance refuse l'accès, 403). | La proposition le dit et renvoie au CIBS « relu au lot qui le code ». |

Rien n'est affirmé sans preuve. Ce que les plateformes accepteront au flux 1 n'est prouvé nulle part, mais la règle ne l'affirme pas :

- elle le met dans le contrôle d'avant le code (W30-3) ;
- elle dit quoi faire en cas de refus (réponse de l'éditeur à QW30-6 bis et à QW30-7 bis, jamais de remboursement ni de montant de l'arrondi) ;
- son code attend cette réponse (commission l. 24).

## 2. Argent

### `calculs.py` relancé

La sortie est identique à `calculs.txt`, octet pour octet (« ERREURS : 0 »).

### Calcul indépendant (`argent3.py`)

Le script est écrit autrement que celui de la proposition, en fractions exactes, et se termine par « ERREURS : 0 ». Il couvre :

- 20 % ; 8,5 % ; 0 % ; 21 % ; 9 % ; 10 % ; 5,5 % ; 2,1 % ; 19,6 % ; 13 % ;
- 0,22 € sur 20 000 totaux, et chaque prix de 0,01 à 0,99 € (forfaits propres) sur 400 totaux.

Résultats :

- **TTC = somme retenue partout**, HT et TVA jamais négatifs. Montant à payer nul, aucun cas où la société paierait plus que la facture, aucun centime retenu et non facturé.
- **HT exact quand il existe.** Le HT de la règle est toujours le B unique tel que B + arrondi(B × taux) = R.
- **Critère « TVA = BR-CO-17 ».** Il est tenu pour chaque total qui a un HT exact. Pour les autres (7,83 % des totaux à 8,5 % avec 0,22 €), aucune répartition de la somme retenue ne peut le tenir : la piste du montant de l'arrondi, seule à le tenir, se heurte à BR-FR-CO-09, bloquante. Ce n'est donc pas un défaut bloquant, et c'est pour cela que le point va à W30-3 et à QW30-6 bis.
- **Totaux sans HT exact :**
  - 0,22 € à 20 % : aucun. À 8,5 % : 7,83 %. À 21 % : 18,18 %.
  - À 20 %, chaque prix d'un nombre impair de centimes en a.
  - Les prix multiples impairs de 0,03 € en ont dès un seul paiement, et pour chaque nombre impair de paiements : c'est ce que disent la règle et la question.
- **Écart de la TVA :** toujours ≤ 1 centime de arrondi(HT × taux) ; avec 0,22 €, < 0,6 c de HT × taux à chaque taux essayé (mesuré à ce seul prix).
- **Lignes par cumul :**
  - leur somme fait le HT de chaque taux, aucune ligne n'est négative ;
  - écart à quantité × prix unitaire : au plus 1,05 c dans mes mois à deux prix (borne de la règle : 1,5 c) ;
  - 2 paiements à 20 % donnent 0,19 € et 0,18 €, comme le dit QW30-6 bis.
- **Mois à deux taux** (hausse légale, lignes avec et sans TVA) : TTC = retenu.
- **Avoirs tirés du cumul** (un à un, groupés, `fr_` partiels, remboursement partiel) :
  - jamais négatifs ni au-delà de la facture ;
  - une facture rendue en entier est rendue exactement, HT et TVA ;
  - TVA d'un avoir toujours à ≤ 1 centime de arrondi(HT × taux), donc dans la tolérance de 1 centime par ligne (`avoirs3.py` : 545 937 avoirs, 0 hors tolérance) ;
  - ligne d'un avoir : écart ≤ 1,49 c (borne : 2 c) ;
  - avoirs d'une commission qui s'écartent de la règle stricte : 33,3 % à 20 % et 27,7 % à 8,5 %, comme le disent QW30-7 bis et W30-3.
- **Exemples des règles et des questions, tous justes :** 22,00 € = 18,33 + 3,67 ; 22,00 € = 20,28 + 1,72 ; 1,98 € = 1,82 + 0,16 ; 4,40 € = 4,06 + 0,34 ; 11,00 € = 9,17 + 1,83 et 9,09 + 1,91 ; 33 lignes à 0,19 € sur 100 ; partage 4 + 5 ; 0,15 € à 20 % ; prix qui ne se partagent pas à 8,5 % et à 21 %.

### Sens du centime

Totaux sans HT exact, 0,22 € à 8,5 %, de 1 à 20 000 paiements :

- dans 829 sur 1 567 (52,9 %), la TVA de l'option a est **un centime en dessous** de arrondi(HT × taux) ;
- dans 738, elle est un centime au-dessus.

Exemple : 4,40 €, soit 4,06 € HT et 0,34 € de TVA, alors que 4,06 × 8,5 % = 0,3451 → 0,35.

L'option a est neutre : elle arrondit au plus près la TVA que contient la somme. Elle ne fait donc pas « toujours » prendre le centime par l'éditeur, au sens de la consigne de Claude, point 3. Voir D1.

## 3. Complétude

Ma propre recherche dans la copie et dans l'état appliqué ne trouve plus aucun de ces termes : « trop retenu », `trop_retenus`, « somme rendue », « vous seront rendus », « 0,24 € », « somme retenue par territoire », « prix HT figé », « Arrondi et trop retenu », QW30-1, QW30-3, QW30-5, les remboursements partiels de PILIQI ni les clés d'idempotence du remboursement. Les seuls résultats sont deux faux amis dans `prix-et-tva.md` (« totaux figés », « rendue en partie »).

- « 0,22 € » ne s'écrit qu'à la ligne 22 de `commission-paiement-en-ligne.md`. Ailleurs, chaque règle dit « sa commission » et renvoie à ce fichier.
- « 0,20 € HT » ne reste qu'à la ligne 33 de `abonnements-formules.md` (factures en plus), comme voulu.
- CLAUDE.md, ligne 85, ne porte plus de montant.
- Aucun montant dans le code : il n'y a pas de code.
- J'ai passé au crible, par script, les 199 lignes non touchées qui parlent de la commission, et lu leurs extraits (`untouched-commission.txt`) : aucun ne contredit le nouveau calcul.
- **P4** (commission l. 26) est inchangée. `abonnements.md` l. 50 garde « n'a jamais d'avoir » (décision de l'éditeur).
- **La détection** d'un remboursement fait à la main chez Stripe reste (notification `application_fee.refunded` et rapprochement par les événements), avec sa conséquence : une ligne écrite une fois, une entrée dans « À traiter » une fois, un avoir par deux opérateurs, `4711` qui retient la clôture.
- **La bulle** dit « [prix] TTC » dans tous les territoires, et « 0 € » garde son texte. La case de la connexion et la page « Paiement en ligne » disent aussi TTC ; dans un territoire sans TVA, la page dit « sans TVA » (décision de Claude).

Tout s'accorde entre les thèmes :

- tables : `remboursements_commissions`, (societe_id, commission_id) vers l'unicité (societe_id, id) de `commissions_paiement_en_ligne`, déclarée ;
- contraintes, déclencheurs et index partiel des lignes sans avoir ;
- RLS et droits sans suppression ;
- `app:verifier-isolation` sur les trois tables ;
- lectures hors portée (commission l. 34, isolation l. 42 et 81, administration l. 46 et 91) ;
- jetons (demandes répétées l. 31) et journaux (e-mails et audit l. 49, gestes à deux l. 30) ;
- conservation de dix ans (l. 48) ;
- comptes `4711` (comptabilité l. 37 et 40, commission l. 35, intégrations l. 48) ;
- tests (l. 37) et écrans en attente d'image (l. 38, nouveau PILIQI l. 42) ;
- lois à relire W30-1, W30-3 et W30-5, changées sur place dans `lois-a-relire-suite.md`, rien dans `lois-a-relire.md`.

Pour `vitesse-et-tables-de-totaux.md` (l. 18, 88, 89, 96), qui nomme `commissions_mois` sans `remboursements_commissions` : cette table n'est pas une table de totaux. Son index et sa lecture sont dans sa fiche (commission l. 29) et dans l'isolation (l. 81), comme l'étaient avant les tables du trop retenu. Le fichier est à 39 817 caractères : aucun changement n'y est conseillé.

## 4. Forme

- `outils/controle.py --depot …/regles-w30 proposition.json` : « AUCUNE ERREUR ».
- Mon application (`appliquer3.py`) :
  - 52 entrées dans 17 fichiers, 0 erreur ;
  - chaque « avant » est la ligne de la copie, mot pour mot ;
  - aucun saut de ligne, aucune entrée « fin » ;
  - même nombre de lignes dans chaque fichier ;
  - le résultat est identique à `sortie/`.
- Tailles (`LC_ALL=C.UTF-8 wc -m`) : commission 39 727, tables de la base 38 816, administration 38 790, intégrations 38 764, abonnements 38 383, formules 37 391, CLAUDE.md 23 409. Il ne reste qu'environ 270 caractères dans `commission-paiement-en-ligne.md`.
- Marques :
  - « décision de l'éditeur » pour 0,22 € TTC partout, TVA comprise, montant dans ce seul fichier, rien à rendre, commission TTC dans les conditions générales, et P4 ;
  - « décision de Claude, option recommandée » pour le calcul, les lignes, le profil, le cadre, le forfait propre dit TTC, le taux qui change, la détection et l'avoir (QW30-6 bis, QW30-7 bis) ;
  - les marques QW30-1, 3 et 5 sont enlevées partout.
- CLAUDE.md et la feuille de route : changement nécessaire, et la raison est dite (montant et trop retenu dans le sommaire et dans l'étape 12).
- Questions : claires et justes dans leurs chiffres, mais le corps de QW30-6 bis est chargé de codes (D5).

## 5. Défauts

Tous les défauts sont **non bloquants**.

### D1 · QW30-6 bis ne dit pas dans quel sens tombe le centime

Fichiers : `questions-lot1bis.md`, `releve-lignes.md`, `verification-tour2.md`.

L'option a écrit la TVA que contient la somme, arrondie au plus près. Pour un total sans HT exact à 8,5 %, elle est un centime **en dessous** de arrondi(HT × taux) dans 52,9 % des cas :

- 4,40 € donne 4,06 € HT + 0,34 €, alors que 4,06 × 8,5 % = 0,35 ;
- la seule autre répartition qui tombe sur 4,40 € est 4,05 € + 0,35 €, centime à la charge de l'éditeur.

QW30-6 bis ne montre que l'exemple de 1,98 €, où la TVA est au-dessus. Et elle donne comme troisième raison d'écarter l'option c « un centime de TVA de plus », c'est-à-dire justement un centime à la charge de l'éditeur, ce que demandait la consigne « l'éditeur prenant toujours le centime à sa charge » (« Ce que Claude en tire », point 3). `releve-lignes.md` (point 3) et `verification-tour2.md` écrivent « l'éditeur prend le centime », ce qui n'est pas exact pour l'option a.

Ce n'est pas bloquant :

- la consigne vient de Claude, pas de l'éditeur ;
- l'option a a sa source (BOFiP, BOI-TVA-BASE-10-20-20, § 30) ;
- la société ne paie jamais plus que ce que Stripe a retenu ;
- aucune répartition de 4,40 € ne tient la règle stricte.

**Correction**, dans `questions-lot1bis.md`, QW30-6 bis, partie « 1. La TVA du total » :

- Ajouter l'exemple de 4,40 €, dit simplement : « une fois sur deux environ, la TVA de l'option a est un centime au-dessous du calcul sur le HT ; l'autre répartition, 4,05 € + 0,35 €, mettrait ce centime à la charge de l'éditeur ».
- Dire pourquoi l'option a garde la TVA contenue : c'est la base que donne le BOFiP pour un prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30).
- Dire que l'éditeur peut préférer l'autre répartition, qui met toujours le centime à sa charge, et lui laisser ce choix dans la question.
- Pour écarter l'option c, garder les raisons 1 et 2, BR-FR-CO-09 restant la première, et remplacer la troisième par la note de D2.
- Dans `releve-lignes.md` (point 3), remplacer « l'éditeur prend le centime » par « la société paie exactement ce que Stripe a retenu ; la TVA est celle que contient cette somme, arrondie au plus près ».

### D2 · L'annexe A, pour BT-114, n'est pas citée

Fichiers : `recherche-droit.md`, `questions-lot1bis.md`, éventuellement `lois-a-relire-suite.md`.

XP Z12-012, annexe A V1.4, feuille « Flux 2 UBL EXT-CTC-FR », ligne 465, colonne « CIUS (CORE INVOICE USAGE SPECIFICATION) » : « This mechanism is not applied in France. » Le même texte est à la ligne 269 de la feuille « Flux 2 UBL EN16931 FR ». BT-114 a aussi « - » au flux 1 démarrage et cible de cette annexe.

`recherche-droit.md` dit déjà que l'annexe 1 ne liste pas BT-114 au flux 1. Seule la note de la colonne CIUS manque. Elle appuie le rejet de la piste −0,01 €, sans plus : c'est la colonne où se trouve aussi R120, que la proposition range hors des colonnes de règles françaises, et BT-114 reste listé 0..1.

**Correction :**

- dans `recherche-droit.md`, section « BT-114 », citer cette ligne et sa colonne ;
- dans QW30-6 bis, option c, en faire la troisième raison, en appui (« l'annexe de la norme note que ce mécanisme n'est pas appliqué en France »), BR-FR-CO-09 restant la première, et l'ajouter au paragraphe « Textes » ;
- dans `lois-a-relire-suite.md`, W30-3, ajouter « BT-114, mécanisme non appliqué en France (annexe A, colonne CIUS) » si l'on veut le relire au lot. Le fichier a de la place : 8 497 caractères.

### D3 · W30-3 ne nomme pas la loi qui réduit la TVA par un avoir

Fichier : `lois-a-relire-suite.md`, l. 18.

La ligne 30 de la commission (avoir d'une commission remboursée, TVA tirée du cumul) et QW30-7 bis dépendent de la réduction de prix et de la réduction de la base qui en découle. QW30-7 bis cite CIBS, art. L. 213-70, et la directive 2006/112/CE, art. 90 et 203. W30-3 ne nomme aucun de ces textes, et W30-5 non plus.

**Correction :** dans W30-3, changé sur place, ajouter « CIBS, art. L. 213-70 (réduction de prix ; BOI-ANNX-000514), directive 2006/112/CE, art. 90 et 203, ou les textes qui les reprennent » aux textes relus pour « avoir déjà remboursé, sa TVA tirée du cumul ».

### D4 · Le lot 2 écrit « [prix] HT » pour la commission

Fichier : `propositions-lot2/proposition.json`, entrée « nouveau » de `.claude/rules/cabinets-suite.md`, l. 31.

Le nouveau texte de la page de l'invitation d'un cabinet dit : « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne ». Une fois les deux lots appliqués, il contredit la ligne 28 de la commission (« chaque texte prend le prix TTC ») et la décision de l'éditeur. Le texte est aussi dans `sortie-avec-lot2/.claude/rules/cabinets-suite.md`, l. 31.

La proposition du lot 1 bis dit avoir été appliquée avec le lot 2 sans ligne commune, ce qui est vrai, mais elle n'a pas contrôlé ce contenu. Ce n'est pas un défaut du texte du lot 1 bis.

**Correction**, à faire dans le lot 2 avant son commit :

- remplacer ce premier « [prix] HT » par « [prix] TTC » ;
- garder HT pour « Votre comptable » ([prix] HT par mois), qui est le prix d'une fonction.

Dans `proposition.md` du lot 1 bis, la phrase sur l'application avec le lot 2 peut le signaler.

### D5 · Mots simples

Fichier : `questions-lot1bis.md`.

Le corps de QW30-6 bis aligne des codes que l'éditeur n'a pas à connaître : BR-CO-10, BR-CO-17, R120, CALCUL_ERR, PU_ERR, statut 210, « flux 1 » et « flux 2 ». Ils sont expliqués, mais ils alourdissent la lecture.

**Correction :** dans le corps, garder l'explication seule, par exemple « la règle de calcul de la TVA », « la règle du réseau européen Peppol » ou « le motif « Erreur de calcul » », et porter les codes dans le paragraphe « Textes » de la fin.

### Remarque de forme

Fichier : `questions-lot1-mises-a-jour.md`.

QW30-1, « Tranchée par l'éditeur », énumère métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane et Mayotte. La règle (commission l. 22) dit aussi Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon. Écrire « partout, dans tous les territoires » ou ajouter ces trois-là.

## 6. Hors du champ de ce lot, pour information

- `vitesse-et-tables-de-totaux.md` est à 39 817 caractères. Tout ajout futur y demandera un partage du fichier.
