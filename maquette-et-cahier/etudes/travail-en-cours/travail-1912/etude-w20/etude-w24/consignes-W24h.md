# Lot W24h : Paie et DSN : les états de la page à la disposition du modèle

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24h`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 7. Ce lot ne crée aucune page : il corrige en place les 13 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `missions-du-cabinet.md` l. 15 à l. 31, `equipe-du-cabinet.md` l. 25, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `claire`, route `{ v: 'dos', d: '0427', t: 'paie' }`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24h/modele-*.png` et `.html`. Scripts dans `W/travail/W24h/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord, regarde sa capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-paie.png`.

## Ce qui change : Paie et DSN (plan, partie 7)

Modèle : compte `claire`, `{ v: 'dos', d: '0427', t: 'paie' }` ; captures `modeles/dos-paie.png`, `mont/dos-paie.png`.

**Revient du modèle**
- Les quatre tuiles en tête (rangée `.tiles`).
- La grille à deux colonnes : carte « DSN de novembre · échéance le 15/12 » | carte « Décembre 2027 : variables ».
- Dans la carte DSN, la frise de trois étapes du modèle, adaptée aux états de la règle : « Pièces de paie déposées le 26/11 » → « À déposer avant le 15/12 » → « Déposée (notée) » (ou « Rejetée »).
- Le tableau des pièces de paie du mois dans l'allure du modèle (carte pleine largeur).

**Reste de l'écran modernisé**
- La carte « À faire », « DSN des mois passés », « Saisir l'écriture de paie », « Ouvrir » par salarié, les établissements employeurs (une paire de cartes DSN | variables par établissement), les gestes de chaque rôle.

**Reste retiré ou changé par une règle**
- PILIQI ne calcule aucun bulletin : « Bulletins » devient « Pièces de paie » (`missions-du-cabinet.md` l. 19).
- Les variables se demandent et se reçoivent par un échange « Paie » (l. 23).
- États d'une DSN : à déposer, déposée, rejetée ; PILIQI ne paie rien ; aucune DSN ne part de PILIQI tant que l'éditeur n'a pas choisi le canal (l. 28, l. 30, l. 31).
- Le propriétaire sans rôle de paie ne lit que les totaux du mois et l'état des DSN (`missions-du-cabinet.md` l. 15 ; `equipe-du-cabinet.md` l. 25).

## Points de ce lot

- « Bulletins » ne revient pas : PILIQI ne calcule aucun bulletin ; le tableau du modèle porte les « Pièces de paie » de la page.
- Pages 6 et 7 : une grille DSN | variables par établissement employeur, dans l’ordre de la page.
- Pages 10 et 11 : `cp` de la page 1 refaite, puis leurs quatre images recapturées.
- Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté.

## La liste fermée (13 pages, chemins sous `EC`)

1. `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html` · page principale · Atelier Morel, état de référence.
2. `images-module-18/R18.2-paie-et-dsn-dsn-deposee.html` · page principale · frise à la 3e étape, « variables reçues ».
3. `images-module-18/R18.2-paie-et-dsn-dsn-rejetee.html` · page principale · frise « Rejetée », motif.
4. `images-module-18/R18.2-paie-et-dsn-aucune-paie.html` · page principale · Vincennes, DSN « néant » : tuiles à zéro du mois si la page n'en a pas d'autres, carte DSN seule.
5. `images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html` · page principale · Mobile Express, totaux et états seulement : tuiles « Brut », « Salariés », puis les cartes DSN par établissement ; pas de tableau des pièces.
6. `images-module-18/R18.2-paie-et-dsn-etablissements-employeurs.html` · page principale · Mobile Express, trois établissements : tuiles, « À faire », puis une grille DSN | variables par établissement.
7. `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie.html` · page principale · même dossier, comme 6.
8. `images-module-18/N18.2-dsn-teletransmise-piliqi-option-question-q18-2.html` · page principale · Troc Multimédia, option de Q18.2 : frise « Télétransmise ».
9. `images-module-18/Q18.2-dsn-qui-depose-option-a.html` · page principale · page de la question Q18.2, option a : même façon.
10. `images-module-26b/F14.11a-R18.2-paie-et-dsn-dsn-a-deposer.html` · copie de `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html`
11. `images-module-26b/F18.19-R18.2-paie-et-dsn-dsn-a-deposer.html` · copie de `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html`
12. `images-module-18/R18.2-paie-et-dsn-depot-remplace.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Déposer les pièces de paie » sur 1 ; fond comme 1.
13. `images-module-18/N18.2-apercu-compte-rendu-dsn-pdf.html` · page de fond (fenêtre ou menu sur la vue) · aperçu du compte rendu sur 1 ; fond comme 1.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier ». Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R18.2-paie-et-dsn-dsn-a-deposer` refaite dans ce lot. N’ajoute au fond aucun bloc qu’il n’avait pas.

- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/W24h/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24h/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24h/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R18.2-paie-et-dsn-dsn-a-deposer refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24h <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24h/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24h.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24h · Paie et DSN : les états de la page à la disposition du modèle » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24h-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
