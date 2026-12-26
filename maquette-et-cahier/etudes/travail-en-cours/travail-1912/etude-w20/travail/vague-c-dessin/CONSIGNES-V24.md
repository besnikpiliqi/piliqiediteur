# Maquette cliquable, version 24 : la vague C

But : la maquette cliquable (`R/maquette-cliquable`, moteur dans `moteur/`) suit les écrans de la vague C, avec 0 erreur aux essais. Rien ne se publie : tu prépares les listes d'envoi.

R = `/tmp/claude-0/s/776445562285/scratchpad` ; EC = `R/maquette/maquette-et-cahier/en-cours` ; EV = `R/etude-w20/travail/ecrans-vagues`.

## Lis d'abord
1. `R/etude-w20/travail/vague-b-dessin/integration-v23.md` et ses outils `integration/` (la version 23, même travail en plus petit) : reprends-les, en copie dans `R/etude-w20/travail/vague-c-dessin/integration/`.
2. `R/maquette-cliquable/moteur/LISEZMOI.md`, `R/etude-w20/outils/integrer.py` et `refaire-parties.sh`.

## Ce qui est nouveau dans la maquette
- `EV/vague-c-table.tsv` : une ligne par page (colonnes page_vivante, sorte, variantes_a_corriger, quoi_faire). « corriger » : la page a changé, les numéros d'ordre de ses éléments aussi. « nouvelle » : page à ajouter. « retirer » : page partie ; `quoi_faire` finit par « Lien à porter vers : <page> », la page qui la remplace.
- Pages parties : tout ce qui est sous `R/retires/vague-c/images-module-*/` (464 pages). Une page partie sans remplaçante dans la table : prends la page la plus proche du même écran et du même compte ; sinon le geste devient `affichage`.
- Les index `EC/images-module-*/index.html` sont refaits (`section.ecran`, `h2.groupe`/`h3.groupe`) : le moteur les lit tels quels, tu ne les changes pas.
- Les 8 pages « Prix de vente » (partie 05) et les interrupteurs corrigés en mode sombre entrent aussi.

## Ce que tu fais
1. Sauvegarde d'avant (décisions, `w20.json`, `_reliure.json`) dans `R/maquette-cliquable/sauvegardes-moteur/vague-c/`.
2. `index_global.py`, puis `inventaire.py` des parties touchées.
3. Par programme : ôter des décisions les éléments des pages parties ; porter chaque cible qui visait une page partie vers sa remplaçante ; remettre d'accord, par zone et libellé, les numéros d'ordre des pages corrigées.
4. Pages nouvelles et pages corrigées : menus et boutons par les mêmes règles que la version 23 ; les décisions à la main seulement pour ce qui reste « à décider ».
5. Construire, vérifier, relier, assembler, essayer (`essai-tout`, `essai-fenetres`, `essai-entete`, `essai-menu`, `essai-gestes`, liens dans le voile). Résultats dans `R/maquette-cliquable/essai-v24/`.
6. `moteur/a_publier.py publie-tout` → `R/maquette-cliquable/a-publier-v24.json`, partagé en listes de 60 Mo au plus, `index.html` et `manifeste.json` dans la dernière. Sans `--publie`.
7. Si c'est un simple choix de lien : caisse du propriétaire (87 boutons « Caisse ») vers l'écran de la caisse du propriétaire s'il existe dans EC ; les 20 boutons « à dessiner » de la version 23 qui ont maintenant une page ; liens légaux des pages N23.4-retour-*. Sinon, laisse.

## Fini quand
« RÉSULTAT : OK » pour chaque partie ; 0 élément « à décider » ; 0 lien vers une page partie ; 0 erreur JavaScript et 0 défilement de côté aux essais ; nombre de pages expliqué.

## Limites
- Tu n'écris que dans `R/maquette-cliquable`, `R/etude-w20/travail/vague-c-dessin/integration/` et `R/etude-w20/verif/`. Jamais dans EC, le cahier, `.claude/` ni `/home/user/piliqiediteur`. Aucun git, même en lecture. Rien ne se publie, rien ne s'envoie.
- Rien ne s'efface : un dossier remplacé va dans `/dev/shm/retires/`. Le disque `/tmp` n'a que 2,4 Go libres : arrête-toi sous 1,5 Go.
- `python3 -I` toujours ; les recherches dans toutes les pages en parallèle, sans expression régulière sur les polices du `<head>` ; ne tue que tes programmes.
- Un seul passage : corrige ce qui bloque, note le reste en une ligne. Une étape qui résiste deux fois se simplifie.
- Tout texte écrit dit l'état présent, jamais ce qui a changé.

## Rapport
Dix lignes au plus : nombre de pages, liens, résultats des essais, listes d'envoi, ce qui reste. Une seule fiche : `integration-v24.md` dans ton dossier.
