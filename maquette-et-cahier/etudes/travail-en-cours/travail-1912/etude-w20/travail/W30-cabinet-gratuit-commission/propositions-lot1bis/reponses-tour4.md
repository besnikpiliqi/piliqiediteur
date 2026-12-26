# W30 · lot 1 bis · réponses au quatrième tour de vérification

Réponse à chaque défaut de `verification-tour4.md`. Chaque fichier changé a sa copie d'avant dans `avant-correction-tour4/` ; les scripts et sorties du tour sont dans `travail/tour4/`.

**À lire d'abord : les lettres a et e de QW30-6 bis sont échangées.** La vérification demande de recommander l'option e (le centime toujours à la charge de l'éditeur) et de garder l'option a (la TVA contenue arrondie au plus près) comme alternative. Or la recommandation de Claude est toujours l'option a (`organisation-du-travail.md` : « chaque question porte la recommandation de Claude, l'option a ; sans réponse, elle s'applique aussitôt »), et `outils/controle.py` le vérifie. Laisser la manière retenue sous la lettre e ferait appliquer, par qui suit cette règle, la mauvaise manière. Donc :

- **option e de la vérification = option a de QW30-6 bis aujourd'hui** (recommandée, écrite dans la règle) ;
- **ancienne option a = option e aujourd'hui** (l'alternative, « TVA au plus près de celle que contient le prix ») ;
- les options b, c et d ne changent pas, ni QW30-7 bis ; la phrase du défaut 2, qui cite b, c et d, reste juste.

`calculs.py`, `calculs.txt`, `recherche-droit.md` (réponse courte et complément du tour 4), `proposition.md`, `releve-lignes.md` et `questions-lot1-mises-a-jour.md` suivent les lettres nouvelles. Le complément du tour 3 de `recherche-droit.md` garde ses lettres d'alors, avec une note en tête. Aucune règle ni aucun fichier du lot 2 (lot 2 et lot 2 bis) ne cite une lettre de QW30-6 bis (recherche faite) : l'échange ne touche rien hors de ce dossier.

## D1 · bloquant · le centime toujours à la charge de l'éditeur — corrigé

**Accepté.** Les chiffres de la vérification sont refaits et justes (`calculs.txt`, points 14 et 15) : à 8,5 %, avec 0,22 €, de 1 à 100 000 paiements, la TVA au plus près laisse le centime dans le HT de l'éditeur dans 4 147 des 7 834 totaux sans HT exact (4,40 € = 4,06 € + 0,34 €) ; la manière retenue fait la même facture dans les 3 687 autres et quand un HT exact existe.

**La règle** (`commission-paiement-en-ligne.md`, entrées refaites dans `outils/fabriquer_proposition.py`) :

- **l. 24** : « son HT est le plus haut B, en centimes, tel que B + arrondi(B × taux) ne dépasse pas R, l'arrondi au centime le plus proche, un demi-centime exact au centime supérieur, et sa TVA est R − B » ; pour un total sans HT exact, « la TVA est arrondi(B × taux) plus un centime, à moins d'un centime de B × taux, ce centime toujours à la charge de l'éditeur, pris sur son HT (à 8,5 %, 1,98 € : 1,82 € HT et 0,16 € de TVA ; 4,40 € : 4,05 € HT et 0,35 €, et non 4,06 € et 0,34 €) » ; la marque dit « calcul, centime à la charge de l'éditeur, lignes, profil et cadre : décision de Claude, option recommandée, QW30-6 bis » ; la borne des lignes passe à 1,6 centime (ci-dessous).
- **l. 30** : la TVA de chaque taux de l'avoir est « celle que donne le calcul de la facture (ci-dessus, « HT et TVA tirés de la retenue ») pour tout ce qui a été remboursé sur cette facture à ce taux, cet avoir compris, moins la TVA de ce taux déjà portée par les avoirs précédents ». Vérifié : 569 693 avoirs, jamais négatifs, chaque facture rendue exactement (le HT de la manière retenue croît d'au plus un centime quand le cumul croît d'un centime).
- **l. 37 (tests)** : « deux qui n'en ont pas (1,98 € à 8,5 % : 1,82 € HT et 0,16 € de TVA ; 4,40 € : 4,05 € HT et 0,35 €, le centime à la charge de l'éditeur) », « chaque ligne à au plus 1,6 centime de quantité × prix unitaire ».
- **Taille** : 39 923 caractères (`LC_ALL=C.UTF-8 wc -m`), seul, avec le lot 2 et avec le lot 2 bis ; 77 de marge. La l. 24 a été resserrée pour cela (exemples groupés, « et non 4,06 € et 0,34 € »).

**La borne des lignes change : 1,6 centime au lieu de 1,5.** Avec la TVA au plus près, le HT s'écartait de R ÷ (1 + t) d'au plus un demi-centime ; avec la manière retenue, d'au plus (0,5 + t) ÷ (1 + t) centime. La borne d'une ligne devient 1 + (0,5 + t) ÷ (1 + t) centime : 1,5835 à 20 %, 1,5393 à 8,5 %, 1,5869 à 21 %, moins de 1,6 à tout taux sous 25 %, toujours sous les 0,02 € de R120 chez Peppol (preuve dans l'en-tête de `calculs.py`, point 7 ; essais : 0,6667 c à 20 % et 0,7235 c à 8,5 % au prix public seul, 1,2661 c dans 300 000 mois à deux prix mêlés). Ce « 1,6 » est écrit partout où « 1,5 » l'était : l. 24, l. 37, W30-3, QW30-6 bis, `proposition.md`, `recherche-droit.md`.

**La déduction ne départage pas les deux options** (dit dans QW30-6 bis, avec les chiffres). La TVA écrite dépasse celle que contient le prix, de 1 à 100 000 paiements à 0,22 € :

| Taux | Option a (retenue) | Option e (au plus près) |
|---|---|---|
| 20 % | 33 334 totaux, au plus 0,3333 c | 33 334 totaux, au plus 0,3333 c |
| 8,5 % | 53 917 totaux, au plus 0,5392 c | 49 770 totaux, au plus 0,4977 c |
| 21 % (hausse) | 54 546 totaux, au plus 0,5455 c | 45 455 totaux, au plus 0,4545 c |
| 9 % (hausse) | 54 129 totaux, au plus 0,5413 c | 49 542 totaux, au plus 0,4954 c |

Genius Holding (C-342/87, point 19 et dispositif) touche donc les deux options presque à l'identique ; Wetherspoon (C-302/07, dispositif, points 1 et 2) laisse aux États membres la méthode d'arrondi ; le § 30 de BOI-TVA-BASE-10-20-20 et le § 330 de BOI-TVA-DECLA-30-20-20-10 ne fixent aucun sens d'arrondi. La raison du tour 3 (« C'est pour cela que a reste recommandée ») est retirée de la question et remplacée dans `recherche-droit.md` (complément du tour 4).

**W30-3** (`lois-a-relire-suite.md` l. 18) : garde la vérification de la déduction, « pour l'une et l'autre option », avec Genius Holding et Wetherspoon nommés parmi ses textes ; enlève la lecture du § 330 par Claude, qui servait l'ancienne manière ; dit le calcul retenu. 9 815 caractères.

**QW30-6 bis** : l'option a (recommandée) est la manière retenue ; l'option e, l'alternative au plus près, « Même facture que a quand un HT juste existe ; sinon, un peu plus d'une fois sur deux, le centime reste dans votre HT (4,40 € = 4,06 € HT + 0,34 €), au lieu d'être toujours à votre charge ». La question ne dit pas que l'éditeur a demandé le centime à sa charge : la consigne vient de ce que Claude tire de sa décision (`verification-tour3.md`, D1).

## D2 · flux 1 et règle stricte — corrigé

La phrase demandée est dans « Le risque » de QW30-6 bis, mot pour mot : « Les deux tableaux cochent la règle stricte pour les données envoyées au portail public. S'il l'applique, ces mois-là ne passeraient qu'avec l'option b (deux factures) ; un avoir refusé ne serait pas émis et suivrait l'option c de QW30-7 bis (option d). » Les lettres b, c et d sont celles d'avant et d'après l'échange. `recherche-droit.md` (complément du tour 4, « Flux 1 ») le redit.

## D3 · « [prix] HT » du lot 2 — signalé, pas écrit

Les dossiers du lot 2 sont en lecture seule pour ce lot. Recherche faite : `../propositions-lot2/proposition.json` et `../propositions-lot2bis/proposition.json` (89 entrées chacune) portent tous deux, dans `cabinets-suite.md` (fichier nouveau, l. 31, page de l'invitation d'un cabinet), « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne ». À faire dans le lot 2, avant la fusion : ce « [prix] HT » devient « [prix] TTC » ; le « [prix] HT par mois » de « Votre comptable », prix d'une fonction, reste HT. `proposition.md` (« Contrôles faits ») le dit, pour les deux propositions.

## D4 · code et longueur dans les questions — corrigé

- « au compte d'attente (`4711`) » devient « au compte d'attente » (QW30-7 bis).
- « (prouvé, `calculs.txt`) » devient « prouvé par le calcul » ; le nom du fichier passe dans « Textes » (QW30-6 bis et QW30-7 bis). Le corps des deux questions ne contient plus aucun nom de fichier ni de compte (vérifié : aucun accent grave hors des parenthèses « Textes »).
- QW30-6 bis : le détail des options b (forfaits propres qui ne se partagent pas, contrôle du prix d'un forfait) et d (essais, deux prix unitaires, motif PU_ERR) passe dans « Textes » ; les trois paragraphes sur le sens du centime deviennent trois puces ; l'option c tient en une phrase. Le corps, hors « Textes », passe de 2 513 à 2 125 mots, alors qu'il gagne le paragraphe de la déduction et la phrase de D2. Avec « Textes », la section garde sa longueur (2 863 mots avant comme après), puisque la correction y renvoie le détail.

## D5 · tolérance des avoirs sous la forme non arrondie — corrigé

- **l. 37** : « la TVA de chaque avoir à un centime au plus par ligne de son HT × taux arrondi au centime ».
- **QW30-7 bis** : « toujours dans la tolérance du contrôle publié par la FNFE ; selon le texte de la norme, sans arrondi, un avoir d'un remboursement partiel peut s'en écarter de très peu (1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais ; par exemple, une commission de 0,22 € rendue en deux fois, 0,06 € puis 0,12 € : le second avoir dit 0,12 € HT et 0,00 € de TVA, quand 0,12 € × 8,5 % = 0,0102 €) ». Ses « Textes » nomment les deux formes.
- **W30-3** : le cas s'ajoute aux écarts à faire accepter avant le code (« selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, à un peu plus d'un centime de son HT × taux pour un avoir d'une ligne né d'un remboursement partiel (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais ; 1,16 centime à 21 % ; aucun à 20 %) »).

**Pourquoi « environ un sur 1 800 » et non « environ un sur 2 000 ».** La phrase demandée donne les chiffres de l'ancienne option a (0,05 %). Avec la manière retenue, refaits par `calculs.py`, point 15 (20 000 factures par taux, de 1 à 40 commissions, chaque `fr_` partiel trois fois sur dix) : 136 avoirs sur 243 645 à 8,5 % (0,056 %, un sur 1 791), 922 sur 244 250 à 21 % (0,377 %), 151 sur 242 896 à 9 %, aucun à 20 % ni à 10 % ; tous d'une ligne ; au plus 1,065 c (8,5 %), 1,160 c (21 %) ; jamais hors de la forme arrondie (ancienne option a : 131, 980 et 142). L'exemple de la vérification (0,19 € puis 0,13 €) tombe, avec la manière retenue, dans les deux formes (0,17 € + 0,02 €, puis 0,12 € + 0,01 €, 1,020 c au taux) ; la question donne donc le plus petit exemple de la manière retenue. La fréquence dépend de la part des remboursements partiels, que personne ne connaît : « dans les essais » le dit.

Les factures, elles, tiennent les deux formes (au plus 0,710 centime de HT × taux sans arrondi, à 21 % ; 0,585 à 8,5 %) : remarque R3.

## D6 · « Aucun passage » dont la société est connue — signalé pour un lot suivant

La correction le place « dans un lot suivant (pas forcément celui-ci) » et la règle est d'avant ce lot : aucune ligne n'est changée. Le fait qui départage : pour une entrée « Aucun passage », la fonction du compte connecté ne rend que l'uuid de la société (`commission-paiement-en-ligne.md` l. 33), jamais l'établissement ; or le montant et la TVA d'une commission suivent le territoire de l'établissement. Quand le compte Stripe sert toute la société et que ses établissements sont dans des territoires différents, une facture complémentaire n'a donc pas de taux sûr ; quand ils sont tous dans le même territoire, le taux est connu. Un remboursement à la main chez Stripe n'en a pas besoin, et la règle dit déjà que le remboursement d'une commission que le rapprochement ne trouve pas n'a « ni ligne ni avoir » (l. 30), l'entrée de son `fee_` valant pour lui.

Question prête à poser à l'éditeur, au lot qui reprend `administration-de-l-editeur.md` l. 91 :

> **Une commission retenue par Stripe sans passage chez PILIQI.** Le rapprochement de chaque nuit peut trouver chez Stripe une commission retenue sur un paiement que PILIQI n'a jamais ouvert (« Aucun passage »). PILIQI connaît la société par son compte Stripe, mais pas toujours l'établissement, donc pas toujours le taux de TVA (un compte Stripe peut servir toute la société, et ses établissements peuvent être dans des territoires différents). PILIQI n'a pour elle ni commission, ni facture, ni avoir ; la société la voit dans son versement de Stripe, sans pièce.
> - **a) (recommandée)** Vous la remboursez à la main depuis le tableau de bord de Stripe, après l'avoir vérifiée dans l'onglet « Commissions » ; aucune somme n'est gardée sans facture, et rien d'autre ne se fait dans PILIQI.
> - **b)** Elle naît sur une facture complémentaire de la société, au taux d'un établissement que vous choisissez ; si la société a des établissements dans des territoires différents, le taux peut être faux.
> - **c)** Vous choisissez au cas par cas, entre a et b.

## Remarques

- **R1** (à 20 % et 10 %, 0,22 € a toujours un HT exact) : juste, et redit dans QW30-6 bis et `recherche-droit.md`.
- **R2** (le § 30 est sous le titre de la facture qui ne mentionne pas la TVA) : `recherche-droit.md` (complément du tour 4) dit « principe rappelé » ; la règle cite « prix convenu TTC, base égale au prix diminué de la taxe », qui est le principe.
- **R3** (deux formes de la tolérance) : traité avec D5.

## Contrôles refaits

- `calculs.py` : « ERREURS : 0 » (`calculs.txt`, 381 lignes ; une relance sans l'échange des lettres donnait les mêmes nombres ligne par ligne, `travail/tour4/calculs-tour4.txt` face à `calculs.txt`).
- `outils/controle.py` sur `proposition.json` : « AUCUNE ERREUR » (`travail/tour4/controle-seul.txt`) ; avec le lot 2 et avec le lot 2 bis : 54 messages chacun, aucun sur une entrée du lot 1 bis (`travail/tour4/controle-avec-lot2.txt`, `travail/tour4/controle-avec-lot2bis.txt`).
- `outils/appliquer.py` sur des copies neuves : seul (`travail/tour4/sortie-seul/`, `travail/tour4/sortie-final/`), avec le lot 2 (`travail/tour4/sortie-avec-lot2/`) et avec le lot 2 bis (`travail/tour4/sortie-avec-lot2bis/`) ; aucune ligne commune ; chaque fichier garde son nombre de lignes et reste sous 40 000 (plus grands : `cabinets.md` 39 989, `commission-paiement-en-ligne.md` 39 923, `vitesse-et-tables-de-totaux.md` 39 907). `sortie/` et `sortie-avec-lot2/` sont refaites par-dessus et identiques aux copies neuves.
- Recherche des restes de l'ancienne manière (« que contient », « plus près », « 1,5 centime », « reste recommandée », « 4,06 », « tantôt », « option a », « option e ») dans la proposition, ses raisons, les questions, les documents, les relevés `.tsv` et `calculs.py` : chaque occurrence restante est lue et juste avec les lettres nouvelles, hors les compléments de `recherche-droit.md` écrits avant le tour 4 (« 0,22 € TTC partout », tours 2 et 3), qui gardent leur calcul et leurs lettres d'alors sous une note en tête qui le dit et renvoie au complément du tour 4 ; la vérification de la déduction y est dite, aux deux endroits qui la limitaient à une option, « pour l'une et l'autre option » (`travail/tour4/patch_recherche_notes.py`).

**Effacements.** Pendant les essais, Claude a effacé plusieurs fois un dossier de sortie qu'il venait de créer lui-même (`travail/tour4/sortie-essai/`, refait aussitôt). Rien d'autre n'a été effacé ; les applications suivantes ont pris un dossier neuf chacune.
