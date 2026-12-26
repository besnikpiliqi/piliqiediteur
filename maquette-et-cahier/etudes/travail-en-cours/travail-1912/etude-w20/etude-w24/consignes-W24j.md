# Lot W24j : Juridique : « Vie sociale » à côté de la fiche juridique

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24j`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 8. Ce lot ne crée aucune page : il corrige en place les 9 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `missions-du-cabinet.md` l. 32 à l. 36, `equipe-du-cabinet.md` l. 25, `cabinet-hors-des-etablissements.md` l. 22, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `marc`, route `{ v: 'dos', d: '0427', t: 'juridique' }`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24j/modele-*.png` et `.html`. Scripts dans `W/travail/W24j/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord, regarde sa capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-juridique.png`.

## Ce qui change : Juridique (plan, partie 8)

Modèle : compte `marc`, `{ v: 'dos', d: '0427', t: 'juridique' }` ; captures `modeles/dos-juridique.png`, `mont/dos-juridique.png`.

**Revient du modèle**
- La grille à deux colonnes : « Vie sociale » (tableau et ses quatre boutons) | la fiche juridique en lignes clé / valeur (Forme, Dirigeant, Associés, SIREN, Clôture), suivie des réglages juridiques en cases.

**Reste de l'écran modernisé**
- Le titre « Associés et réglages juridiques », les associés (nom, titres, pourcentage), les gestes du rôle, les états (comptes à approuver, approuvés, délai passé), les formalités notées.

**Reste retiré ou changé par une règle**
- Associés et réglages juridiques (associé unique, dirigeant associé unique, délai des statuts, consultation écrite) (`missions-du-cabinet.md` l. 33).
- PILIQI ne tient pas les registres et ne fait signer aucun procès-verbal : la décision signée se dépose en PDF (l. 34).
- Les formalités se font sur le guichet unique, hors de PILIQI, et se notent (l. 36).
- Pas de « Résultat provisoire » ni de chiffre clé : ni chiffres clés pour le cabinet (`cabinet-hors-des-etablissements.md` l. 22), et le juriste n'ouvre que le juridique (`equipe-du-cabinet.md` l. 25).

## Points de ce lot

- La fiche juridique ne prend que les lignes du modèle dont la page a déjà la donnée ; « Résultat provisoire » ne s’ajoute pas.
- Fenêtres 5 à 9 : le fond garde exactement les blocs qu’il montre ; seules leur place dans la grille et leur allure suivent la page refaite du même dossier.

## La liste fermée (9 pages, chemins sous `EC`)

1. `images-module-18/R18.3-juridique-comptes-approuves.html` · page principale · Atelier Morel.
2. `images-module-18/R18.3-juridique-comptes-a-approuver.html` · page principale · Mobile Express, Marc L.
3. `images-module-18/R18.3-juridique-associe-unique-dirigeant.html` · page principale · Troc Multimédia.
4. `images-module-18/R18.3-juridique-delai-passe.html` · page principale · Maison Ferrand, sans signataire ; la colonne de droite seulement si la page a la fiche.
5. `images-module-18/R18.3-juridique-fenetre-formalite.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Noter une formalité » ; fond comme 1.
6. `images-module-18/R18.3-juridique-fenetre-programmer.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Programmer l'approbation » ; fond comme 2.
7. `images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html` · page de fond (fenêtre ou menu sur la vue) · aperçu ; fond comme 2.
8. `images-module-18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution.html` · page de fond (fenêtre ou menu sur la vue) · fond comme 3.
9. `images-module-18/N18.3-cabinet-noter-le-paiement-et-la-2777.html` · page de fond (fenêtre ou menu sur la vue) · fond comme 3.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier ». Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page refaite dans ce lot qui montre le même dossier (1 Atelier Morel, 2 Mobile Express, 3 Troc Multimédia). N’ajoute au fond aucun bloc qu’il n’avait pas.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24j/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24j/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page refaite dans ce lot qui montre le même dossier (1 Atelier Morel, 2 Mobile Express, 3 Troc Multimédia) ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24j <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24j/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24j.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24j · Juridique : « Vie sociale » à côté de la fiche juridique » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24j-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
