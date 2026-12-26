# Lot W24n : Accueil du cabinet : le fond des bandeaux, du menu du compte et de la cloche

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24n`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 9. Ce lot ne crée aucune page : il corrige en place les 14 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `cabinets.md` l. 40, `tableau-de-bord.md` l. 32, `echanges-cabinet-client.md` l. 25, `demonstration.md` l. 18, `ecrans.md` l. 74, l. 79 et l. 100, `production-comptable-du-cabinet.md` l. 31, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `claire`, routes `{ v: 'c', t: 'dash' }` (écran 209) et `{ v: 'home' }` (écran 110) ; captures du relevé `W/travail/audit-modeles/modeles/accueil-c-209.png`, `accueil-portefeuille-110.png`, montage `W/travail/audit-modeles/mont/accueil-c-209.png`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24n/modele-*.png` et `.html`. Scripts dans `W/travail/W24n/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : `EC/images-module-13/R13.1-accueil-proprietaire.html`, refaite en W24k.

## Ce qui change : Accueil du cabinet (plan, partie 9)

Modèle : écran 209, compte `claire`, `{ v: 'c', t: 'dash' }`, et écran 110, `{ v: 'home' }` ; captures `modeles/accueil-c-209.png` et `accueil-portefeuille-110.png`, montage `mont/accueil-c-209.png`. La page fond 209 et 110 ; elle suit déjà 110 (tuiles, « À faire », « Échéances à venir », « Activité récente »).

**Revient du modèle**
- Le tableau de 209 pour la liste des dossiers : colonnes séparées, dans cet ordre : Dossier (code et nom), SIREN, État de la société, Fin d'exercice, Établissements (le nombre ouvert au lien), Factures à encaisser, Charges, Lié depuis, Mon rôle, Ouvrir. Aujourd'hui SIREN, établissements, fin d'exercice et date du lien sont tassés sous le nom. Les puces de filtre (Tous, Liés, Non liés, Invitations envoyées, Liens terminés) et le choix « Établissement de facturation » restent au-dessus. Le titre est la question 3.
- La carte « Vérification du cabinet » (phrase d'état et SIREN), au propriétaire, seulement tant que la vérification reste à finir (`cabinets.md` l. 40) : elle revient sur `R13.1-accueil-cabinet-non-actif` ; ailleurs, cabinet actif, le repère « Cabinet actif » reste seul.
- « Vos étapes » dépliée : la liste à cocher du modèle (rond vert coché, titre en lien, ligne de date dessous).

**Reste de l'écran modernisé**
- Les quatre tuiles, « Votre société », « À faire » et ses puces, « Mes signatures », « Échéances à venir », « Activité récente », « Cabinet actif », « Nouveau dossier », la ligne repliée « Vos étapes : les huit sont faites », les états du cabinet (non actif, suspendu, sans dossier, membre sans rôle).

**Reste retiré ou changé par une règle**
- « Ma démonstration » : retirée, la démonstration publique est la maquette (`demonstration.md` l. 18).
- « Bonjour Claire D. » et « Déconnexion » : un seul accueil (`cabinets.md` l. 40) ; « Déconnexion » est dans le menu du compte (`ecrans.md` l. 74 et l. 79).
- « Vos priorités » et « À traiter » : fondus dans l'« À faire » (`tableau-de-bord.md` l. 32 ; `echanges-cabinet-client.md` l. 25).
- « Mes dossiers » d'un membre : bornés aux dossiers où il a un rôle, son rôle sur chaque ligne (`cabinets.md` l. 40).
- Pas de montant de CFE dans les échéances (`production-comptable-du-cabinet.md` l. 31).

## Points de ce lot

- Attends la fin du lot W24k (`W/travail/w24k-a-commiter.txt` existe).
- Le fond garde exactement les blocs qu’il montre ; seul le tableau des dossiers suit `R13.1-accueil-proprietaire` refaite. Le bandeau, le menu ou la carte de la cloche ne changent pas.
- Le tableau des dossiers a dix colonnes : il défile en lui-même dans sa carte (`overflow-x:auto` sur sa boîte, comme le `.tw` du modèle) ; à 390, la page ne défile jamais de côté. Garde le titre de la page (« Vos dossiers » pour le propriétaire, « Mes dossiers » pour un membre) tant que l’éditeur n’a pas répondu à la question 3 de `W/etude-w24/questions.md`.
- Pages 2, 4, 6, 8, 10, 12 et 14 : `cp` de leur source refaite, puis leurs quatre images recapturées.

## La liste fermée (14 pages, chemins sous `EC`)

1. `images-module-26/N26.2-maintenance-bandeau-cabinet.html` · page de fond (fenêtre ou menu sur la vue) · et 2. sa copie `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html`
2. `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` · copie de `images-module-26/N26.2-maintenance-bandeau-cabinet.html`
3. `images-module-26/N26.3-trop-de-demandes-cabinet.html` · page de fond (fenêtre ou menu sur la vue) · et 4. sa copie 1d
4. `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` · copie de `images-module-26/N26.3-trop-de-demandes-cabinet.html`
5. `images-module-26/N26.4-connexion-cabinet-perdue.html` · page de fond (fenêtre ou menu sur la vue) · et 6. sa copie 1d
6. `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` · copie de `images-module-26/N26.4-connexion-cabinet-perdue.html`
7. `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` · page de fond (fenêtre ou menu sur la vue) · et 8. sa copie 1d
8. `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` · copie de `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html`
9. `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` · page de fond (fenêtre ou menu sur la vue) · et 10. sa copie 1d
10. `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` · copie de `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html`
11. `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` · page de fond (fenêtre ou menu sur la vue) · et 12. sa copie 1d
12. `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` · copie de `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html`
13. `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` · page de fond (fenêtre ou menu sur la vue) · et 14. sa copie 1d
14. `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` · copie de `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html`

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant la première carte sous l’en-tête « Accueil » (barre du haut, menu, titre, « Cabinet actif », « Nouveau dossier »), puis les tuiles, « Votre société », « À faire », « Mes signatures », « Échéances à venir » et « Activité récente », qui ne changent pas. Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R13.1-accueil-proprietaire` refaite en W24k. N’ajoute au fond aucun bloc qu’il n’avait pas.

- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/W24n/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24n/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24n/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R13.1-accueil-proprietaire refaite en W24k ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24n <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24n/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24n.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24n · Accueil du cabinet : le fond des bandeaux, du menu du compte et de la cloche » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24n-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.

## Ajout du 21/12/2026 : question 6 réglée par l'option a (une page de plus)

La question 6 de `questions.md` est réglée par l'option a, avec cette précision : `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` est un écran d'origine (« E ») et reste tel quel, octet pour octet, avec ses images (décision de l'éditeur du 13/12/2026 : la correction d'un écran d'origine va sur une page à part).

- Crée une seule page nouvelle, `images-module-03/R3.5-menu-du-cabinet-version-des-regles.html` : le menu du cabinet ouvert, identique à celui de E3.5 (élément trouvé par `html.parser`, octet pour octet) ; derrière lui, le fond refait comme l'accueil du propriétaire refait par W24k (`images-module-13/R13.1-accueil-proprietaire.html`), sans « Bonjour Claire D. » ni « Déconnexion » hors du menu du compte (`cabinets.md` l. 40, `ecrans.md` l. 74 et l. 79). Son `<title>` est celui de E3.5. Sa bande dit en premier `<li>` : `<b>Corrigé le 21/12/2026</b>` « correction de E3.5 : le fond montre l'accueil d'aujourd'hui ; E3.5 reste l'écran d'origine », puis reprend les lignes de la bande de E3.5 avec leurs règles citées.
- Capture-la comme les autres (quatre images). Ajoute-la à la galerie `images-module-03/index.html`, juste après la section de E3.5, au même format (titre, « Ouvrir la page », quatre figures).
- Ajoute-la à `W/travail/w24n-a-commiter.txt` avec ses images et la galerie, et étends ton `verifier.py` : E3.5 inchangée (comparée à `git show HEAD:` de son chemin, pour la page et ses quatre images), menu de R3.5 identique à celui de E3.5, fond sans « Bonjour » ni « Déconnexion » hors du menu du compte, nombres du fond de R13.1 présents, quatre images. Il doit toujours finir par « 0 problème ».
- Le lot passe donc à 15 pages ; la phrase « Ce lot ne crée aucune page » vaut pour les 14 autres.
