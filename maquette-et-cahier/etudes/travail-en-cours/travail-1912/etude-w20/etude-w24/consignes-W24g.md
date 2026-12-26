# Lot W24g : Mission, Conseil et IS : les grilles à deux colonnes du modèle

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24g`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 5 et la partie 6. Ce lot ne crée aucune page : il corrige en place les 15 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `equipe-du-cabinet.md` l. 45 et l. 67, `production-comptable-du-cabinet.md` l. 28, `missions-du-cabinet.md` l. 43 à l. 48, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `paul`, routes `{ v: 'dos', d: '0427', t: 'mission' }` et `{ v: 'dos', d: '0427', t: 'conseil' }`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24g/modele-*.png` et `.html`. Scripts dans `W/travail/W24g/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : aucune page n’est encore refaite pour ces vues : les pages 1 (Mission) et 7 (Conseil et IS) deviennent les exemples ; fais-les d’abord, regarde leur capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-mission.png` et `dos-conseil.png`.

## Ce qui change : Mission (plan, partie 5)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'mission' }` ; captures `modeles/dos-mission.png`, `mont/dos-mission.png`.

**Revient du modèle**
- La grille à deux colonnes : à gauche « Lettre de mission » puis « Lettre de mission 2028 » avec ses deux lignes de signature « Cabinet » et « Client » et leur état, et la note bleue ; à droite « Temps passé en 2027 » avec le grand chiffre, « sur 142 h budgétées » et la barre, puis « Honoraires facturés » en tableau.

**Reste de l'écran modernisé**
- Le choix de l'exercice, la ligne du mandat, le temps par mission, par mois et par membre (pour les rôles qui le lisent), le tableau complet des honoraires, l'alerte de dépassement, « Télécharger le PDF ».

**Reste retiré ou changé par une règle**
- « Interne au cabinet » devient : le client lit le temps passé en total par mission et par mois, face au budget, jamais par membre ni par jour (`equipe-du-cabinet.md` l. 45).
- Les honoraires viennent de la lettre de mission signée et se facturent dans l'établissement de facturation du dossier (`production-comptable-du-cabinet.md` l. 28) ; numéros de factures de la série de cet établissement.
- La lettre de mission au modèle du cabinet, signée des deux côtés (`equipe-du-cabinet.md` l. 67).

## Ce qui change : Conseil et IS (plan, partie 6)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'conseil' }` ; captures `modeles/dos-conseil.png`, `mont/dos-conseil.png`.

**Revient du modèle**
- La grille à deux colonnes : « Estimation de l'impôt sur les sociétés 2027 » à gauche, « Notes de conseil » à droite, à la place des « Pistes pour 2028 » du modèle (liste et note gardées dans leur allure).
- « Historique des estimations » en dessous, pleine largeur, en carte du modèle.

**Reste de l'écran modernisé**
- La ligne du rôle, les états (préparée, remise, dispense du 4e acompte), les cases du taux réduit, les gestes.

**Reste retiré ou changé par une règle**
- L'estimation est un travail du comptable, jamais un calcul de PILIQI ; taux réduit à trois cases (`missions-du-cabinet.md` l. 43).
- « Remettre au client » ; une estimation remise ne change plus, une nouvelle la remplace, l'ancienne reste lisible (l. 45).
- « Notes de conseil » (l. 48).

## Points de ce lot

- Une colonne du modèle que la page n’a pas pour ce rôle (par exemple « Honoraires facturés » pour une collaboratrice qui ne lit que son temps) ne s’ajoute pas : la grille garde ce que la page montre.
- Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté.

## La liste fermée (15 pages, chemins sous `EC`)

1. `images-module-17/R17.4-mission-chef-de-mission.html` · page principale · Paul R.
2. `images-module-17/R17.4-mission-collaboratrice-son-temps.html` · page principale · Inès B., son temps seulement ; pas de colonne de droite « Honoraires » si la page ne l'a pas.
3. `images-module-17/R17.4-mission-lettre-non-signee.html` · page principale · Mobile Express, lettre 2027 signée par le cabinet seulement : ligne « Client » à signer.
4. `images-module-17/R17.4-mission-signataire-lettre-a-signer.html` · page principale · Claire D., signataire, lettre à signer.
5. `images-module-17/R17.4-mission-signee-hors-de-piliqi.html` · page principale · Dr A. K., dossier non lié, lettre signée hors de PILIQI.
6. `images-module-17/R17.4-mission-temps-au-dela-du-budget.html` · page principale · 148,5 h sur 142 h : barre pleine, alerte.
7. `images-module-18/R18.1-conseil-et-is-estimation-preparee.html` · page principale
8. `images-module-18/R18.1-conseil-et-is-estimation-remise.html` · page principale
9. `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte.html` · page principale · Lebrun Mobile.
10. `images-module-18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees.html` · page principale
11. `images-module-18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice.html` · page principale
12. `images-module-18/R18.1-conseil-et-is-dossier-non-lie.html` · page principale · Boulangerie des Quais.
13. `images-module-18/R18.1-onglets-societe-suspendue.html` · page principale · Hôtel des Tilleuls, bandeau de la société suspendue au-dessus de la grille.
14. `images-module-18/N18.1-notes-conseil-cours-modification.html` · page principale · la carte « Notes de conseil » en modification, dans la colonne de droite.
15. `images-module-18/N18.1-notes-conseil-cours-modification-apres.html` · page principale · après l'enregistrement.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier ». Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24g/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24g/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page refaite du même dossier ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24g <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24g/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24g.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24g · Mission, Conseil et IS : les grilles à deux colonnes du modèle » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24g-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
