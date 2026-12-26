# Consignes communes : rendre une partie de la maquette cliquable (moteur)

Tu rends cliquable une ou plusieurs parties de la maquette de PILIQI (logiciel de facturation en ligne, en français ; tout texte visible est en français) avec le moteur existant. D'autres agents font en même temps d'autres parties : tu n'écris que dans le dossier de tes parties.

## Lire d'abord

- `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/LISEZMOI.md` en entier : fonctionnement du moteur, format de `decisions.json`, et surtout la **« Politique des liens de contenu (20/12/2026) »**, qui prime sur tout autre texte (dont les rapports des parties 23 et 24, écrits avant elle).
- Exemples de `decisions.json` : `moteur/parties/23/decisions.json` et `moteur/parties/24/decisions.json` (style des règles par clé avec `*`, des entrées par élément, de `proposition` pour « Fermer »). Leurs « à dessiner » d'un écran dessiné pour une autre société d'exemple ne sont plus permis.
- Les pages dessinées (lecture seule) : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-<NN>/` (galerie `index.html` ; `depart-*` ignorés) et leurs copies corrigées `images-module-1d/images-module-<NN>-*.html`, qui remplacent les originaux. La galerie et la bande « Annotation de maquette » de chaque page disent ce que montre chaque état.

## Faire, pour chaque partie NN

1. Depuis `moteur/` : `python3 -I inventaire.py NN`, puis lire `parties/NN/a-decider.md` de haut en bas et remplir `parties/NN/decisions.json` pour chaque élément « à décider » :
   - un bouton de contenu mène à la page qui montre son résultat pour le même compte ; sinon à la page de la partie qui montre le **même écran pour un autre compte d'exemple du même côté** (autre société d'exemple, ou autre compte de la même société) : le moteur la marque seul « Autre exemple » ; sinon « hors » (écran d'une autre partie, `cible_hors` = `"MM:page"` trouvée dans `parties/_global.json` ou dans la galerie `images-module-MM/index.html` ; `null` si dessiné ailleurs sans page sûre) ; « à dessiner » seulement quand **aucune page d'aucune partie** ne montre ce résultat, pour aucun compte ;
   - « Fermer », « Annuler », « Retour », « Non », « Plus tard » : la page sous la fenêtre, sinon l'état dessiné le plus proche avec `au_plus_proche: true` ; jamais une page d'erreur (« introuvable », « non ouverte à votre compte ») ;
   - entrées de menu et d'en-tête : même compte seulement (règle 7) ;
   - même compte mais autres données (« Voir » un autre client, une autre facture que celle dessinée) : `decision: page` vers l'écran le plus proche avec `au_plus_proche: true` ; le moteur le marque seul « Autre exemple » ;
   - un geste qui ne change que l'affichage (dont « Voir les chiffres » d'un graphique, `ecrans.md`) est « affichage », jamais « à dessiner » ;
   - deux cibles possibles : choisir celle dont l'état correspond aux données de la page (même société, même facture, même date) et le dire dans `raison` ;
   - `commencer` : la première page du parcours principal de la partie (le premier écran qu'un utilisateur voit pour ce sujet), pas forcément la première de la galerie.
2. `python3 -I construire.py NN` puis `python3 -I verifier.py NN`, jusqu'à « RÉSULTAT : OK » avec 0 « à décider ». Viser le plus de pages atteignables depuis « Commencer » par les seuls liens.
3. Contrôle visuel, **toujours sous verrou** (une seule fenêtre de navigateur à la fois sur la machine) : `flock /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/pw.lock node controle_pixels.js NN <page1> <page2>` puis `python3 -I comparer_pixels.py NN` (2 pages : la page « Commencer » et une page à fenêtre). Puis un seul parcours cliqué avec Playwright (`require('playwright')`, `chromium.launch()`, facteur 1), lui aussi sous `flock` du même verrou : depuis « Commencer », 4 à 6 clics d'un vrai parcours de la partie et retour ; aucune capture gardée au-delà de 6 images.
4. Écrire `parties/NN/RAPPORT.md` (en français, court) : heure de début et de fin, durée ; éléments mécaniques / décidés par règle / par élément ; marques (liens, dont « Autre exemple », hors, à dessiner, affichage, sans effet) ; pages atteignables depuis « Commencer » ; la liste des « Écran à dessiner » (page, bouton, écran qu'il faudrait), chacun classé **« manque pour le code »** (aucune règle ni aucun écran ne montre ce que fait ce geste : le code ne saurait pas quoi afficher) ou **« manque pour la maquette seulement »** (le code le sait par une règle ou un écran voisin) ; les contradictions vues entre pages (montants, dates, libellés) ; le résultat de `verifier.py` ; ce qui dans le moteur ou la politique t'a gêné.

## Limites

- N'écrire que dans `moteur/parties/<NN>/` de tes parties (tes scripts d'aide aussi, dans `parties/<NN>/outils/`). Ne jamais modifier le moteur (`moteur/*.py`, `*.js`, `LISEZMOI.md`), `parties/_global.json`, les autres parties, la maquette, les règles, `CLAUDE.md`, `.claude/`, aucun dépôt git ; ne jamais committer ni pousser ; ne jamais relancer `index_global.py`. Un défaut du moteur se décrit dans le rapport.
- `python3 -I` pour Python. Aucun envoi de quoi que ce soit sur PILIQI, son éditeur ou le projet vers un site.
- Le disque est presque plein : ne copie pas les pages, ne garde pas de captures en plus de celles du contrôle.

## Message final (en français, court)

Pour chaque partie : durée, nombre d'éléments, liens (dont « Autre exemple »), hors, à dessiner (dont « manque pour le code »), pages atteignables depuis « Commencer », résultat de `verifier.py`.
