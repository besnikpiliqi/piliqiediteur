# Lot W24c : Charges du dossier : même écran que la page de la société

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24c`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 2. Ce lot ne crée aucune page : il corrige en place les 8 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `charges-et-tva.md` en entier (l. 12 jusqu’au bout de la ligne, l. 16 à l. 31 surtout), `equipe-du-cabinet.md` l. 36 à l. 41, la dernière ligne de `ecrans.md`. Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `paul`, route `{ v: 'dos', d: '0633', t: 'charges' }` ; page de la société : compte `shaddad`, route `{ v: 'fin', t: 'charges' }`. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24c/modele-*.png` et `.html`. Scripts dans `W/travail/W24c/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : `EC/images-module-14/R14.2-charges-collaboratrice.html`, refaite en W23c : c’est l’exemple à suivre (captures du modèle `W/travail/W23c/modele-charges-cabinet.png` et `modele-charges-societe.png`, avec leur `.html`).

## Ce qui change : Charges du dossier (plan, partie 2)

Modèle : compte `paul`, `{ v: 'dos', d: '0633', t: 'charges' }` et page de la société `shaddad`, `{ v: 'fin', t: 'charges' }` ; captures `W/travail/W23c/modele-charges-cabinet.png` et `modele-charges-societe.png`. Page d'essai refaite : `EC/images-module-14/R14.2-charges-collaboratrice.html` (lot W23c), qui sert d'exemple.

**Revient du modèle**
- Les tuiles en tête : « Charges validées en 2027 », « TVA récupérée », « À valider », « Renvoyées à la société ».
- Les choix « Période », « Vue », « Établissement », puis « Télécharger » et « Ajouter une charge ».
- La carte « Ce qui est déjà saisi » : une case par type et par mois, ses couleurs et sa légende.
- « Charges de novembre 2027 » avec les puces des mois, puis la liste : État, Type et date, Fournisseur et n°, (Établissement quand le lien en ouvre plusieurs), TTC, TVA déductible, gestes en icônes ; total du mois.
- La carte « La TVA du mois » : choix « Mois », quatre tuiles, tableau du trimestre « Réelle / Estimation ».

**Reste de l'écran modernisé**
- La ligne du rôle. Sous les onglets, tout est **identique à l'écran d'origine** (décision de l'éditeur du 21/12/2026 : il a refusé la page d'essai et demandé « comme l'écran d'origine ») : mêmes textes, mêmes boutons, mêmes gestes de ligne (une charge validée : « Corriger » seul, sans icône de pièce en plus ; à valider : pièce, « Valider », modifier, renvoyer, supprimer), seuls les gestes que le rôle n'a pas disparaissent. La page d'essai refaite en W23f (`R14.2-charges-collaboratrice`) est l'exemple exact : prends son HTML sous la ligne du rôle comme gabarit.
- Les bandeaux d'état (sans signataire, report du crédit) et leurs phrases.

**Reste retiré ou changé par une règle**
- « Types de charge » et « Ajouter un type » : présents, comme l'origine, pour le comptable qui valide les charges ; absents pour un rôle qui ne valide pas (l'assistant) et quand aucune validation n'est possible (sans signataire valable) (`charges-et-tva.md` l. 31, changée le 21/12/2026).
- Les gestes suivent le rôle du dossier : l'assistant saisit, ne valide pas ; sans signataire valable, aucune validation (`charges-et-tva.md` l. 20 ; `equipe-du-cabinet.md` l. 36 à l. 41).
- « Établissement », jamais « magasin ».

## Points de ce lot

- Les gestes suivent le rôle de la page : l’assistante (page 1) saisit et ne valide pas ; sans signataire valable (page 3), aucune validation.
- Pages 2 et 3 : le lien ouvre plusieurs établissements, la colonne « Établissement » revient dans la liste, comme dans le modèle `{ v: 'dos', d: '0641', t: 'charges' }` (capture `W/travail/audit-modeles/modeles/dos-charges-0641.png`).
- Pages 7 et 8 : pages de correction à elles (titre et bande « Correction proposée ») ; leur contenu suit la page d’essai, leur titre et leur bande restent les leurs.
- Ne relie aucune case du tableau « Ce qui est déjà saisi » : la fenêtre `R14.2-fenetre-charges-d-une-case` n’est dessinée que pour Lebrun Mobile.
- La liste des charges défile en elle-même dans sa carte : à 390, la page ne défile jamais de côté.

## La liste fermée (8 pages, chemins sous `EC`)

1. `images-module-14/R14.2-charges-assistante.html` · page principale · Atelier Morel, Sarah V., assistante : pas de « Valider ».
2. `images-module-14/R14.2-charges-sans-report-du-credit.html` · page principale · Mobile Express (0641), lien qui ouvre 2 des 3 établissements : la colonne « Établissement » revient ; la phrase « Sans le report du crédit… 2 des 3 établissements » reste.
3. `images-module-14/R14.2-charges-sans-signataire.html` · page principale · Maison Ferrand (0702), 5 établissements : la colonne « Établissement » ; le bandeau « sans signataire » ; pas de « Valider ».
4. `images-module-17/N17.12-modification-charge-formulaire-edition-apres.html` · page principale · Lebrun Mobile, la liste du mois après la modification d'une charge.
5. `images-module-14/R14.2-renvoyer-une-charge.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Renvoyer la charge au client » ; fond comme la page d'essai.
6. `images-module-17/N17.12-modification-charge-formulaire-edition.html` · page de fond (fenêtre ou menu sur la vue) · fenêtre « Modifier la charge » ; fond comme la page d'essai.
7. `images-module-17/F17.12-R14.2-charges-collaboratrice.html` · page de correction à elle · correction à elle (« Correction proposée », question 4) ; contenu comme la page d'essai, titre et bande gardés.
8. `images-module-17/F17.12-R14.2-renvoyer-une-charge.html` · page de correction à elle, de fond · correction à elle ; fond comme 5, fenêtre et bande gardées.

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier ». Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R14.2-charges-collaboratrice`. N’ajoute au fond aucun bloc qu’il n’avait pas.

- **Page de correction à elle** : elle garde son `<title>`, sa description et sa bande ; son contenu suit sa page d’origine refaite, avec ce que sa propre bande y change.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24c/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24c/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (charges-et-tva.md l. 12).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R14.2-charges-collaboratrice ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (charges-et-tva.md l. 12).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24c <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24c/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24c.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24c · Charges du dossier : même écran que la page de la société » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24c-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
