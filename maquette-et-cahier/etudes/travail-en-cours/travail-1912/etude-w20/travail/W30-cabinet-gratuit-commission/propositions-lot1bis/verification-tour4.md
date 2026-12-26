# W30 · lot 1 bis · vérification indépendante, tour 4

Vérification adverse, sans rien corriger, de la proposition du lot 1 bis (commission de 0,22 € TTC par paiement réussi par un lien, partout, TVA comprise, rien à rendre). Essais et copies dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/` ; ce fichier est le seul écrit dans `propositions-lot1bis/`.

## Verdict

**Un défaut bloquant (D1) : `ok` faux.** La règle écrite (option a de QW30-6 bis) ne met pas toujours le centime à la charge de l'éditeur, alors que la consigne du lot (point 3 : « l'éditeur prenant toujours le centime à sa charge ») et le contrôle « Argent » (« l'éditeur prenant le centime ») l'exigent, et que l'option e, déjà écrite et vérifiée dans la proposition, le fait sans obstacle de droit qui la distingue de a. Cinq défauts non bloquants (D2 à D6) et des remarques suivent.

Pour le reste, le droit dont dépend la méthode est relu sur ses sources officielles et tient tel que la proposition l'écrit, hors la tolérance des avoirs sous la forme non arrondie (D5) ; l'argent tombe juste dans tous les essais des factures (« ERREURS : 0 ») ; aucune trace du trop retenu ne reste ; la forme est sans erreur.

## 1. Droit (relu sur les sources)

Sources téléchargées à neuf (empreintes SHA-256 égales aux copies de la proposition) : paquet des spécifications externes v3.3 (impots.gouv.fr, annexes 1, 2, 3, 6, 7 V2.0), XP Z12-012 annexe A V1.4 et schematrons de la FNFE (dépôt public France_RFE), XP Z12-014 annexe A, pages BOFiP, schematron Peppol BIS Billing 3.0 (3.1.0), directive 2006/112/CE et arrêt Genius Holding (Office des publications de l'Union, `publications.europa.eu`, EUR-Lex refusant l'accès automatique). **Légifrance a refusé l'accès (403)** : l'article 283, 3 du CGI et l'article 242 nonies A de l'annexe II sont lus par le BOFiP qui les cite (BOI-TVA-DECLA-30-20-20-10, § 310 et § 210), comme la proposition.

| Point | Ce que disent les sources | Conclusion |
|---|---|---|
| BT-114, montant de l'arrondi, et son signe | Annexe A, feuille « FE EN16931 + EXTENDED » : BT-114 0..1, signe « - » permis (BR-FR-DEC-01). Feuilles « Flux 2 UBL EXT-CTC-FR » l. 465 et « Flux 2 UBL EN16931 FR » l. 269, colonne CIUS : « This mechanism is not applied in France. » ; flux 1 : « - ». | Note citée exactement ; colonne CIUS informative (elle mêle des notes CHORUSPRO), utilisée seulement « en appui ». |
| Facture déjà payée | Annexe A, « BR-France CTC » l. 47, BR-FR-CO-09 (cadres B2, S2, M2) : BT-113 = BT-112, BT-115 = 0, BT-9 présent ; schematron FNFE BR-FR-Flux2 : trois assertions bloquantes. XP Z12-014, cas n° 2 (p. 39-40) : même chose, statut « Encaissée » si TVA à l'encaissement, avoir remboursé « déjà payé ». | Un « −0,01 € » en BT-114 casse BT-113 = BT-112 ou BT-115 = 0 : option c écartée à bon droit. |
| BR-CO-16 | Annexe A : EN16931 X, EXT-CTC-FR « - », F1 « - » (« Replaced by BR-FXEXT-CO-16 ») ; annexe 7 : « En profil extended, la règle BR-CO-16 ne s'applique pas » ; schematron FNFE EXTENDED-CTC-FR (UBL et CII) : BR-CO-16 active, bloquante. | Exactement ce qu'écrit W30-3 ; tenue de toute façon (BT-115 = 0). |
| BR-CO-17 | Annexe A : EN16931 X, EXT-CTC-FR « - », F1 base X, F1 complet X ; annexe 7 : F1 X ; schematrons FNFE EXTENDED-CTC-FR UBL (l. 411-413) et CII (l. 938-939) : « Règle désactivée dans l'EXTENDED-CTC-FR ». | Au flux 2, profil étendu : ne s'applique pas (prouvé, deux syntaxes). Au flux 1 : cochée par les deux tableaux (D2). Aucun partage d'un total sans HT exact ne peut la tenir sans BT-114 (prouvé) : « TVA = BR-CO-17 » est impossible pour ces totaux, ce que la consigne prévoyait (« sinon, trouver une autre manière »). |
| Tolérance de la TVA | BR-FREXT-S-09 (annexe A, EXT-CTC-FR X, F1 complet X, F1 base « - ») : texte non arrondi, ≤ 0,01 × nombre de lignes ; schematrons FNFE UBL l. 853 et CII l. 837 : forme arrondie, bloquante ; EXTCTCFR-BR-S-9 de l'annexe 7 cochée au F1 ; BR-S-09 désactivée (UBL et CII). | Factures : les deux formes tenues (écart maximal 0,54 c à 8,5 %, 0,40 c à 20 %). Avoirs : forme arrondie toujours tenue, forme non arrondie dépassée dans de rares cas (D5). |
| Lignes : somme et décimales | BR-CO-10 gardée exacte ; annexe 7 G1.16 : prix ≤ 6 décimales, jamais négatif ; BT-131 à 2 décimales (BR-DEC-23). Aucun schematron FNFE (UBL, CII, Factur-X) ne compare une ligne à quantité × prix (BR-FXEXT-S-08 compare la base à la somme des lignes). PEPPOL-EN16931-R120 citée par l'annexe A en colonne CIUS seule (flux 2 EXTENDED-CTC-FR et flux 1 UBL l. 115) ; schematron Peppol 3.1.0 : R120 bloquante avec `u:slack(…, 0.02)`. | Exact. Écart des lignes : 0,82 c au plus au prix de 0,22 €, 1,27 c dans des mois à deux prix, 1,54 c sur un avoir : toujours sous 0,02 €. |
| Motifs de statuts | Annexe A, « Tableau des motifs de STATUTS » : CALCUL_ERR (« Soit détecté au schematron, soit après (pour les lignes, ou arrondi non accepté) ») cochée pour REJETÉE à l'émission, REJETÉE en réception, REFUSÉE B2B, EN LITIGE, REFUSÉE B2G ; PU_ERR seulement pour EN LITIGE et APPROUVÉE PARTIELLEMENT. | Exactement ce que disent W30-3 et QW30-6 bis. |
| Profil EXTENDED-CTC-FR | XP Z12-014 annexe A, p. 10 : « Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter ». | Exact ; que SUPER PDP l'émette reste à vérifier (W30-3 le dit). |
| Prix unitaire hors taxe | BOI-TVA-DECLA-30-20-20-10, § 210 et 220 : le prix unitaire HT est celui qui sert à calculer la base ; § 310 : TVA mentionnée due (CGI, art. 283, 3) ; § 330 : taux légal appliqué au prix HT, rien sur l'arrondi. | Exact ; « prix HT avant arrondi » bien marqué comme lecture de Claude. |
| TVA contenue dans un prix TTC | BOI-TVA-BASE-10-20-20, § 30 : base = prix convenu diminué de la taxe. | Exact (remarque R2 sur son titre). Il ne fixe aucun sens d'arrondi : a (au plus près) et e (centime à la charge de l'éditeur) font tous deux base + taxe = prix. |
| Avoir et réduction de prix ; TVA mentionnée due | Directive 2006/112/CE, art. 90, 1 : « réduction de prix après le moment où s'effectue l'opération, la base d'imposition est réduite à due concurrence » ; art. 203 : « La TVA est due par toute personne qui mentionne cette taxe sur une facture. » ; BOI-ANNX-000514 (CIBS, art. L. 213-70). | Exact, cité mot pour mot. |
| Déduction limitée à la taxe due | CJCE, 13 décembre 1989, C-342/87, Genius Holding : le droit à déduction « ne s'étend pas à la taxe qui est due exclusivement […] parce qu'elle est mentionnée sur la facture ». | Exact ; mais il touche a autant que e (D1). |
| TVA d'un arrondi en faveur de l'acheteur | Sans objet : aucun montant de l'arrondi n'est écrit (option c écartée). | — |

Aucune affirmation de droit de la règle n'est restée sans source ; les points ouverts (flux 1, plateformes, prix unitaire, tolérance des avoirs, déduction du centime) sont écrits comme « à vérifier avant le code » (W30-3), avec une réponse de l'éditeur pour suite. Le raisonnement qui fait préférer a à e repose en revanche sur une différence que les chiffres ne montrent pas (D1).

## 2. Argent

- `calculs.py` de la proposition relancé (copie `outils/calculs-copie.py`) : sortie identique octet pour octet à `calculs.txt`, « ERREURS : 0 ».
- Programme indépendant `outils/argent4.py` (fractions exactes, centimes entiers, sans rien reprendre de `calculs.py`) : « ERREURS : 0 » (`argent4.txt`, 3 min 20 s). Contrôlé :
  - 0,22 € de 1 à 100 000 paiements, à dix taux (20, 8,5, 0, 21, 9, 10, 5,5, 2,1, 19,6, 13 %) : TTC de la facture = somme retenue, montant payé = TTC, montant à payer nul, sans BT-114, HT et TVA jamais négatifs ; HT exact toujours trouvé quand il existe (options a et e) ; totaux sans HT exact : 0 à 20 %, 10 % et 0 % ; 7 834 à 8,5 % (4 147 sous le calcul sur le HT, 3 687 au-dessus) ; 18 182 à 21 % ; 8 257 à 9 % ;
  - forfaits propres de 0,01 € à 0,99 € × 1 à 3 000 paiements à six taux ; 0,15 € à 20 % sans HT exact si et seulement si le nombre de paiements est impair ;
  - lignes par cumul : somme = HT de chaque taux, prix unitaire à six décimales, écart au plus 0,82 c (prix public), 1,27 c (60 000 mois à deux prix tirés au hasard) ;
  - 20 000 factures à plusieurs taux (hausse légale, lignes avec et sans TVA) : `627` + `44566` = somme retenue (`4711` soldé au centime) ;
  - 30 000 suites de remboursements (359 629 avoirs, `fr_` partiels ou entiers, groupés) : TVA tirée du cumul, avoirs jamais au-delà de la facture, facture remboursée en entier rendue exactement (HT et TVA), chaque avoir dans la tolérance **sous la forme arrondie** du schematron FNFE, lignes à moins de 2 c (1,54 c au plus) ;
  - hausse du taux : 50 paiements = 11,00 € à 20, 21, 8,5 et 9 %, somme retenue inchangée, sans remise ;
  - exemples des règles et des questions (1,98 € = 1,82 + 0,16 ; 4,40 € = 4,06 + 0,34, option e 4,05 + 0,35 ; 22,00 € = 18,33 + 3,67, 20,28 + 1,72, 22,00 sans TVA ; 0,88 € = 0,81 + 0,07 ; 1,10 € = 1,01 + 0,09) : tous justes.
- `outils/optionsbe.py` (« ERREURS : 0 ») : avec 0,22 €, tout mois sans HT exact se partage en deux mois exacts, à 8,5, 20, 21, 9 et 10 % (jusqu'à 20 000 paiements) ; forfaits cités qui ne passent pas l'option b (0,06, 0,19, 0,32, 0,45, 0,57 € à 8,5 % ; 0,14, 0,20, 0,26 € à 21 % ; multiples impairs de 0,03 € à 20 %) : exacts ; écart d'une ligne avec l'option e : 1,28 c au plus, sous les 1,6 c annoncés.
- `outils/avoirs-nonarrondi.py` (`avoirs-nonarrondi.txt`) :
  - TVA de l'option a moins TVA contenue, totaux sans HT exact à 8,5 % : de −0,50 c à +0,50 c ; option e : de +0,47 c à +0,54 c ; a et e font la même facture dans 3 687 cas sur 7 834 ;
  - avoirs tirés du cumul, forme non arrondie de BR-FREXT-S-09 : dépassée dans 130 avoirs sur 244 502 à 8,5 % (0,05 %), 899 sur 244 179 à 21 %, 137 sur 242 319 à 9 %, aucun à 20 %, tous des avoirs d'une seule ligne venus de `fr_` partiels ; plus grand écart 1,065 c à 8,5 %, 1,16 c à 21 % ; forme arrondie : jamais dépassée (D5).
- Aucun cas où la société paie plus que la facture ; aucun cas où PILIQI garde une somme retenue non facturée sur une commission née (facture du mois ou complémentaire). Une commission retenue sans passage, elle, n'est ni facturée ni rendue (D6, règle d'avant ce lot).
- « L'éditeur prenant le centime » : tenu par l'option e, pas par l'option a écrite dans la règle (D1).

## 3. Complétude

- Recherche sur les règles appliquées (copie `applique/`) : aucun « trop retenu », « trop-retenu », « trop_retenu », « somme rendue », « seront rendus », remboursement partiel de PILIQI, essai répété, « idempoten », « Idempotency », « 0,24 € », « somme retenue par territoire », « prix HT figé », « Arrondi et trop retenu », « remise taux par taux », QW30-1, QW30-3, QW30-5 ; tables `trop_retenus_*` absentes. « 0,20 € » seulement dans `abonnements-formules.md` l. 33 (factures en plus, gardé). « 0,22 € » seulement dans `commission-paiement-en-ligne.md` l. 22. `CLAUDE.md` l. 85 et la feuille de route l. 27 sans montant ni trop retenu, leur changement justifié par la nécessité (la ligne disait « 0,20 € HT » et « trop retenu à rendre », l'étape 12 « le remboursement de son trop retenu »).
- Chaque autre mention de la commission près d'un prix dit TTC sans montant (abonnements l. 24, intégrations l. 24 et 39, administration l. 32, tables l. 226, formules l. 53 et 55). La bulle dit « Chaque paiement réussi par un lien : [prix] TTC pour PILIQI, en plus des frais de Stripe. » partout, texte de 0 € gardé.
- Gardés : P4 (l. 26, inchangée) et la détection du remboursement fait à la main chez Stripe (notification `application_fee.refunded` et rapprochement de chaque nuit), sa suite posée en QW30-7 bis.
- `remboursements_commissions` est tenue partout où une table l'est : fiche et contraintes (commission l. 29), base et RLS (l. 31), tables de la base l. 226, conservation l. 48, demandes répétées l. 31, isolation l. 42 et 81, lectures hors portée (l. 34), tests (l. 37, dont concurrence et gestes en navigateur), écrans (l. 38), e-mails l. 49, comptes de la société (l. 35, `4711`), administration l. 30, 73 et 91, lois à relire W30-1, W30-3, W30-5. `vitesse-et-tables-de-totaux.md`, non touché, ne nommait pas les tables du trop retenu ; l'index partiel de la nouvelle table est dit dans sa fiche.
- Aucun code de PILIQI ne porte de montant de commission (recherche dans `app`, `config`, `database`, `resources`, `routes`, `tests`, `lang` de `regles-w30` : seuls des textes sur la Commission européenne).
- Avec le lot 2 actuel (`propositions-lot2/proposition.json`, 89 entrées) appliqué par-dessus : aucune ligne commune, aucune erreur d'« avant », résultat identique à `sortie-avec-lot2/` ; reste le « [prix] HT » du lot 2 (D3).

## 4. Forme

- `outils/controle.py` de la proposition, lancé sur `regles-w30` : « AUCUNE ERREUR » (`controle-lot1bis.txt`). Le contrôle d'origine du lot 1, lancé pour comparaison, ne refuse que la forme « bis » des numéros de questions et l'absence de QW30-7 bis dans `questions-lot1.md` (41 messages, tous de cette sorte : `controle-lot1-original.txt`), ce pour quoi la copie adaptée existe.
- Application indépendante (`outils/appliquer4.py`) : 52 entrées, 17 fichiers, 0 erreur ; chaque « avant » égal mot pour mot à la ligne de `regles-w30` ; une ligne remplacée par une ligne, aucune ligne insérée ni enlevée, mêmes nombres de lignes ; puce, retrait et barres de tableau gardés ; résultat identique à `sortie/`.
- Tailles (`wc -m`) : toutes sous 40 000 ; les plus grandes : `vitesse-et-tables-de-totaux.md` 39 817 (non touché), `commission-paiement-en-ligne.md` 39 727 (39 981 avant), `lois-a-relire.md` 39 657 (non touché) ; avec le lot 2 : `cabinets.md` 39 989, `vitesse-et-tables-de-totaux.md` 39 907. La correction de D1 doit tenir `commission-paiement-en-ligne.md` sous 40 000 (273 caractères de marge).
- Marques : « décision de l'éditeur » pour 0,22 € TTC partout, TVA comprise, rien à rendre, montant écrit dans un seul fichier (l. 22, 23, 24, 30 ; formules l. 53 « commission TTC ») ; « décision de Claude, option recommandée » pour le reste, avec QW30-6 bis ou QW30-7 bis où il le faut ; marques QW30-1, QW30-3, QW30-5 et « trop retenu » enlevées. Aucune loi nouvelle dans `lois-a-relire.md` ; W30-1, W30-3, W30-5 changées sur place dans `lois-a-relire-suite.md`. Aucune adresse e-mail ni identifiant de modèle.
- Questions : en mots simples, exemples chiffrés justes ; deux petites traces de code restent dans leur corps (D4).

## 5. Défauts

### D1 · bloquant · `commission-paiement-en-ligne.md` l. 24 (et l. 30, avoirs « arrondie comme ci-dessus »), `questions-lot1bis.md` QW30-6 bis, `lois-a-relire-suite.md` W30-3

**Ce qui ne va pas.** La consigne du lot (point 3) demande, si BT-114 est refusé, « une autre manière juste en droit, l'éditeur prenant toujours le centime à sa charge », et le contrôle « Argent » vérifie « l'éditeur prenant le centime ». La règle écrite applique l'option a (TVA contenue arrondie au plus près) : à 8,5 %, dans 4 147 des 7 834 totaux sans HT exact sur 100 000 (52,9 %), la TVA tombe un centime sous le calcul sur le HT et ce centime reste dans le HT de l'éditeur (4,40 € = 4,06 € HT + 0,34 €) ; même chose à 21 % ou 9 % après une hausse, ou avec un forfait propre. L'option e (HT le plus haut qui ne dépasse pas la somme retenue, TVA = reste) tient la consigne dans tous les cas, sans BT-114 ni remboursement, et fait la même facture que a quand un HT exact existe et dans 3 687 des 7 834 autres cas.

La raison donnée pour préférer a ne sépare pas les deux options : la TVA de a dépasse la TVA contenue jusqu'à 0,50 c (1,98 € : 0,16 € pour 0,1551 €), celle de e jusqu'à 0,54 c (4,40 € : 0,35 € pour 0,3447 €) ; la limite de la déduction (Genius Holding) toucherait donc a comme e, à 0,04 c près, et le § 30 du BOFiP ne fixe aucun sens d'arrondi. Soumettre la question à l'éditeur est juste ; écrire dans la règle, en attendant, l'option qui contredit la consigne ne l'est pas.

**Correction.** Écrire l'option e dans la règle (l. 24 : HT = le plus haut HT B tel que B + arrondi(B × taux) ne dépasse pas la somme retenue de ce taux, TVA = la somme moins B, centime toujours à la charge de l'éditeur ; l. 30 : TVA de chaque avoir tirée du cumul par le même calcul, comme la proposition l'a déjà vérifié) et la recommander dans QW30-6 bis, l'option a devenant l'alternative (« TVA au plus près de celle que contient le prix ») ; dire dans la question, avec les chiffres ci-dessus, que la déduction joue de la même façon pour a et e ; garder dans W30-3 la vérification de la déduction par la société, pour les deux ; mettre à jour les tests de la l. 37 (4,40 € = 4,05 € + 0,35 €) ; tenir `commission-paiement-en-ligne.md` sous 40 000 caractères.

### D2 · non bloquant · `questions-lot1bis.md`, QW30-6 bis, « Le risque »

**Ce qui ne va pas.** Pour le flux 1, la question dit que les tableaux publiés « se contredisent ». C'est exact (l'annexe 7 coche à la fois BR-CO-17 et la tolérance au F1), mais les deux tableaux cochent BR-CO-17 au flux 1 (annexe 7 : F1 ; annexe A : flux 1 de base et complet). La question ne dit pas ce que deviendraient les mois et les avoirs touchés si le portail public appliquait BR-CO-17 telle qu'elle est publiée.

**Correction.** Ajouter une phrase simple : « Les deux tableaux cochent la règle stricte pour les données envoyées au portail public. S'il l'applique, ces mois-là ne passeraient qu'avec l'option b (deux factures) ; un avoir refusé ne serait pas émis et suivrait l'option c de QW30-7 bis (option d). »

### D3 · non bloquant · `propositions-lot2/proposition.json`, `cabinets-suite.md` l. 31 (lot 2)

**Ce qui ne va pas.** Le lot 2 actuel (89 entrées) écrit encore « hors une commission de [prix] HT sur chacun de ses propres paiements en ligne » dans le texte de la page de l'invitation d'un cabinet. Une fois les deux lots fusionnés, ce « HT » contredit la commission, somme TTC (`commission-paiement-en-ligne.md` l. 22 et 28, décision de l'éditeur). Le lot 1 bis le signale (`proposition.md` l. 227) et ne peut pas l'écrire (dossier du lot 2 en lecture seule).

**Correction.** Dans le lot 2, avant la fusion : « [prix] HT » de la commission devient « [prix] TTC » ; le « [prix] HT par mois » de « Votre comptable », prix d'une fonction, reste HT.

### D4 · non bloquant · `questions-lot1bis.md`

**Ce qui ne va pas.** Deux traces de code ou de fichier restent dans le corps des questions : « compte d'attente (`4711`) » (QW30-7 bis) et « (prouvé, `calculs.txt`) » (QW30-6 bis, point 2 ; aussi options d et e). QW30-6 bis est longue (environ 2 500 mots).

**Correction.** « au compte d'attente » sans numéro, « prouvé par le calcul » sans nom de fichier (le fichier peut aller dans « Textes ») ; raccourcir QW30-6 bis en renvoyant le détail des options b et d vers « Textes ».

### D5 · non bloquant · `commission-paiement-en-ligne.md` l. 37, `questions-lot1bis.md` QW30-7 bis, `lois-a-relire-suite.md` W30-3

**Ce qui ne va pas.** Un avoir d'un `fr_` partiel, sa TVA tirée du cumul, peut s'écarter de plus d'un centime de son HT × taux pris sans arrondi, forme du texte de BR-FREXT-S-09 dans l'annexe A. Exemple à 8,5 %, deux commissions de 0,22 € sur une facture : premier avoir, `fr_` de 0,19 € = 0,18 € + 0,01 € ; second avoir, `fr_` partiel de 0,13 € sur l'autre commission : cumul 0,32 € contenant 2,507 c, arrondi à 3 c, d'où 0,11 € HT + 0,02 €, alors que 0,11 € × 8,5 % = 0,935 c : écart 1,065 c pour une ligne. Fréquence : 0,05 % des avoirs à 8,5 %, 0,37 % à 21 %, aucun à 20 % ; la forme arrondie du schematron FNFE passe toujours. Trois textes sont donc faux tels qu'écrits : le test de la l. 37 (« la TVA de chaque avoir à un centime au plus par ligne de son HT × taux », qui échouerait en CI si « HT × taux » s'entend sans arrondi), QW30-7 bis (« toujours dans la tolérance d'un centime par ligne du profil étendu ») et le compte rendu de W30-3, qui ne cite pas ce cas.

**Correction.** l. 37 : « à un centime au plus par ligne de son HT × taux arrondi au centime » ; QW30-7 bis : « toujours dans la tolérance du contrôle publié par la FNFE ; selon le texte de la norme, sans arrondi, un avoir d'un remboursement partiel peut s'en écarter de très peu (1,07 centime à 8,5 %, environ un avoir sur 2 000) » ; W30-3 : ajouter ce cas aux écarts à faire accepter avant le code.

### D6 · non bloquant, règle d'avant ce lot · `administration-de-l-editeur.md` l. 91, `commission-paiement-en-ligne.md` l. 33

**Ce qui ne va pas.** Une commission que Stripe a retenue et que le rapprochement trouve sans passage (« Aucun passage ») n'a ni commission chez PILIQI, ni facture, ni avoir ; aucune règle ne dit ce qu'en fait l'éditeur. Avec « rien à rendre », la seule issue écrite est un remboursement à la main chez Stripe (« ni ligne ni avoir ») ; sinon PILIQI garde une somme retenue sans facture, et la société la voit dans son versement de Stripe sans pièce, au compte d'attente. Cas d'anomalie, inchangé par le lot 1 bis, mais il touche le critère « aucun cas où PILIQI garderait de l'argent non facturé ».

**Correction.** Dans un lot suivant (pas forcément celui-ci) : dire dans `administration-de-l-editeur.md` ce que fait l'éditeur d'une entrée « Aucun passage » dont la société est connue (la rembourser à la main chez Stripe, ou la faire naître sur une facture complémentaire de cette société), et poser la question à l'éditeur si les deux se défendent.

## 6. Remarques (sans défaut)

- **R1.** À 20 % et 10 %, 0,22 € a toujours un HT exact (prouvé de 1 à 100 000 paiements) : la facture des établissements de métropole et de Corse ne touche aucun écart de TVA, quelle que soit l'option ; seuls les totaux à 8,5 % (et à 21 % ou 9 % après une hausse) et les avoirs y sont exposés.
- **R2.** BOI-TVA-BASE-10-20-20, § 30 se trouve sous le titre « Facture ne comportant pas mention de la TVA » ; il y rappelle toutefois le principe général (base = prix convenu diminué de la taxe), ce qui suffit à l'usage qu'en fait la proposition. On pourrait écrire « principe rappelé au § 30 ».
- **R3.** La tolérance de l'annexe A (texte non arrondi) et celle des schematrons FNFE (arrondie) diffèrent ; pour les factures, les deux sont tenues (0,54 c au plus) ; pour les avoirs, voir D5.

## 7. Fichiers de la vérification

- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/outils/argent4.py` et `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/argent4.txt` (argent, indépendant) ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/outils/optionsbe.py` et `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/optionsbe.txt` (options b et e) ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/outils/avoirs-nonarrondi.py` et `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/avoirs-nonarrondi.txt` (avoirs sous la forme non arrondie, écarts de a et e à la TVA contenue) ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/outils/calculs-copie.py` et `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/calculs-relance.txt` ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/outils/appliquer4.py`, `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/applique/` (lot 1 bis appliqué), `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/avec-lot2/` (avec le lot 2) ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/controle-lot1bis.txt`, `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/controle-lot1-original.txt` ;
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-4/sources/` (spécifications v3.3, dépôt FNFE, XP Z12-014, BOFiP, schematron Peppol, directive et arrêt Genius Holding).
