# Étude : un site public très moderne, rapide et beau

Décision de l'éditeur du 14/12/2026 (`/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, ligne « Site public, aspect et comparaison ») : le site est très moderne, rapide et beau. Claude étudie les sites comparables à PILIQI, en reprend les idées sans rien copier (ni texte, ni image, ni nom) et les adapte à PILIQI et à ses règles.

Deux études du 09 et 10/12/2026 ont déjà lu ces sites pour leur **contenu** : ce qu'ils disent, dans quel ordre, ce qui convainc. Ne les refais pas. Ton étude porte sur ce qu'elles n'ont pas regardé : **l'aspect, la façon de montrer le logiciel, le mouvement, la vitesse et le téléphone**. Elle donne à PILIQI son propre style de site, meilleur que les autres.

Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/comparaison/site/`. Tu ne touches à aucune page de la maquette, ni aux règles, ni au cahier. Tu ne fais aucun commit et tu ne lances aucun agent. Lance Python avec `python3 -I`.

## Vie privée

- Tu ne fais que lire des pages publiques et des recherches générales.
- Tu n'envoies à aucun site rien sur PILIQI, son éditeur ou ce projet : ni nom, ni adresse, ni texte du projet.
- Aucun compte, aucun formulaire rempli, aucune démo demandée, aucun e-mail laissé.

## Lire d'abord

- Les règles du site :
  - `/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, lignes du site public ;
  - `/home/user/piliqiediteur/.claude/rules/ecrans.md`, en entier. Note surtout les points suivants :
    - aucune page ne charge rien d'un autre site, et la police Inter est servie par PILIQI (l. 54) ;
    - la politique de contenu (`default-src 'self'`) ;
    - les traceurs (l. 43) ;
    - le niveau AA, en clair et en sombre (l. 63 et 64) ;
    - les écrans du téléphone ;
    - un geste qui ne change que l'affichage n'appelle jamais le serveur.
- Les idées du site : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.md`, idées 1 à 213. Lis surtout les « Forme ».
- Les deux études de contenu, dans le même dossier : `etude-des-sites-gestion.md` et `etude-des-sites-caisse-et-metiers.md`. Lis leurs sections 3 et 5 en entier et leurs fiches en survol. Elles te donnent la liste des sites et ce qui est déjà relevé.
- Le site actuel de la maquette : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public/`.
  - Ses pages HTML et leurs captures `*-clair-1280*.webp` et `*-clair-390*.webp`. Regarde quelques captures avec l'outil de lecture d'images.
  - Un autre travail redessine ces pages en ce moment : lis-les, ne les change pas.
  - Lis aussi `/tmp/claude-0/s/776445562285/scratchpad/site-public/consignes-dessin.md`.

## Ce que tu regardes

1. **Les sites comparables**, au moins quinze. Prends-les dans les deux études, plus tout autre site sérieux qui manque :
   - caisse et commerce : par exemple SumUp, Zettle, Square, Lightspeed, Zelty, L'Addition, Tiller, Hiboutik, Tactill, Shopify POS ;
   - facturation, gestion, comptabilité et cabinets : par exemple Pennylane, Qonto, Shine, Tiime, Indy, Axonaut, Sellsy, Odoo, Inqom.
2. **Les sites de logiciels connus pour leur aspect**, au moins huit, pour les façons de faire les plus modernes. Par exemple : Stripe, Linear, Vercel, Notion, Mercury, Ramp, Alan, Payfit, Swile, Spendesk.

Pour chaque site, une fiche courte :
- comment il montre le logiciel : vraie capture, capture animée, maquette dessinée, vidéo, démonstration qu'on manipule ;
- le haut de page ;
- le rythme des sections ;
- les couleurs, les polices, les illustrations ;
- le mouvement : quoi bouge, quand, et ce que voit quelqu'un qui demande moins d'animations ;
- la page des prix ;
- le téléphone (capture à 390 px) ;
- le mode sombre ;
- ce qui le rend beau ou daté ;
- ce qui ralentit.

**La vitesse, mesurée.** Avec Playwright et le Chromium déjà installé (`require('playwright')`, `chromium.launch()`, aucune installation), charge la page d'accueil, sans cliquer sur aucun bandeau. Note :
- le poids transféré ;
- le nombre de requêtes ;
- les domaines tiers ;
- les scripts ;
- les polices ;
- le temps du plus grand élément affiché (LCP, par `PerformanceObserver`) ;
- le décalage de mise en page (CLS).

Écris les mesures dans un tableau. Si le réseau refuse un site, note-le et passe au suivant ; ne contourne rien.

Prends des captures pour toi (facteur 1, dans `comparaison/site/captures/`). Elles ne servent qu'à ton étude et ne vont jamais dans la maquette.

## Ce que tu rends

1. **`etude-aspect.md`** : les fiches, le tableau des mesures, puis « Ce qui rend un site de logiciel moderne et beau en 2026 » et « Ce qui le rend lent ou daté ». Chaque fois, dis quel site le montre, en une phrase, sans citer ses textes.
2. **`principes.md`** : le style propre au site de PILIQI.
   - **Couleurs.** Clair et sombre, chaque paire contrôlée à 4,5:1 au moins pour le texte.
   - **Polices.** Inter, servie par PILIQI, avec ses tailles et ses graisses.
   - **Grille et espacements.**
   - **Composants** : haut de page, montre du logiciel, bande du fil (idées 158 et 159), sections de fonctions, preuves, page des prix, questions fréquentes, appel final, pied.
   - **Façon de montrer le logiciel.** Ce sont les vrais écrans de la maquette. Dis comment les mettre en scène : cadre, recadrage, zoom sur un détail, suite d'écrans, petit mouvement en CSS seul.
   - **Mouvement.** CSS seul, jamais au défilement lourd, et rien qui bouge sous `prefers-reduced-motion`.
   - **Budget de vitesse**, par exemple :
     - HTML et CSS de la page sous 100 Ko compressés ;
     - aucun cadre JavaScript ;
     - aucune requête vers un autre site ;
     - images WebP ou AVIF à plusieurs tailles (`srcset`), chargées tard sous la ligne de flottaison ;
     - le plus grand élément affiché en moins de 1,5 s sur une connexion 4G ;
     - aucun décalage de mise en page.
   - **Accessibilité AA**, au clavier et pour qui demande moins d'animations.
   - **Ce qui distingue le site de PILIQI.** Pour chaque principe, dis d'où vient l'idée (« vu chez X, adapté ») et comment il respecte les règles, avec la ligne citée.
3. **`idees-aspect.md` et `idees-aspect.json`** : idées nouvelles pour le site, numérotées à partir de 214, dans la forme de `idees-des-pages.md` et `.json` (mêmes clés). Elles sont surtout de type « Forme ».
   - Une idée de contenu que les deux études n'ont pas relevée peut s'y ajouter. Elle doit être vraie selon les règles, avec sa ligne citée.
   - Une idée qui demande une décision de l'éditeur est une « Question », avec son option a recommandée.
4. **`prototype/SP1-accueil-prototype.html`** : l'accueil du site redessiné selon tes principes, avec le même contenu que la page actuelle (textes et images des idées), pour juger le style.
   - Il est autonome : CSS dans la page, aucune ressource d'un autre site. Les images sont les captures de la maquette, appelées par un chemin relatif vers `en-cours/` ou copiées dans `prototype/`.
   - Capture-le en clair et en sombre, à 1280 et 390, facteur 2, en WebP : `prototype/SP1-prototype-<clair|sombre>-<1280|390>.webp`.
   - Mesure-le comme les autres sites (poids, requêtes, LCP, CLS) et compare-le aux mesures des sites étudiés.
   - Vérifie qu'il n'a aucun défilement de côté à 390 et 1280, et que son contraste est AA dans les deux modes.

Rends à la fin un compte rendu court, en français simple :
- les sites lus et ceux refusés ;
- les cinq idées d'aspect les plus fortes ;
- le budget de vitesse ;
- les mesures du prototype face aux autres sites ;
- les questions ;
- ce qui reste douteux.
