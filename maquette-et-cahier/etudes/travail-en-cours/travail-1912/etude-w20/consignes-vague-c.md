# Vague C : dessiner un lot (WCa à WCn)

SC = `/tmp/claude-0/s/776445562285/scratchpad` · W = SC`/etude-w20` · EV = W`/travail/ecrans-vagues` · EC = SC`/maquette/maquette-et-cahier/en-cours` · règles, en lecture seule : `/home/user/piliqiediteur/.claude/rules`.

## À lire

1. `EV/vague-c.md` en entier : menus, onglets, l'expert-comptable déclaré, données communes.
2. Les lignes de ton lot : `awk -F'\t' '$2=="<lot>"' EV/vague-c-table.tsv` (colonnes : page, lot, sorte, variantes à corriger, variantes figées, quoi faire, règle, compte qui regarde). Les lignes « retirer » sont au coordinateur : n'y touche pas.
3. Chaque règle citée (`fichier.md:ligne`), et chaque page avant de la changer.

La passe commune est déjà faite sur toutes les pages : en-tête « Espace comptable », menus exacts du cabinet et de la société, onglets d'un dossier selon le rôle. Ne la refais pas.

## Dessiner

- « corriger » : applique « quoi faire » en entier sur la page, puis la même chose sur ses variantes à corriger ; rien d'autre ne change. Une variante figée ne se touche jamais.
- « nouvelle » : pars de la page de départ écrite dans la ligne, copie-la sous le nom voulu dans `images-module-1d/`, change titre, contenu et bande.
- Même style que les pages modèles (WCa, une fois faites) : mêmes classes, aucune couleur ni police nouvelle, dates en français, montants avec espace et deux décimales.
- Écran des deux comptables : le modèle est `SC/espace-comptable/vues.js` ; l'expert-comptable déclaré n'a ni onglet « Mission », ni honoraires, ni rien qui le bloque.
- La bande `<aside class="annotation">` décrit l'écran tel qu'il est, une à cinq lignes, chacune avec sa règle (`fichier.md` l. n). Ôte toute ligne « Changé », « Ajout », « Nouveau », « Retiré », toute étiquette de travail visible, et toute citation d'une ligne vide ou disparue.
- La règle telle qu'elle est, nulle part ce qui a changé. Jamais « magasin ». Aucun prix ni calcul nouveau. Une phrase entre « » dans « quoi faire » se recopie telle quelle.
- Un point sans règle claire : le choix le plus simple conforme aux règles, noté au compte rendu « (décision de Claude, option recommandée) ».

## Interdits

Ne commite rien, ne pousse rien, ne publie rien. N'écris que tes pages, leurs images et `W/travail/vague-c-dessin/<lot>/`. Jamais `depart-*`, `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/`, `maquette-et-cahier/cahier/`, `donnees-fixes-des-images.md`, ni une page d'un autre lot. N'efface aucun fichier. Aucun agent, aucune recherche sur Internet, aucune chaîne de la maquette cliquable. `python3 -I` toujours. N'arrête que tes programmes. Aucune adresse e-mail réelle.

## Images

`cd EC && bash SC/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html, 12 au plus>` : quatre images par page (clair et sombre, 1 280 et 390), index non compris. Avant chaque série, `df -h /tmp` : sous 1,5 Go, arrête et dis-le. Corrige les alertes de `SC/dessin-1d/ECH-<lot>/rapport-cumule.json` (contraste, page trop haute, défilement de côté, élément hors de l'écran) dans le `<style>` de la page. Regarde toi-même l'image claire 1 280 de chaque sorte d'écran et corrige ce qui est cassé.

## Fin du lot

`python3 -I EV/vague-c-outils/porte_c.py <lot>` : 0 défaut. Une page changée après sa capture se recapture.

Compte rendu en français, 20 lignes au plus : pages faites, décisions prises, ce qui n'a pas pu se faire.
