# Lot W24e : TVA du dossier : dossier non lié, liens réduits et blocs de la TVA

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24e`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 3. Ce lot ne crée aucune page : il corrige en place les 12 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `declaration-de-tva.md` l. 21 à l. 45 et l. 55, `equipe-du-cabinet.md` l. 72, `cabinet-hors-des-etablissements.md` l. 22, la dernière ligne de `ecrans.md`. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `paul`, route `{ v: 'dos', d: '0427', t: 'tva' }` (et `d: '0633'`) ; page de la société : compte `shaddad`, route `{ v: 'fin', t: 'tva' }`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24e/modele-*.png` et `.html`. Scripts dans `W/travail/W24e/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : `EC/images-module-17/R17.1-tva-a-preparer.html`, refaite en W23c (captures du modèle `W/travail/W23c/modele-tva-cabinet.png`, `modele-tva-cabinet-0633.png`).

## Ce qui change : TVA du dossier (plan, partie 3)

Modèle : compte `paul`, `{ v: 'dos', d: '0427', t: 'tva' }` (et `d: '0633'`), page de la société `shaddad`, `{ v: 'fin', t: 'tva' }` ; captures `W/travail/W23c/modele-tva-cabinet.png`, `modele-tva-cabinet-0633.png`, `modele-tva-societe.png`. Page d'essai refaite : `EC/images-module-17/R17.1-tva-a-preparer.html` (lot W23c), qui sert d'exemple.

**Revient du modèle**
- Le bandeau du crédit en tête quand il y en a un ; le titre « TVA de [période] · CA3 » avec le grand montant à droite (`ph2` et `big-amt`).
- Quatre tuiles : « TVA de la période », « Estimation avec les charges à valider », « État », « Échéance ».
- La frise des six étapes du circuit (`ol.steps`), l'étape en cours marquée.
- L'alerte des charges à valider, la rangée de boutons.
- La grille « Déclaration CA3 » (tableau des lignes, libellés qui expliquent) | colonne « Comment ce montant est calculé », « Règles appliquées » en liste.
- La carte « Le crédit de TVA de la société » ; le tableau « Déclarations de TVA 2027 » avec sa colonne « État ».

**Reste de l'écran modernisé**
- La ligne du rôle, les gestes du cabinet selon le rôle (« Préparer la déclaration », « Envoyer pour accord », « Relancer le client », « Télétransmettre », « Noter le dépôt »), les mentions de chaque état (préparée, envoyée, accord donné, télétransmise, rejetée, remplacée, rectificative), « Historique des dépôts de la période ».
- « vers le JJ » pour l'échéance (`declaration-de-tva.md` l. 34).

**Reste retiré ou changé par une règle**
- Le comptable ne voit la TVA de la société que si son lien ouvre tous les établissements et la case des charges ; sinon l'onglet dit seulement la phrase de la règle, sans CA3 (`declaration-de-tva.md` l. 23 et l. 32).
- Rejet, remplacement, rectificative complète (`declaration-de-tva.md` l. 40 à l. 42).
- Société suspendue : aucune CA3 ne se prépare plus dans PILIQI ; la page, en lecture, dit que la société déclare elle-même hors de PILIQI (`declaration-de-tva.md` l. 55).
- Lien terminé : le dossier reste au cabinet en lecture, sans accès aux pièces ni aux partages (`equipe-du-cabinet.md` l. 72).
- Ni chiffres clés ni graphiques du client (`cabinet-hors-des-etablissements.md` l. 22).

## Points de ce lot

- Pages 4, 5 et 7 : une règle réduit la page (lien partiel, lien terminé, société suspendue) ; seuls reviennent la carte et l’allure du modèle autour de ce que la page montre ; aucune tuile, frise ni bouton que la règle retire.
- Pages 9 à 12 : la page ne montre qu’un ou deux blocs de l’onglet ; chaque bloc passe dans une carte du modèle (`section.card`, titre `h2`, tableau à l’allure du modèle), sans redessiner le reste de l’onglet ni ajouter de chiffre de la CA3 (question 5 de `W/etude-w24/questions.md`, option a, en attendant la réponse de l’éditeur).
- Page 6 : `cp` de la page 5 refaite, puis ses quatre images recapturées.
- Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté.

## La liste fermée (12 pages, chemins sous `EC`)

1. `images-module-17/R17.1-tva-dossier-non-lie.html` · page principale · Boulangerie des Quais, dossier non lié : circuit réduit à ce qui se note.
2. `images-module-17/R17.1-tva-noter-le-depot.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Noter le dépôt de la CA3 » sur 1 ; fond comme 1.
3. `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html` · page principale · après la note du dépôt.
4. `images-module-17/R17.1-tva-lien-partiel.html` · page principale · Lebrun Mobile, lien partiel : titre de la vue, puis seulement la phrase de la règle (l. 23 et l. 32) dans une carte du modèle ; pas de tuiles ni de frise.
5. `images-module-17/R17.1-tva-lien-termine.html` · page principale · Café Rivoli, lien terminé : bandeau, lecture seule, pas de CA3 à préparer ; tableau de l'année gardé.
6. `images-module-26b/F26.22-R17.1-tva-lien-termine.html` · copie de `images-module-17/R17.1-tva-lien-termine.html`
7. `images-module-17/R17.1-tva-societe-suspendue.html` · page principale · Hôtel des Tilleuls : bandeau, phrase de la règle (l. 55), pas de frise ni de bouton ; tableau de l'année gardé.
8. `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html` · page principale · Troc Multimédia, 4e trimestre : disposition complète, puis les blocs « TVA sur la marge », « Ventes dans l'Union », « E-reporting du mois », chacun dans une carte du modèle.
9. `images-module-14/N14.4-tva-sur-la-marge-cabinet.html` · page principale · la page ne montre qu'un bloc de l'onglet ; le bloc passe dans une carte du modèle (voir la question 5).
10. `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html` · page principale · même façon, deux blocs.
11. `images-module-14/N14.4-lien-sans-tous-les-etablissements.html` · page principale · Mobile Express, lien sur 2 des 3 établissements : la phrase de la règle (l. 23) et le bloc qu'elle laisse, en cartes du modèle.
12. `images-module-14/N14.5-guichet-unique-oss-cabinet.html` · page principale · blocs « Ventes dans l'Union », « Guichet unique (OSS) », « E-reporting du mois » en cartes du modèle.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier ». Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R17.1-tva-dossier-non-lie` refaite dans ce lot. N’ajoute au fond aucun bloc qu’il n’avait pas.

- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/W24e/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24e/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24e/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (declaration-de-tva.md l. 22).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R17.1-tva-dossier-non-lie refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (declaration-de-tva.md l. 22).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24e <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24e/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24e.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24e · TVA du dossier : dossier non lié, liens réduits et blocs de la TVA » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24e-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
