# Site public de PILIQI : principes d'aspect

Étude du 14/12/2026. L'éditeur veut un site « très moderne, rapide et beau » (`nouveau-piliqi.md`, l. 39). Ce fichier dit comment chaque page publique se dessine. Les règles de `.claude/rules/` priment sur lui. Les idées 214 à 238 (`idees-aspect.md`) en sont la forme à soumettre à l'éditeur. Le prototype `prototype/SP1-accueil-prototype.html` les applique à l'accueil. Les sites lus et leurs mesures sont dans `etude-aspect.md`.

En une phrase : le vrai logiciel, grand et net, sur un fond gris calme ; une seule police ; une seule couleur vive pour agir, et trois couleurs pour dire où se passe chaque chose ; rien d'un autre site, presque rien qui bouge, une page qui s'affiche tout de suite.

## 1. Couleurs

Toutes les couleurs viennent de quatre gammes : le gris « Gray » de la maquette (`ecrans.md`, l. 62), le vert émeraude de PILIQI, l'indigo et le bleu ciel. Ce sont les couleurs des panneaux du logiciel : indigo pour l'établissement, vert pour la société, bleu ciel pour le cabinet. Aucune autre teinte.

### Jetons

Chaque couleur est un jeton CSS. Le mode sombre ne change que les jetons.

| Jeton | Sert à | Clair | Sombre |
|---|---|---|---|
| `--fond` | fond de la page | `#ffffff` blanc | `#030712` Gray 950 |
| `--fond-2` | bandes teintées, pied | `#f9fafb` Gray 50 | `#111827` Gray 900 |
| `--fond-3` | survol du menu, image en attente | `#f3f4f6` Gray 100 | `#1f2937` Gray 800 |
| `--surface` | cartes, tuiles, bouton secondaire | `#ffffff` | `#111827` Gray 900 |
| `--bord` | filets de décor (pas une bordure utile) | `#e5e7eb` Gray 200 | `#1f2937` Gray 800 |
| `--bord-2` | bord des captures | `#d1d5db` Gray 300 | `#374151` Gray 700 |
| `--bord-fort` | bordures utiles : bouton secondaire, bouton « Menu » | `#6b7280` Gray 500 | `#6b7280` Gray 500 |
| `--texte` | titres, texte | `#111827` Gray 900 | `#f9fafb` Gray 50 |
| `--texte-2` | texte courant secondaire, menu | `#374151` Gray 700 | `#e5e7eb` Gray 200 |
| `--texte-3` | légendes, petits textes, date | `#4b5563` Gray 600 | `#9ca3af` Gray 400 |
| `--accent` | boutons principaux, liens, surtitres, focus | `#047857` Emerald 700 | `#34d399` Emerald 400 |
| `--accent-fort` | survol des liens et des boutons | `#065f46` Emerald 800 | `#6ee7b7` Emerald 300 |
| `--accent-doux` | pastille verte, encadré de relance | `#ecfdf5` Emerald 50 | `#022c22` Emerald 950 |
| `--sur-accent` | texte du bouton principal | `#ffffff` | `#022c22` Emerald 950 |
| `--etab` / `--etab-doux` | espace « Établissement » | `#4338ca` Indigo 700 / `#eef2ff` Indigo 50 | `#a5b4fc` Indigo 300 / `#1e1b4b` Indigo 950 |
| `--soc` / `--soc-doux` | espace « Société » | égaux à `--accent` / `--accent-doux` | égaux à `--accent` / `--accent-doux` |
| `--cab` / `--cab-doux` | « Votre comptable » | `#0369a1` Sky 700 / `#f0f9ff` Sky 50 | `#7dd3fc` Sky 300 / `#082f49` Sky 950 |
| `--appel-1` / `--appel-2` | bande de l'appel final, la même dans les deux modes | `#022c22` / `#064e3b` Emerald 950 / 900 | les mêmes |
| `--appel-texte` / `--appel-bouton` | texte et bouton de l'appel final | `#ecfdf5` / `#34d399` | les mêmes |

Ombres : une ombre douce pour les cartes, une ombre longue teintée de vert pour les écrans du logiciel. En sombre, les ombres deviennent noires et plus fortes.

Halo : trois taches floues, vert, indigo et bleu ciel, très pâles, derrière le haut de l'accueil, et une tache de la couleur de l'espace derrière chaque capture de carte. Ce sont des fonds CSS (`radial-gradient`), pas des images.

### Contrastes

Chaque paire ci-dessous est mesurée par `outils/contrastes.py` (formule du WCAG 2.1). Toutes passent : 4,5:1 pour le texte, 3:1 pour les bordures utiles et le contour du focus (`ecrans.md`, l. 63). Le prototype est aussi mesuré texte par texte dans le navigateur (`outils/verifier-prototype.js`) : 156 textes, contraste le plus bas 4,72 en clair et 6,13 en sombre, aucun sous le seuil.

| Usage | Clair : couleurs | Clair : contraste | Sombre : couleurs | Sombre : contraste | Seuil |
|---|---|---:|---|---:|---:|
| texte courant | `#111827 / #ffffff` | 17,74 | `#f9fafb / #030712` | 19,27 | 4,5 |
| texte sur bande teintée | `#111827 / #f9fafb` | 16,98 | `#f9fafb / #111827` | 16,98 | 4,5 |
| texte des cartes | `#111827 / #ffffff` | 17,74 | `#f9fafb / #111827` | 16,98 | 4,5 |
| texte secondaire | `#374151 / #ffffff` | 10,31 | `#e5e7eb / #030712` | 16,26 | 4,5 |
| texte secondaire sur bande | `#374151 / #f9fafb` | 9,86 | `#e5e7eb / #111827` | 14,33 | 4,5 |
| menu survolé | `#374151 / #f3f4f6` | 9,37 | `#e5e7eb / #1f2937` | 11,86 | 4,5 |
| légendes, petits textes | `#4b5563 / #ffffff` | 7,56 | `#9ca3af / #030712` | 7,93 | 4,5 |
| légendes sur bande | `#4b5563 / #f9fafb` | 7,23 | `#9ca3af / #111827` | 6,99 | 4,5 |
| légendes des cartes | `#4b5563 / #ffffff` | 7,56 | `#9ca3af / #111827` | 6,99 | 4,5 |
| liens, surtitres | `#047857 / #ffffff` | 5,48 | `#34d399 / #030712` | 10,47 | 4,5 |
| liens sur bande | `#047857 / #f9fafb` | 5,25 | `#34d399 / #111827` | 9,23 | 4,5 |
| liens des cartes | `#047857 / #ffffff` | 5,48 | `#34d399 / #111827` | 9,23 | 4,5 |
| lien survolé | `#065f46 / #ffffff` | 7,68 | `#6ee7b7 / #030712` | 13,21 | 4,5 |
| icônes et texte sur pastille verte | `#047857 / #ecfdf5` | 5,21 | `#34d399 / #022c22` | 7,88 | 4,5 |
| texte de la relance | `#111827 / #ecfdf5` | 16,84 | `#f9fafb / #022c22` | 14,5 | 4,5 |
| bouton principal | `#ffffff / #047857` | 5,48 | `#022c22 / #34d399` | 7,88 | 4,5 |
| bouton principal survolé | `#ffffff / #065f46` | 7,68 | `#022c22 / #6ee7b7` | 9,94 | 4,5 |
| étape « établissement » du fil | `#4338ca / #eef2ff` | 7,07 | `#a5b4fc / #1e1b4b` | 8,02 | 4,5 |
| rond du fil (bordure utile) | `#4338ca / #f9fafb` | 7,56 | `#a5b4fc / #111827` | 8,9 | 3,0 |
| étape « société » du fil | `#047857 / #ecfdf5` | 5,21 | `#34d399 / #022c22` | 7,88 | 4,5 |
| étape « comptable » du fil | `#0369a1 / #f0f9ff` | 5,57 | `#7dd3fc / #082f49` | 8,32 | 4,5 |
| rond du fil (bordure utile) | `#0369a1 / #f9fafb` | 5,68 | `#7dd3fc / #111827` | 10,64 | 3,0 |
| point de couleur d'une pastille | `#4338ca / #ffffff` | 7,9 | `#a5b4fc / #111827` | 8,9 | 3,0 |
| point de couleur d'une pastille | `#0369a1 / #ffffff` | 5,93 | `#7dd3fc / #111827` | 10,64 | 3,0 |
| bordure du bouton secondaire | `#6b7280 / #ffffff` | 4,83 | `#6b7280 / #030712` | 4,16 | 3,0 |
| bordure du bouton sur bande | `#6b7280 / #f9fafb` | 4,63 | `#6b7280 / #111827` | 3,67 | 3,0 |
| bordure du bouton dans une carte | `#6b7280 / #ffffff` | 4,83 | `#6b7280 / #111827` | 3,67 | 3,0 |
| contour du focus | `#047857 / #ffffff` | 5,48 | `#34d399 / #030712` | 10,47 | 3,0 |
| texte de l'appel final (haut) | `#ecfdf5 / #064e3b` | 9,23 | `#ecfdf5 / #064e3b` | 9,23 | 4,5 |
| texte de l'appel final (bas) | `#ecfdf5 / #022c22` | 14,38 | `#ecfdf5 / #022c22` | 14,38 | 4,5 |
| bouton de l'appel final | `#022c22 / #34d399` | 7,88 | `#022c22 / #34d399` | 7,88 | 4,5 |
| contour du focus sur l'appel | `#34d399 / #064e3b` | 5,06 | `#34d399 / #064e3b` | 5,06 | 3,0 |
| bordure du bouton secondaire de l'appel | `#79a698 / #064e3b` | 3,57 | `#79a698 / #064e3b` | 3,57 | 3,0 |

Règles de couleur :

- Le vert ne sert qu'à agir (boutons, liens) et à l'espace « Société ». Il ne colore jamais un grand fond, sauf l'appel final.
- Une couleur ne dit jamais seule une chose : chaque pastille porte aussi son mot (« Établissement », « Société », « Votre comptable »).
- Les filets de décor (`--bord`) peuvent rester sous 3:1, car ils ne portent aucune information. Toute bordure qui dit où cliquer prend `--bord-fort`.
- Un dégradé n'est jamais sous un texte, sauf l'appel final, dont les deux bouts sont mesurés.

## 2. Police

Une seule police : Inter, servie par PILIQI (`ecrans.md`, l. 54 : « la police Inter est servie par PILIQI »). C'est celle du logiciel : le site ressemble à ce qu'il montre.

- Un seul fichier : Inter variable, graisses 100 à 900, jeu latin, en WOFF2 : 47 Ko (`polices/inter-latin-wght-normal.woff2`). Sa licence (SIL Open Font License 1.1) est rangée à côté.
- `font-display: swap`, et une police de repli réglée sur les mesures d'Inter (`size-adjust: 107 %`, hauteurs fixées), pour que le texte ne saute pas quand Inter arrive.
- Le fichier se précharge dans l'en-tête de chaque page et se garde un an dans le cache, son nom changeant à chaque nouvelle version.
- Aucune police d'icônes : les icônes sont des dessins SVG en ligne, reprises une fois dans un `<symbol>` et appelées par `<use>`.

| Rôle | Taille | Graisse | Interligne | Interlettrage |
|---|---|---:|---:|---:|
| Titre de la page (h1) | 34 à 68 px, `clamp(2.125rem, 1.05rem + 4.3vw, 4.25rem)` | 750 | 1,04 | −0,035 em |
| Titre de section (h2) | 28 à 44 px, `clamp(1.75rem, 1.12rem + 2.15vw, 2.75rem)` | 720 | 1,1 | −0,03 em |
| Titre d'une carte | 24 à 32 px | 720 | 1,1 | −0,03 em |
| Petit titre (h3) | 17 px | 650 | 1,3 | −0,01 em |
| Chapeau | 17 à 20 px | 400, sources en 600 | 1,55 | 0 |
| Texte courant | 16 à 17 px | 400 | 1,6 | 0 |
| Petits textes, légendes | 13 à 14 px | 400 | 1,55 | 0 |
| Surtitre | 13 px, capitales | 650 | — | +0,06 em |
| Boutons | 15 px | 600 | 1,2 | 0 |
| Grand prix | 44 à 72 px, chiffres de largeur fixe | 750 | 1 | −0,04 em |

- Lignes de 75 signes au plus ; titres équilibrés (`text-wrap: balance`), paragraphes sans mot seul en dernière ligne (`text-wrap: pretty`).
- Typographie française : espace insécable avant « : », fine insécable avant « ; ? ! », espaces insécables dans les guillemets, entre un nombre et son unité (« 49 € », « 10 ans »), apostrophe courbe. Le générateur du prototype les pose sans changer le texte.
- Les montants sont en chiffres de largeur fixe (`font-variant-numeric: tabular-nums`, `ecrans.md`, l. 64).

## 3. Grille

- Contenu de 1 280 px au plus, centré. Marges de côté de 16 px sur téléphone à 32 px sur ordinateur (`clamp(16px, 4vw, 32px)`).
- Espacements par multiples de 4 px. Sections séparées de 56 à 112 px sur ordinateur, 44 px sur téléphone.
- Les sections alternent le fond blanc et la bande gris très pâle (`--fond-2`), bordée d'un filet. Aucun autre décor.
- Cinq largeurs de passage :
  - 1 220 px : le menu se replie dans le bouton « Menu » ;
  - 1 024 px : tablette, les grilles passent de cinq à trois colonnes, de quatre à deux ;
  - 760 px : une colonne, le fil devient vertical ;
  - 640 px : téléphone, boutons pleine largeur, captures agrandies sur un détail ;
  - 375 px : petit téléphone, le logo sans son nom.
- Toutes les grilles sont en `minmax(0, 1fr)` : aucun contenu ne pousse la page de côté. Le prototype n'a aucun défilement de côté de 320 à 1 440 px, menu ouvert ou fermé.

## 4. Composants

### Haut de page

- Une ligne fine au-dessus de l'en-tête : « Cabinets d'expertise comptable » (avec le point bleu ciel) et « Se connecter », à droite.
- L'en-tête reste en haut pendant la lecture : logo, cinq entrées du menu, deux boutons. Hauteur 64 px.
- Sous 1 220 px, un bouton « Menu » de 44 px ouvre toute la liste. C'est un `<details>` : il s'ouvre sans script, au doigt comme au clavier. « Essayer la démonstration » reste visible à côté du logo.
- Sous 375 px, seul le carré du logo se voit ; le nom reste lu par les lecteurs d'écran. Ainsi rien ne déborde, même à 320 px.
- Le haut de l'accueil : l'accroche en très grand, sur toute la largeur, en trois lignes au plus (23 caractères de large au plus). Dessous, deux colonnes : la phrase de la loi et l'hébergement à gauche, ce que fait PILIQI, les deux boutons et la date à droite. Une seule colonne sur téléphone, dans le même ordre.
- Fond : le halo des trois couleurs, très pâle.

### Vitrine du logiciel

- Sous le haut, le tableau de bord en grand dans un cadre clair (6 px de marge, coins de 18 px, ombre longue), et le même écran sur téléphone posé sur son coin bas à droite.
- Sur téléphone, seul l'écran du téléphone se montre, centré, dans son cadre de téléphone.
- Dessous, une légende : la pastille de l'espace et une phrase courte.
- Un clic ouvre la capture entière.

### Bande du fil (idées 158 et 159)

- Les neuf étapes, de la facture du fournisseur à la déclaration de TVA, en ronds de 44 px reliés par un trait.
- Chaque rond prend la couleur de l'espace où l'étape se fait. Le trait change de couleur avec les étapes.
- Chaque étape est un lien vers sa section de « Ce que fait PILIQI ».
- Une légende redit les trois couleurs, en mots.
- Sur téléphone, la bande devient une colonne, le trait à gauche.
- Seul mouvement : une petite lumière parcourt le trait une fois, en 2,4 s, quand on survole la bande ou qu'on y entre au clavier.

### Sections des fonctions

- Tuiles : une icône verte, un titre de 16 px, une ligne. Cinq ou quatre par rang, puis trois, deux, une. Au survol, la tuile se lève de 2 px et son bord passe au vert.
- Cartes : une par grande fonction. Pastille de l'espace, titre, deux phrases, lien « en détail », puis la capture qui sort par le bord droit de la carte, sur un halo de la couleur de l'espace.
- Deux cartes côte à côte, puis les cartes larges sur toute la largeur.
- Encadré de relance : vert très pâle, bord vert, une phrase et les deux boutons. Une fois au milieu de la page, pas plus.

### Preuves

- Section « Confiance » : le titre reste à gauche pendant qu'on lit (`position: sticky`). À droite, les preuves en liste : une icône ronde, un titre court, une phrase, un filet entre chaque.
- Aucun logo de client, aucune note, aucun avis, aucun compteur (idée 3). Les preuves sont des faits du logiciel : la loi suivie, l'hébergement en France, la conservation, la sécurité de la connexion.

### Page des prix

- Sur l'accueil : le prix en très grand, sa phrase, une capture de l'écran « Abonnement » à côté. Sur téléphone, la capture du même écran à 390 px.
- Page « Abonnements » (idée 236) : les formules en colonnes, de la base à la formule complète (`abonnements.md`, l. 25), chacune en carte. Nom, prix mensuel HT par établissement en grand, limites, liste cochée de ce qu'elle comprend.
- La formule complète est marquée « Toutes les fonctions », jamais « la plus choisie ».
- Dessous, un tableau qui compare les formules ligne par ligne. Sur téléphone, les cartes passent l'une sous l'autre et le tableau défile dans son cadre.
- Pas de prix barré, pas de bascule mensuel ou annuel tant qu'il n'y a pas de prix annuel. Les prix attendent l'accord écrit de l'éditeur (Q24.1).

### Questions fréquentes

- Une liste de `<details>` : une question par ligne, en 17 px et en 600 ; la réponse s'ouvre au clic ou au clavier. Le signe « + » devient « − ».
- Un filet entre chaque question. Zone de clic de 48 px de haut au moins.
- À l'impression, toutes les réponses s'ouvrent, sans script : `@media print { details::details-content { content-visibility: visible } }`. Vérifié dans Chromium 158 ; les navigateurs qui ne connaissent pas `::details-content` impriment les questions seules.

### Appel final

- Une bande vert très foncé, la même en clair et en sombre, avec une lueur verte en haut.
- Le titre en blanc vert, centré, sur 22 caractères de large au plus.
- Deux boutons : « Essayer la démonstration » en vert clair plein, « Inscrire ma société » en contour.
- C'est la seule grande surface de couleur de la page.

### Pied

- Fond gris très pâle. Trois colonnes : le logo, la ligne de l'hébergement et la ligne de la loi ; les pages du site ; les pages légales.
- Dessous, la ligne de l'idée 235 (rien d'un autre site, aucune mesure, aucun bandeau), puis la date du texte. Le prototype ne la montre pas encore : il garde le contenu de l'accueil en cours.
- Sur téléphone, deux colonnes de liens, chaque lien haut de 32 px au moins.

## 5. Montrer le logiciel

Le logiciel est la meilleure image du site. On le montre tel qu'il est, jamais retouché.

- **Cadre.** Ordinateur : un cadre gris clair, fin, aux coins arrondis, sans barre de navigateur dessinée. Téléphone : un bord sombre de 7 px aux coins de 34 px. Le cadre suit le mode sombre.
- **Recadrage.** Chaque capture perd sa bande d'annotation et le haut du navigateur. On garde la partie qui prouve la phrase à côté : la liste des clôtures pour la caisse, le tableau des charges pour le comptable. Le recadrage est fait une fois, par un script (`outils/recadrer.py`), qui garde la trace de chaque boîte (`outils/recadrages.json`).
- **Tailles.** Chaque capture existe en WebP en deux à cinq largeurs (de 390 à 2 400 px). Le navigateur prend la bonne avec `srcset` et `sizes`. Largeur et hauteur sont écrites : rien ne bouge au chargement.
- **Clair et sombre.** Chaque capture a sa jumelle sombre, choisie par `<picture>` et `prefers-color-scheme`. Aucun script.
- **Zoom sur un détail.** Sur téléphone, une capture large serait illisible. Elle s'agrandit à 135 % ou 220 % dans son cadre, qui coupe le reste : on lit les premières colonnes. Quand la capture du même écran à 390 px est propre, on la prend à la place.
- **Suite d'écrans.** La bande du fil montre l'ordre des choses : chaque étape mène à son écran, dans sa section. Les cartes suivent le même ordre.
- **Petit mouvement.** Le téléphone de la vitrine monte une fois, en 0,7 s, à l'arrivée sur la page. C'est tout.
- **Chargement.** Seule l'image du haut se charge tout de suite (`fetchpriority="high"`). Les autres se chargent quand on s'en approche (`loading="lazy"`).
- **Source.** En production, les captures se refont depuis la démonstration publique (idée 234), qui « ne montre que ce que PILIQI fait en production » (`demonstration.md`, l. 21).

## 6. Mouvement

- Tout le mouvement est en CSS. Aucun script, aucune bibliothèque d'animation, aucune vidéo.
- Deux mouvements sur l'accueil : le téléphone qui monte une fois (0,7 s) et la lumière du fil au survol (2,4 s, une fois).
- Ailleurs, seulement des retours de survol : une tuile se lève de 2 px, une flèche avance de 3 px, en 0,15 s.
- Rien ne bouge seul plus de cinq secondes : le niveau AA le demande pour tout ce qui bouge sans qu'on le demande.
- Ni carrousel, ni compteur qui défile, ni effet au défilement, ni contenu qui n'apparaît qu'au défilement.
- Les animations sont écrites dans `@media (prefers-reduced-motion: no-preference)`. Sous `reduce`, une règle de sûreté coupe tout : `animation: none`, `transition: none`. Vérifié sur le prototype : 0 animation, 0 transition, à 390 et 1 280 px.

## 7. Mode sombre

- Le site suit le thème de l'appareil, par `prefers-color-scheme`. Pas de bouton, rien de gardé dans le navigateur : un choix gardé serait un traceur (`ecrans.md`, l. 43 : « Tout ce que PILIQI écrit ou lit dans le navigateur, témoin ou stockage, est un traceur »).
- `color-scheme: light` et `dark` sont déclarés, avec une couleur de barre (`theme-color`) pour chaque mode.
- Chaque jeton, chaque capture et chaque ombre a sa valeur sombre. Le fond sombre est presque noir (Gray 950) ; les cartes sont un cran plus claires (Gray 900).
- Le contraste se vérifie dans les deux modes (`ecrans.md`, l. 63).

## 8. Budget de vitesse

Chaque page publique tient ce budget. Un test en navigateur le contrôle (Playwright, le seul outil Node permis : `outillage.md`, l. 30).

| Mesure | Budget | Prototype de l'accueil | Médiane des 29 sites lus |
|---|---|---:|---:|
| HTML et CSS, compressés | moins de 100 Ko | 13,3 Ko | — |
| Scripts | aucun cadriciel ; aucun script pour lire la page | 0 | 50 |
| Domaines d'autres sites | 0 (`ecrans.md`, l. 54) | 0 | 19 |
| Polices | 1 fichier, moins de 50 Ko | 1 fichier, 47 Ko | 4 |
| Requêtes du premier écran | moins de 15 | 4 sur ordinateur, 3 sur téléphone | 137 en tout |
| Poids du premier chargement | moins de 500 Ko sur ordinateur, 300 Ko sur téléphone | 180 Ko et 129 Ko | 3 240 Ko et 2 777 Ko |
| Une image | WebP, à la largeur affichée, 150 Ko au plus | 118 Ko au plus (2 400 px) | — |
| Plus grand affichage (LCP), téléphone en 4G simulée | moins de 1,5 s | 0,5 s, mesuré sur cette machine | 4,0 s |
| Décalage de la mise en page (CLS) | 0 | 0 | 0,014 |

- Le serveur compresse le HTML et le CSS (Brotli ou gzip) et garde un an dans le cache la police, la feuille de style et les images, leur nom changeant à chaque version.
- Le plus grand affichage du haut est un texte, pas une image : il ne dépend que du HTML et de la police.
- Les mesures du prototype viennent d'un serveur local sans compression ; celles des sites passent par Internet et un mandataire. Elles disent l'ordre de grandeur, pas une course.

## 9. Accessibilité AA

Les pages publiques visent le niveau AA du WCAG 2.1 (`ecrans.md`, l. 41). Aucun texte ne dit le site « conforme » (`ecrans.md`, l. 65).

- Un lien « Aller au contenu » en premier, visible au focus.
- Contour du focus de 3 px, de la couleur d'action, écarté de 3 px, visible dans les deux modes et sur l'appel final.
- L'ordre du clavier suit l'ordre de lecture. Le menu replié s'ouvre et se ferme au clavier. Sur le prototype : 64 arrêts, tous avec un contour.
- Boutons et bouton « Menu » de 44 px de haut au moins ; liens du pied de 32 px au moins.
- Un seul titre principal par page, des titres dans l'ordre.
- Chaque capture a un texte de remplacement qui dit ce qu'elle montre. Les icônes de décor sont cachées aux lecteurs d'écran.
- Une couleur ne dit jamais seule une chose.
- Tout tient à 320 px de large, sans défilement de côté ; le zoom du navigateur à 200 % ne coupe donc rien (à 1 280 px, la page se lit alors comme à 640 px). Vérifié sur le prototype de 320 à 1 440 px.
- Le texte seul agrandi à 200 % ne déborde pas non plus, de 320 à 1 440 px : les boutons, les liens du pied et l'en-tête passent à la ligne, et un mot trop long se coupe (`overflow-wrap`).
- Mode de contraste forcé (`forced-colors: active`) : les boutons, cartes et cadres gardent un bord visible.
- Un test en navigateur mesure le contraste de chaque texte affiché, en clair et en sombre, à 390 et 1 280 px (`ecrans.md`, l. 63 et 64).

## 10. En production

- Feuille de style écrite à la main (`ecrans.md`, l. 61), sans outil Node. Une seule feuille pour toutes les pages publiques, dans un fichier servi par PILIQI, gardée dans le cache. Si elle reste dans la page, la balise `<style>` porte le nonce de la politique de contenu (`ecrans.md`, l. 57 : « `style-src 'self' 'nonce-…'` »).
- Aucun attribut `style` dans les pages publiques, même si la politique les permet.
- Aucun script. Le menu, les questions et le mode sombre marchent sans.
- Images et police servies par PILIQI (`img-src 'self'`, `font-src 'self'`).
- Aucun bandeau de cookies : le site ne pose que des témoins exemptés (`ecrans.md`, l. 41 et 43).

## 11. Ce qui distingue le site de PILIQI

Chaque principe ci-dessous est une idée vue sur un site du lot, puis adaptée aux règles de PILIQI. Rien n'est copié : ni texte, ni image, ni nom. La dernière colonne dit comment le principe respecte les règles, avec la ligne citée.

| Principe | Vu chez | Adapté pour PILIQI | Comment il respecte les règles |
|---|---|---|---|
| Le vrai logiciel, grand, au premier écran | Linear, qui montre son logiciel en entier sous le titre | Le tableau de bord de PILIQI, capture de la maquette puis de la démonstration, jamais retouchée | `demonstration.md`, l. 21 : « Elle ne montre que ce que PILIQI fait en production » |
| Ordinateur et téléphone ensemble | Pennylane, qui pose un téléphone à côté de l'écran | Le même écran 001 sur les deux, en CSS seul, sans photo de bureau | `ecrans.md`, l. 36 : « L'application de PILIQI est le site ouvert sur un téléphone, sans application à installer » |
| Une seule couleur vive sur des gris | Ramp, son jaune seul sur des gris et des beiges | Le vert de PILIQI, sur le gris de la maquette | `ecrans.md`, l. 62 : « Le gris des écrans est le gris « Gray » de la maquette » |
| Une seule police de la famille d'Inter | Linear, Inter Variable seule pour le texte | Inter, un fichier de 47 Ko, servi par PILIQI | `ecrans.md`, l. 54 : « la police Inter est servie par PILIQI » |
| Titre court, très grand, serré | Notion, son titre centré en noir sur blanc | L'accroche de l'idée 7, de 34 à 68 px, en graisse 750 | `nouveau-piliqi.md`, l. 36 : « fluide, simple, moderne et convaincante » |
| De l'air, une idée par section | Linear, presque un écran par idée | Sections de 56 à 112 px, une idée chacune | `nouveau-piliqi.md`, l. 39 : « très moderne, rapide et beau » |
| Captures recadrées sur un détail | Ramp, ses petites cartes de captures | Recadrage sans la bande d'annotation, zoom de 135 % ou 220 % sur téléphone | `demonstration.md`, l. 24 : « elle n'a ni les annotations de travail » |
| Un schéma qui relie les choses | Qonto, son schéma des intégrations en cercle | La bande du fil : neuf étapes reliées, chacune dans la couleur de son espace | `nouveau-piliqi.md`, l. 38 : « chaque fonction reliée aux autres » |
| Prix en colonnes simples, liste cochée | Shine, sa page des prix sur un écran | Formules de la base à la complète, sans « la plus choisie », sans prix barré | `abonnements.md`, l. 25 : « de la formule de base à la formule complète » |
| Questions dépliables | Shine, ses questions dépliables | `<details>` sans script, ouvertes à l'impression | `ecrans.md`, l. 26 : un geste d'affichage « n'appelle jamais le serveur » |
| Bande sombre pour finir | Pennylane, sa bande sombre en bas de page | L'appel final vert très foncé, le même dans les deux modes | `ecrans.md`, l. 63 : contraste vérifié « dans les deux modes » |
| Aucun tiers | Inqom, qui n'en charge aucun | Aucun : ni police, ni mesure, ni vidéo d'un autre site | `ecrans.md`, l. 54 : « Aucune page ne charge rien d'un autre site » ; l. 43 : « aucune mesure d'audience » |
| Mode sombre qui suit l'appareil | Vercel, le seul du lot | Suivi de l'appareil, sans bouton ni choix gardé | `ecrans.md`, l. 43 : « Tout ce que PILIQI écrit ou lit dans le navigateur […] est un traceur » |
| Mouvement réduit respecté jusqu'au bout | Alan, qui arrête tout et montre un bouton pause | Deux mouvements en CSS, coupés sous `reduce`, aucun de plus de cinq secondes | `ecrans.md`, l. 65 : « Le niveau AA vaut partout : […] les pages publiques » |
| Une page qui ne bouge pas au chargement | Vercel, à un CLS de 0 sur ordinateur et sur téléphone | Tailles des images écrites, police de repli réglée : CLS de 0 | `nouveau-piliqi.md`, l. 39 : « rapide » |
| Une page légère | Inqom, 1 Mo et aucun tiers | 180 Ko en tout, 4 requêtes, aucun script | `nouveau-piliqi.md`, l. 39 : « rapide » ; `ecrans.md`, l. 54 : « Aucune page ne charge rien d'un autre site » |
| Des écrans réels du métier | Hiboutik, son écran de caisse tel quel | La caisse sécurisée, les clôtures, la facture électronique, les charges vues par le comptable | `nouveau-piliqi.md`, l. 38 : « le site présente tout ce que les sociétés font dans PILIQI » |

### Propre à PILIQI, vu sur aucun site du lot

Ces principes ne viennent d'aucun site lu. Ils viennent des règles de PILIQI ou de son logiciel.

| Principe | D'où il vient | Comment il respecte les règles |
|---|---|---|
| Trois couleurs pour trois espaces : indigo, vert, bleu ciel | Les panneaux du logiciel ; aucune règle ne le fixe : c'est l'idée 214, soumise à l'éditeur | `ecrans.md`, l. 64 : « chaque état a une couleur et un mot » (chaque pastille porte son mot) ; l. 63 : contraste AA, vérifié plus haut |
| Pas de fenêtre de cookies | La règle ; à l'inverse de Tiime, dont la fenêtre cache la moitié du premier écran | `ecrans.md`, l. 41 : « aucun bandeau » ; une ligne du pied le dit (idée 235) |
| Le lieu des données dit en haut | La règle de l'hébergement | `outillage.md`, l. 73 : « Vos données et leurs sauvegardes sont hébergées en France, chez Scaleway. » |
| La loi en haut et au pied | La décision de l'éditeur sur la loi | `nouveau-piliqi.md`, l. 37 : « se lit en haut de l'accueil » et « le pied de chaque page la redit en une ligne » |
| Montants en chiffres de largeur fixe | La règle des écrans | `ecrans.md`, l. 64 : « les montants s'alignent à droite, en chiffres de largeur fixe » |
