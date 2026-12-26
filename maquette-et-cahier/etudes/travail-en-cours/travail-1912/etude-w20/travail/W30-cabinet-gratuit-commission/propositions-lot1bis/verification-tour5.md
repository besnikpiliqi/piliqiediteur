# W30 · lot 1 bis · vérification indépendante, tour 5

Vérificateur indépendant. Rien n'a été corrigé. Mes essais sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/`. Ce fichier est le seul que j'écris dans `propositions-lot1bis/`.

## Verdict

**Non : un défaut bloquant (D1), deux non bloquants (D2 et D3).**

- La forme, l'argent et la complétude des 52 entrées sont justes. Je n'y trouve aucun reste du trop retenu, aucun « 0,20 € HT » ni « 0,24 € » de la commission, et aucun montant dans le code.
- Le calcul de la facture et des avoirs tient chaque contrôle d'argent.
- Le défaut bloquant porte sur le texte, pas sur le calcul. La phrase « la déduction ne départage pas les options a et e » n'est pas prouvée, et les chiffres du lot la contredisent. `recherche-droit.md` nomme bien la proportionnalité (l. 132 et 416), mais sans dire ce qu'elle exige (arrêt Wetherspoon, point 36) ; QW30-6 bis et W30-3 n'en disent rien. Ni le calcul de la règle ni l'ordre des options ne changent.

## 1. Droit (relu sur les sources)

Légifrance a répondu 403 à chaque essai. impots.gouv.fr était en maintenance : par deux fois, le lien du zip des spécifications externes v3.3 a rendu une page HTML de 1 159 796 octets. J'ai donc lu l'annexe 7 V2.0 dans la copie du tour 4 (`verif-lot1bis-4/sources/specs/2- Annexes_v3.3/20261218_Annexe 7 - R#U00e8gles de gestion - V2.0.xlsx`, zip d'empreinte SHA-256 fb3409c7…). J'ai téléchargé à nouveau les autres sources ; chacune a la même empreinte qu'au tour 4 :

- l'archive FNFE `France_RFE.tar.gz`, SHA-256 fbaeb046… ;
- les pages BOFiP ;
- les arrêts C-302/07 et C-342/87.

| Point | Source relue | État |
|---|---|---|
| Prix convenu présumé TTC, base égale au prix diminué de la taxe, sans sens d'arrondi | BOI-TVA-BASE-10-20-20, § 30 | Confirmé |
| Prix unitaire HT (8°), taxe par taux (11°), TVA mentionnée due (CGI, art. 283, 3), taux légal appliqué au prix HT sans règle d'arrondi | BOI-TVA-DECLA-30-20-20-10, § 210, 220, 300, 310, 330 (Légifrance indisponible) | Confirmé |
| BT-114, montant de l'arrondi : « This mechanism is not applied in France. » | XP Z12-012, annexe A V1.4 : Flux 2 UBL EXT-CTC-FR l. 465 et Flux 2 UBL EN16931 FR l. 269, colonne CIUS | Confirmé |
| Cadre S2 : BT-113 = BT-112, BT-115 = 0, BT-9 = date du paiement | Annexe A, onglet BR-France CTC l. 47 (BR-FR-CO-09) ; XP Z12-014, § 3.2.3, cas n° 2, avec l'avoir lui aussi déjà payé | Confirmé |
| BR-CO-16 | Non cochée pour EXT-CTC-FR (« Replaced by BR-FXEXT-CO-16 ») ; l'annexe 7 dit qu'elle ne s'applique pas en profil étendu ; schematrons FNFE UBL et CII : active, fatale | Confirmé, et tenue (BT-115 = 0) |
| BR-CO-17 | Annexe A : EXT-CTC-FR « - », F1 base X, F1 full X ; annexe 7 : F1 X ; schematrons FNFE EXTENDED-CTC-FR : commentée (« Règle désactivée ») | Confirmé (voir D2 pour le flux 1) |
| BR-FREXT-S-09, tolérance d'un centime par ligne | Annexe A : EXT-CTC-FR X, F1 full X, F1 base « - » ; schematron UBL l. 853, CII BR-FXEXT-S-09 l. 837, sur l'arrondi de HT × taux | Confirmé |
| Lignes avec et sans TVA (BR-O-11) | Annexe A : EXT-CTC-FR « - » ; annexe 7 : EXTCTCFR-BR-O-11 ne s'applique pas en profil EXTENDED ; schematron UBL : commentée | Confirmé |
| BR-CO-10 | Annexe A : remplacée par BR-FREXT-CO-10, tolérance de 0,01 × nombre de lignes ; somme exacte par cumul dans la règle | Confirmé (la règle fait mieux) |
| Décimales | BR-DEC-23 (montant d'une ligne à 2 décimales) ; annexe 7 G1.16 (prix au plus 6 décimales, F1 et F10) | Confirmé |
| R120, montant de ligne = quantité × prix net, tolérance 0,02 € | Schematrons Peppol UBL, fatale, `u:slack` 0,02 ; annexe A, BT-131, colonne CIUS seule | Confirmé |
| CALCUL_ERR (« arrondi non accepté »), PU_ERR | Annexe 7, motifs | Confirmé |
| Profil EXTENDED-CTC-FR dans le socle que toute plateforme agréée doit savoir traiter | XP Z12-014, p. 10 | Confirmé |
| Déduction limitée à la taxe légalement due | CJCE, C-342/87, Genius Holding, points 15 et 19, dispositif | Confirmé |
| Méthode d'arrondi laissée aux États membres | CJCE, C-302/07, Wetherspoon, points 32 et 33, dispositif | Confirmé ; **mais le point 36 n'est pas repris** (D1) |
| TVA d'un arrondi en faveur de l'acheteur | Aucune règle française trouvée sur l'arrondi de la TVA d'une facture : BOFiP n'arrondit que la CA3, à l'euro | Le lot le dit ; point gardé à W30-3 |

## 2. Argent

- **Le calcul du lot, relancé.** J'ai relancé une copie de `calculs.py` (`verif-lot1bis-5/outils/calculs-copie.py`, 1 min 25 s). Sa sortie est identique octet pour octet à `calculs.txt` (`cmp`), avec « ERREURS : 0 ».
- **Mon propre calcul.** J'ai écrit `verif-lot1bis-5/outils/argent5.py`, en entiers seulement, sans partir du code du lot. Il a trouvé 0 erreur (sortie : `verif-lot1bis-5/argent5.txt`).

| Contrôle | Résultat |
|---|---|
| 0,22 € à 20 %, 1 à 100 000 paiements | Toujours un HT exact. La TVA écrite est la TVA contenue arrondie au plus près. |
| 0,22 € à 8,5 % | 7 834 totaux sans HT exact. Dans 4 147 d'entre eux, la TVA écrite dépasse d'un centime la TVA contenue arrondie au plus près (premier cas : 20 paiements, 4,40 € = 4,05 + 0,35, contre 0,34 au plus près). La TVA écrite dépasse la TVA contenue d'au plus 0,539 centime. |
| 0,22 € sans TVA | TTC = HT = R |
| 0,22 € à 21 %, 9 %, 5,5 %, 2,1 % (hausse ou nouveau taux) | Sans HT exact : 18 182, 8 257, 5 214, 2 057. Centime au-dessus de l'arrondi au plus près : 9 091, 4 587, 2 844, 1 077. |
| Forfaits propres de 0,01 € à 0,99 €, 1 à 3 000 paiements, six taux | HT + TVA = R ; HT et TVA jamais négatifs ; HT exact toujours trouvé s'il existe ; sinon TVA = arrondi(HT × t) + 1, à moins d'un centime de HT × t. À 0,15 € et 20 %, pas de HT exact pour exactement les nombres impairs de paiements. |
| Exemples des règles | 1,98 = 1,82 + 0,16 ; 4,40 = 4,05 + 0,35 ; 22,00 = 18,33 + 3,67 / 20,28 + 1,72 / 22,00 ; mois coupé par une hausse : 11,00 = 9,17 + 1,83 et 11,00 = 9,09 + 1,91 |
| Tolérance BR-FREXT-S-09, forme arrondie du schematron FNFE | Toujours tenue (facture et avoirs) |
| Lignes par cumul | Somme = HT de chaque taux. Écart de quantité × prix unitaire à six décimales : au plus 0,82 centime avec un seul prix, 1,03 centime avec deux prix mêlés. Borne théorique 1 + (0,5 + t)/(1 + t) : 1,58 centime à 20 %, 1,60 à 25 %. Toujours sous les 1,6 centime de la règle et les 0,02 € de R120. |
| Comptes, 20 000 factures à plusieurs taux | 627 + 44566 = somme retenue, donc 4711 soldé au centime |
| HT(C) quand C croît d'un centime | Croît de 0 ou de 1 (0 à 300 000 centimes, sept taux) : un avoir tiré du cumul n'est jamais négatif |
| Avoirs tirés du cumul, 182 536 avoirs tirés au hasard | Une facture remboursée en entier rend exactement son HT et sa TVA. Exemples : 0,06 € puis 0,12 € à 8,5 % = (0,05 + 0,01) puis (0,12 + 0) ; deux commissions à 20 % = (0,18 + 0,04) puis (0,19 + 0,03) ; 100 avoirs à 20 % = 18,33 + 3,67. Ligne d'avoir au plus 1,5 centime de quantité × prix unitaire (règle : 2 centimes). |
| Ce que paie la société, ce que garde PILIQI | TTC = R, montant payé = TTC, montant à payer = 0. L'acheteur ne paie jamais plus que la facture, et PILIQI ne garde rien qui ne soit facturé. Le centime d'un total sans HT exact est toujours à la charge de l'éditeur (HT plus bas). |

Le lot écrit qu'un avoir peut s'écarter « jusqu'à 1,16 centime à 21 % » de HT × taux non arrondi (W30-3). Mon essai trouve 1,17 centime, mais pour un forfait propre de 0,30 €. À 0,22 €, je retrouve bien 1,16 centime (6 c : 4 + 2) et 1,065 centime à 8,5 %. Ce n'est pas un défaut.

## 3. Complétude

J'ai cherché (avec `timeout`) dans la copie appliquée de toutes les règles (`verif-lot1bis-5/applique/`) :

- les restes du trop retenu : « trop retenu », « trop-retenu », « trop_retenu », « somme rendue », « seront rendu », `application_fees/`, `/refunds`, « idempoten », « QW30-1 », « QW30-3 », « QW30-5 », « Arrondi et trop », « remise taux », « rang de sa tentative » : 0 partout ;
- les montants : « 0,24 », « 0,1833 », « 0,2028 », « somme retenue par territoire », `(20|22|24) centimes`, « [prix] HT », « HT par paiement » : 0 partout.

Ce qui reste est juste :

- « 0,20 € HT » ne reste qu'à `abonnements-formules.md` l. 33, pour les factures en plus, qui ont un autre prix et restent telles quelles.
- Les autres « 0,20 » sont des intérêts de retard en %.
- « 0,22 € » n'apparaît qu'à `commission-paiement-en-ligne.md` l. 22, et CLAUDE.md l. 85 n'a plus de montant.
- Aucun montant de la commission dans le code de `regles-w30` : les « commission » trouvées sont celles de VIES (Commission européenne), et les « 0.20 » sont des prix du semis.

Ce qui est gardé ou cohérent :

- **Remboursement et contestation.** P4 (l. 26) est inchangée.
- **Remboursement fait à la main chez Stripe.** Sa détection est gardée : notification `application_fee.refunded`, rapprochement par `GET /v1/events` (l. 30 et 33). Sa suite est dite : une ligne de `remboursements_commissions`, une entrée de « À traiter », puis un avoir de PILIQI par deux opérateurs (QW30-7 bis). En attendant, le 4711 bloque la clôture (`comptabilite-cloture-banque-et-tresorerie.md` l. 37 et 40).
- **Bulle.** Elle dit, dans tous les territoires, « Chaque paiement réussi par un lien : [prix] TTC pour PILIQI, en plus des frais de Stripe. », le prix étant lu dans la table, jamais écrit dans le code (l. 28).
- **La table `remboursements_commissions`.** Elle est la même partout où elle paraît : tables (l. 29 et 31, `tables-de-la-base.md` l. 226), isolation (l. 42, 79 et 81), conservation (l. 48), demandes répétées (l. 31), journal (l. 49), éditeur (l. 30, 31, 46, 73 et 91), Stripe (l. 20, 21, 24, 39, 48 et 64), abonnements (l. 24, 50 et 85), formules (l. 20, 53 et 55), relevé (`nouveau-piliqi.md` l. 31 et 42), comptes (l. 35), tests (l. 37) et écrans (l. 38).
- **Catégorie O ajoutée à l. 25.** Elle s'accorde avec `territoires-et-ventes-hors-de-france.md` l. 68, où la Guyane et Mayotte sont des territoires tiers pour une prestation à un professionnel, et avec `facture-electronique.md`, où cette prestation est en O (VATEX-EU-O).
- **QW30-1, QW30-3 et QW30-5.** Elles sont dites « tranchée par l'éditeur » ou « sans objet » (`questions-lot1-mises-a-jour.md`), et aucune règle ne les cite plus.

## 4. Forme

- **Application sur une copie.** Mon outil à moi (`verif-lot1bis-5/outils/appliquer5.py`) applique les 52 entrées sur 17 fichiers avec 0 erreur. Chaque « avant » égale sa ligne de `regles-w30`. Le nombre de lignes de chaque fichier est inchangé : aucune ligne n'est ajoutée ni retirée au milieu.
- **Taille des fichiers.** Chacun reste sous 40 000 caractères (`wc -m`) ; le plus grand est `commission-paiement-en-ligne.md`, à 39 923.
- **Copie de sortie.** La copie complète appliquée (`verif-lot1bis-5/applique/`) est identique à `propositions-lot1bis/sortie/`, hors `laravel-boost/`, que je n'ai pas copié.
- **Contrôle du lot.** Une copie de `outils/controle.py` (`verif-lot1bis-5/outils/controle-copie.py`) dit « AUCUNE ERREUR », code de sortie 0.
- **Marques.** « Décision de l'éditeur » marque les 0,22 € TTC partout, la TVA comprise et « rien à rendre ». « Décision de Claude, option recommandée » marque le reste, avec QW30-6 bis et QW30-7 bis là où elles s'appliquent. Les marques de QW30-1, QW30-3 et QW30-5 sont retirées.
- **Lois à relire.** Les relectures nouvelles sont dans `lois-a-relire-suite.md` (W30-1, W30-3, W30-5), jamais dans `lois-a-relire.md`.

## 5. Défauts

### D1 · bloquant · « la déduction ne départage pas les options a et e » n'est pas prouvé

**Où :**
- `questions-lot1bis.md` l. 27 (« La question se pose presque à l'identique pour les deux options : elle ne les départage pas » ; Wetherspoon réduit à « laisse à chaque État la manière d'arrondir ») ;
- `questions-lot1bis.md` l. 62, option e (« la déduction de la société se pose pour elle de la même façon ») ;
- `recherche-droit.md` l. 14 (« La société paie exactement… » : la déduction « se vérifie avant le code pour les deux »), l. 205 et 302 (« la déduction se vérifie pour les deux options »), l. 417 et 426 ;
- entrée W30-3 de `lois-a-relire-suite.md` (`proposition.json`, l. 18 : « pour l'une et l'autre option », Wetherspoon cité pour les seules méthodes laissées aux États).

**Le défaut.** Le lot ne compare chaque option qu'à la TVA contenue non arrondie. `recherche-droit.md` nomme la proportionnalité (l. 132 et 416) sans dire ce qu'elle exige, et QW30-6 bis et W30-3 n'en disent rien. Or une taxe due s'écrit en centimes. Selon l'arrêt Wetherspoon, point 36, la proportionnalité exige « que tout montant arrondi corresponde le plus possible à celui résultant de l'application du taux en vigueur », même si plus d'une méthode peut y satisfaire. L'arrêt Genius Holding (point 15) exclut la déduction d'une taxe « plus élevée que celle légalement due ».

- **Option e.** Elle écrit toujours la TVA contenue arrondie au plus près.
- **Option a.** Elle écrit un centime de plus que cet arrondi dans 4 147 des 7 834 totaux sans HT exact à 8,5 % (de 1 à 100 000 paiements ; 9 091 sur 18 182 à 21 %). Exemple : 4,40 €, 0,35 € pour 0,34 €.
- **Ce qui ne les distingue pas.** Pour un total sans HT exact, ni a ni e n'écrivent arrondi(HT × taux) : par définition, aucun HT n'y donne R avec sa TVA arrondie. Seul l'écart à la TVA contenue arrondie au plus près distingue a.

Le doute sur la déduction pèse donc d'abord sur a. C'est même la conclusion du tour 3 (`recherche-droit.md` l. 394-396), que le tour 4 a écartée sans preuve.

**Ce qui l'atténue, et que le lot ne dit pas non plus.** Même si ce centime n'était pas déductible, la société ne paierait pas plus qu'avec e : 4,05 € de charge + 0,01 € non déduit = 4,06 €, la charge de e.

**Correction (texte seulement).** Le calcul de la règle ne change pas, et les lettres a et e ne s'échangent pas.

- Réécrire les passages ci-dessus pour dire que :
  - e est toujours l'arrondi au plus près de la TVA contenue ;
  - a le dépasse d'un centime dans les cas chiffrés (4 147 sur 7 834 à 8,5 %, exemple de 4,40 €), donc le doute sur la déduction pèse d'abord sur a ;
  - la société n'y perd jamais plus qu'avec e.
- Citer Wetherspoon, point 36, avec les points 32 et 33.
- Garder a recommandée si Claude le veut, l'éditeur choisissant en le sachant.
- Dans W30-3, faire vérifier précisément la déduction du centime de a au-dessus de l'arrondi au plus près.
- Retirer « ne les départage pas », « de la même façon » et « pour les deux options », là où ils portent sur la déduction.

### D2 · non bloquant · BR-CO-17 au flux 1 : « ses tables publiées se contredisent »

**Où :** l'entrée W30-3 (`proposition.json`, l. 18).

**Le défaut.** Les deux tables ne se contredisent pas.
- L'annexe 7 V2.0 et l'annexe A cochent toutes deux BR-CO-17 stricte au flux 1 : F1 dans l'annexe 7, F1 base et F1 full dans l'annexe A.
- Elles cochent aussi la règle à tolérance, mais pas pour les mêmes flux : EXTCTCFR-BR-S-9 au F1 dans l'annexe 7, BR-FREXT-S-09 au seul F1 full dans l'annexe A.

À la lettre, un total sans HT exact (7,8 % des totaux à 8,5 %) serait donc refusé au flux 1. QW30-6 bis (« Le risque ») le dit, mais W30-3 le présente comme une contradiction.

**Correction.** Écrire que les deux tables cochent la règle stricte au flux 1 et qu'un refus y est possible, à établir avant le code.

### D3 · non bloquant · hors de ce lot · « [prix] HT » au lot 2

**Où :** `propositions-lot2/proposition.json` l. 108, texte de la page de l'invitation : « hors une commission de [prix] HT ».

**Le défaut.** Ce texte contredit le prix TTC partout une fois les deux lots fusionnés. Le lot 1 bis le signale déjà (D3 du tour 4).

**Correction.** Mettre « [prix] TTC » à la fusion. Le point « Aucun passage » (D6 du tour 4) reste lui aussi pour un lot suivant.

## 6. Remarques

- `CIBS, art. L. 213-70` et la numérotation du CIBS n'ont pu être relus : Légifrance répond 403. Ce n'est pas un défaut : le calcul de la facture et des avoirs n'en dépend pas (la réduction de la base tient aussi par la directive, art. 90), et W30-3 impose leur relecture avant le code.
- Les sections de `recherche-droit.md` d'avant le tour 4 gardent les anciennes lettres, mais chacune s'ouvre sur un renvoi au complément qui prime (l. 205, 302 et 363) : ce n'est pas un défaut.
- La phrase « environ un avoir sur 1 800 » (W30-3) dépend du tirage des essais du lot. Je ne l'ai pas refaite à l'identique : mes tirages, sur d'autres prix, donnent l'ordre de grandeur.

## 7. Fichiers de la vérification

- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/outils/appliquer5.py`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/applique-touches/`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/applique/`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/outils/controle-copie.py`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/controle-lot1bis.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/outils/calculs-copie.py`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/calculs-relance.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/outils/argent5.py`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/argent5.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/outils/diffmots.py`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/diff-autres.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/diff-commission.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/annexeA-regles.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/annexeA-statuts.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/annexe7-extraits.txt`
- `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-5/sources/` (FNFE, BOFiP, Peppol, XP Z12-014, arrêts C-302/07 et C-342/87)
