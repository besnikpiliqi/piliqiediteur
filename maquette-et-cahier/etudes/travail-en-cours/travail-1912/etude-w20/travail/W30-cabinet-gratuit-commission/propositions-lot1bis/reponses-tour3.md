# W30 · lot 1 bis · réponses à la vérification du tour 3

Réponse à chacun des six défauts de `verification-tour3.md`, tous non bloquants. Aucun n'est jugé faux. Le défaut 4 touche le texte du lot 2 : il est signalé, non corrigé, ce lot n'écrivant pas dans le dossier du lot 2.

Les fichiers changés ont d'abord été copiés dans `avant-correction-tour3/` : `proposition.json`, `proposition.md`, `questions-lot1bis.md`, `questions-lot1-mises-a-jour.md`, `recherche-droit.md`, `releve-lignes.md`, `releve-lignes.tsv`, `releve-complement.tsv`, `calculs.py`, `calculs.txt`, `outils/`, `sortie/` et `sortie-avec-lot2/`. Les scripts et sorties de ce tour sont dans `travail/tour3/`. La proposition se refait toujours par `outils/fabriquer_proposition.py` ; avant tout changement, ce script redonnait `proposition.json` octet pour octet.

`verification-tour2.md` et `verification-tour3.md` restent tels quels : ce sont les relevés du vérificateur. La phrase « l'éditeur prend le centime » de `verification-tour2.md` (l. 8) n'y est donc pas changée ; ce qui la corrige est dans `releve-lignes.md`, `recherche-droit.md` et QW30-6 bis.

## Défaut 1 · Le sens du centime avec l'option a

**Corrigé.**

- **Le fait, recalculé** (`calculs.py`, point 14 nouveau ; `calculs.txt`, section « Sens du centime (option a) et option e de QW30-6 bis ») :
  - 0,22 € à 8,5 %, de 1 à 20 000 paiements : 1 567 totaux sans HT exact ; la TVA de l'option a est un centime au-dessous de arrondi(HT × taux) dans 829 (52,9 %), au-dessus dans 738. Ce sont les chiffres de la vérification.
  - De 1 à 100 000 paiements : 4 147 au-dessous sur 7 834. À 21 % : 9 091 sur 18 182 (50 %) ; à 9 % : 4 587 sur 8 257 (55,6 %).
  - Avec un forfait propre de 0,15 € à 20 %, l'option a tombe toujours au-dessus (0 au-dessous sur 50 000).
- **QW30-6 bis, partie « 1. La TVA du total »** :
  - l'exemple de 4,40 € s'ajoute, en mots simples, à celui de 1,98 € ;
  - un paragraphe nouveau, « Dans quel sens tombe ce centime », montre les deux partages qui ne s'écartent que d'un centime du calcul sur le HT (4,06 € + 0,34 € et 4,05 € + 0,35 € ; 1,82 € + 0,16 € et 1,83 € + 0,15 €). Il dit que l'option a garde la TVA que contient la somme, base que le BOFiP donne pour un prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30), et que le centime tombe donc tantôt au-dessus, tantôt au-dessous (au-dessous dans 53 % des mois sans HT juste) ;
  - la question dit qui garde le centime : au-dessus, l'éditeur le reverse en TVA ; au-dessous, il reste dans son HT ;
  - prendre toujours le partage dont la TVA est au-dessus du calcul sur le HT, qui met toujours le centime à la charge de l'éditeur, devient l'**option e**, laissée à son choix ; les options b et d s'y ajoutent comme à a. Les lettres a à d ne changent pas, puisque `recherche-droit.md`, `proposition.md` et QW30-7 bis les citent ;
  - « la règle stricte » est définie à sa première mention dans le corps.
- **L'option e est vérifiée par le calcul** avant d'être proposée. Règle : HT = le plus grand B tel que B + arrondi(B × t) ≤ R ; TVA = R − HT. De 1 à 100 000 paiements, pour quatre prix et cinq taux, `calculs.py` vérifie :
  - HT + TVA = R, et ni l'un ni l'autre n'est jamais négatif ;
  - même facture que l'option a quand un HT exact existe ;
  - sinon, une TVA exactement un centime au-dessus de arrondi(HT × t), qui est la TVA de la piste du montant de l'arrondi, sans ce montant ;
  - la tolérance BR-FREXT-S-09 tenue ;
  - une TVA au-dessus de la TVA contenue d'au plus (0,5 + t) ÷ (1 + t) centime, soit 0,5392 c à 8,5 %.

  Les lignes ont une borne un peu plus haute : 1 + (0,5 + t) ÷ (1 + t) centime, 1,5835 c à 20 %, toujours sous les 0,02 € de Peppol ; dans les essais, au plus 1,1843 c pour 100 000 mois à deux prix mêlés. Les avoirs tirés du cumul suivent la même règle : 569 693 avoirs, 0 erreur, et chaque facture rendue en entier l'est exactement. Les tirages au hasard de ce point ont leurs propres graines : la sortie des points 1 à 13 reste identique, octet pour octet.
- **Ce que l'option e pose en droit.** L'option a arrondit au plus près la TVA que contient le prix : elle peut la dépasser, d'un demi-centime au plus (1,98 € : 0,16 € pour 0,1551 €). L'option e prend le centime au-dessus même quand le plus près est au-dessous (4,40 € : 0,35 € pour 0,3447 €, qui s'arrondit à 0,34 €) : elle écrit alors un centime de plus que la TVA arrondie au plus près. Mentionnée, cette TVA est due par l'éditeur (CGI, art. 283, 3 ; directive, art. 203). Mais l'arrêt Genius Holding (CJCE, 13 décembre 1989, C-342/87, point 19, relu dans `sources/eu_61987CJ0342.txt`) dit que la déduction « ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture ». Que la société puisse déduire ce centime n'est donc pas établi.

  QW30-6 bis le dit, et Claude le vérifierait avant le code si l'éditeur choisit e. C'est la raison donnée pour laisser a recommandée. Les deux options s'écartent d'un centime de la règle stricte : e ne met pas à l'abri d'un refus, et la question le dit.
- **Option c, ses raisons.** Dans l'ordre :
  1. la facture déjà payée (BR-FR-CO-09, dont le code est porté dans « Textes ») ;
  2. le centime resté dans les comptes de la société ;
  3. en appui, la note de l'annexe A (défaut 2).

  L'ancienne troisième raison, « un centime de TVA de plus », s'enlève. Une phrase dit que l'option e met ce centime à la charge de l'éditeur sans montant de l'arrondi. Dans `recherche-droit.md`, la raison 4 de « La piste… » devient une conséquence, non une raison de l'écarter.
- **`releve-lignes.md`, point 3** : « l'éditeur prend le centime » est remplacé par « la société paie exactement ce que Stripe a retenu ; la TVA est celle que contient cette somme, arrondie au plus près », avec un renvoi à l'option e.
- **`recherche-droit.md`** :
  - réponse courte, point 5, refaite dans le même sens ;
  - nouveau « Complément du tour 3 », avec le tableau des sens par prix et par taux, l'option e et son point de droit.
- **QW30-7 bis** : l'avoir tire sa TVA comme la facture, « option a de QW30-6 bis, ou son option e si vous la choisissez ».
- **Les règles ne changent pas.** Elles appliquent l'option a, marquée QW30-6 bis, et la question pose le choix. `commission-paiement-en-ligne.md` reste à 39 727 caractères.

## Défaut 2 · La note de l'annexe A sur BT-114

**Corrigé, et vérifié dans le fichier officiel.** Fichier lu : `XP_Z12-012_Annexe_A_2026_V1.4_VF.xlsx`, archive France_RFE de la FNFE, déjà dans `sources/`. Scripts : `travail/tour3/colonne_bt114.py` et `travail/tour3/flux1_bt114.py`.

- **Ce qui est lu dans l'annexe A** :
  - « Flux 2 UBL EXT-CTC-FR », ligne 465, et « Flux 2 UBL EN16931 FR », ligne 269, colonnes AJ (facture) et CD (avoir), titrées « CIUS (CORE INVOICE USAGE SPECIFICATION) » : « This mechanism is not applied in France. » ;
  - « CII D22B & FX EXT-CTC-FR », ligne 609, et « CII D22B & FX EN16931 FR », ligne 315 : colonne AJ, « Spécification d'usage (CIUS) », « Ce mécanisme n'est pas praiqué [sic] en France. » ; colonne BT, « This case is not applied in France. » ;
  - colonnes « Flux 1 DEMARRAGE » et « FLUX 1 CIBLE » de la ligne 465 : « - ».
- **`recherche-droit.md`, section « BT-114 »** : ces lignes et ces colonnes sont citées. La section précise aussi trois choses :
  - aucune source lue ne dit la force de la colonne CIUS, où l'annexe cite aussi R120 ;
  - BT-114 reste listé 0..1 ;
  - la note appuie le rejet sans le fonder, BR-FR-CO-09 le fondant.
- **QW30-6 bis, option c** : la note devient la troisième raison, « en appui », et entre dans le paragraphe « Textes ».
- **W30-3** (`lois-a-relire-suite.md` l. 18) : « qui excluent un montant de l'arrondi (BT-114, mécanisme que la colonne CIUS de l'annexe A dit non appliqué en France) ».

## Défaut 3 · W30-3 et les textes de la réduction de prix

**Corrigé.** Entrée de `lois-a-relire-suite.md` l. 18, changée en place par `outils/fabriquer_proposition.py`. C'est la seule entrée de `proposition.json` qui diffère de celle du tour 2 : 52 entrées, comparées une à une.

- **Liste des textes** : « CIBS, art. L. 213-70 (réduction de prix ; BOI-ANNX-000514), directive 2006/112/CE, art. 90 et 203 » est placé avant « ou les textes qui les reprennent », que la ligne porte déjà une fois.
- **Partie « avoir déjà remboursé, sa TVA tirée du cumul »** : « réduction de prix qui réduit la base (CIBS, art. L. 213-70 ; directive, art. 90), TVA mentionnée due jusqu'à l'avoir (directive, art. 203) ».
- **Sources relues** :
  - BOI-ANNX-000514 (`sources/bofip/glossaire.txt`) : « La réduction de prix s'entend de toute forme de minoration des contreparties […] » ;
  - directive, art. 90 et art. 203 (`sources/eu_directive.txt`), cités mot pour mot dans le complément du tour 3 de `recherche-droit.md`.
- **Taille** : `lois-a-relire-suite.md` passe à 8 817 caractères avec la proposition seule, et à 11 441 avec le lot 2. La « raison » de l'entrée le dit (tour 3, défauts 2 et 3).

## Défaut 4 · Le lot 2 écrit « [prix] HT » pour la commission

**Signalé, non corrigé ici** : le dossier du lot 2 est en lecture seule pour ce lot.

- **Le défaut est toujours là**, relu le 24/12 à 14 h 12 UTC. La proposition du lot 2, datée de 14 h 06 UTC, a 89 entrées sur 31 fichiers ; elle est copiée dans `travail/tour3/proposition-lot2-1412.json`. Son entrée « nouveau » de `.claude/rules/cabinets-suite.md` porte, à la ligne 31, « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne ». Le même texte est dans `sortie-avec-lot2/.claude/rules/cabinets-suite.md`, l. 31.
- **C'est la seule entrée du lot 2 qui dit la commission en HT.** Recherche par script dans ses 89 entrées : « commission », « paiement en ligne », « paiement par lien », « retenu par Stripe » ou `application_fee`, près de « HT », « hors taxe » ou d'un montant de 0,2x €.
- **Correction à faire dans le lot 2, avant son commit** : ce premier « [prix] HT » devient « [prix] TTC », comme le veut `commission-paiement-en-ligne.md` l. 28 (« chaque texte prend le prix TTC »). Le « [prix] HT par mois » de « Votre comptable », prix d'une fonction, reste HT.
- **Où c'est écrit** : `proposition.md` (« Contrôles faits », puce « à corriger dans le lot 2 ») et la réponse finale de ce tour.

## Défaut 5 · Mots simples dans QW30-6 bis

**Corrigé.** Le corps de QW30-6 bis ne porte plus de code de norme.

- **Ce que dit le corps** :
  - « la règle générale de la facture électronique européenne » (BR-CO-17) ;
  - « une règle du réseau européen Peppol » (R120) ;
  - « Erreur de calcul de la facture » (CALCUL_ERR) et « Prix unitaires incorrects » (PU_ERR) ;
  - « la société qui la reçoit peut la refuser » (statut 210) ;
  - « Les données de chaque facture partent aussi vers le portail public de l'administration », « leur forme de base » et « la forme complète de ces données » (flux 1) ;
  - « la facture elle-même, qui passe d'une plateforme agréée à l'autre » (flux 2).
- **Le paragraphe « Textes » porte les codes**, chacun avec son sens : BR-CO-10, BR-CO-17, BR-FREXT-S-09, BR-FR-CO-09, R120, BT-114 et sa note, CALCUL_ERR, PU_ERR, statuts 210 et 213, flux 1 et flux 2.
- **Contrôle par script** du corps, entre le titre et « (Textes : » : il n'y reste aucun de BR-, R120, CALCUL_ERR, PU_ERR, statut 210 ou 213, flux, BT-, EXTENDED, CIUS, S2, XP Z12, EN 16931 ni schematron. Les seuls « 210 » sont ceux du § 210 du BOFiP, référence de droit.
- **Le même tour a corrigé la liste des territoires sans TVA de la question.** Elle disait « Guyane et Mayotte » ; elle dit maintenant « Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon », comme `commission-paiement-en-ligne.md` l. 25 et 35. Le tableau de `proposition.md` suit.

## Remarque de forme · QW30-1 et les territoires

**Corrigé** dans `questions-lot1-mises-a-jour.md` :

- « la même somme partout, dans tous les territoires (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon), cabinet compris » ;
- l'exemple sans TVA nomme les cinq territoires sans TVA ;
- le renvoi à QW30-6 bis nomme le sens du centime (options a et e).

## Contrôles relancés

- **Proposition** : `outils/fabriquer_proposition.py` redonne `proposition.json`. Seule l'entrée de `lois-a-relire-suite.md` l. 18 change.
- **Contrôle** : `outils/controle.py --depot …/regles-w30 proposition.json` donne « AUCUNE ERREUR ».
- **Contrôle avec le lot 2** : lancé sur les deux propositions ensemble, il donne 54 messages (`travail/tour3/controle-avec-lot2.txt`). Tous portent sur des entrées ou des lignes du lot 2 ; aucun ne porte sur une ligne que touche le lot 1 bis. Ce sont :
  - ses numéros de questions et son propre fichier de questions ;
  - les lignes du tableau qu'il ajoute à `CLAUDE.md` ;
  - des « part rendue » d'acomptes du cabinet, faux amis de « somme rendue ».
- **Application sur des copies neuves** (`outils/appliquer.py`, rien n'est effacé) :
  - `travail/tour3/sortie/` : 52 entrées sur 17 fichiers, chaque fichier avec son nombre de lignes ;
  - `travail/tour3/sortie-avec-lot2/` : 141 entrées sur 38 fichiers, sans ligne commune aux deux lots.

  `sortie/` et `sortie-avec-lot2/`, réappliqués, sont identiques à ces copies neuves (`diff -r`).
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`) : tout fichier reste sous 40 000.
  - Proposition seule : les plus grands sont `vitesse-et-tables-de-totaux.md` (39 817, non touché), `commission-paiement-en-ligne.md` (39 727) et `lois-a-relire.md` (39 657, non touché).
  - Avec le lot 2 : `cabinets.md` (39 989) et `vitesse-et-tables-de-totaux.md` (39 907).
  - Le tableau de `releve-lignes.md` est refait.
- **Calculs** : une nouvelle exécution de `calculs.py` est identique à `calculs.txt` et donne « ERREURS : 0 ». Le docstring perd le mot « informative » pour la colonne CIUS, faute de texte qui le dise.
- **Copie lue** : `/tmp/claude-0/s/776445562285/scratchpad/regles-w30` n'a rien de changé (`git status` vide, commit 348f0bf0).
