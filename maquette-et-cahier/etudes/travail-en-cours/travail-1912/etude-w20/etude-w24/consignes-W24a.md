# Lot W24a : Ventes et achats : les journaux à la disposition de l’écran d’origine

Lis d’abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24a`) et son aspect valent ici. Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/etude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie 1. Ce lot ne crée aucune page : il corrige en place les 14 pages de sa liste, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.

## Pourquoi

Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `cabinet-hors-des-etablissements.md` l. 23 à l. 35 (l. 23 jusqu’au bout de la ligne), `societe-et-etablissements.md` (« établissement »), la dernière ligne de `ecrans.md` (compteurs d’une liste). Cite les règles par leur fichier et leur ligne.

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : compte `claire`, route `{ v: 'dos', d: '0633', t: 'vach' }`, vue « Journaux » (`[data-a="cptm"][data-v="A"]`). Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/W24a/modele-*.png` et `.html`. Scripts dans `W/travail/W24a/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.

Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id="maquette">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.

Exemple : `EC/images-module-14/R14.1-journal-ventes.html`, refaite en W23b : c’est l’exemple à suivre pour chaque journal (sa capture claire 1280 à côté de `W/travail/W23b/origine-journaux.png`). Son code et l’extrait de l’origine : `W/travail/W23/origine-journaux-et-mois.txt` ; les classes `cpt-card`, `cx-seg`, `cpt-num`… sont déjà dans le `<style id="maquette">` de chaque page.

## Ce qui change : Ventes et achats (plan, partie 1)

Modèle : compte `claire`, `{ v: 'dos', d: '0633', t: 'vach' }`, vues « Journaux » et « Mois par mois » ; pages d'essai refaites : `EC/images-module-14/R14.1-journal-ventes.html` et `R14.1-mois-par-mois.html` (lot W23b), qui servent d'exemple.

**Revient du modèle**
- Une seule carte `cpt-card` par vue.
- Dans « Journaux », les onglets des journaux dans un `cx-seg`, chacun avec son icône et son nombre (`span.n`) : « Ventes », « Achats », « Encaissements », « Clôtures de caisse ».
- La ligne de titre du journal : icône, « [Journal] · novembre 2027 », bulle « i », code du journal ; à droite les boutons.
- Le tableau du modèle : en-têtes clairs, lignes fines, montants à droite, TTC en gras, numéro de pièce en police à chasse fixe et couleur de lien.
- Dans « Mois par mois », les chiffres du mois en `cpt-ks` (étiquette, grand montant, ligne dessous) et une carte par établissement du lien (`cpt-etab` : ventes, encaissements, caisse, achats, à vérifier).

**Reste de l'écran modernisé**
- Le choix « Exercice 2027 » et ses mois, la ligne du rôle, l'encadré « Seulement les pièces comptables… », le sélecteur « Journaux · Mois par mois · Suivi des pièces ».
- Les colonnes de la page (Date, Pièce, Établissement, Journal, Libellé, Nom sur la pièce, HT, TVA, TTC), la colonne « Paiement en ligne » des pages R23.1, le total, la pagination.
- « Préparer le ZIP du mois » et « Exporter » (`cabinet-hors-des-etablissements.md` l. 24 et l. 27).
- La bascule « Mois » / « Exercice », « Stock à la fin du mois », « Marge à 20 % », « Voir l'état du stock à une date », le tableau « Mois par mois · exercice ».

**Reste retiré ou changé par une règle**
- Pas d'onglet « Avoirs » : les avoirs des clients sont dans « Ventes », ceux des fournisseurs dans « Achats » (`cabinet-hors-des-etablissements.md` l. 26).
- Une case fermée laisse son journal visible et grisé, « Non accordé par [client]. » ; avec les huit cases fermées, seul « Mois par mois » reste (l. 32).
- Société suspendue : la lecture continue, avec un bandeau qui dit son état, jamais son motif (l. 33 et l. 34).
- « Établissement », jamais « magasin » (`societe-et-etablissements.md`, rappel de `CLAUDE.md`).

## Points de ce lot

- Le lot W23e est fini (`W/travail/w23e-a-commiter.txt` existe). Vérifie que les cinq fenêtres 10 à 14 existent ; s’il en manque une, arrête-toi et dis-le, sans la remplacer.
- Fais d’abord les pages 1 et 2, puis les fenêtres. W23e a posé chaque fenêtre sur une copie complète de sa page de départ, assombrie : son fond reprend donc, octet pour octet, le contenu de la vue de la page refaite (1 pour 10 à 13, 2 pour 14), sous le voile. Si un fond n’est pas une copie complète, il garde seulement ses blocs, à la disposition de la page refaite. La fenêtre elle-même ne change pas.
- Chaque numéro de pièce d’un journal reste un lien, avec le même texte : `W/lots/W23e-liens-pages-corrigees.json` relie ceux de `R14.1-journal-achats`, `R14.1-journal-encaissements` et `R14.1-journal-clotures` à leur fenêtre.
- Le tableau d’un journal défile en lui-même dans sa carte (`overflow-x:auto` sur sa boîte, comme `R14.1-journal-ventes`) : à 390, la page ne défile jamais de côté.

## La liste fermée (14 pages, chemins sous `EC`)

1. `images-module-14/R14.1-journal-achats.html` · page principale · Troc Multimédia, journal « Achats » ; onglet « Achats » allumé.
2. `images-module-14/R14.1-journal-encaissements.html` · page principale · Lebrun Mobile, journal « Encaissements ».
3. `images-module-14/R14.1-journal-clotures.html` · page principale · Mobile Express, journal « Clôtures de caisse ».
4. `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html` · page principale · comme 2, avec la colonne « Paiement en ligne ».
5. `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` · page principale · comme 3, avec la colonne « Paiement en ligne ».
6. `images-module-14/R14.1-case-close.html` · page principale · Troc Multimédia, case « Paiements » fermée : l'onglet « Encaissements » (et « Clôtures de caisse » si la page le grise) reste dans le `cx-seg`, grisé, avec « Non accordé par Troc Multimédia. » (l. 32).
7. `images-module-14/R14.1-huit-cases-fermees.html` · page principale · Lebrun Mobile, les quatre onglets grisés « Non accordé », le lien « Ouvrir « Mois par mois » » gardé (l. 32).
8. `images-module-14/R14.1-cabinet-non-verifie.html` · page principale · Maison Ferrand, cabinet plus vérifié : les quatre onglets grisés, la phrase « Les pièces ne se lisent plus · Votre cabinet n'est plus vérifié » gardée.
9. `images-module-14/R14.1-societe-suspendue.html` · page principale · Maison Ferrand, bandeau de la société suspendue (l. 33 et l. 34) au-dessus de la carte ; onglets « Ventes 60 · Achats 6 · Encaissements 158 · Clôtures de caisse 52 » dans le `cx-seg`, avec le journal que la page montre.
10. `images-module-14/R14.1-fenetre-facture-d-achat.html` · page de fond (fenêtre ou menu sur la vue) · sur `R14.1-journal-achats` (F-2027-0988).
11. `images-module-14/R14.1-fenetre-facture-d-achat-piece-manquante.html` · page de fond (fenêtre ou menu sur la vue) · sur `R14.1-journal-achats` (F-2027-1011).
12. `images-module-14/R14.1-fenetre-rachat.html` · page de fond (fenêtre ou menu sur la vue) · sur `R14.1-journal-achats` (RB-NTE-2027-0412).
13. `images-module-14/R14.1-fenetre-piece-en-question.html` · page de fond (fenêtre ou menu sur la vue) · sur `R14.1-journal-achats` (F-2027-0988).
14. `images-module-14/R14.1-fenetre-encaissements.html` · page de fond (fenêtre ou menu sur la vue) · sur `R14.1-journal-encaissements` (TK-LYN-2027-005012).

## Chaque sorte de page

- **Page principale** : garde à l’identique, octet pour octet, tout ce qui vient avant le choix « Exercice 2027 » (barre du haut, menu, en-tête et onglets du dossier, ligne du rôle, encadré « Seulement les pièces comptables… », sélecteur « Journaux · Mois par mois · Suivi des pièces »). Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.

- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page `R14.1-journal-achats` ou `R14.1-journal-encaissements` refaite dans ce lot. N’ajoute au fond aucun bloc qu’il n’avait pas.

## Pour chaque page (hors copies)

- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/W24a/avant/<dossier>/`.
- Change la page par un script Python dans `W/travail/W24a/`, jamais à la main.
- Garde son `<title>` et sa bande `<aside … class="annotation">`. En tête de la liste de la bande, ajoute :
  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran d’origine reprise, avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23).</li>`
  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R14.1-journal-achats ou R14.1-journal-encaissements refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>`
  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.
  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.
- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».
- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).
- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24a <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.
- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W24a/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :
- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;
- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;
- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;
- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;
- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;
- quatre images présentes, plus récentes que la page.
Il doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/W24a.json` et ne passe pas la porte `porte-w20.py`.

## Fin du lot

- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « W24a · Ventes et achats : les journaux à la disposition de l’écran d’origine » qui les liste, page par page.
- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/w24a-a-commiter.txt`.
- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.

## Compte rendu

Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.
