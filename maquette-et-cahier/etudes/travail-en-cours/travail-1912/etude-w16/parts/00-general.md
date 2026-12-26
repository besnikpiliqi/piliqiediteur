# Consignes de dessin des lots W16 (W16a à W16h)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon l'étude W16 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w16/classement.json`). Chaque dessinateur a un lot W16. Ne touche à aucune page d'un autre lot : deux lots n'ont aucune page ni aucune galerie en commun.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures et le script des copies nommés plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## État de départ

- L'appelant a fait le commit de W15 : `72467841` (« Lot W15 : 30 écrans qui manquaient pour le code »). La base de W16 est `HEAD` au moment où tu commences : ce commit, ou celui que l'appelant ferait encore avant W16. Le dossier de travail est propre, hors trois dossiers non suivis : `maquette-et-cahier/en-cours/essai-factures-recues/`, que la porte ignore, et, hors de EC, `maquette-et-cahier/etudes/travail-en-cours/` et `maquette-et-cahier/maquette/outils/__pycache__/`, que la porte dit en avertissement. Tu n'y touches pas.
- W16 change des pages de départ de W15 (R17.1, N17.4, N17.8, N11.7, N11.9, E5.12, E6.11, E9.8, N20.4, E13.2, E24.5, R13.3…) et trois pages que W15 a dessinées (`images-module-17/R17.1-tva-relance-envoyee.html`, `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html`, `images-module-15/R15.1-echanges-question-close-et-fil-clos.html`) : une porte W15 relancée après W16 dirait des problèmes. Elle ne se relance plus.
- Avant de lancer un dessinateur, l'appelant, sans aucun changement en cours dans EC :
  - lance une fois `python3 -I tout.py --date base-W16` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/` : sans `controles/resultats/base-W16`, la porte dit un problème ;
  - relance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/plan_depuis_consignes.py --base HEAD` : il relit chaque texte d'avant dans les pages du commit ; il doit dire 0 problème et 0 texte non lu. La porte refuse un plan dont le hachage n'est plus celui des consignes.

## Ce qui guide la correction (décisions de l'éditeur du 13/12/2026 et du 19/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste ; ne se corrige dans la maquette que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran (nouveau-piliqi.md l. 36). Quand une image et une règle diffèrent, la règle l'emporte.
- Un écran venu de la maquette unique se garde tel quel ; sa correction se fait sur sa page à part de `images-module-1d/` (ecrans.md l. 17). Une page dessinée par Claude (pages N, F, C, R, X, SP, pages des dossiers `images-module-1c/` et `images-module-1d/`, écrans de l'espace du cabinet) se corrige à sa place.
- Test qui les sépare (celui des plans V, W et W15, `etude-w16/outils-etude/facon.py`), dans cet ordre : une page `depart-*` ne change jamais ; une copie identique (`controles/pages-suivies.json`, `groupes_de_copies`) change comme sa source, dans le même lot ; `index.html` est une galerie ; une page de `images-module-1d/` est une page à part (part) ; une page de `images-module-1c/` est de Claude ; un écran de la maquette unique (nom qui commence par « E » et un chiffre, ou dossier `images-module-1`, `-2`, `-2b`, `-2c`, `-2d`, `images-remises-p1-p2`), hors espace du cabinet, se corrige sur sa page à part `images-module-1d/<dossier>-<nom>` ; un écran de l'espace du cabinet se corrige à sa place (cabinet) ; toute autre page est de Claude.
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Les données d'exemple ne s'accordent pas d'une page à l'autre ; sur un même écran, elles restent justes entre elles.

## Façons

- **claude**, **cabinet** et **part** : la page se corrige à sa place, comme le disent ses changements ; quatre images recapturées.
- **part, images gardées** : seul un attribut change (le lien d'« En savoir plus ») ; rien de visible ne change : les quatre images se gardent, sans capture.
- **bande seule** : rien ne change à l'écran ; seule la bande reçoit ses lignes ; les quatre images se gardent, sans capture ; la porte vérifie que l'écran est celui de la base.
- **copie de `<source>`** : ne se corrige jamais à la main. Quand toutes les sources du lot sont finies, lance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/copies_w16.py <lot> --essai`, puis la même commande sans `--essai` : chaque copie prend le HTML de sa source ; sa bande garde ses lignes de la base, puis reçoit les lignes nouvelles de sa source ; son titre et sa description restent les siens. Quatre images (sauf une copie d'une page en bande seule).
- **nouveau** (W16h) : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné. La page de départ ne change pas. Quatre images.
- **ajout-a-part** (W16h) : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné, la ligne « Repris » en dernier. Une fenêtre entière ne se cerne pas du cadre « Ajout ». La page de départ ne change pas. Quatre images.
- **galerie** (W16h) : l'`index.html` de la partie se change à sa place : chapeau et cartes. Ni image, ni bande.

## Changements à l'écran

Chaque changement est une ligne de la liste « Écran ». La porte vérifie chacun, hors de `<aside class="annotation">`, sur chaque page de la section qui le porte dans la base :
- `« a » → « b »` : le texte visible « a » part de l'écran, toutes ses occurrences, et « b » y est, tel quel (balises ôtées, espaces normalisés, apostrophe `’`). Sur une section de plusieurs pages, un changement ne vise que les pages qui portent « a ».
- `Retiré : « a »` : le texte visible « a » part de l'écran (plusieurs textes se séparent par « ; »).
- `Ajout : « b »` : le texte visible « b » est à l'écran de chaque page de la section.
- ``HTML : `a` → `b` `` : le morceau de HTML `a` part de la page (hors bande) et `b` y est, octet pour octet.
- ``HTML retiré : `a` `` et ``HTML ajout : `b` `` : le morceau de HTML part de la page, ou y est.
- `Consigne : …` : ce que tu fais sans que la porte le vérifie ; regarde la capture.

Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`, et chaque texte se recopie tel quel depuis ces consignes.

## Bande

- L'écran change, la bande d'avant jamais (claude, cabinet, part, bande seule) : chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre. Les lignes nouvelles s'ajoutent à la fin, dans l'ordre donné, telles quelles.
- Une ligne de bande s'écrit `<li><b>Changé</b> · …</li>` (ou `<b>Retiré</b>`, `<b>Ajout</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne d'une page nouvelle, qui porte sa marque.
- Sur une section de plusieurs pages, les lignes de bande données vont sur chaque page de la section, dans l'ordre des sections du lot.
- **Marques** : si une page nouvelle n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
- **Fenêtre recopiée** : quand une consigne dit de recopier la fenêtre d'une autre page, recopie aussi, avant `</style>`, chaque règle CSS de cette fenêtre qui manque à ta page (la porte ne le vérifie pas : regarde la capture).

## Ordre de travail dans ton lot

1. Pages claude, cabinet, part et bande seule : leurs changements à l'écran, puis leurs lignes de bande.
2. Pages nouvelles (W16h) : depuis leur page de départ, telle qu'elle est dans la base.
3. Copies : `copies_w16.py`, comme plus haut.
4. Captures de chaque écran changé ou nouveau, copies comprises ; une page « bande seule » ou « images gardées » ne se recapture pas.
5. LISEZMOI.
6. Porte, puis corrige jusqu'à 0 problème.

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W16a`… à la place de `W1`….

- Quatre images par page changée ou nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le dossier peut être `site-public` (W16h). Les pages de `images-module-1d/` et `images-module-1c/` se capturent dans leur dossier, comme les autres.
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, copies, pages en bande seule et galerie comprises. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Quand tout est fait, lance la porte, en une seule commande, avec ton lot (W16a à W16h) à la place de `<lot>`. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w16/verif/porte-lot-w16.py <lot>`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) : un compte de contrôle plus haut qu'avant ; une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre ; des fichiers changés d'un autre lot W16. Dis-les dans le compte rendu.
- La sortie est aussi écrite dans `etude-w16/verif/o-porte-<lot>.txt`.

## Ton compte rendu

Court, en français : le résultat de la porte (problèmes et avertissements) ; les pages de ton lot ; ce que tu n'as pas pu faire, et pourquoi.

