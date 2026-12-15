# Site public de PILIQI : idées d'aspect (idées 214 à 238)

Étude de l'aspect du 14/12/2026 (décision de l'éditeur : un site « très moderne, rapide et beau »). Ces idées complètent celles de `idees-des-pages.md` (1 à 213, puis 300 à 307), sans en changer aucune, et prennent les numéros libres à partir de 214. Elles disent comment les pages se présentent. L'étude des sites et ses mesures sont dans `etude-aspect.md`, le style complet dans `principes.md`, le prototype de l'accueil dans `prototype/SP1-accueil-prototype.html`.

## Comment répondre

- Même façon que pour les idées de `idees-des-pages.md` : sans réponse, chaque idée « Forme » ou « Contenu » est retenue et chaque question prend son option a, recommandée.
- Répondez par numéros, par exemple : « oui 214 à 221, 222 : b ».
- **Forme** : comment la page ou la section se présente. **Contenu** : une phrase prête pour la page, avec sa règle citée. **Question** : un choix qui vous revient, l'option recommandée en premier.
- Le fichier `idees-aspect.json`, à côté, porte les mêmes idées, mot pour mot.

## Tout le site

### Le style

**214. Forme.** Trois couleurs disent les trois espaces de PILIQI, partout sur le site : indigo pour l'établissement, vert émeraude pour la société, bleu ciel pour le comptable, les couleurs de leurs panneaux dans le logiciel. Elles teintent les pastilles, les ronds du fil et le halo des cartes. Le vert de PILIQI sert aux boutons et aux liens ; tout le reste est dans le gris « Gray » de la maquette. Chaque paire de couleurs est calculée : 4,5:1 au moins pour le texte, 3:1 pour les grands textes et les bordures utiles, en clair comme en sombre (tableau de `principes.md`).

**215. Question.** La police du site public.
- a. (recommandée) Inter seule, servie par PILIQI, la même que dans le logiciel : un fichier de 47 Ko pour toutes les graisses. Les titres se distinguent par leur taille, leur graisse (750) et un interlettrage serré. C'est la police que nomme la règle des écrans (« la police Inter est servie par PILIQI »), et le site ressemble ainsi au logiciel qu'il montre.
- b. Archivo pour les titres et IBM Plex Sans pour le texte, comme le dessin en cours, servies par PILIQI : au moins deux fichiers de plus à charger. Aujourd'hui, les pages en cours les nomment sans les servir : un appareil qui ne les a pas montre une police de remplacement.

**216. Forme.** Les titres sont grands et serrés : 34 à 68 px pour le titre de la page, 28 à 44 px pour celui d'une section, en graisse 720 à 750, l'interlettrage resserré. Le texte courant fait 16 px, interligne 1,6, 75 signes au plus par ligne ; le chapeau, 17 à 20 px. Les tailles suivent la largeur de l'écran, sans palier. La typographie française est tenue : espace insécable avant les deux-points et dans les guillemets, espace fine avant le point-virgule, le point d'exclamation et le point d'interrogation, apostrophe courbe.

**217. Forme.** Une grille simple : un contenu large de 1 280 px au plus, des marges de 16 px sur téléphone à 32 px sur ordinateur, des espacements par multiples de 4 px, des sections séparées de 56 à 112 px. Les sections alternent fond blanc et bande gris très pâle, sans autre décor. Quatre largeurs de passage : 1 220 px (menu replié), 1 024 px (tablette), 760 px (une colonne), 640 px (téléphone). Aucune page ne défile de côté, à 390 px comme à 1 280 px.

### L'en-tête

**218. Forme.** L'en-tête reste en haut de l'écran pendant la lecture. Au-dessus, une ligne fine porte « Cabinets d'expertise comptable » et « Se connecter » ; dessous, le logo, les cinq entrées du menu (idée 1) et les deux boutons (idée 2). Sous 1 220 px, un bouton « Menu » ouvre la liste entière, sans script, et « Essayer la démonstration » reste visible à côté du logo. Sous 375 px, seul le carré du logo se voit, le nom restant lu par les lecteurs d'écran : rien ne déborde, même à 320 px.

## Accueil

### Le haut

**219. Forme.** Le haut de l'accueil : l'accroche (idée 7) sur toute la largeur, en trois lignes. Dessous, deux colonnes : à gauche l'idée 156, ses trois sources en gras, puis la ligne de l'hébergement (idée 100) ; à droite les idées 8 et 9, les deux boutons et la date. Sur téléphone, tout passe en une colonne, dans le même ordre (idée 157).

**220. Forme.** Sous le haut, l'écran du tableau de bord (écran 001, idée 13) dans un cadre clair à l'ombre douce, et le même écran sur téléphone, posé sur son coin bas à droite : on voit d'un coup que PILIQI est le même sur ordinateur et sur téléphone. Sur téléphone, seul l'écran du téléphone se montre, dans son cadre. La légende porte la pastille de l'espace (« Établissement »). Un clic ouvre la capture entière.

## Tout le site

### Les images

**221. Forme.** Chaque capture est recadrée sans sa bande d'annotation, jamais retouchée, et réduite en WebP en quatre ou cinq largeurs, le navigateur prenant la bonne (`srcset` et `sizes`). Sa jumelle sombre vient avec le mode sombre de l'appareil. Chaque image a sa largeur et sa hauteur écrites, pour que rien ne bouge au chargement. Seule l'image du haut se charge tout de suite, les autres quand on s'en approche. Sur téléphone, un tableau large se montre agrandi sur ses premières colonnes, le cadre coupant le reste, ou par la capture du même écran à 390 px quand elle est propre.

## Accueil

### Ce que vous faites avec PILIQI

**222. Question.** La bande du fil (idée 159), dessinée aussi sur l'accueil ?
- a. (recommandée) Oui, dans la section « Ce que vous faites avec PILIQI », entre l'idée 158 et les cinq verbes : les neuf étapes en ronds reliés, chacune de la couleur de l'espace où elle se fait (idée 214) et menant à sa section de « Ce que fait PILIQI » ; en colonne sur téléphone. Le lien « Tout ce que fait PILIQI » reste dessous. L'idée 158 dit que chaque étape part de la précédente : la bande le montre d'un coup d'œil, sans section de plus (l'accueil reste à dix sections, idée 161).
- b. Non : l'accueil garde seulement le lien vers la bande (idée 161).

## Tout le site

### Les trois espaces

**223. Forme.** Une pastille dit où se passe ce que montre chaque carte et chaque image : « Établissement », « Société » ou « Votre comptable », avec le point de sa couleur (idée 214). Sous la bande du fil, une légende redit les trois couleurs : « Dans chaque établissement », « Dans l'espace de la société », « Avec votre comptable ». Le visiteur voit, sans lire, où chaque chose se fait.

## Accueil

### Les fonctions

**224. Forme.** Les sections 4 à 7 de l'idée 13 (Facture électronique, Caisse sécurisée, Plusieurs établissements, Votre expert-comptable) deviennent quatre cartes : deux côte à côte, puis deux en pleine largeur. Chacune porte sa pastille, son titre, ses phrases, son lien « en détail » et une capture qui déborde du bord droit de la carte, sur un halo de la couleur de son espace. Les sections gardent leur ordre et leur texte ; l'accueil reste à dix sections.

### Le bouton du milieu

**225. Question.** La place des boutons du milieu de l'accueil (idée 2) ?
- a. (recommandée) Dans un encadré vert pâle, juste après les quatre cartes des fonctions, avec la phrase de l'idée 136 : c'est le milieu réel de la page, après ce que fait PILIQI, et la phrase dit en une ligne pourquoi essayer.
- b. Dans la section « Caisse sécurisée », comme le dessin en cours, sans phrase.

### Confiance

**226. Forme.** La section « Confiance » : sur ordinateur, le titre reste à gauche pendant qu'on lit ; à droite, cinq preuves en liste, chacune une icône ronde, un titre court et la phrase de son idée (124, 99, 110, 111, 12), séparées par un filet. Le lien « Sécurité et données » est sous le titre. Aucun logo de client, aucune note, aucun avis (idée 3).

### Abonnements

**227. Forme.** La section « Abonnements » met le prix en très grand, puis la suite de sa phrase, l'idée 112 et le lien ; à droite, la capture de l'écran « Abonnement ». Sur téléphone, la capture devient celle du même écran à 390 px, lisible sans zoom.

### L'appel final

**228. Forme.** L'appel final est une bande vert très foncé, la même en clair et en sombre, avec son titre en blanc et les deux boutons : « Essayer la démonstration » en vert clair, « Inscrire ma société » en contour. C'est la seule grande surface de couleur de la page : l'œil s'y arrête.

## Tout le site

### Le pied

**229. Forme.** Le pied, sur fond gris très pâle : à gauche le logo, la ligne de l'hébergement et celle de la loi (idée 157) ; au milieu les pages du site ; à droite les pages légales ; dessous, la date du texte. Sur téléphone, deux colonnes de liens, chaque lien haut de 32 px au moins.

### Le mouvement

**230. Forme.** Le mouvement est rare et fait en CSS, sans script. Sur l'accueil, l'écran du téléphone monte une fois, en 0,7 s, et une petite lumière parcourt une fois la bande du fil, en 2,4 s, quand on la survole ou qu'on y entre au clavier ; ailleurs, une carte ou une tuile se lève de 2 px au survol. Ni vidéo qui se lance seule, ni carrousel, ni effet au défilement, ni contenu qui n'apparaît qu'au défilement : tout se lit, même sans script. Rien ne bouge seul plus de cinq secondes, ce qu'exige le niveau AA pour tout ce qui bouge sans qu'on le demande. Quand l'appareil demande moins d'animations, plus rien ne bouge ni ne glisse (contrôlé dans le prototype : aucune animation).

### Le mode sombre

**231. Forme.** Le site suit le thème de l'appareil, clair ou sombre, sans bouton et sans rien garder dans le navigateur : un choix gardé serait un traceur (`ecrans.md`). Chaque couleur a sa valeur sombre, chaque capture sa jumelle sombre, et le contraste est vérifié dans les deux modes.

### La vitesse

**232. Forme.** Chaque page publique tient un budget, vérifié par un test en navigateur (Playwright, le seul outil Node permis) : HTML et CSS sous 100 Ko compressés ; aucun cadriciel JavaScript ; aucune requête vers un autre site ; une seule police, en un fichier de moins de 50 Ko ; des images en WebP avec `srcset`, de 150 Ko au plus chacune, chargées tard sous le premier écran ; moins de 15 requêtes et moins de 500 Ko sur ordinateur (300 Ko sur téléphone) pour le premier chargement ; le plus grand affichage (LCP) sous 1,5 s au profil 4G du téléphone ; aucun décalage de la mise en page (CLS 0). L'accueil prototype pèse 13,3 Ko compressés et 129 Ko en tout sur téléphone, en 3 requêtes.

### L'accessibilité

**233. Forme.** Chaque page publique vise le niveau AA (`ecrans.md`) : un lien « Aller au contenu » en premier, un contour de focus de 3 px visible dans les deux modes, l'ordre du clavier égal à l'ordre de lecture, le menu replié ouvert au clavier, des cibles de 44 px au moins, un texte de remplacement pour chaque capture qui dit ce qu'elle montre, un seul titre principal. Un test en navigateur mesure le contraste de chaque texte affiché, en clair et en sombre, à 390 et 1 280 px.

### Les images

**234. Question.** D'où viennent les images du site, à la mise en production ?
- a. (recommandée) De la démonstration publique : ses données fictives fixes sont justes, elle « ne montre que ce que PILIQI fait en production » et n'a « ni les annotations de travail » (`demonstration.md`). Les captures se refont depuis elle à chaque mise en production qui change un écran, en clair, en sombre et à 390 px, son bandeau « Démonstration » recadré. Le site montre alors ce que le visiteur peut essayer. Plusieurs captures de la maquette portent encore des marques « Ajout » en pointillés, et l'une (« Établissements », 390 px, sombre) a une ligne d'en-tête de tableau restée claire.
- b. Des captures de la maquette de travail, recadrées comme dans le prototype.

### Le pied

**235. Contenu.** « Ce site ne charge rien d'un autre site et ne mesure pas votre visite ; il n'a pas de bandeau de cookies, car il ne pose que des témoins exemptés de consentement, listés dans « Cookies et traceurs ». »
- Source : `ecrans.md` (« Aucune page ne charge rien d'un autre site (la police Inter est servie par PILIQI). ») et (« aucun bandeau, tous les témoins servant la connexion ou sa sécurité ») et (« il n'en pose que d'exemptés de consentement, chacun listé dans « Cookies et traceurs » avec sa finalité et sa durée ») et (« aucune mesure d'audience »). Dans le pied de chaque page, sous la ligne de l'hébergement.

## Abonnements

### La page

**236. Forme.** La page « Abonnements » montre les formules en colonnes, de la formule de base à la formule complète, chacune en carte : son nom, son prix mensuel HT par établissement en grand, ses limites, puis ce qu'elle comprend en liste cochée. La formule complète est marquée « Toutes les fonctions », jamais « la plus choisie » (idée 3). Dessous, un tableau compare les formules ligne par ligne ; sur téléphone, les cartes passent l'une sous l'autre et le tableau défile dans son cadre. Pas de bascule mensuel ou annuel tant qu'aucun prix annuel n'existe.

## Aide et contact

### Les questions

**237. Forme.** Les questions fréquentes (idée 135) se lisent en liste dépliable, sans script : une question par ligne, la réponse ouverte au clic ou au clavier, le signe « + » devenant « − ». À l'impression, toutes les réponses s'ouvrent.

## Accueil

### Abonnements

**238. Question.** Le prix de l'accueil, maintenant qu'il y aura plusieurs formules (décision de l'éditeur du 14/12/2026, `abonnements.md` : « de la formule de base à la formule complète ») ? Le dessin en cours et le prototype disent « 49 € HT par établissement ouvert et par mois, tout compris » (option a de la question 24.1), que cette décision dépasse.
- a. (recommandée) Le grand chiffre devient le prix de la formule de base, « à partir de … € HT par établissement et par mois », sans « tout compris » ; les formules se comparent sur la page « Abonnements » (idée 236). Le chiffre attend l'accord écrit de l'éditeur (Q24.1).
- b. Aucun prix sur l'accueil, seulement le lien « Les abonnements, en détail ».
