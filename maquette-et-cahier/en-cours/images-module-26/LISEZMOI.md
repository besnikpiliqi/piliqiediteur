# Partie 26 · Écrans communs et finition : images

Images seulement : aucun code de PILIQI n’est écrit. Tout est dans `images-module-26/` ; `index.html` les range en quatre groupes ; chaque page a son `<nom>.html` (la page figée, avec sa bande d’annotation) et, pour un écran existant, son `depart-<nom>.html` (« Tel qu’il est »).

## Ce que contient le dossier

| Groupe | Pages | Images (facteur 2, WebP sans perte) |
|---|---|---|
| Ajouts aux écrans existants | 26 | 68 |
| Corrections proposées | 11 | 44 |
| Écrans modernisés | 5 | 20 |
| Écrans nouveaux | 35 | 134 |
| Total | 77 | 266, plus 74 images « Tel qu’il est » (claires) |

Pages « téléphone » (E26.5 et E26.10) : 390 px seulement, clair et sombre. N26.6 : une feuille A4 portrait, **claire seulement** (`…-clair-a4.webp`, 794 px de large) : une feuille imprimée ne suit pas le mode sombre. Les autres : clair et sombre, 1 280 et 390 px. Aucune image ne dépasse 16 383 px (la liste « Caisse sécurisée » est limitée à ses premières lignes, dit dans sa bande).

## Notes qui valent pour toutes les pages (dites ici une fois)

- **Bande d’annotation** : marque (« Ajout », « Correction proposée », « Modernisé », « Nouvel écran »), puis une ligne par changement par rapport à l’écran tel qu’il est (« Ajout · », « Changé · », « Retiré · », « Données fixes · », « Écran touché · »), chacune avec sa règle (fichier et numéro de ligne actuel, relu au moment de l’écriture dans le fichier de `.claude/rules/`), puis les points de fond (« F26.n · », « D1 · » à « D6 · », « Q26.n, recommandation appliquée (a) · », « Q26.n, question ouverte · »). Les sources de D1 à D6 sont dans le cahier 4 (R440 à R447) ; elles ne sont pas répétées page par page.
- Les éléments de la démonstration (bandeau, « Qui regarde », « Changer de personne (démonstration) », « Parcours guidé », « Réinitialiser », encadré « Écran proposé ») ne paraissent dans aucune image de PILIQI : chaque page dit une fois « Écran touché · … (ecrans.md l. 19) ».
- Écrans de la maquette unique (établissement, société) gardés tels quels ; seul ce qu’une règle exige s’ajoute, dans un liseré en tirets marqué « Ajout » ; ce qu’une règle rend faux est dans une page « Correction proposée », entourée de l’étiquette. Les écrans du cabinet sont au style de R25.1 et R25.2, ceux de l’éditeur au style N25. Chaque page a son image « Tel qu’il est » (la maquette vivante, ou la dernière image de la partie précédente).
- Écran « Correction proposée » : « Correction exigée par la règle citée : elle s’applique, sauf si vous dites non. Si vous dites non, l’écran reste tel qu’il est et la règle se revoit. » (écrite dans la bande de F26.20, la seule où une règle rend un écran faux ; les autres corrections sont des écarts de données ou de mots).
- Alertes de capture (`rapport-cumule.json` du dossier de travail) : toutes les alertes de contraste, de « texte coupé » (`SMALL`/`B` du haut du menu de gauche, nom d’établissement) et d’« élément hors de l’écran » (en-têtes de tableau d’un cadre qui défile) viennent des écrans existants de la maquette vivante, gardés tels quels ; aucune page ne défile de côté à 390 px, aucun appel extérieur, aucun script, aucun mot que le vocabulaire écarte.
- Pages tronquées à 390 px : les tableaux de bord et la caisse sont coupés en bas (hauteur fixe de la partie visible) pour rester sous la hauteur permise d’une image ; ce qui est coupé est l’écran existant, non touché.

## Ce que change chaque écran existant

**E26.1 · menu du compte du panneau d’un établissement (H. Perrin, Montreuil)** (3 pages)
- Ajout : « Votre profil » (ecrans.md l. 74 ; connexion-et-securite.md l. 53), « Aide et contact » (nouvel onglet), « Informations légales » (dépliable : Mentions légales, Politique de confidentialité, Conditions générales d’utilisation) (ecrans.md l. 74).
- Retiré (écran touché) : l’entrée de démonstration « Changer de personne (démonstration) » (ecrans.md l. 19). « Thème clair ou sombre » et « Déconnexion » inchangés (l. 73).

**E26.2 · menu du compte de l’espace de la société (S. Haddad)** (2 pages)
- Mêmes trois ajouts ; « Mes établissements » gardé tel quel (ecrans.md l. 76). Q26.6 (les deux menus de la société) reste ouverte : rien n’en est dessiné.

**E26.5 · listes de l’établissement sur téléphone** (17 pages)
- Ajout : une carte par ligne, libellé à gauche, valeur à droite, tri en pastilles (ecrans.md l. 36), pour 17 listes du menu de Montreuil : Clients, Devis, Factures, Avoirs, Paiements, Les caisses, Clôtures de caisse, Produits, Services, Fournisseurs, Factures d’achat, Avoirs fournisseur, Inventaire d’ouverture, Livre de police, E-reporting, Caisse sécurisée, Postes reconnus.
- Changé : le tableau qui défilait de côté est remplacé par les cartes ; mêmes colonnes et mêmes gestes (case, nom ou numéro, icônes) ; chaque page dit les colonnes et le tri.
- Données fixes : les 8 premières lignes de chaque liste sont dessinées (Caisse sécurisée : 8 sur 100, et son « Tel qu’il est » en montre 12) ; les suivantes ont la même forme. SIRET et numéros de TVA de la liste des fournisseurs : voir « Numéros remplacés ».
- Pas dessiné : « Mouvements de stock » (aucune entrée au menu de Montreuil) ; « Équipe de l’établissement » (la page n’est pas un tableau).

**E26.6 · journal d’audit de la société : l’heure répétée** (1 page)
- Ajout : deux lignes « Connexion » du 31/10/2027 à 02:30, « (heure d’hiver) » puis « (heure d’été) » (outillage.md l. 60). Données fixes : compteur « 32 entrées » devenu « 34 entrées » (le « 32 » de E25.1 ne correspondait déjà pas aux 49 lignes de la page : écart ancien, non corrigé ici).

**E26.8 · « La société » vue d’un établissement** (2 pages)
- Ajout : « Type de société », « Code d’activité de l’établissement » (code et libellé NAF 2025) et « Activités cochées » (inscription-et-verification.md l. 70). Vincennes : 47.40Y ; Lyon : 47.27H (Lyon · Les Halles est un établissement de Maison Ferrand). Donnée fixe : la maquette vivante porte 47.79Z et 47.29Z (NAF rév. 2) (demonstration.md l. 37).
- **Rien à dessiner pour E26.3** : la maquette vivante dit déjà « établissement » et porte déjà le SIRET 00556990000029 pour Montreuil.

**E26.10 · livre de police : champ de photo** (1 page)
- Ajout : à 390 px, la fenêtre du système (photothèque, appareil photo, fichier) qu’ouvre le champ de fichier (ecrans.md l. 36).

**E26.11 · palette Ctrl K (groupe « Corrections proposées »)** (3 pages)
- La palette existe dans la maquette vivante, gardée. Retiré : les lignes de démonstration (« Qui regarde : choisir un compte », « Ouvrir le parcours guidé », « Réinitialiser la démo ») (ecrans.md l. 19). Changé : le champ « Un dossier, un écran, une personne… » devient « Un écran… » (ecrans.md l. 68 ; isolation-et-lectures.md l. 28). États : ouverte, saisie (« fact »), « Aucun résultat » (déjà dans la maquette).

**F26.20 · menu du compte du panneau (propriétaire et administrateur)** (2 pages)
- Retiré : « Administration de la société » et « Changer d’établissement » avec la liste des autres établissements, que la maquette vivante montre encore à S. Haddad et L. Fontaine dans le panneau de Montreuil (ecrans.md l. 72, l. 76). Changé : le rôle de l’administrateur se lit « Administrateur · Montreuil · Croix-de-Chavaux » (ecrans.md l. 72). Numéro F26.20 donné par moi (la ligne C26.9 de l’étude).

**F26.17 · tableau de bord de la société** (1 page)
- Retiré : la carte « Ma démonstration » (demonstration.md l. 18). Bâtie sur la page entière de la maquette vivante : la dernière image (E25.8) ne montre que le haut de la page.

**F26.2 · codes d’activité des images des parties 3 et 18** (4 pages)
- Changé : le libellé faussé par un code NAF 2025 exact (demonstration.md l. 37) : Maison Ferrand 47.27H (2 pages, images de la partie 3), Troc Multimédia 47.79H, Atelier Morel 43.32G (images de la partie 18). **Non redessinées** : E3.3 (2 pages), E9.12, E12.6, E19.9, E19.10, C19.12, A-modification (partie 1), R16.2 ×2 portent encore un ancien code (95.12Z, 47.42Z, 43.32A, 47.79Z) : elles le prennent à leur prochain dessin.

**F26.21 · espace de l’éditeur** (1 page)
- Changé : « Se déconnecter » devient « Déconnexion » (ecrans.md l. 77), au menu de gauche et sur la ligne du téléphone. Numéro F26.21 donné par moi. Le 14/12/2026, les pages N25 sont passées à « Déconnexion » par le balayage des données (voir le LISEZMOI de la partie 25), et les pages N26.8 et N26.1 de l’espace de l’éditeur aussi (recapturées).

**R26.1 · menu du compte du cabinet (Claire D.)** (2 pages)
- Ajout : les trois entrées, comme E26.1. Rien de Q22.1 (aucune entrée « API et webhooks », « Intégrations », « Paiement en ligne »). Modernisé : au style R25.2.

**R26.2 · cloche et cartes du cabinet** (3 pages)
- Ajout : la carte de notification (une carte, trois cartes, ouverture de session), en haut à droite sous la barre (ecrans.md l. 47 à 53). La pastille « 5 » de la cloche reste (Q26.10 ouverte).

## Écrans nouveaux

N26.1 erreur du serveur (établissement, société, cabinet, éditeur, hors session) · N26.2 maintenance (bandeau 48 h : métropole, outre-mer avec l’heure de son territoire, société, cabinet, connexion ; page pendant la maintenance ; caisse 15 minutes avant ; caisse pendant, panier gardé) · N26.3 trop de demandes (3 espaces) · N26.4 connexion perdue (établissement, société, cabinet), revenue, bouton « Enregistrement… » · N26.5 carte de notification (établissement : une carte, trois, ouverture ; société : une carte) · N26.6 impression d’une liste et d’une fiche (**Nouvel écran · sans règle, à accepter par l’éditeur** ; « Page n sur N » dépend du navigateur) · N26.8 maintenances de l’éditeur (liste vide, annoncée, en cours, terminée, formulaire, deux refus, annulation avec confirmation).

## Ce qui n’est pas dessiné, et pourquoi

- **EM26.1** (e-mail de maintenance) : l’option retenue n’envoie pas d’e-mail.
- **E26.7** (bulle du nom entier d’un établissement ou d’une personne) : aucune ligne de règle ne la demande. **Point pour l’éditeur** : « Montreuil · Croix-de-Chav… » reste coupé sans bulle dans les images.
- **E26.9** : rien à l’image. **E26.3** : rien à dessiner (voir E26.8). **E26.4** (le second menu de la société) : question ouverte Q26.6 ; seules deux corrections de F26.20 sont dessinées.
- **Q26.9** (code NAF rév. 2 dont le libellé porte le mot écarté), **Q26.10** (pastille de la cloche : aucune ajoutée ni retirée), **Q22.1 / Q23.1** (aucune entrée « API et webhooks », « Intégrations » ni « Paiement en ligne ») : questions ouvertes, rien n’est dessiné dessus.
- **Page « session finie »** : déjà dessinée en partie 2 (`images-module-2b/C1-connexion-session-terminee`, « Votre session a pris fin : reconnectez-vous. ») : non redessinée.
- **« Écran indisponible »** : réponse d’un écran déjà ouvert dont le code échoue (ecrans.md l. 79), non demandée dans la liste : non dessinée.
- La phrase « Vos données sont gardées. » du texte d’étude de N26.2 n’est pas dans la règle (ecrans.md l. 83) : elle n’est pas dessinée.

## Données fixes

- **Dates** : vendredi 03/12/2027 ; maintenance d’exemple annoncée le lundi 29/11/2027 pour le dimanche 05/12/2027 de 02:00 à 04:00 (Paris) ; outre-mer (« Fort-de-France », Martinique, UTC−4, 5 heures de moins que Paris en décembre) : samedi 04/12/2027 de 21:00 à 23:00. Fort-de-France est un établissement de Maison Ferrand dans les données de la maquette (dossier 0702, app-fin.js) sans panneau vivant : il prend l’aspect de Lyon · Les Halles (image E26.8), code court « FDF », responsable fictif R. Belrose ; son tableau de bord n’est pas dessiné (dit dans la bande).
- **Codes d’activité (NAF 2025, libellés du fichier INSEE)** : Vincennes 47.40Y · Commerce de détail d’équipements de l’information et de la communication ; Lyon 47.27H ; Maison Ferrand 47.27H · Commerce de détail spécialisé d’autres produits d’épicerie et d’autres produits alimentaires n.c.a. ; Troc Multimédia 47.79H · Commerce de détail d’autres biens d’occasion ; Atelier Morel 43.32G · Travaux de menuiserie bois et PVC ; société Mobile Express 47.40Y et Montreuil 95.10Y, cabinet 69.20Y : non dessinés (aucun écran ne les montre). Chaque ancien code remplacé est écrit « Données fixes · » avec demonstration.md l. 37.
- **Numéros remplacés dans les listes** (« Données fixes · » dans la bande de chaque liste ; ce sont les numéros que `patch_donnees` de la partie 4 donne déjà aux fournisseurs, tous en « 00… », clé juste ; aucun SIREN de la liste de la consigne (498 127 653, 402 118 533, 008 250 774, 004 118 227, 777 888 991) ne paraît dans les écrans de cette partie) :
  - SIRET 57108294330675 → 00763003143594
  - SIRET 87000273567416 → 00847043795396
  - SIRET 84110749177892 → 00808555768411
  - SIRET 61966512930797 → 00297328721610
  - SIRET 70381018292923 → 00957382581719
  - SIRET 54218770841151 → 00386528459202
  - SIRET 89595607809845 → 00074549710015
  - SIRET 47251043207185 → 00814404038709
  - SIRET 95374655152274 → 00359013062856
  - SIRET 38582471960090 → 00448815125779
  - SIRET 92779321803399 → 00753462193156
  - SIRET 48439722183580 → 00343471946289
  - SIRET 75174328717661 → 00860352457276
  - SIRET 90516437573104 → 00046085732132
  - SIRET 41471995449614 → 00437112679653
  - SIRET 98264179541798 → 00801250283430
  - SIRET 93405961304532 → 00043277305181
  - SIRET 73270542682447 → 00422128961642
  - SIRET 59076988299369 → 00304868326345
  - TVA FR16895217341 → FR45007630031
  - TVA FR55967333130 → FR39008470437
  - TVA FR51766001702 → FR87008085557
  - TVA FR18900222654 → FR44002973287
  - TVA FR64920048161 → FR78009573825
  - TVA FR12693885913 → FR96003865284
  - TVA FR26765854607 → FR71000745497
  - TVA FR96851951947 → FR63008144040
  - TVA FR83631486560 → FR07003590130
  - TVA FR59650473424 → FR89004488151
  - TVA FR60987158637 → FR62007534621
  - TVA FR69693738818 → FR53003434719
  - TVA FR92919062423 → FR48008603524
  - TVA FR73626628342 → FR42000460857
  - TVA FR63851804852 → FR57004371126
  - TVA FR87832817988 → FR45008012502
  - TVA FR61698597036 → FR83000432773
  - TVA FR68784694376 → FR44004221289
  - TVA FR30698744131 → FR28003048683
- **Codes EAN-13** : aucun écran de cette partie n’en montre (le code-barres de la fiche produit n’est pas dessiné) ; aucun n’a été calculé. (La maquette vivante porte 3714165906107 pour la carte microSD, premier chiffre 3 : à remplacer quand la fiche produit sera dessinée.)
- **Stock de la carte microSD (SD-128), Montreuil (F26.4)** : la liste « Produits » en carte affiche **1** (stock bas, seuil 3), chiffre de la maquette vivante, positif. La fiche du produit liste 15 mouvements, tous des sorties de tickets (−28 au total) sans l’entrée qui les couvre : le stock 1 vient donc de 29 − 28 si l’inventaire d’ouverture est de 29, chiffre que je n’ai pas pu lire dans la maquette ; à confirmer par le coordinateur.
- **Comptes** : S. Haddad, L. Fontaine, H. Perrin, R. Diallo, Claire D., Opérateur A ; Paul R. (notification) ; aucune personne réelle.

## Code d’activité de Lyon

« Lyon · Les Halles » est un établissement de Maison Ferrand (SIREN 007 788 995), une épicerie fine : son code est 47.27H, celui de Maison Ferrand. La consigne donnait à tort 95.10Y pour « Mobile Express, Lyon ».

## Repère des pages N26.1

Les quatre pages N26.1 (espaces connectés) citaient « Q26.3, recommandation appliquée (a) » pour ecrans.md l. 80 ; cette ligne est une décision de Claude du 13/12/2026, non l’option a de Q26.3 (la maintenance) : la ligne de bande est devenue « Écran touché », pages recapturées le 14/12/2026.

## Textes que j’ai écrits, à relire

- Bandeau de maintenance outre-mer : « Maintenance prévue le 05/12/2027 de 02:00 à 04:00 (heure de Paris), soit le 04/12/2027 de 21:00 à 23:00 (heure de la Martinique) : PILIQI sera indisponible. » (la règle dit seulement « aussi à l’heure de son territoire, nommée »).
- Bandeau métropole : « Maintenance prévue le 05/12/2027 de 02:00 à 04:00 : PILIQI sera indisponible. » (texte de l’étude N26.2).
- Pages N26.1 hors session : « Revenir à la page de connexion » (la règle dit « à la page de connexion » sans libellé).
- Cartes de notification (titres, textes, bouton « Voir ») et carte d’ouverture « Vous avez 3 notifications non lues » / « Ouvrez la cloche pour les lire. » : exemples, aucune règle n’en donne le texte.
- Maintenances de l’éditeur : « Annuler cette maintenance ? », « Garder la maintenance », « Aucune maintenance annoncée. », « Ce que verront les sociétés », texte d’exemple « Mise à jour de la base de données. » ; nouvelle entrée « Maintenances » au menu de l’administrateur.
- Impression : « Période : toutes les dates », « Imprimé le 03/12/2027 à 09:12 », « Page 1 sur 2 ».
- Pastilles « Trier par » des listes en cartes.

## Par où commencer

1. **F26.20** (menu du compte du panneau, deux pages) : seule correction exigée par une règle ; sans réponse, elle s’applique.
2. **E26.1 et E26.2** (menu du compte), puis **E26.5** (une liste, par exemple Factures), **N26.5** (carte de notification) et **N26.2** (maintenance, caisse).
3. **N26.6** (impression, sans règle) et **N26.8** (maintenances de l’éditeur).

## Balayage des données du 14/12/2026

- Données fixes : le SIREN de la Boulangerie des Quais, qui appartenait à une vraie entreprise, devient 004 981 270 (même remplacement que dans les parties 1 à 25), sur les pages du cabinet N26.2, N26.3, N26.4, R26.1 et R26.2 et leurs départs ; pages recapturées.
- Données fixes : les codes-barres de `E26.5-liste-produits-telephone` commencent par 2, avec leur clé (demonstration.md l. 36), mêmes codes que dans les parties 1 à 25 ; ligne « Données fixes » ajoutée à la bande ; le départ garde ceux de la maquette vivante.
- Les numéros cités plus haut dans ce fichier (§ « Numéros remplacés dans les listes ») le sont comme anciens numéros, remplacés.
