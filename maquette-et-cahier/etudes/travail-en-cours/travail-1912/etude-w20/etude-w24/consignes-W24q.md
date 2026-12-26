# Lot W24q : le journal des ventes du dossier tient dans sa carte à 1280

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W24q`) et son aspect valent ici. Ce lot ne crée aucune page et ne change aucun texte ni aucun chiffre : il resserre un tableau.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`.

Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*`. Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `maquette-et-cahier/maquette` (lecture seule, pas même un fichier temporaire), ni `/home/user/piliqiediteur`. Aucun commit, aucune suppression, rien sur Internet. Python avec `python3 -I`.

## Pourquoi

À 1280, le tableau du journal des ventes de `EC/images-module-14/R14.1-journal-ventes.html` déborde de sa carte (boîte `cpt-tw` : 938 px pour 918) ; ses dernières colonnes passent derrière le défilement. Les journaux des achats et des clôtures ont été resserrés par le lot W24a2 : `<style id="w24a2">` de `EC/images-module-14/R14.1-journal-achats.html`, écrit par `W/travail/W24a2/refaire2.py` (au-dessus de 640 px : police 13 px dans le tableau, 12 px sur les en-têtes et les numéros, marges latérales des cellules de 6 px, en-têtes sur deux lignes, libellés et noms qui passent à la ligne, montants jamais coupés). Les fonds de `R14.1-export` et `R14.1-zip-du-mois` ont la même correction dans leur `<style id="w24b">`.

## Pages

1. `images-module-14/R14.1-journal-ventes.html`
2. Les six pages dont le fond reprend sa vue : `images-module-14/R14.1-fenetre-cloture-de-caisse.html`, `R14.1-fenetre-facture.html`, `R14.1-fenetre-poser-une-question-cloture.html`, `R14.1-fenetre-ticket.html`, `R14.1-fenetre-ventes-au-comptoir.html`, `R14.1-societe-suspendue.html`.
3. Cherche (avec `timeout`) les copies de ces sept pages ailleurs dans `EC` (par exemple `images-module-1d/images-module-14-R14.1-…`, `images-module-26b/…`) qui ne sont pas des `depart-*`, et ajoute-les à la liste si elles débordent de la même façon.

## Ce qui change

Ajoute après le `<style id="maquette">` de chaque page un `<style id="w24q">` court qui fait la même compaction que W24a2, réservé aux écrans de plus de 640 px. La fenêtre des pages de fond ne change pas. Rien d'autre : aucun texte, aucun chiffre, aucune colonne, aucune ligne de bande, les fiches à 390 inchangées.

## Vérification

- Copies `avant/` dans `W/travail/W24q/` au début.
- `W/travail/W24q/verifier.py` : en retirant le `<style id="w24q">`, chaque page redonne exactement sa copie `avant/` ; il doit finir par « 0 problème ».
- Mesure Playwright à 1280, clair et sombre (comme `W/travail/W24b/mesure.js`, ou `node /tmp/claude-0/s/776445562285/scratchpad/page-w24/outils/debord.js <pages>` qui ne doit rien afficher avant « fin ») : aucune boîte ne défile de côté.
- Recapture (`ECH-W24q`), puis chaque image s'ouvre avec PIL et chaque page finit par `</html>`. Regarde la capture claire 1280 du journal des ventes.

## Fin du lot

Liste des fichiers changés dans `W/travail/w24q-a-commiter.txt` (chemins relatifs à `EC`). Compte rendu court en français simple.
