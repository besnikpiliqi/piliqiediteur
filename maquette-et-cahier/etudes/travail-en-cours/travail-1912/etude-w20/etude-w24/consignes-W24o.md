# Lot W24o : Équipe des dossiers et Télécharger les documents, à la disposition du modèle

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24o`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 10 et la partie 11. Ce lot ne crée aucune page : il corrige en place les 11 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `equipe-du-cabinet.md` l. 25, l. 36 à l. 43, `ecrans.md` l. 100, `emails-audit-fichiers.md` l. 55 à l. 75, `nouveau-piliqi.md` l. 19. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `claire`, routes `{ v: 'team' }` (écran 219) et `{ v: 'c', t: 'dl' }` (écran 214) ; captures du relevé `W/travail/audit-modeles/modeles/equipe-droits-219.png`, `telecharger-214.png`, montages dans `W/travail/audit-modeles/mont/`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24o/modele-*.png` et `.html`. Scripts dans `W/travail/W24o/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : aucune page n’est encore refaite pour ces vues : les pages 1 (équipe) et 7 (téléchargement) deviennent les exemples ; fais-les d’abord.

## Ce qui change : Équipe des dossiers (plan, partie 10)

Modèle : écran 219, compte `claire`, `{ v: 'team' }` ; captures `modeles/equipe-droits-219.png`, `mont/equipe-droits-219.png`.

**Revient du modèle**
- Le tableau « Affectation des dossiers » avec une colonne par rôle, à la place de la colonne « Autres rôles » : Signataire, Chef de mission, Collaborateur comptable, Assistant, Consultation, Gestionnaire de paie, Juriste (noms de `equipe-du-cabinet.md` l. 25).
- Dans chaque case : l'avatar et le nom ; le code du dossier en pastille de couleur.

**Reste de l'écran modernisé**
- Les onglets « Membres » / « Équipes des dossiers » et leur nombre, le bandeau « Un dossier est sans signataire », « Équipe du dossier » sur chaque ligne, « Nouveau membre », la note « En clair ».

**Reste retiré ou changé par une règle**
- La matrice « Droits par personne » : retirée ; les droits suivent le rôle dans chaque dossier (`equipe-du-cabinet.md` l. 25 et l. 36 à l. 41) et le menu est le même pour chaque membre (`ecrans.md` l. 100).
- « Comptable au quotidien » devient « Collaborateur comptable », « Accès au dossier » devient « Consultation » (l. 25).

## Ce qui change : Télécharger les documents (plan, partie 11)

Modèle : écran 214, compte `claire`, `{ v: 'c', t: 'dl' }` ; captures `modeles/telecharger-214.png`, `mont/telecharger-214.png`.

**Revient du modèle**
- La carte du client choisi en tête.
- Les champs de dates et les puces de période, dont « Trimestre dernier », avec « Exercice en cours » (`emails-audit-fichiers.md` l. 56).
- Les cases des types, avec « Origine des factures d'achat et des avoirs fournisseurs » (l. 57), « Seulement les charges validées / Toutes » (l. 66) et « Toute la société (charges sans établissement) » (l. 67 et l. 68).
- La carte « Documents trouvés : N » : tableau à cases à cocher, « Tout sélectionner / Tout désélectionner », pagination et total de la sélection (l. 55).
- La carte « Format et téléchargement » : PDF (ZIP) ou CSV (l. 55), avec le bouton de la page « Préparer le téléchargement ».

**Reste de l'écran modernisé**
- « État du stock à une date » (l. 61), la liste des clients bornée au rôle (`equipe-du-cabinet.md` l. 43), le bloc « Vos téléchargements » des sept derniers jours sur la même page, qui se relit tant qu'un téléchargement se prépare (l. 70).

**Reste retiré ou changé par une règle**
- Préparation en arrière-plan, lien valable 7 jours ; une charge sans pièce est « Manquante » (l. 69 et l. 71).
- Droits : propriétaire, signataire, chef de mission et collaborateur comptable (`equipe-du-cabinet.md` l. 43 ; `emails-audit-fichiers.md` l. 72 à l. 74).

## Points de ce lot

- Le tableau des équipes a une colonne par rôle (sept) : il défile en lui-même dans sa carte ; à 390, la page ne défile jamais de côté. Une case vide dit « — ».
- La matrice « Droits par personne » du modèle ne revient pas (equipe-du-cabinet.md l. 25 et l. 36 à l. 41 ; ecrans.md l. 100).
- Télécharger : ce qui revient du modèle et que la page n’a pas encore (cases à cocher des documents trouvés, total de la sélection) prend les documents et les chiffres que la page montre ; s’il en faut d’autres, prends-les dans les pages du même client et de la même période (`timeout 60 grep -l`), et note-les à la fin de `EC/donnees-fixes-des-images.md`.
- Pages 2, 6 et 9 : `cp` de leur source refaite, puis leurs quatre images recapturées.

## La liste fermée (11 pages, chemins sous `EC`)

1. `images-module-13/R13.4-equipes-des-dossiers.html` · page principale · propriétaire, neuf dossiers.
2. `images-module-26b/F26.22-R13.4-equipes-des-dossiers.html` · copie de `images-module-13/R13.4-equipes-des-dossiers.html`
3. `images-module-13/N13.2-equipe-du-dossier.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Équipe du dossier » ; fond comme 1.
4. `images-module-13/N13.2-equipe-du-dossier-deja-un-signataire.html` · page de fond (fenêtre ou menu sur la vue) · même fond.
5. `images-module-13/N13.2-equipe-du-dossier-qualite-perdue.html` · page de fond (fenêtre ou menu sur la vue) · même fond.
6. `images-module-26b/F26.22-N13.2-equipe-du-dossier.html` · copie de `images-module-13/N13.2-equipe-du-dossier.html`
7. `images-module-14/R14.4-telecharger-les-documents.html` · page principale · propriétaire.
8. `images-module-14/R14.4-clients-du-membre.html` · page principale · membre, clients bornés à ses dossiers.
9. `images-module-26b/F26.22-R14.4-clients-du-membre.html` · copie de `images-module-14/R14.4-clients-du-membre.html`
10. `images-module-14/R14.4-aucun-dossier.html` · page principale · aucun client : cartes du modèle vides, phrase gardée.
11. `images-module-14/R14.4-telechargement-pret-et-expire.html` · page principale · le bloc « Vos téléchargements » dans la carte du modèle, au pied de la page.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de la page sous son titre (pour l’équipe : jusqu’aux onglets « Membres » / « Équipes des dossiers » et au bandeau « Un dossier est sans signataire », compris). Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R13.4-equipes-des-dossiers` refaite dans ce lot. N’ajoute au fond aucun bloc qu’il n’avait pas.

- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/W24o/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24o/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24o/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R13.4-equipes-des-dossiers refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24o <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24o/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24o.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24o · Équipe des dossiers et Télécharger les documents, à la disposition du modèle » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24o-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
