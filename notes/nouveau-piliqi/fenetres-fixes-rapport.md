# Rapport : une fenêtre ou un panneau ouvert reste fixe, la page derrière ne défile pas

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/voile-fixe/copie` (branche `travail-voile-fixe`, commit 872b672d). Rien n'est commité ni poussé.

## Cause confirmée
`.voile` (section 26 de `app-m1.css`) était en `position:absolute; min-height:100%` : voile et panneau faisaient partie de la page et défilaient avec elle. `.ov` était fixe, mais la page derrière n'était pas bloquée. Toutes les fenêtres s'écrivent dans `#modal` (les quatre `voile` de `app-m1.js` et `openModal`), donc aucun changement de JS n'est nécessaire. Aucun `.voile` n'est enfant direct de `#app` : la règle `#app:has(>.voile){position:relative}` est supprimée.

## Fichiers touchés (tous dans `maquette-et-cahier/maquette/`)
- `demo/app-m1.css`, section 26 :
  - `.voile` : `position:fixed; inset:0` (même `z-index:70`), `overscroll-behavior:contain` ; `min-height:100%` et `#app:has(>.voile)` supprimés.
  - `.voile--centre` : ajout de `overflow-y:auto` (il défile en lui-même quand sa fenêtre dépasse l'écran).
  - `.voile--droite .panneau-lateral` : `height:100%; height:100dvh; min-height:0` (toute la hauteur de l'écran, y compris sur téléphone). Largeur inchangée : `min(780px,100%)`, donc toute la largeur à 390 px.
  - `.panneau-lateral__corps` (le formulaire) : `min-height:0; overflow-y:auto; overscroll-behavior:contain`, plus deux ajouts nécessaires :
    - `grid-auto-rows:max-content`, sinon les groupes d'autorisations (`overflow:hidden`) s'écrasent dans la grille dès que le corps a une hauteur fixe ;
    - `margin:0`, car la page n'a pas de doctype et le `<form>` portait une marge basse de 1em (14 px) qui laissait une bande vide au-dessus du pied.
  - Page bloquée : `html:has(#modal .voile,#modal .ov){overflow:hidden; scrollbar-gutter:stable; background:<teinte du voile> sur var(--bg)}`. Une seule règle couvre toutes les façons d'ouvrir une fenêtre (molette, pavé tactile, doigt, clavier), sans toucher aux gestes. La position de défilement de la page est conservée : à la fermeture, `overflow` revient à sa valeur, sans saut. La teinte du voile (variable `--teinte-du-voile`, clair et sombre, `.voile` et `.ov`) peint la bande que `scrollbar-gutter` réserve à la place de la barre de défilement, pour qu'elle ne reste pas claire à côté du voile.
- `demo/app.css` : `.ov` reçoit `overscroll-behavior:contain`.
- `run-all.sh` : `fenetres-fixes` ajouté à `TESTS_EN_NAVIGATEUR` (la commande par défaut `node tests/<nom>.js $F` convient).
- `tests/fenetres-fixes.js` : nouveau test (voir ci-dessous).
- `piliqi-demo.html` et `piliqi-demo-publique.html` : reconstruits (sorties de `build.py`).
- Le guide `#tour` n'est pas touché et ne bloque pas la page (vérifié par le test).

Choix à signaler : `scrollbar-gutter:stable` n'est posé que pendant qu'une fenêtre est ouverte. Posé en permanence, il rétrécit la page de 15 px même quand les barres sont cachées (headless) et fait échouer `debord.js` (`page = -15`), un test existant qu'on ne touche pas. Conséquence : sur une page trop courte pour défiler, avec une barre de défilement classique, l'ouverture d'une fenêtre réserve la place d'une barre (la page se décale de 15 px sous le voile). Toutes les pages testées défilent, sans décalage.

## Test ajouté : `tests/fenetres-fixes.js`
Lance Chromium avec de vraies barres de défilement (`ignoreDefaultArgs: --hide-scrollbars`, 15 px), à 1 280 et 390 px (hauteur 700), en clair et en sombre (`colorScheme`), 4 combinaisons. C. Ferrand, équipe de Lyon. « Besnik » n'existe pas dans les données de la maquette : le compte utilisé est D. Roux, vendeur de Lyon (même panneau, même parcours).

Quatre fenêtres, chacune après avoir descendu la page (`scrollY` > 0, noté) :
1. Panneau « Rôle et autorisations » : le voile et le panneau occupent exactement l'écran (0 à hauteur), pleine largeur à 390 px ; le corps déborde et défile ; molette sur le corps jusqu'en bas et au-delà : `scrollY` inchangé, `scrollTop` du corps jusqu'en bas ; tête, pied et « Annuler » restent dans l'écran ; molette sur le voile hors du panneau (1 280 px) : `scrollY` inchangé ; touches Fin, Page suivante, Espace : inchangé ; geste du doigt (CDP `synthesizeScrollGesture`, 390 px) : inchangé ; « Annuler » : `scrollY` = valeur notée, `overflow` de la page rétabli, la molette refait défiler la page.
2. Fenêtre centrée « Nommer responsable » (`voile--centre`, `app-m1.js`) : voile plein écran, page bloquée, molette sur la fenêtre et sur le voile, clavier, doigt, fermeture.
3. Fenêtre du retrait d'une activité (`voile--centre`, plus haute que l'écran) : le voile défile en lui-même jusqu'au bout, le bouton de confirmation est atteignable, page inchangée, fermeture.
4. Fenêtre `.ov` d'`openModal` (haute de plusieurs écrans) : même contrôle, plus `overscroll-behavior:contain` lu en calcul de style.
Pour chaque ouverture, la largeur utile et la position gauche/droite de la page ne changent pas à l'ouverture ni à la fermeture. Un dernier contrôle vérifie que le guide `#tour` ouvert ne bloque pas la page. Environ 250 vérifications.

Mutations (CSS puis reconstruction, test lancé, CSS remis) :
- `.voile` remis en `position:absolute` : échec, 24 vérifications (voile et panneau à -292 px de l'écran, tête hors écran, etc.).
- Sans `overflow:hidden` sur `html` : échec, 26 vérifications (« la page derrière est bloquée », « la page ne bouge pas »).
- Sans `scrollbar-gutter:stable` : échec, 54 vérifications (largeur utile 1 265 puis 1 280 : la page se décale).
- Corps du panneau sans `overflow-y:auto` : lancé mais interrompu par moi (le test attend jusqu'à son délai sur des boutons hors écran) ; non compté.
Le CSS correct est remis et la page reconstruite : le test passe, `aucune erreur`.

## `run-all.sh`
Dernière ligne de la dernière exécution complète :
`== TOUT EST VERT : reconstruction, base et 37 tests en navigateur`
(Deux exécutions précédentes ont échoué : la première sur `debord` à cause d'un `scrollbar-gutter` permanent, corrigé comme dit plus haut ; la deuxième sur `flows`, qui passe seul avec 36/36 et a réussi à la troisième exécution complète, donc instable quand quatre navigateurs tournent ensemble, sans lien avec ce changement.)

## Captures (panneau défilé jusqu'en bas, clair)
- `/tmp/claude-0/s/776445562285/scratchpad/voile-fixe/panneau-defile-1280.png`
- `/tmp/claude-0/s/776445562285/scratchpad/voile-fixe/panneau-defile-390.png`
(Les deux montrent la tête, le pied « Annuler / Enregistrer » fixes, et le bas du corps défilé ; hauteur 700.)
