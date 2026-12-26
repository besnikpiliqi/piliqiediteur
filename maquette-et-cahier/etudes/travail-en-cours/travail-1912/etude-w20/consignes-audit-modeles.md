# Relevé : les écrans modernisés de l'espace du cabinet suivent-ils leur modèle ?

Travail en lecture seule. Tu n'écris que dans `W/travail/audit-modeles/`. Tu ne changes aucune page, aucune image, aucune règle ; aucun commit.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette` (la maquette unique, lecture seule ; son fichier `piliqi-demo.html` est le modèle).

## Pourquoi

Les écrans de l'espace du cabinet ont été « modernisés » : redessinés page par page (pages `R…` surtout, bande qui commence par « Modernisé »). L'éditeur a vu que trois d'entre eux (« Journaux », « Mois par mois », « Suivi des pièces » de « Ventes et achats ») ne suivaient plus la disposition de leur modèle de la maquette unique, qui était meilleure. Sa décision du 20/12/2026 : chaque écran modernisé garde la disposition de son modèle (cartes, onglets avec leur nombre, puces, chiffres, blocs, listes) et y ajoute tout ce que l'écran modernisé avait de plus et ce que les règles y changent. Il faut savoir, pour tous les autres, lesquels s'écartent de leur modèle et comment.

## Ce que tu fais

1. Liste les pages concernées : dans `EC/images-module-13` à `EC/images-module-18`, `EC/images-module-21` à `EC/images-module-26b` et `EC/images-module-1d`, les pages `.html` (pas `depart-…`, pas `index.html`) dont la bande `<aside class="annotation">` contient « Modernisé », ou dont le nom commence par `R` et qui montrent l'espace du cabinet. Laisse de côté les pages du « Suivi des pièces », de « Journaux » et de « Mois par mois » de « Ventes et achats » (déjà traitées). Utilise `timeout 60 grep -l` et des scripts Python (`python3 -I`), jamais de recherche sur tout le disque.
2. Regroupe-les par écran du modèle : la vue de la démonstration qu'elles redessinent (la bande cite souvent « écran 173 », « image 114 », un onglet du dossier, une page du menu du cabinet). Trouve la vue dans le code de `piliqi-demo.html` (routes `{ v: …, d: …, t: … }`, fonctions qui rendent chaque onglet du dossier et chaque page du cabinet).
3. Pour chaque vue du modèle, ouvre-la dans le navigateur, en lecture seule, comme `/tmp/claude-0/s/776445562285/scratchpad/correction-4/sonde-p19-dos.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, `t.aller('claire', route)` (ou le compte qui la voit), et enregistre une capture 1280 de sa zone principale dans `W/travail/audit-modeles/modeles/<nom-court>.png`. Scripts dans `W/travail/audit-modeles/`.
4. Compare chaque groupe de pages modernisées à sa vue du modèle, sur la disposition seulement (pas les chiffres, qui sont fictifs) : ce qui organise l'écran (cartes, onglets et leurs nombres, puces de filtre, tuiles de chiffres, blocs, liste en cartes ou tableau, barre de sélection, boutons et leur place, état vide).

## Ce que tu rends

`W/travail/audit-modeles/rapport.md`, en français simple :
- un tableau, une ligne par vue du modèle : vue (comment l'ouvrir dans la démonstration), capture du modèle, pages modernisées qui la redessinent, verdict « suit son modèle » ou « s'en écarte », et pour celles qui s'écartent, en deux listes courtes : ce que le modèle a et que la page n'a plus ; ce que la page a de plus que le modèle ;
- à la fin, la liste des pages modernisées pour lesquelles tu n'as trouvé aucun modèle (écran nouveau), avec une phrase chacune ;
- les nombres : pages vues, vues du modèle, vues suivies, vues qui s'écartent.

Termine par un compte rendu court en français : ces nombres, les cinq écarts les plus visibles, ce que tu n'as pas pu ouvrir.
