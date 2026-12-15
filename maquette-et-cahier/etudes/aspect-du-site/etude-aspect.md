# Site public de PILIQI : étude de l'aspect des sites comparables

Étude du 14/12/2026, après la décision de l'éditeur : le site public doit être « très moderne, rapide et beau ». Elle ne reprend pas le contenu, déjà étudié dans `etude-des-sites-gestion.md` et `etude-des-sites-caisse-et-metiers.md`. Elle regarde la forme : comment chaque site montre son logiciel, son haut de page, son rythme, ses couleurs et ses polices, son mouvement, sa page des prix, son téléphone, son mode sombre, et ce qui le ralentit.

Aucune phrase des sites n'est citée : les titres sont décrits, jamais recopiés. Les noms des sites ne servent qu'ici et dans `principes.md` ; les idées (`idees-aspect.md`) n'en nomment aucun.

## Ce qui a été lu

- 30 sites essayés, le 14/12/2026 entre 23 h 22 et 23 h 47 (heure de Paris), chacun en trois passages : ordinateur clair, ordinateur sombre avec mouvement réduit, téléphone 4G.
  - Caisse et commerce (11) : SumUp, Zettle, Square, Lightspeed, Zelty, L'Addition, Tiller, Hiboutik, Tactill, Shopify POS, Obat.
  - Gestion et comptabilité (9) : Pennylane, Qonto, Shine, Tiime, Indy, Axonaut, Sellsy, Odoo, Inqom.
  - Sites connus pour leur aspect (10) : Stripe, Linear, Vercel, Notion, Mercury, Ramp, Alan, PayFit, Swile, Spendesk.
- Refusés, sans rien contourner :
  - Odoo : page de contrôle anti-robot (403) aux trois passages ; rien lu.
  - Square : l'accueil sur ordinateur a été lu ; les passages sombre et téléphone, et la page des prix, ont reçu une limite de débit (429). Ces valeurs manquent.
  - Sellsy : la grande vidéo sous le titre vient d'un lecteur d'un autre site, que le réseau a bloqué ; elle n'a pas pu être jugée.
- 28 sites lus en entier, plus Square en partie : 19 sites comparables (au moins 15 demandés) et 10 sites connus pour leur aspect (au moins 8).
- Ni compte, ni formulaire, ni bandeau touché, ni démo demandée. Le navigateur gardait son agent par défaut.

## Méthode des mesures

- Outil : Playwright et Chromium, sans extension, sans clic. Chaque page attend le calme du réseau, puis 3 à 5 s.
- Poids : octets reçus sur le réseau (en-têtes compris), comptés par le protocole du navigateur. Requêtes, domaines tiers (regroupés par domaine, rangés en mesure et publicité, consentement, discussion, vidéo, polices, CDN), scripts et polices par type.
- LCP : `PerformanceObserver` du plus grand affichage. CLS : la plus grande fenêtre de décalages (moins d'1 s entre deux, 5 s au plus), comme les Signaux Web essentiels.
- Ordinateur : 1 280 × 800, sans freinage. Téléphone : 390 × 844, tactile, profil 4G lent de Lighthouse (150 ms, 1,6 Mbit/s, 750 kbit/s, processeur ÷ 4).
- Mouvement réduit : `getAnimations()` compte les animations CSS et Web, pas le canvas ni ce qu'un script fait bouger ; les vidéos en lecture sont comptées à part.
- Mode sombre : jugé sur la capture du passage sombre, pas sur la feuille de style (souvent, seule celle d'un bandeau de consentement en a un).
- Limites :
  - les sites passent par le mandataire de cette machine : les temps absolus sont gonflés et varient d'un essai à l'autre ; ils servent à comparer les sites entre eux ;
  - une seule mesure par site, à une heure donnée ; une offre ou une bannière du jour change le poids ;
  - le prototype et l'accueil en cours sont servis sur cette machine, sans compression et sans mandataire : leurs poids sont des plafonds, leurs temps ne se comparent pas aux autres (voir la fin).
- Captures à facteur 1, pour cette étude seulement : `captures/` (écran et page entière, clair, sombre avec mouvement réduit, téléphone, page des prix). Mesures brutes : `mesures/<site>.json`. Outils : `outils/`.

## Fiches

Chaque fiche : 1. le logiciel montré ; 2. le haut de page ; 3. le rythme des sections ; 4. couleurs, polices, illustrations ; 5. le mouvement, et ce que voit une personne qui demande moins d'animations ; 6. la page des prix ; 7. le téléphone (390 px) ; 8. le mode sombre ; 9. ce qui rend beau ou daté ; 10. ce qui ralentit.

### Caisse et commerce

#### SumUp

1. Peu de logiciel : le terminal de paiement en photo, dans la main d'une cliente ; les produits en cartes noires.
2. Titre très gras en deux lignes à gauche, sur une grande photo détourée d'un commerçant souriant sous un ciel rose ; deux boutons, noir et contour.
3. Bande de notes d'avis, cartes de produits qui défilent de côté, actualités, outils.
4. Crème, noir et une touche de rose ; deux polices maison, une très grasse et une étroite.
5. Cinq vidéos qui se lancent seules ; avec le mouvement réduit, elles s'arrêtent, mais les six animations CSS restent.
6. Trois colonnes nettes : le taux par transaction en grand, l'abonnement mensuel en petit.
7. Titre empilé, boutons pleine largeur, photo sous le texte ; aucun défilement de côté.
8. Pas de mode sombre.
9. Beau : la photo vivante et la typographie franche. Daté : la bande d'avis et les cartes qui défilent.
10. 5,1 Mo, 203 requêtes, 28 domaines tiers dont 16 de mesure ou de publicité ; CLS de 0,88 sur ordinateur, le plus fort mesuré.

#### Zettle (PayPal POS)

1. Une photo de commerçant derrière son comptoir et le lecteur de carte en image ; aucun écran du logiciel au premier écran.
2. Une fenêtre de consentement couvre le haut ; dessous, un titre court centré, un paragraphe, une photo.
3. Sections blanches très espacées, une idée chacune.
4. Bleu marine et blanc, la police de la marque mère.
5. Aucun mouvement.
6. Page bleu nuit : frais par transaction et matériel, lisibles.
7. Bande d'annonce bleue, titre centré, photo ; le plus grand affichage arrive à 7 s en 4G.
8. Pas de mode sombre.
9. Beau : la sobriété. Daté : la fenêtre de consentement qui bloque la page.
10. Léger (1,4 Mo, 27 requêtes), mais l'image principale est lourde.

#### Square

1. Photos de mains avec téléphone et terminal ; captures du logiciel en petites cartes.
2. Une fenêtre de choix de la région couvre un titre géant noir sur blanc, à gauche ; photo à droite.
3. Blocs gris clair, trois colonnes d'images, une bande noire de preuves chiffrées.
4. Noir, blanc et bleu vif des boutons ; police maison variable (cinq fichiers).
5. Animations vectorielles au premier écran ; le mouvement réduit n'a pas pu être lu (refusé).
6. Refusée (limite de débit, 429).
7. Refusé (429).
8. Refusé (429).
9. Beau : le titre géant et l'air. Daté : la fenêtre de région.
10. 5,6 Mo, 185 requêtes, 33 domaines tiers dont 22 de mesure ou de publicité.

#### Lightspeed

1. Le terminal en photo dans une salle de restaurant ; captures du logiciel dans des cartes en carrousel.
2. Fenêtre de choix du pays et bandeau de cookies l'un sur l'autre ; le titre, en bas, sur une photo assombrie.
3. Logos de restaurants, carrousels, grille d'icônes d'intégrations ; plusieurs blocs restent vides tant qu'on ne défile pas.
4. Noir, blanc et rouge ; trois fichiers de police maison.
5. Animations vectorielles et carrousels ; cinq animations, trois encore avec le mouvement réduit.
6. Tableau à trois formules, la colonne du milieu mise en avant en bleu.
7. Fenêtre du pays et bandeau couvrent l'écran ; plus grand affichage à 22,9 s en 4G.
8. Pas de mode sombre.
9. Beau : les photos de restaurant. Daté : les fenêtres empilées et les carrousels.
10. 4 Mo, 135 requêtes ; CLS de 0,32.

#### Zelty

1. Une illustration vectorielle (un personnage qui sort d'un téléphone) ; la capture de la caisse n'est que sur la page du produit.
2. Titre en deux tons (bleu clair et marine), paragraphe long, un bouton, logos de clients.
3. Blocs icône et texte, bande marine d'avis, chiffres clés en grand.
4. Bleu ciel, marine, vert d'eau ; Open Sans.
5. Aucun mouvement.
6. Pas de prix public : la page de la caisse finit sur une demande de démo.
7. Propre, bouton en dégradé.
8. Pas de mode sombre.
9. Beau : la clarté. Daté : l'illustration et le petit texte gris pâle.
10. 1,8 Mo, 85 requêtes, 24 domaines tiers.

#### L'Addition

1. Captures réelles de la caisse sur tablette, en mosaïque derrière le titre.
2. Une très grande fenêtre de consentement masque le titre.
3. Ronds décoratifs pastel, bande violette, avis.
4. Rouge corail, bleu et pastels ; deux polices en neuf fichiers (572 Ko).
5. Apparitions au défilement ; arrêtées avec le mouvement réduit.
6. Page de devis en ligne, sans prix au premier écran.
7. La page défile de côté à 390 px (seul site du lot) ; plus grand affichage à 17 s en 4G.
8. Pas de mode sombre.
9. Beau : les écrans réels. Daté : les ronds décoratifs et la fenêtre de cookies.
10. Plus grand affichage à 7,2 s sur ordinateur ; 572 Ko de polices.

#### Tiller

1. Tablettes inclinées montrant la caisse, en flou.
2. Titre fin gris-bleu sur fond gris, logos de clients en gris.
3. Grandes photos de restaurant, carrousel d'avis, bande bleue d'appel.
4. Bleu roi et gris ; Open Sans en graisse 300 et trois polices d'icônes.
5. Aucune animation mesurée, mais des sections vides tant qu'on ne défile pas.
6. Les cartes des formules arrivent tard : le premier écran est vide.
7. Texte posé sur l'image ; plus grand affichage à 21 s en 4G ; CLS de 0,38.
8. Pas de mode sombre.
9. Daté : texte maigre gris sur gris, polices d'icônes.
10. 1,2 Mo de polices ; CLS de 0,21 sur ordinateur.

#### Hiboutik

1. L'écran de caisse sur une tablette tenue en main : net et lisible.
2. Fond bleu uni, logo, gros bouton orange, titre à droite, icônes des commerces.
3. Bandes alternées, logos de conformité, captures et photos.
4. Bleu et orange ; Source Sans Pro et Didact Gothic.
5. Aucun mouvement.
6. Options payantes en cartes, prix en orange.
7. Lisible ; le bandeau de cookies prend le bas de l'écran.
8. Pas de mode sombre.
9. Beau : le vrai écran. Daté : la composition et les captures en PNG.
10. 7,7 Mo, presque tout en images PNG non converties ; aucun domaine tiers.

#### Tactill

1. Une illustration isométrique de boutique ; les captures de l'iPad plus bas.
2. Titre au mot clé en vert ; fenêtre de cookies en bas à gauche.
3. Logos, notes des magasins d'applications, blocs alternés, avis.
4. Vert et blanc ; Roboto et Font Awesome.
5. Aucun mouvement.
6. Trois formules en cartes, une bascule mensuel ou annuel, la carte du milieu mise en avant : nette.
7. Lisible ; plus grand affichage à 1,2 s en 4G, parmi les meilleurs.
8. Pas de mode sombre.
9. Beau : la page des prix. Daté : l'isométrique, les notes et logos.
10. 24 domaines tiers, 45 scripts.

#### Shopify POS

1. Le terminal posé sur un comptoir, en photo, son écran visible ; captures du logiciel dans des cartes.
2. Bande d'offre, très grand titre fin centré, deux boutons en pilule, noir et contour.
3. Logos de marques, cartes photo, bandes noires et beiges, beaucoup d'air.
4. Beige, noir et vert de plante ; une seule police, dérivée d'Inter.
5. Deux animations, gardées avec le mouvement réduit.
6. Page sombre, quatre formules en cartes noires, bascule annuelle.
7. Titre sur quatre lignes, gros logos.
8. Pas de mode sombre (la page des prix est toujours sombre).
9. Beau : le produit en situation, la typographie fine.
10. 250 requêtes, 179 scripts ; plus grand affichage à 6,1 s en 4G.

#### Obat

1. Une vidéo d'artisan, puis la capture de la bibliothèque de prix avec un badge.
2. Titre moyen aux mots clés en bleu, puces cochées, note d'avis, bouton en pilule.
3. Cartes de promesses, logos d'institutions, bande bleue.
4. Bleu vif et gris clair ; Aeonik et Poppins.
5. Une vidéo qui se lance seule et continue avec le mouvement réduit.
6. Le lien des tarifs mène à une page de produit, pas à une grille.
7. Bon, avec les boutons des magasins d'applications.
8. Pas de mode sombre.
9. Beau : clair et dense. Daté : badges et notes en tête.
10. Un des plus sobres : 1,4 Mo, 42 requêtes, un seul domaine tiers.

### Gestion et comptabilité

#### Pennylane

1. Le tableau de bord dans un écran d'ordinateur posé sur un bureau, avec un téléphone à côté ; captures en cartes plus bas.
2. Bande d'annonce vert vif, onglets de public, menu dans une barre arrondie vert sombre, grand titre à gauche, image à droite, champ de question flottant.
3. Logos, bande vert vif, grille de cartes de fonctions, avis en vidéo, bande sombre.
4. Vert sombre et vert vif ; Manrope et DM Sans.
5. Animations vectorielles ; une animation CSS, aucune avec le mouvement réduit.
6. Le lien du menu mène à une page de dépôt de capital, avec onglets de profil.
7. Annonce, onglets puis menu : le titre n'arrive qu'à mi-écran.
8. Pas de mode sombre.
9. Beau : le vrai écran en situation. Daté : rien, mais le haut est encombré.
10. CLS de 0,40 sur ordinateur et 0,21 sur téléphone.

#### Qonto

1. Une bande de photos et de captures qui défile sous le titre.
2. Bande bleue d'annonce, titre noir gras centré, un bouton noir.
3. Section noire de chiffres, grilles de cartes, schéma des intégrations en cercle.
4. Noir et blanc, touches violettes ; police maison.
5. Bande qui défile, neuf vidéos ; une animation reste avec le mouvement réduit.
6. Le lien du menu mène au financement, pas aux tarifs.
7. Titre à gauche, bande d'images coupée à droite.
8. Pas de mode sombre.
9. Beau : le noir et blanc net.
10. 47 domaines tiers (le plus), 283 requêtes, 3,5 Mo de scripts.

#### Shine

1. Petites captures dans des cartes de couleur ; capture de l'application plus bas.
2. Bande vert sapin, onglets de public, titre en sérif à gauche, deux preuves à droite.
3. Cartes de couleur, bloc jaune, questions dépliables.
4. Vert sapin, jaune pâle, crème ; un sérif maison et Inter.
5. Une vidéo, arrêtée avec le mouvement réduit.
6. Quatre formules en cartes, une mise en avant en vert, bascule mensuel ou annuel.
7. Soigné, titre centré.
8. Pas de mode sombre.
9. Beau : le sérif chaleureux et la page des prix.
10. Parmi les plus légers : 1,2 Mo, 48 requêtes, deux domaines tiers, plus grand affichage à 0,3 s.

#### Tiime

1. Le tableau de bord dans un hexagone, avec la photo d'un client.
2. Titre en capitales très grasses ; une fenêtre de cookies couvre la moitié de l'écran.
3. Logos de presse, cartes, avis, questions, bande marine.
4. Marine, vert et rose ; Poppins et Nunito.
5. Sept animations, douze avec le mouvement réduit : la demande est ignorée.
6. Quatre formules, une en vert, onglets par taille d'entreprise.
7. Plus grand affichage à 28,7 s en 4G, le plus lent.
8. Pas de mode sombre.
9. Daté : les capitales et la fenêtre de cookies.
10. 5,5 Mo, 154 requêtes ; CLS de 0,29.

#### Indy

1. Photos de personnes et cartes de chiffres flottantes autour du titre.
2. Titre en sérif centré, tons beige et rose ; une fenêtre de cookies au centre voile tout le haut.
3. Onglets de fonctions, captures, avis, questions ; des vides tant qu'on ne défile pas.
4. Beige et rose ; un sérif fin et une linéale.
5. Deux animations, gardées avec le mouvement réduit.
6. Trois formules, bascule de statut, prix en sérif fin.
7. Page très longue (16 400 px).
8. Pas de mode sombre.
9. Beau : la palette douce. Daté : le voile du consentement.
10. 208 requêtes.

#### Axonaut

1. Photo de deux personnes et d'un robot mascotte ; les captures flottent sur les pages des produits.
2. Bloc bleu aux bords obliques, titre en capitales.
3. La page entière reste vide au-delà du haut tant qu'on ne défile pas.
4. Bleu et orange pâle ; Montserrat et Open Sans.
5. Aucune animation mesurée.
6. Le lien des tarifs mène à une page de produit.
7. Page très longue (21 000 px).
8. Pas de mode sombre.
9. Daté : la mascotte et les capitales.
10. 21 domaines tiers.

#### Sellsy

1. Une grande vidéo sous le titre (bloquée ici, non jugée) ; cartes de fonctions colorées plus bas.
2. Fond lavande très pâle, titre centré au mot en dégradé, deux boutons, trois réassurances.
3. Cartes, bande en dégradé, réassurances.
4. Lavande et violet ; une police maison et Bricolage Grotesque.
5. Animations vectorielles ; aucune animation CSS.
6. Trois formules, prix barrés, une marquée populaire, bascule annuelle.
7. Soigné.
8. Pas de mode sombre.
9. Beau : propre. Daté : les prix barrés.
10. 32 domaines tiers, dont 18 de mesure ou de publicité.

#### Odoo

Refusé : page de contrôle anti-robot (403) aux trois passages. Rien n'a été lu.

#### Inqom

1. Captures réelles du logiciel (graphiques, listes) en grand sous le titre, avec un téléphone.
2. Bande lilas d'annonce, titre blanc centré sur fond prune, un bouton.
3. Logos, sections très espacées, citation, cartes.
4. Prune, lilas, blanc ; une police maison en un fichier.
5. Deux animations, aucune avec le mouvement réduit.
6. Aucun lien vers des prix.
7. Une fenêtre de cookies couvre la capture.
8. Pas de mode sombre (le fond prune est fixe).
9. Beau : la palette sombre et les vraies captures.
10. Le plus sobre des sites de gestion : 1 Mo, 29 requêtes, aucun domaine tiers, trois scripts.

### Sites connus pour leur aspect

#### Stripe

1. Captures d'un téléphone et de formulaires de paiement, cadrées dans des cartes à dégradé.
2. Titre long en deux tons (noir puis gris-bleu), un compteur qui défile, un grand ruban de couleurs animé à droite.
3. Logos, cartes de produits avec captures, bande bleu nuit de chiffres, mosaïque.
4. Blanc, violet et dégradé orange-rose ; police maison fine (graisse 300).
5. Ruban animé et compteur ; cinq animations, quatre avec le mouvement réduit.
6. Deux cartes (standard, sur mesure) sur fond dégradé, puis les produits.
7. Le ruban passe derrière le titre.
8. Pas de mode sombre.
9. Beau : la typographie fine en deux tons et des captures bien cadrées.
10. 164 scripts (2,3 Mo).

#### Linear

1. Le logiciel lui-même, en grand, en sombre, sous le titre ; une saisie se tape en direct.
2. Titre blanc à gauche, deux boutons, fond noir.
3. Logos, sections très espacées, captures de détail, une idée par écran.
4. Noir, gris et blanc ; Inter Variable et une police à chasse fixe.
5. La saisie animée ; quatre animations, deux avec le mouvement réduit.
6. Quatre colonnes simples, listes cochées, sur noir.
7. La capture garde sa taille, coupée par le bord.
8. Toujours sombre.
9. Beau : le logiciel est la vitrine, rien d'autre.
10. 373 requêtes et 272 petits scripts ; plus grand affichage à 3,7 s sur ordinateur.

#### Vercel

1. Le logo en triangle lumineux au centre ; les captures du produit plus bas.
2. Titre court à gauche, triangle, trois lignes à droite.
3. Logos, sections blanches, grilles fines.
4. Noir et blanc strict ; Geist et Geist Mono.
5. Lueur du triangle en canvas ; aucune animation CSS.
6. Trois colonnes, prix en grand, listes à icônes.
7. Centré, sans défilement de côté.
8. Suit le thème de l'appareil : le seul du lot.
9. Beau : la sobriété, un mode sombre soigné.
10. CLS de 0 ; 3,1 Mo dont 1,85 Mo de scripts.

#### Notion

1. Le logiciel dans une fenêtre de bureau, sur fond de peinture ; puis des captures de pages réelles.
2. Très grand titre noir centré, deux boutons, la fenêtre du logiciel.
3. Dessins au trait, grilles de cartes, carrousel de cas.
4. Blanc, noir et touches de couleur ; trois polices maison.
5. Sept animations, aucune avec le mouvement réduit : la demande est tenue.
6. Quatre formules avec dessins au trait, bascule annuelle.
7. La capture est coupée à droite.
8. Pas de mode sombre.
9. Beau : la vraie capture dans un cadre peint.
10. 265 requêtes.

#### Mercury

1. Aucun logiciel au premier écran : un paysage brumeux avec un bureau en plein air ; le logiciel plus bas.
2. Titre blanc centré sur la photo, champ d'adresse et bouton.
3. La page entière est restée vide au-delà du haut tant qu'on ne défilait pas.
4. Bleu nuit et violet ; police maison.
5. Vidéo et animations vectorielles ; deux animations gardées avec le mouvement réduit.
6. Trois formules en colonnes, bascule annuelle.
7. Photo plein écran, texte dessus.
8. Pas de mode sombre.
9. Beau : l'ambiance.
10. 7,1 Mo, surtout l'image et la vidéo.

#### Ramp

1. Petites cartes de captures (notifications, rapprochements) posées sur des panneaux de matière, papier ou bois.
2. Titre court centré, champ d'adresse et bouton jaune vif, bande de compteurs en direct.
3. Chiffres clés sur photos, grilles, citations, bandes grises.
4. Beige, gris et jaune vif ; Lausanne et IBM Plex Mono.
5. Onze animations, aucune avec le mouvement réduit, mais une vidéo continue.
6. Trois formules, une encadrée de jaune.
7. Page de 18 500 px.
8. Pas de mode sombre.
9. Beau : les matières et les petites captures. Daté : les compteurs en direct.
10. 7,2 Mo, 40 domaines tiers.

#### Alan

1. L'application sur téléphone au centre d'une scène en 3D avec des personnages.
2. Vidéo en plein écran avec un bouton pause ; fenêtre de cookies au centre.
3. Chiffres, logos, grandes bandes de couleur.
4. Bleu-violet, vert sapin et pastels ; police maison.
5. 42 animations et deux vidéos, toutes arrêtées avec le mouvement réduit, et un bouton pause visible : le meilleur respect du lot.
6. Un parcours de devis par questions, pas de grille.
7. Correct.
8. Pas de mode sombre.
9. Beau : la 3D et le bouton pause.
10. 6 Mo ; plus grand affichage à 7,4 s en 4G.

#### PayFit

1. Photos de campagne ; captures du logiciel en cartes colorées plus bas.
2. Bande noire d'offre, fond bleu ciel, titre en sérif gras à gauche, grande photo, fenêtre de cookies.
3. Cartes pastel (jaune, rose), avis en cartes.
4. Bleu ciel, jaune et rose ; deux polices maison, un sérif et une linéale.
5. Quatre animations, aucune avec le mouvement réduit.
6. Un configurateur par nombre de salariés, avec le prix calculé.
7. Plus grand affichage à 11,4 s en 4G.
8. Pas de mode sombre.
9. Beau : le sérif éditorial.
10. 69 scripts.

#### Swile

1. La carte de paiement en 3D sur fond noir ; l'application plus bas.
2. Très grand titre blanc sur noir ; fenêtre de cookies au centre.
3. Blocs blancs presque vides tant qu'on ne défile pas.
4. Noir, blanc et dégradé arc-en-ciel ; 28 fichiers de polices (931 Ko).
5. Quatre animations, gardées avec le mouvement réduit.
6. Aucune page des prix trouvée.
7. La fenêtre de cookies masque le titre.
8. Pas de mode sombre.
9. Beau : le rendu 3D.
10. 931 Ko de polices.

#### Spendesk

1. Le tableau de bord en capture sous le titre, avec une carte flottante.
2. Bande violette d'annonce, note d'un comparateur, titre centré au mot en italique, deux boutons.
3. Badges de classement, grille de cartes colorées, avis.
4. Violet et lavande ; Roobert et Inter.
5. Animations vectorielles ; cinq animations, quatre avec le mouvement réduit.
6. Deux colonnes : un configurateur de modules et une demande de devis.
7. CLS de 0,28.
8. Pas de mode sombre.
9. Beau : le vrai tableau de bord au premier écran. Daté : badges et notes.
10. 249 requêtes.

## Tableau des mesures

Poids et requêtes : accueil sur ordinateur. « Domaines tiers » : domaines d'autres sociétés que le site. LCP et CLS : ordinateur, puis téléphone 4G. Les deux dernières lignes sont mesurées sur cette machine (voir la méthode).

| Site | Groupe | Poids (Ko) | Requêtes | Domaines tiers | Scripts | Polices | LCP ordinateur (ms) | CLS ordinateur | LCP téléphone 4G (ms) | CLS téléphone | Mode sombre | Animations CSS → mouvement réduit | Vidéos en lecture → mouvement réduit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| SumUp | Caisse et commerce | 5116 | 203 | 28 | 73 (3017 Ko) | 2 (122 Ko) | 1376 | 0.881 | 4288 | 0.002 | non | 6 → 6 | 5 → 0 |
| Zettle (PayPal POS) | Caisse et commerce | 1387 | 27 | 4 | 11 (1029 Ko) | 2 (54 Ko) | 1844 | 0.001 | 7016 | 0.001 | non | 0 → 0 | 0 → 0 |
| Square | Caisse et commerce | 5565 | 185 | 33 | 50 (3257 Ko) | 5 (217 Ko) | 1296 | 0.002 | refusé (429) |  | refusé (429) | refusé (429) | — |
| Lightspeed | Caisse et commerce | 3959 | 135 | 19 | 52 (2132 Ko) | 4 (239 Ko) | 1328 | 0.316 | 22908 | 0 | non | 5 → 3 | 0 → 0 |
| Zelty | Caisse et commerce | 1829 | 85 | 24 | 31 (1568 Ko) | 2 (98 Ko) | 840 | 0.072 | 2048 | 0.007 | non | 0 → 0 | 0 → 0 |
| L'Addition | Caisse et commerce | 3022 | 119 | 14 | 25 (765 Ko) | 9 (572 Ko) | 7192 | 0.013 | 17040 | 0.006 | non | 2 → 0 | 0 → 0 |
| Tiller | Caisse et commerce | 5388 | 114 | 20 | 43 (1647 Ko) | 8 (1182 Ko) | 4192 | 0.209 | 20992 | 0.378 | non | 0 → 0 | 0 → 0 |
| Hiboutik | Caisse et commerce | 7713 | 56 | 0 | 5 (35 Ko) | 2 (73 Ko) | 2232 | 0.042 | 5340 | 0.047 | non | 0 → 0 | 0 → 0 |
| Tactill | Caisse et commerce | 2417 | 92 | 24 | 45 (1551 Ko) | 9 (315 Ko) | 1188 | 0 | 1172 | 0 | non | 0 → 0 | 0 → 0 |
| Shopify POS | Caisse et commerce | 2253 | 250 | 9 | 179 (1511 Ko) | 1 (56 Ko) | 588 | 0 | 6136 | 0 | non | 2 → 2 | 0 → 0 |
| Obat | Caisse et commerce | 1447 | 42 | 1 | 6 (82 Ko) | 5 (130 Ko) | 1540 | 0.018 | 1844 | 0 | non | 1 → 0 | 1 → 1 |
| Pennylane | Gestion et comptabilité | 3240 | 105 | 14 | 28 (2292 Ko) | 2 (129 Ko) | 720 | 0.398 | 2008 | 0.208 | non | 1 → 0 | 0 → 0 |
| Qonto | Gestion et comptabilité | 4926 | 283 | 47 | 133 (3540 Ko) | 4 (107 Ko) | 1088 | 0.164 | 8676 | 0.151 | non | 1 → 1 | 0 → 0 |
| Shine | Gestion et comptabilité | 1221 | 48 | 2 | 16 (662 Ko) | 1 (27 Ko) | 324 | 0.014 | 1956 | 0.001 | non | 0 → 0 | 1 → 0 |
| Tiime | Gestion et comptabilité | 5546 | 154 | 24 | 44 (2691 Ko) | 3 (87 Ko) | 3204 | 0.285 | 28736 | 0.001 | non | 7 → 12 | 0 → 0 |
| Indy | Gestion et comptabilité | 3774 | 208 | 19 | 76 (1649 Ko) | 8 (174 Ko) | 2048 | 0.008 | 4960 | 0.009 | non | 2 → 2 | 0 → 0 |
| Axonaut | Gestion et comptabilité | 1978 | 97 | 21 | 31 (1450 Ko) | 4 (162 Ko) | 1316 | 0.007 | 2040 | 0.008 | non | 0 → 0 | 0 → 0 |
| Sellsy | Gestion et comptabilité | 2710 | 148 | 32 | 57 (2159 Ko) | 4 (148 Ko) | 472 | 0.082 | 1536 | 0.066 | non | 0 → 0 | 0 → 0 |
| Odoo | Gestion et comptabilité | refusé (403, page de contrôle anti-robot) | | | | | | | | | | | |
| Inqom | Gestion et comptabilité | 1019 | 29 | 0 | 3 (5 Ko) | 1 (175 Ko) | 1540 | 0 | 792 | 0.174 | non | 2 → 0 | 0 → 0 |
| Stripe | Sites connus pour leur aspect | 2952 | 255 | 24 | 164 (2319 Ko) | 2 (71 Ko) | 804 | 0.012 | 2576 | 0.017 | non | 5 → 4 | 0 → 0 |
| Linear | Sites connus pour leur aspect | 3646 | 373 | 0 | 272 (1492 Ko) | 3 (525 Ko) | 3684 | 0 | 4676 | 0.001 | toujours sombre | 4 → 2 | 0 → 0 |
| Vercel | Sites connus pour leur aspect | 3103 | 137 | 1 | 90 (1850 Ko) | 7 (252 Ko) | 564 | 0 | 3252 | 0 | oui, suit le système | 0 → 0 | 0 → 0 |
| Notion | Sites connus pour leur aspect | 4440 | 265 | 24 | 96 (2764 Ko) | 6 (276 Ko) | 1044 | 0.032 | 3388 | 0.102 | non | 7 → 0 | 0 → 0 |
| Mercury | Sites connus pour leur aspect | 7125 | 84 | 4 | 51 (1450 Ko) | 7 (246 Ko) | 764 | 0.103 | 2340 | 0.199 | non | 2 → 2 | 0 → 0 |
| Ramp | Sites connus pour leur aspect | 7167 | 237 | 40 | 98 (3017 Ko) | 9 (495 Ko) | 1320 | 0.002 | 3672 | 0.015 | non | 11 → 0 | 1 → 1 |
| Alan | Sites connus pour leur aspect | 5973 | 154 | 4 | 48 (1974 Ko) | 1 (82 Ko) | 1464 | 0.019 | 7392 | 0.026 | non | 42 → 0 | 2 → 0 |
| PayFit | Sites connus pour leur aspect | 3205 | 157 | 9 | 69 (2203 Ko) | 4 (211 Ko) | 604 | 0.008 | 11388 | 0.026 | non | 4 → 0 | 0 → 0 |
| Swile | Sites connus pour leur aspect | 2392 | 87 | 7 | 28 (1158 Ko) | 28 (931 Ko) | 1320 | 0.004 | 6188 | 0.025 | non | 4 → 4 | 0 → 0 |
| Spendesk | Sites connus pour leur aspect | 3581 | 249 | 19 | 103 (2483 Ko) | 4 (126 Ko) | 724 | 0.05 | 2852 | 0.279 | non | 5 → 4 | 0 → 0 |
| Prototype de l'accueil (cette étude, sur cette machine) | PILIQI | 180 | 4 | 0 | 0 (0 Ko) | 1 (47 Ko) | 168 | 0 | 468 | 0 | oui, suit le système | 0 → 0 | 0 → 0 |
| Accueil en cours (sur cette machine) | PILIQI | 1664 | 7 | 0 | 0 (0 Ko) | 0 (0 Ko) | 204 | 0 | 324 | 0 | oui, suit le système | 0 → 0 | 0 → 0 |

Ce que disent les chiffres (29 sites lus) :

- Médianes : 3,2 Mo, 137 requêtes, 19 domaines tiers, 50 scripts, 4 fichiers de police, LCP 1,3 s sur ordinateur et 4 s en 4G, CLS 0,014.
- Les plus sobres : Inqom (1 Mo, aucun tiers), Shine (1,2 Mo, deux tiers), Zettle (1,4 Mo) et Obat (1,4 Mo, un tiers). Linear et Vercel n'ont presque aucun tiers, mais beaucoup de scripts.
- Les mises en page qui sautent (CLS au-dessus de 0,1) : SumUp, Pennylane, Lightspeed, Tiime, Tiller, Qonto, Mercury.
- Plus de 20 s en 4G : Tiime, Lightspeed et Tiller.
- Mode sombre qui suit l'appareil : Vercel seulement. Linear est toujours sombre.
- Mouvement réduit tenu en entier : Alan, Notion, Ramp pour le CSS (mais une vidéo continue), PayFit, Pennylane, Inqom, L'Addition. Ignoré ou à moitié : SumUp, Tiime (plus d'animations), Stripe, Swile, Spendesk, Shopify, Indy, Mercury, Linear, Qonto, Lightspeed, Obat (vidéo).

## Ce qui rend un site de logiciel moderne et beau en 2026

1. Le vrai logiciel au premier écran, grand et net, sans décor autour : Linear le montre en entier sous son titre.
2. Le même écran sur ordinateur et sur téléphone, posés ensemble : Pennylane met le tableau de bord sur un écran avec un téléphone à côté.
3. Un titre court, très grand et serré, et une seule phrase dessous : Notion le centre en noir sur blanc.
4. Une palette resserrée autour d'une seule couleur vive : Ramp n'a que son jaune sur des gris et des beiges.
5. Une seule police variable, souvent de la famille d'Inter : Linear s'en contente, avec une seule police à chasse fixe à côté.
6. Beaucoup d'air, une idée par section : Linear donne presque un écran à chaque idée.
7. Des captures recadrées sur un détail plutôt que l'écran entier : Ramp pose de petites cartes de captures sur des matières.
8. Une page des prix en colonnes simples, une formule mise en avant, une liste cochée : Shine la tient sur un écran.
9. Le mouvement réduit respecté jusqu'à la vidéo, avec un bouton pause : Alan arrête tout quand l'appareil le demande.
10. Le mode sombre qui suit l'appareil, soigné jusqu'aux images : Vercel, le seul du lot.
11. Une page qui ne bouge pas au chargement : Vercel reste à un CLS de 0, sur ordinateur comme sur téléphone.
12. Peu ou pas de services d'autres sites : Inqom n'en charge aucun.
13. Des couleurs chaudes et une typographie éditoriale plutôt que des dégradés génériques : Shine le fait avec un sérif sur du vert sapin et du crème.
14. Des écrans réels du métier plutôt qu'une illustration : Hiboutik montre son écran de caisse tel quel, sur une tablette tenue en main.

## Ce qui le rend lent ou daté

1. Une fenêtre de cookies ou de pays qui couvre le premier écran : chez Tiime, elle cache la moitié de l'écran.
2. Des dizaines de domaines tiers de mesure et de publicité : Qonto en charge 47.
3. Une mise en page qui saute au chargement : SumUp atteint un CLS de 0,88.
4. Des images lourdes non converties : Hiboutik envoie 7,7 Mo, presque tout en PNG.
5. Trop de fichiers de police : Swile en charge 28, pour 931 Ko.
6. Des polices d'icônes au lieu d'icônes dessinées : Tiller en charge trois.
7. Un contenu qui n'apparaît qu'au défilement : chez Axonaut, la page reste vide au-delà du haut tant qu'on ne défile pas.
8. Des animations qui ignorent la demande de mouvement réduit : Tiime en ajoute même.
9. Une vidéo qui se lance seule et ne s'arrête pas : Obat la garde avec le mouvement réduit.
10. Des illustrations d'une autre époque : Tactill ouvre sur une boutique dessinée en isométrique.
11. Des titres en capitales et un texte maigre gris sur gris : Tiller.
12. Des carrousels et des bandes qui défilent : SumUp fait glisser ses cartes de produits de côté.
13. Des bandeaux d'annonce empilés au-dessus du menu : chez Pennylane, le titre n'arrive qu'à mi-écran du téléphone.
14. Des badges, notes et classements en tête de page : Spendesk.
15. Le téléphone traité après l'ordinateur : L'Addition défile de côté à 390 px.
16. Des prix cachés derrière une démo ou un devis : Zelty.
17. Des prix barrés : Sellsy.

## Le prototype de l'accueil, comparé

Le prototype (`prototype/SP1-accueil-prototype.html`) reprend le contenu de l'accueil en cours (`en-cours/site-public/SP1-accueil.html`) dans le style de `principes.md`. Les deux sont servis sur cette machine (`python3 -m http.server`), sans compression ni mandataire, avec le même outil de mesure.

| | Prototype | Accueil en cours | Médiane des 29 sites | Meilleur des 29 |
|---|---:|---:|---:|---:|
| Poids, ordinateur | 180 Ko (HTML non compressé) | 1 664 Ko | 3 240 Ko | 1 019 Ko (Inqom) |
| Poids, téléphone 4G | 129 Ko | 1 199 Ko | 2 777 Ko | 656 Ko (Inqom) |
| HTML compressé (gzip -9) | 13,3 Ko | 10,8 Ko | — | — |
| Requêtes, ordinateur | 4 | 7 | 137 | 27 (Zettle) |
| Requêtes, téléphone | 3 | 7 | — | — |
| Domaines tiers | 0 | 0 | 19 | 0 (Inqom, Hiboutik, Linear) |
| Scripts | 0 | 0 | 50 | 3 (Inqom) |
| Fichiers de police | 1 (47 Ko) | 0 (polices nommées, non servies) | 4 | 1 |
| CLS ordinateur / téléphone | 0 / 0 | 0 / 0 | 0,014 / 0,012 | 0 |
| LCP ordinateur / téléphone 4G | 168 ms / 468 ms | 204 ms / 324 ms | 1 316 / 3 980 ms | 324 / 792 ms |
| Mode sombre | suit l'appareil | suit l'appareil | — | Vercel seul |
| Animations, mouvement réduit | 0 → 0 (une seule, à l'arrivée, finie en 0,9 s ; aucune avec le mouvement réduit) | 0 → 0 | — | — |

- Le prototype pèse vingt fois moins que la médiane, sans aucun tiers ni script. Sur téléphone, il ne charge que trois fichiers au premier écran : la page, la police et l'image du tableau de bord.
- L'accueil en cours charge les captures entières à 2 560 px (1,6 Mo) ; le prototype charge des dérivés recadrés à la largeur utile.
- Les temps du prototype et de l'accueil en cours ne se comparent pas à ceux des sites, qui traversent le mandataire et Internet : ils disent seulement que rien, dans la page, ne retarde l'affichage. D'une mesure à l'autre, ils varient d'environ 10 % (164 à 184 ms sur ordinateur, 468 à 524 ms en 4G pour le prototype). Le plus grand affichage du prototype est un paragraphe de texte, pas une image.
- Contrôles du prototype : aucun défilement de côté de 320 à 1 440 px, menu ouvert ou fermé, en clair et en sombre, ni avec le texte seul agrandi à 200 % ; 156 éléments de texte mesurés un à un, tous AA (contraste le plus bas : 4,72 en clair, 6,13 en sombre) ; aucune animation ni transition avec le mouvement réduit ; 64 arrêts au clavier, tous avec un contour visible ; 113 liens et images, tous trouvés ; aucune adresse vers un autre site.
