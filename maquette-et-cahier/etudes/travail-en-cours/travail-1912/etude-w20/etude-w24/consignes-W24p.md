# Lot W24p : Journal des dossiers et fenêtre « Nouveau dossier », à la disposition du modèle

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24p`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 12 et la partie 13. Ce lot ne crée aucune page : il corrige en place les 8 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `equipe-du-cabinet.md` l. 53 et l. 63, `isolation-et-lectures.md` l. 83, `production-comptable-du-cabinet.md` l. 28, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `claire`, route `{ v: 'audit' }` (écran 221) ; fenêtre « Nouveau client » de l’écran 213 : route `{ v: 'c', t: 'clients' }`, bouton « Nouveau client » ; captures du relevé `W/travail/audit-modeles/modeles/journal-dossiers-221.png`, `fenetre-nouveau-client.png`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24p/modele-*.png` et `.html`. Scripts dans `W/travail/W24p/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : aucune page n’est encore refaite pour ces vues : les pages 1 et 7 deviennent les exemples ; fais-les d’abord.

## Ce qui change : Journal des dossiers (plan, partie 12)

Modèle : écran 221, compte `claire`, `{ v: 'audit' }` ; captures `modeles/journal-dossiers-221.png`, `mont/journal-dossiers-221.png`.

**Revient du modèle**
- La liste « Dernières actions » en phrases : avatar, phrase (« Inès B. a validé… »), pastille du dossier, date et heure, lignes fines.

**Reste de l'écran modernisé**
- Les filtres « Du / au », « Dossier », « Membre », « Nature » ; la phrase de la période vide.

**Reste retiré ou changé par une règle**
- Le journal réunit, pour chaque membre, les seuls dossiers où il a un rôle ; période bornée, filtre par dossier, 50 lignes par page (`equipe-du-cabinet.md` l. 53).

## Ce qui change : Fenêtre « Nouveau dossier » (plan, partie 13)

Modèle : fenêtre « Nouveau client » de l'écran 213, compte `claire`, `{ v: 'c', t: 'clients' }`, bouton « Nouveau client » ; capture `modeles/fenetre-nouveau-client.png`.

**Revient du modèle**
- Les deux étapes du modèle en tête de la fenêtre (étape 1 la société, étape 2 la mission), et le panneau « Ce que PILIQI paramètre seul ».

**Reste de l'écran modernisé**
- Les champs de la page (dénomination, SIREN, forme, fin d'exercice, régimes…), « Créer le dossier », « Annuler ».

**Reste retiré ou changé par une règle**
- Aucune recherche parmi les sociétés inscrites sur PILIQI : le cabinet qui crée un dossier ne lit aucune inscription (`isolation-et-lectures.md` l. 83) ; voir la question 1.
- Le choix de l'« Établissement de facturation » du dossier, par le propriétaire (`equipe-du-cabinet.md` l. 63).
- Pas d'honoraires dans la fenêtre : ils viennent de la lettre de mission (`production-comptable-du-cabinet.md` l. 28).

## Points de ce lot

- Page 7 : c’est la fenêtre qui change, pas son fond : les deux étapes du modèle en tête, le panneau « Ce que PILIQI paramètre seul », les champs de la page, le choix de l’« Établissement de facturation » s’il n’y est pas encore (equipe-du-cabinet.md l. 63) ; aucune recherche parmi les sociétés inscrites (isolation-et-lectures.md l. 83 ; question 1 de `W/etude-w24/questions.md`, option a) ; pas d’honoraires (production-comptable-du-cabinet.md l. 28).
- Pages 3 et 8 : `cp` de leur source refaite, puis leurs quatre images recapturées.

## La liste fermée (8 pages, chemins sous `EC`)

1. `images-module-16/R16.7-journal-des-dossiers-proprietaire.html` · page principale
2. `images-module-16/R16.7-journal-des-dossiers-membre.html` · page principale
3. `images-module-26b/F26.22-R16.7-journal-des-dossiers-membre.html` · copie de `images-module-16/R16.7-journal-des-dossiers-membre.html`
4. `images-module-16/R16.7-journal-des-dossiers-periode-vide.html` · page principale · liste vide du modèle, phrase gardée.
5. `images-module-16/N16.1-journal-dossiers-vu-ib-ines-b.html` · page principale · Inès B.
6. `images-module-16/N16.3-journal-dossiers-vu-sv-sarah-v.html` · page principale · Sarah V.
7. `images-module-13/R13.3-nouveau-dossier.html` · fenêtre redessinée, fond inchangé · fenêtre ; le fond (liste des dossiers) ne change pas.
8. `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` · copie de `images-module-13/R13.3-nouveau-dossier.html`

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, journal : tout ce qui vient avant la liste des actions (titre et filtres « Du / au », « Dossier », « Membre », « Nature » compris) ; fenêtre « Nouveau dossier » : tout ce qui n’est pas la fenêtre (le fond ne change pas). Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/W24p/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.

- **Fenêtre redessinée** : le fond derrière la fenêtre ne change pas ; seule la fenêtre prend la disposition du modèle, avec tout ce qu’elle montrait et ce que les règles y changent.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24p/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24p/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page refaite du même dossier ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24p <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24p/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24p.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24p · Journal des dossiers et fenêtre « Nouveau dossier », à la disposition du modèle » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24p-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
