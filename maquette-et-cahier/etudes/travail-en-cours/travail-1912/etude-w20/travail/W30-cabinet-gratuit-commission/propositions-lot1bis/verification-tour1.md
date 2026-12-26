# W30 · lot 1 bis · vérification, tour 1

Vérification indépendante, sans rien corriger, de la proposition du lot 1 bis : commission à 0,22 € TTC par paiement réussi par un lien, la même partout, rien à rendre.

Fichiers lus : `proposition.json` (49 entrées), `proposition.md`, `questions-lot1bis.md`, `questions-lot1-mises-a-jour.md`, `recherche-droit.md`, `releve-lignes.md`, `calculs.py`, `calculs.txt`. Les essais sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot1bis-1/`.

## Verdict

**Pas prêt : un défaut bloquant (n° 1) et sept défauts non bloquants (n° 2 à 8).**

- L'argent est juste. Le TTC est égal à la retenue. Le HT est exact chaque fois qu'il existe. Les avoirs tirés du cumul rendent exactement la facture. Ni la société ni l'éditeur ne gardent un centime qui ne soit pas facturé.
- La forme est juste.
- Il ne reste rien du trop retenu.
- Le défaut tient au droit de la facture électronique : la méthode recommandée suppose que le portail public accepte, au flux 1, un centime d'écart sur BR-CO-17. Les tables officielles se contredisent sur ce point. La règle cite mal la tolérance, et la question QW30-6 bis présente cet écart comme admis.

## 1. Droit (sources officielles relues)

Sources relues :
- **DGFiP, spécifications externes v3.3** (archive du 18/12/2026 sur impots.gouv.fr) : annexe 7 « Règles de gestion » V2.0, feuille « RG Norme EN16931 + EXTCTCFR », lue cellule par cellule.
- **AFNOR XP Z12-012, annexe A V1.4**, publiée par la FNFE-MPE dans `France_RFE` : feuilles « BR EN16931 + EXT FR et FX » et « BR-France CTC ».
- **XP Z12-014, annexe A** (normative).
- **Schematrons FNFE** EXTENDED-CTC-FR (CII et UBL).
- **BOFiP** : BOI-TVA-BASE-10-20-20 et BOI-TVA-DECLA-30-20-20-10.

| Point | Ce que disent les sources | Ce qu'en fait la proposition |
|---|---|---|
| BR-CO-17 (TVA = base × taux, arrondie à 2 décimales) | **Annexe 7** : cochée « Flux applicable au F1 », extension « N/A ». **Annexe A** : EN 16931 X, EXTENDED-CTC-FR « - », Flux 1 base X, Flux 1 full X. **Schematron EXTENDED-CTC-FR** : règle commentée (« Rule disabled »). | Voir défaut n° 1 |
| Tolérance d'un centime par ligne | **Annexe 7** : EXTCTCFR-BR-S-9 étend **BR-S-9**, pas BR-CO-17, et est cochée F1. **Annexe A** : BR-FREXT-S-09, EXTENDED-CTC-FR X, Flux 1 base « - », Flux 1 full X. BR-FXEXT-S-09 ne vaut que pour EXTENDED (Factur-X). | « remplace BR-CO-17 » : inexact (n° 1) |
| BR-S-9 | **Annexe A** : EXTENDED-CTC-FR « - », Flux 1 « - » | — |
| BR-O-11 (catégorie O seule sur la facture) | **Annexe 7** : non cochée F1, EXTCTCFR-BR-O-11 « BR-O-11 n'est pas appliquée » en EXTENDED. **Annexe A** : « - » pour EXTENDED-CTC-FR et pour le flux 1. | Juste : des lignes avec et sans TVA peuvent aller sur une même facture |
| BR-CO-16 et montant de l'arrondi (BT-114) | **Annexe A** : BR-CO-16 « - » pour EXTENDED-CTC-FR et le flux 1, avec la mention « Replaced by BR-FXEXT-CO-16 », règle cochée pour EXTENDED (Factur-X) seulement. Le schematron FNFE EXTENDED-CTC-FR garde pourtant une assertion BR-CO-16. **BR-FR-CO-09** (annexe A, feuille « BR-France CTC », renvoi G1.33 de l'annexe 7) : en B2/S2/M2, BT-113 = BT-112, BT-115 = 0, BT-9 = date du paiement. **XP Z12-014, cas n° 2** : de même en B2/S2/M2 **ou B1/S1/M1**. | Le refus de BT-114 = −0,01 est juste, mais il tient par BR-FR-CO-09 et le cas n° 2, pas par BR-CO-16 (n° 4) |
| EXTENDED-CTC-FR dans le socle | **XP Z12-014, annexe A** : partie du « Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter » | Juste |
| Décimales | **Annexe 7 G1.16** : prix (BT-146) à 6 décimales au plus, jamais négatif. **BR-DEC-23** : BT-131 à 2 décimales. **Annexe A** : BT-131 « Pas dans le flux 1 (pour l'instant) ». Aucune règle de l'annexe 7 ni des schematrons ne lie quantité × prix au montant de la ligne. | Juste |
| Prix unitaire HT | **BOI-TVA-DECLA-30-20-20-10, § 210 et 220** : mention obligatoire (CGI, ann. II, art. 242 nonies A, I, 8°). **§ 330** : « appliquer les taux légaux de la taxe au prix « hors taxe » ». | § 210 et 220 : juste. § 330 non traité (n° 5) |
| Prix convenu TTC | **BOI-TVA-BASE-10-20-20, § 30** : prix présumé TTC, base égale au prix diminué de la taxe qu'il contient | Juste |
| TVA d'un arrondi en faveur de l'acheteur | CGI, art. 283, 3, et directive 2006/112/CE, art. 203 : la TVA mentionnée est due | Juste. Le chemin BT-114 écrirait, dans 4 147 cas sur 7 834, une TVA plus haute que celle que contient le prix ; il est écarté à bon droit |

## 2. Argent

**`calculs.py` relancé** (`calculs-relance.txt`) : sortie identique à `calculs.txt`, 0 erreur.

**Calcul indépendant** (`outils/argent_independant.py`, fractions exactes, n de 1 à 20 000, sortie `argent-independant.txt`) : **0 erreur**.

Taux essayés : 20 %, 8,5 %, 0 %, 21 % et 9 % (hausses), ainsi que 10 %, 2,1 %, 22 % et 19,6 %. Prix essayés : 18 prix, de 0 à 0,99 €, pairs et impairs.

Cas vérifiés dans chaque essai :
- **HT + TVA = retenue** : le TTC est la somme retenue, le montant payé égal au TTC, rien à payer. L'acheteur ne paie jamais plus que la facture, et PILIQI ne garde rien qui ne soit pas facturé.
- **HT exact** : le HT de la règle est toujours ce HT, chaque fois qu'il existe.
- **TVA** : elle est toujours à moins d'un demi-centime de la TVA que contient la retenue. Son écart au HT × taux reste sous 1 centime : 0,40 centime au plus à 20 % pour 0,22 €, 0,54 à 8,5 %, 0,60 au plus en tout.
- **L'éditeur porte le centime** : une hausse du taux baisse son HT sans rien changer à ce que paie la société.

Totaux sans HT exact :

| Taux | Prix | Totaux sans HT exact | Premiers nombres de paiements concernés |
|---|---|---|---|
| 20 % | 0,22 € | 0 | — |
| 8,5 % | 0,22 € | 1 567 sur 20 000 (7,8 %) | 9, 20, 27 |
| 0 % | tout prix | 0 | — |
| 21 % (hausse) | 0,22 € | 3 636 sur 20 000 (18 %) | — |
| 9 % (hausse) | 0,22 € | 1 652 sur 20 000 | — |
| 20 % | 0,15 € | 10 000 sur 20 000 | tous les nombres impairs |

À 20 %, les prix multiples impairs de 0,03 € (0,03, 0,09, 0,15, 0,33, 0,99 €) manquent 50 % des totaux. Les autres prix impairs (0,05, 0,07, 0,11 €…) en manquent 1 sur 6.

**Lignes** (prix unitaire à 6 décimales, montant par différence de cumuls) :
- Sur 27 000 essais, la somme des lignes est toujours égale au HT du taux, et aucune ligne n'est négative.
- Quand plusieurs prix se mêlent sur un même taux (nouveau prix en cours de mois), le montant d'une ligne peut s'écarter de son prix unitaire de 1,1 centime au plus. Aucune règle ne l'interdit (voir ci-dessus).

**Deux taux dans le mois et lignes sans TVA** :
- 50 paiements à 20 % et 50 à 21 % : 9,17 + 1,83 et 9,09 + 1,91, soit 22,00 €.
- 100 paiements à 8,5 % et 100 à 9 % : 44,00 €.
- 7 paiements à 20 % et 9 sans TVA : 3,52 €.

Dans chaque cas, le TTC est égal à la retenue.

**Avoirs tirés du cumul** : 334 423 avoirs essayés, avec remboursements partiels, plusieurs remboursements par avoir et plusieurs avoirs par facture.
- Aucun avoir n'a un HT ou une TVA négatifs.
- Une facture remboursée en entier est rendue exactement, HT et TVA.
- Les avoirs ne portent jamais plus de TVA que la facture.

**Partage en deux factures** (option b, `outils/partage.py` et `outils/cas_partage.py`) :
- À 0,22 €, le partage est toujours possible jusqu'à 2 000 paiements, à 8,5, 20, 21 et 9 %.
- Avec un forfait propre, il échoue dans des cas que la question décrit mal (n° 2).

## 3. Complétude

**Restes de l'ancien mécanisme** : aucun dans CLAUDE.md, la feuille de route et `.claude/rules` après application, ni ailleurs dans la copie. Mots cherchés :
- trop retenu, `trop_retenus`, « vous seront rendus », somme rendue, « rendue en partie » ;
- idempotence, métadonnées, tentative, trente jours, virement du trop retenu ;
- `application_fees/{id}/refunds` ;
- « 0,24 € », « 0,20 € HT » (hors les factures en plus, autre prix), « somme retenue par territoire » ;
- QW30-1, QW30-3, QW30-5 ;
- prix HT figé, taux figé.

**Montant de la commission** : « 0,22 € » n'est écrit que dans `commission-paiement-en-ligne.md`. Il ne figure dans aucun code (`config`, `.env.example`, `tests`) de la copie.

Points tenus :
- **Bulle** : elle dit « [prix] TTC pour PILIQI » dans tous les territoires.
- **P4** : inchangé (l. 26).
- **Remboursement fait hors de PILIQI** : il entre une seule fois dans « À traiter », sans rien changer, puis donne un avoir de PILIQI fait par deux opérateurs.

Chaque ligne nommée dans `releve-lignes.md` a son entrée, ou son « rien à changer » justifié :
- `charges-et-tva.md` l. 21 et 37 : TVA à un centime de HT × taux recopiée de la pièce ;
- `facture-electronique.md` l. 50 ;
- `comptabilite.md` l. 49 ;
- `abonnements.md` l. 38.

Cohérence entre les thèmes (gestes à deux, jetons, journal, conservation, lectures hors portée, comptes de la société, lois à relire) : tenue, hors le défaut n° 3.

Remarque hors lot : la TVA des ventes de PILIQI se tire aussi d'un prix TTC (`prix-et-tva.md` l. 82). La même question de BR-CO-17 au flux 1 peut donc s'y poser. Ce point préexiste au lot ; il est noté ici seulement.

## 4. Forme

- `outils/controle.py` adapté de la proposition : « AUCUNE ERREUR ». Le contrôle d'origine du lot 1 donne 26 erreurs, toutes dues au numéro « bis » et au fichier de questions, comme le dit `proposition.md`.
- Application faite sur une copie par mon propre script (`outils/appliquer_verif.py`) : les 49 « avant » sont identiques aux lignes de `regles-w30`, une ligne chacun, et aucune ligne n'est ajoutée ni enlevée.
- Tailles après application (`LC_ALL=C.UTF-8 wc -m`) : toutes sous 40 000. Les plus grandes :

| Fichier | Taille |
|---|---|
| `tables-de-la-base.md` | 38 785 |
| `integrations-et-paiement-en-ligne.md` | 38 764 |
| `administration-de-l-editeur.md` | 38 407 |
| `abonnements.md` | 38 383 |
| `commission-paiement-en-ligne.md` | 35 663 (avant : 39 981) |

- `lois-a-relire.md` est inchangé. Les lois nouvelles vont dans `lois-a-relire-suite.md`.
- Les changements de CLAUDE.md (l. 85, « 0,20 € HT » et « trop retenu à rendre ») et de la feuille de route (l. 27, « remboursement de son trop retenu ») sont nécessaires et justifiés.
- Marques : justes, sauf `abonnements-formules.md` l. 53 (n° 7).

## 5. Défauts

### n° 1 — bloquant · BR-CO-17 au flux 1

Fichiers : `commission-paiement-en-ligne.md` l. 24, `questions-lot1bis.md` (QW30-6 bis), `lois-a-relire-suite.md` l. 18.

**a) Une citation fausse à la lettre.** La règle dit « la tolérance d'un centime par ligne (EXTCTCFR-BR-S-9) remplace BR-CO-17 ». Or EXTCTCFR-BR-S-9 (annexe 7), comme BR-FREXT-S-09 (annexe A), étend BR-S-9. BR-CO-17 est seulement décochée pour le profil EXTENDED-CTC-FR (annexe A) et désactivée dans le schematron FNFE.

**b) Une acceptation non prouvée au flux 1.** Les tables officielles se contredisent :
- l'annexe 7 coche au F1 à la fois BR-CO-17 (stricte, sans extension) et EXTCTCFR-BR-S-9 (la tolérance) ;
- l'annexe A coche BR-CO-17 pour le Flux 1 base et le Flux 1 full, et BR-FREXT-S-09 pour le Flux 1 full seulement.

Rien ne prouve donc que le portail public accepte une TVA différente de l'arrondi de HT × taux. La méthode en dépend pour :
- 7,8 % des totaux à 8,5 % ;
- 18 % des totaux à 0,22 € si le taux passait à 21 % ;
- 50 % des totaux d'un forfait propre de 0,15 € à 20 %.

**c) Pas de repli dans la règle.** La l. 24 renvoie à « s'établit avant le code » sans dire ce qui se fait si le portail ou SUPER PDP refuse. Le repli n'est que dans la question.

**d) Une question qui cache le risque.** QW30-6 bis dit « Le profil français étendu … admet ce centime d'écart » sans dire que les règles publiées du portail public cochent le contrôle strict au flux 1. L'éditeur choisirait sans ce fait.

**Correction** : garder a). Faire de b) l'option par défaut changerait « une facture par mois », qui est une décision de l'éditeur. À faire :
- À la l. 24, écrire : « profil EXTENDED-CTC-FR, où BR-CO-17 ne s'applique pas (XP Z12-012, annexe A) et où la TVA de chaque taux suit la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ».
- Dire, dans la règle et dans `lois-a-relire-suite.md` W30-3, que les tables du flux 1 se contredisent (annexe 7 : BR-CO-17 et EXTCTCFR-BR-S-9 toutes deux cochées ; annexe A : BR-CO-17 pour le flux 1 base et full, BR-FREXT-S-09 pour le flux 1 full seulement).
- Écrire dans la règle le repli en cas de refus, soumis à la réponse à QW30-6 bis. Par exemple : « si le portail public ou SUPER PDP refuse cet écart, la facture d'un tel mois se fait comme le dit la réponse à QW30-6 bis ».
- Dans QW30-6 bis, dire en mots simples que les règles publiées du portail public gardent, pour les données qui lui sont transmises, le contrôle strict à côté de la tolérance, et que l'écart peut donc y être refusé.
- Toujours dans QW30-6 bis, dire que b) déroge à « une facture par mois », décision de l'éditeur.

### n° 2 — non bloquant · conditions de l'option b fausses

Fichier : `questions-lot1bis.md` (QW30-6 bis, option b).

- « un forfait propre d'un nombre impair de centimes à 20 % » est trop large : seuls les multiples impairs de 0,03 € échouent (0,03, 0,09, 0,15, 0,21 €…). Les prix 0,05, 0,07 et 0,11 € se partagent toujours.
- « ne donner que des forfaits propres d'un nombre pair de centimes » ne suffit pas :
  - à 8,5 %, 0,06 € et 0,32 € avec un seul paiement dans le mois n'ont ni HT exact ni partage ;
  - après une hausse à 21 %, 0,14, 0,20 et 0,26 € ont aussi des totaux impossibles à partager.

**Correction** : écrire les cas justes. Par exemple : « avec 0,22 €, le partage est toujours possible ; avec un forfait propre, il peut manquer (à 20 %, tout prix multiple impair de 0,03 € avec un nombre impair de paiements ; à 8,5 %, par exemple 0,06 € ou 0,32 € avec un seul paiement) ». Si ce repli entre dans la règle, dire comment se choisit ou se refuse le prix d'un forfait propre.

### n° 3 — non bloquant · le `fr_` sur l'avoir n'a ni table ni unicité

Fichiers : `commission-paiement-en-ligne.md` l. 29, 30, 31 et 37, `demandes-repetees.md` l. 31.

**Le défaut.** La l. 30 dit « chaque `fr_` sur un seul avoir, unique pour sa société ». `demandes-repetees.md` dit « un seul avoir de PILIQI, qui garde ce `fr_` ». Le test dit « un même `fr_` refusé sur un second avoir ». Mais aucune table, colonne, clé ni unicité ne porte cette garantie :
- un avoir porte plusieurs `fr_` ;
- une commission peut avoir plusieurs `fr_` partiels.

Une colonne sur l'avoir ou sur la commission ne suffit donc pas.

**Ce que la proposition a enlevé.** L'unicité (societe_id, `fr_`) de `trop_retenus_mouvements` est retirée. L'unicité (societe_id, id) de `commissions_paiement_en_ligne` aussi (l. 29). Or une ligne d'avoir qui vise sa commission depuis une table de la société a besoin de cette unicité comme cible de sa clé composée (protocole, point 2).

**Ce qui n'est pas dit :**
- d'où vient le montant de chaque `fr_` ;
- si l'avoir ferme l'entrée de « À traiter » ;
- si une entrée déjà « traitée » peut encore donner un avoir.

**Correction** : nommer la table de la société (`BelongsToSociete`) qui lie chaque `fr_` à sa commission et à son avoir, avec :
- uuid, `fr_`, montant en centimes ;
- clé composée (societe_id, commission_id) vers (societe_id, id) de `commissions_paiement_en_ligne`, unicité à rétablir ;
- clé (societe_id, facture_editeur_id) de l'avoir ;
- unicités (societe_id, id) et (societe_id, `fr_`) ;
- index, sécurité au niveau des lignes (RLS), droits et déclencheurs.

Puis mettre à jour « les deux tables » (l. 31 et 37) et `app:verifier-isolation`, et dire le lien entre l'avoir et l'entrée de « À traiter ».

### n° 4 — non bloquant · citations de BR-CO-16 et de BR-FR-CO-09

Fichiers : `commission-paiement-en-ligne.md` l. 24, `lois-a-relire-suite.md` l. 18, `questions-lot1bis.md`.

- « montant de l'arrondi, que le cadre « déjà payée » interdit (BR-CO-16) » : en EXTENDED-CTC-FR et au flux 1, BR-CO-16 est décochée dans l'annexe A. L'interdiction tient par BR-FR-CO-09 (BT-113 = BT-112, BT-115 = 0) et par XP Z12-014, cas n° 2.
- QW30-6 bis cite « annexe 7, règles BR-FR-CO-09 et EXTCTCFR-BR-S-9 ». Or BR-FR-CO-09 est un identifiant de XP Z12-012, annexe A. Son pendant dans l'annexe 7 est G1.33.

**Correction** : citer BR-FR-CO-09 (XP Z12-012, annexe A ; G1.33 de l'annexe 7) et XP Z12-014, cas n° 2. Garder BR-CO-16 seulement comme règle du profil EN 16931.

### n° 5 — non bloquant · BOFiP § 330 non traité

Fichiers : `commission-paiement-en-ligne.md` l. 24, `questions-lot1bis.md`.

BOI-TVA-DECLA-30-20-20-10, § 330 : « appliquer les taux légaux de la taxe au prix « hors taxe » ». Avec l'option a, 1,82 € HT × 8,5 % = 0,1547 €, pour 0,16 € facturés. La règle cite le § 30 du prix convenu TTC sans dire comment elle tient avec le § 330.

**Correction** : dire en une phrase que la TVA est celle que contient le prix convenu TTC (§ 30), qu'elle s'écarte de moins d'un centime du HT × taux (§ 330), et que la TVA mentionnée est due (CGI, art. 283, 3). Citer le § 330 dans les textes de QW30-6 bis.

### n° 6 — non bloquant · « tout tombe toujours juste » seulement au taux d'aujourd'hui

Fichier : `questions-lot1bis.md` (QW30-6 bis).

« En métropole et en Corse (20 %), tout tombe toujours juste » n'est vrai qu'à 20 %. Après une hausse à 21 %, 18 % des totaux à 0,22 € n'ont plus de HT exact : la métropole connaîtrait alors aussi le centime d'écart.

**Correction** : ajouter « au taux d'aujourd'hui » et une phrase sur ce que ferait une hausse du taux.

### n° 7 — non bloquant · marque de `abonnements-formules.md` l. 53

« commission dite TTC : décision de Claude, option recommandée » alors que la commission TTC est une décision de l'éditeur. Seule l'exception à « tous les prix s'affichent hors taxes » vient de Claude.

**Correction** : « commission TTC : décision de l'éditeur ; son exception à « tous les prix s'affichent hors taxes » : décision de Claude, option recommandée ».

### n° 8 — non bloquant · exemple de l'option b

Fichier : `questions-lot1bis.md` (QW30-6 bis, option b).

L'exemple « 0,15 € (0,12 € HT + 0,03 €) » donne le résultat de l'option a, avec son écart : 0,12 € × 20 % = 0,02 €. Il sert à montrer qu'aucun partage n'existe, mais il peut faire croire que 0,12 + 0,03 est un HT exact.

**Correction** : écrire « 0,15 € n'a aucun HT exact : 0,12 € HT donne 0,02 € de TVA (0,14 €), 0,13 € HT donne 0,03 € (0,16 €) ».
