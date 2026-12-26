# Étude des abonnements : les quatre formules de l'éditeur

Chemins : R = /tmp/claude-0/s/776445562285/scratchpad/ ; la maquette est R/maquette (worktree, branche claude/sauvegarde-maquette-cahier) ; les règles sont /home/user/piliqiediteur/.claude/rules/. Tout ton travail s'écrit dans R/etude-abonnements/ et nulle part ailleurs.

## Décision de l'éditeur du 19/12/2026

L'éditeur garde les quatre formules (Simple, Essentielle, Étendue, Complète) et écarte la carte. Sa page des quatre formules est sa décision, acceptée telle qu'elle est :

- R/etude-w/formules-editeur/abonnements-quatre-formules-v7.html (la page) et quatre-formules-texte.txt (son texte visible, annotations comprises) ;
- R/etude-w/formules-editeur/abonnements-a-la-carte-v7-ecartee.html et carte-texte-ecartee.txt : la carte écartée, à lire seulement pour les décisions écrites « sur les deux modèles » (paiement à l'année, 15 % de moins, rien remboursé, monter et baisser en cours d'année), qui valent pour les formules.

Les annotations datées de l'éditeur (16/12, 17/12 et 18/12/2026) sont des décisions de l'éditeur ; les points marqués « à trancher », « à confirmer » ou « proposé » ne le sont pas : chacun devient une question avec ta recommandation en option a.

## Ce qui existe

- Règles actuelles : abonnements.md (trois formules Légère 15 €, Étendue 29 €, Complète 49 € HT par établissement compté, l. 26 ; factures comptées l. 27 ; supplément l. 28 ; aucune remise à l'année l. 38 ; cabinet l. 41 et 42 ; facture mensuelle l. 53 ; résiliation l. 87 et 88), comptabilite.md l. 12, devis.md, charges-et-tva.md, facture-electronique.md l. 46, administration-de-l-editeur.md l. 44. Lis en entier abonnements.md, et ce qui touche aux formules dans les autres (grep « formule », « Étendue », « Complète », « Légère »).
- Étude des formules de Claude : R/maquette/maquette-et-cahier/etudes/formules/ (etude-formules.md, dont § 9 les écrans et § 10 les 185 fonctions et leur formule ; pages-a-redessiner.json ; regles-proposees.md ; questions.txt).
- Plan W : R/etude-w/plan.json et plan.md. Ses lots W4 et W5 (63 pages) dessinent les trois formules des règles actuelles (Légère, Étendue, Complète, par établissement) : ils sont dépassés et tu les remplaces. W1, W1b, W2, W3 et W6 ne parlent pas d'abonnement et restent tels quels ; ne les change pas.
- Passe C (couleurs) : elle s'applique en ce moment à la maquette, sans les pages d'abonnement, qui restent à c88b3302 ; la liste de ces pages sera dans R/etude-v/passe-c/mesure/abonnements-exclus.txt. Chaque page d'abonnement redessinée prend la palette de la passe C (R/etude-v/passe-c/, palette_c.py et sa documentation).
- Étude des caisses (lots K, R/etude-caisses/) en cours : relève les pages que tes lots partagent avec elle.
- Données fixes : R/maquette/maquette-et-cahier/en-cours/../donnees-fixes-des-images.md (cherche le chemin exact), qui ne reçoit que des lignes ajoutées à la fin.
- Porte des lots : R/etude-v/verif/porte-lot-v.py lit etude-v/plan.json ; ton plan.json suit le même format que celui du plan W (R/etude-w/plan.json), pour qu'une copie de la porte le lise.

## Ce qu'il faut produire

1. regles-proposees.md : chaque ligne à ajouter aux règles, son fichier et sa place (après quelle ligne), sa source (décision de l'éditeur du JJ/MM/2026, ou « décision de Claude, option recommandée, 19/12/2026, QMnnn »), et chaque ligne actuelle qu'elle remplace (numéro et début du texte). On n'écrit jamais par-dessus une ligne : une ligne nouvelle dit ce qu'elle remplace. Chaque fichier de règles reste sous 40 000 caractères (wc -m) : si abonnements.md les dépasse, propose un fichier « abonnements-formules.md » avec son en-tête paths et sa ligne du tableau de CLAUDE.md. Une règle s'écrit courte et claire, en français simple, sans la discussion.
2. fonctions-quatre-formules.md : les 185 fonctions de etude-formules.md § 10, et celles qu'ajoute la page, chacune avec sa formule (Simple, Essentielle, Étendue, Complète, ou toutes), d'après les listes de la page ; chaque écart avec § 10 dit pourquoi.
3. Le plan des écrans d'abonnement (plan.json, plan.md), qui remplace W4 et W5 : lots AB1, AB2…, 35 pages au plus chacun, au format de R/etude-w/plan.json. Chaque page qui montre une formule, un prix, une limite, un nombre de factures, une option, le paiement à l'année, une facture de PILIQI, un e-mail d'abonnement, l'abonnement d'une société dans l'espace de l'éditeur, le choix de la formule aux premières étapes, la page « Abonnement » de la société, la résiliation, le changement de formule, les conditions générales (N11), et le site public (SP1, section « Abonnements » ; SP8, qui devient la page de l'éditeur, adaptée seulement au gabarit actuel du site public si les deux diffèrent). Chaque changement « avant → après », avec ses règles et la ligne de bande à ajouter ; les écrans nouveaux (options, paiement à l'année, monter et baisser en cours d'année) avec leur contenu. Les exemples (SAS Mobile Express et ses établissements, les autres sociétés des données fixes, les cabinets) prennent chacun une formule, des options et un paiement cohérents, et leurs montants se calculent exactement (centimes, TVA de PILIQI à 20 % sauf territoire, 15 % de moins à l'année) ; les lignes de données fixes à ajouter sont dans donnees-fixes-proposees.md.
4. questions.txt : chaque point « à trancher », « à confirmer » ou « proposé » de la page, et chaque point qu'aucune règle ni la page ne tranche (dont : avoirs et factures d'acompte comptés ou non ; « Sans comptable » et abonnements.md l. 42, qui disait que la formule ne change jamais ce que lit le cabinet ; relances dans chaque formule ; le cabinet d'expertise comptable et sa propre formule, sa ligne « Espace du cabinet » ; un client invité par son cabinet dans une formule sans « Votre comptable » ; ce qui se cache quand on baisse ; les douze mois de prix gardés, l. 36 ; une société de plusieurs territoires), numérotées à partir de QM155, chacune avec ta recommandation en option a et pourquoi.
5. Le droit : pour chaque point qui le touche (paiement d'avance à l'année et non remboursé entre professionnels, conditions générales acceptées avant le paiement, prix affichés hors taxes à des professionnels, facture de PILIQI et sa TVA, changement de prix), lis le texte en vigueur sur Légifrance, le BOFiP ou impots.gouv.fr et cite-le. N'envoie rien à aucun site : ni compte, ni formulaire, ni demande, ni rien sur PILIQI, son éditeur ou ce projet.

## Interdits

- Ne touche pas à la maquette (R/maquette) : la passe C l'applique en ce moment. Lis-la seulement.
- Ne touche ni aux règles, ni à CLAUDE.md, ni à .claude/ : tu proposes, Claude écrit.
- Aucun commit, aucun git add.
- Python toujours avec python3 -I.
- Ne change pas les lots W1, W1b, W2, W3, W6 ni le plan des caisses.

## Compte rendu

Court : ce que tu as produit (chemins), le nombre de lignes de règles proposées par fichier et la taille de chaque fichier après, le nombre de lots, de pages changées et de pages nouvelles, les questions (numéro, sujet, option a en une ligne), les pages partagées avec les lots K et W, et tes doutes.
