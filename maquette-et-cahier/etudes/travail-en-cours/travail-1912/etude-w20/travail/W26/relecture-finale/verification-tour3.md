# Lot W26 « finitions », tour 3 : vérification indépendante

Vérification faite sans rien changer au lot. Mes outils, sorties et clics sont dans `relecture-finale/verif-tour3/`. Les
vues et sorties lourdes sont dans `/dev/shm/verif-tour3/` et `/dev/shm/vt3/`. Aucun fichier de EC, de la maquette
cliquable, de `travail/W26/` ni de `verif/` n'a changé pendant la vérification (contrôle final ci-dessous).

## Verdict

- **Commit : non. Publication : non.** Il reste un défaut bloquant, sur huit pages : l'onglet « Livre de police 1 »
  contredit le filtre « Pièce manquante 0 » posé par B9.
- Les trois bloquants du tour 2 sont corrigés sur la page, l'image et le lien : « À faire » filtré par dossier (Q2c),
  corps de F21.1-077 (B9) et pages figées sans fenêtre (B6).
- Le reste du tour 3 tient, sorties identiques à celles annoncées :
  - les portes W26a et W26b ;
  - `controle-valeurs.py` ;
  - les deux preuves de falsification ;
  - les essais `essai-v21` ;
  - `a-commiter.txt` et `a-publier-v21.json` ;
  - la fraîcheur de l'assemblage ;
  - 56 liens cliqués pour de vrai.
- Hors du lot, un défaut grave déjà dans la version 20 publiée : les liens placés dans le voile d'une fenêtre mènent à
  une page 404 dans `publie-tout` (260 liens, 66 pages). Il n'est pas introduit par W26 (preuve ci-dessous) et ne bloque
  pas ce lot.

## Bloquant

### Onglet « Livre de police 1 » alors qu'aucun rachat n'est sans pièce (introduit par B9)

- **Pages** : les sept pages B9 du lot, toutes ` M` et dans `a-commiter.txt` :
  - `images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html` ;
  - `images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html` ;
  - `images-module-21/N21.1-cloture-livre-police-etablissement.html` ;
  - `images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html` ;
  - `images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph.html` ;
  - `images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html` ;
  - `images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres.html`.

  Il s'y ajoute `images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html`, inchangée et hors de
  `a-commiter.txt`. Elle montre la même société (N. Lebrun, SAS Lebrun Mobile) et les mêmes rachats (2027-146,
  iPhone XR de 2027-150), avec l'onglet « Livre de police 1 ». Ce sont les seules pages de EC dont l'onglet porte un
  nombre.
- **Ce qu'elles montrent** :
  - l'onglet `Livre de police <span>1</span>` ;
  - sur les mêmes pages : le filtre « Pièce manquante 0 », 2027-147 avec sa pièce (K4TR8N2PX, 09/05/2022, préfecture du
    Rhône) et « Contrôlé », plus aucune alerte ni « Compléter ».
  - Image vue : capture clair 1280 de F21b.3 (`/dev/shm/vt3/pastilles.png`, en haut), « Livre de police 1 » bien
    lisible. Sur 077 et 206, l'onglet est sous la fenêtre ouverte.
- **Pourquoi c'est faux** :
  - Dans la démonstration gelée (`maquette/demo/app-fin3.js` l. 582, lue seulement), le nombre de l'onglet est celui des
    rachats sans pièce : `lp.filter(y => !(y.v && (y.v.pid || y.v.pro))).length || null`. À zéro, l'onglet n'a pas de
    nombre.
  - F21.1-198 et F21.1-202, dont le livre a la pièce de chaque rachat, n'ont aucun nombre sur l'onglet, dans HEAD comme
    aujourd'hui.
  - Dans HEAD, chacune des sept pages avait l'onglet à 1 et le filtre à 1 : c'était cohérent (`o-controles-fin.txt`).
    B9 a mis le filtre à 0 et ôté l'alerte, mais a laissé l'onglet à 1. La contradiction vient donc du lot.
  - C'est le même genre de défaut que la tuile « À faire » de Q2, jugée bloquante aux tours 1 et 2. La vérification du
    tour 2 ne l'a pas relevé. La section F de la porte W26b contrôle l'alerte, le filtre, « Compléter » et la fenêtre
    de 077, mais pas l'onglet.
- **À faire** :
  - retirer le `<span>1</span>` de l'onglet sur ces huit pages, comme sur F21.1-198 et -202, et ajouter une ligne
    « Changé » à la bande de chacune ;
  - ajouter F21b.4 à l'étape B9 de `finitions.py` (elle n'a pas de filtre « Pièce manquante » : la boucle B9 de la
    section F doit en tenir compte) ;
  - recapturer les huit pages (32 images, clair et sombre, 1280 et 390) ;
  - ajouter F21b.4 et ses quatre captures à `a-commiter.txt`, et la ligne B9 de `LISEZMOI-ECH-W26b.md` ;
  - durcir la section F de la porte W26b : sur une page du livre, refuser un nombre d'onglet autre que celui des rachats
    sans pièce, et tout nombre quand il n'y en a aucun ;
  - relancer la chaîne de la maquette cliquable, les essais et `a-publier-v21.json`.

## Points dits corrigés : page, image et lien

| Point | Résultat | Preuve |
|---|---|---|
| Q2c : « À faire » filtré sur 0427 (R15.2 et sa copie F18.2) | OK | « Tout 43 », « Urgent 8 », « En attente 22 », « Pour information 13 », « Tous les dossiers 43 », « Atelier Morel 9 », « Lebrun Mobile 5 » ; 9 lignes pour 0427 ; bande à jour (« Changé » et « compteurs seuls ») ; image clair 1280 vue ; 4 captures plus récentes que chaque page ; « Ouvrir les échanges » → `15:R15.1-echanges-du-dossier` sur les deux pages ; « Ouvrir » de F18.2 → `18:R18.2-paie-et-dsn-dsn-a-deposer` (« Autre exemple », Sarah V.) |
| B9 : corps de F21.1-077 | OK, sauf l'onglet (bloquant ci-dessus) | 2027-147 avec CNI n° K4TR8N2PX · 09/05/2022 · Préfecture du Rhône, « Contrôlé » ; filtre « Pièce manquante 0 » ; ni alerte ni « Compléter » ; fenêtre gardée pour mémoire avec la pièce du livre et le formulaire vide (« jj/mm/aaaa ») ; F4KZR29T7 n'est plus que dans la bande, qui dit son retrait ; image vue |
| B6 : 7 pages du lot et 25 pages d'avant le lot | OK | Mon balayage strict (`role=dialog`, `alertdialog`, `aria-modal`, `dialog[open]`, `.voile`, `.ov`) : 1 039 pages avec un `inert` hors bande, **0** page figée sans fenêtre (`o-figees-strict.txt`) ; images vues (Sarah V. sombre 1280, N13.2 retrait clair, N17.12 mois figé clair) ; captures plus récentes que la page |
| T3m : forme des marques | OK | Bandes de W26a-26 et de la page 0731 « lien terminé » : « selon QW26a-1 (décision de Claude, option recommandée) » ; `LISEZMOI-ECH-W26b.md` : 2 marques, `LISEZMOI-ECH-W26a.md` : 6, `moteur/LISEZMOI.md` : 2, toutes seules entre leurs parenthèses, sans mot devant ni parenthèse doublée |
| T3c : contraste des deux E14.2 du module 14 | OK | `.b.p` à #047857 après le `--ac` vert 600 (porte W26b) ; ces deux pages ne sont pas servies : la maquette cliquable sert leurs jumelles de `images-module-1d` ; les six jumelles (1d du module 14, F17.4 et 1d de F17.4) ont bien `.b.p{…background:var(--p700)…}` (`o-controles-fin.txt`) |
| T3g : galerie 15 | OK | « où va chacune de ses 29 lignes » |
| B9 dans le LISEZMOI | OK | Ligne B9 de `LISEZMOI-ECH-W26b.md` : sept pages, pièce K4TR8N2PX, « (décision de Claude, option recommandée) » une fois |
| Exceptions étroites | OK | Écrites avec leur preuve dans `moteur/LISEZMOI.md` et `LISEZMOI-ECH-W26b.md`. Preuves relancées sur l'état actuel, sorties identiques : `essai_regle7.py` (185 / 185, chaque trait refusé 185 fois, 185 liens « Autre exemple ») et `essai_porte_e.py` (15 branches, 14 refusées par la porte d'avant, refus 11/11, 8/8, 7/7, 15/15, 14/14) |
| Vieilles captures | OK | Ligne B7 de `LISEZMOI-ECH-W26b.md` : hors des pages des finitions, laissées telles quelles (décision du 19/12) |
| Points 1 à 7 de la consigne (déjà faits au tour 2) | OK | Depuis `verification-tour2.md`, 43 fichiers html ou md de EC ont changé : les 40 du tour 3 et les trois md annoncés (`donnees-fixes-des-images.md`, les deux LISEZMOI du lot), tous dans `a-commiter.txt` ; aucun changement non dit (`o-changes-depuis-t2.txt`) ; balayage et clics ci-dessous |

## Balayage de toutes les pages EC (`outils/balayage.py`, `o-balayage.txt`)

- **Tuile « À faire » ≠ « Tout »** : aucune sur les 76 pages qui ont un « À faire ».
  - Restent les écarts voulus déjà dans HEAD : somme des puces inférieure à « Tous les dossiers », les lignes sans
    dossier n'ayant pas de puce.
  - Les deux pages filtrées montrent 9 lignes pour 43 au total : c'est voulu.
  - Aucune ligne « 0633 Programmer l'approbation ».
- **Parenthèses doublées** : six fichiers relevés (quatre C9.1 du module 09, C10.3, N11.14). Tous sont hors du lot,
  inchangés dans git, absents de `a-commiter.txt`. Ce sont des renvois de règle qui contiennent eux-mêmes une
  parenthèse. L'outil du tour 2, relancé tel quel, n'en trouve que deux, sur N11.14.
- **Texte adressé au propriétaire sur une page de l'expert-comptable déclaré** : 149 pages ont l'en-tête de Jean P., 66
  ont un mot relevé, ni plus de pages ni plus de mots qu'au tour 2 (`o-ecd-comparaison.txt`).
  - Sur les deux E14.2 du module 14, les mots relevés sont « Saisi par J. Masson (propriétaire) » (auteur de la saisie)
    et le message de refus de la société cité entre guillemets. Le texte qui s'adresse au lecteur est celui de
    l'expert-comptable déclaré : « déposée par vous hors de PILIQI », « vous le confirmez ou le corrigez ».
- **« Pièce manquante » du rachat 2027-147** : sept pages citent 2027-147, toutes avec la pièce, le filtre à 0 et sans
  « Compléter » ; seul l'onglet reste faux (bloquant).
  - Les « Pièce manquante 1 » des modules 05, 09, 15, 22 et 26 sont des pièces de factures d'achat, pas le livre.

## Contrôles relancés (sorties dans `verif-tour3/`)

| Contrôle | Résultat | Annoncé |
|---|---|---|
| Porte W26a (copie, sortie seule redirigée) | code 0 ; 0 problème, 32 avertissements ; texte identique à `verif/o-porte-W26a.txt` | 0 / 32 |
| Porte W26b (idem) | code 0 ; A à F : 0 problème ; 339 avertissements ; sorties identiques à `verif/o-porte-lot-w26b*.txt` | 0 / 339 |
| Portes depuis le tour 2 | renforcées, rien d'affaibli : le contrôle de la marque QW26a-1 est remplacé par un contrôle plus strict de sa forme ; le test de la fenêtre de `pile-m__page` est plus strict ; la boucle B9 couvre maintenant aussi 077. Un seul changement accepte ce qui était refusé : dans W26a, la comparaison « page = cadre sans sa fenêtre » ignore maintenant les `inert` du cadre ; la ligne juste avant refuse tout `inert` sur la page elle-même, ce n'est donc pas un affaiblissement | — |
| `controle-valeurs.py` (sortie redirigée) | code 0 ; 810 écarts, fichier identique octet pour octet à `travail/W26/ecarts-valeurs.json` | 810 |
| Essais `essai-v21` (mon serveur sur 8765, arrêté par son PID, port libre à la fin) | serveur 200 ; 1 043 pages à fenêtre ; tout : code 0, aucune erreur ; fenêtres : aucune erreur ; 104 sortes, 380 essais ; menu : 0 erreur JS ; gestes : réagit 178, rien 118, introuvable 84, erreur 0 ; en-tête : 0 erreur JS ; les sept sorties et `essai-gestes.json` sont identiques à celles de `essai-v21/` | identique |

## Clics réels dans `publie-tout` (Chromium, sans clic forcé ni en JS)

Ces clics portent sur 56 liens distincts (`clics/`), sur `essai.html` et `page.html`, avec un contexte neuf par cas et le
rôle de « Qui regarde » contrôlé. Ils donnent 0 erreur JS.

- **« Échanges » de Jean P.** mène à `15:N15.1-echanges-expert-comptable` depuis neuf pages : E14.2-tva-credit-a-verifier,
  F17.4-E14.2-tva-credit-a-verifier, N3.9, E14.1-charges-expert-comptable, N18.4-expert-comptable-variables-du-mois,
  N16.1-justificatifs-expert-comptable-declare, N19.1-comptages-et-casses-expert-comptable,
  F17.12-E14.1-charges-expert-comptable et N15.1-echanges-sans-echange. Sur E14.2-noter-une-ca3 et sa copie F17.4, une
  fenêtre est ouverte : le clic est impossible, c'est voulu.
- **Sarah V. (trois pages)** :
  - « Dossiers » mène à `13:N13.2-page-dossiers-vue-sv-sarah-v` ;
  - « Synthèse » mène à `16:N16.1-dossier-maison-ferrand-vu-ib-ines-b` (« Autre exemple »).
- **N17.12 (quatre pages)** :
  - « Dossiers » mène à `13:N13.2-page-dossiers-vue-pr-paul-r` ;
  - « Synthèse » est un geste d'affichage : c'est le reste accepté de `liens-restants.json`.
- **N20.1 (deux pages)** : « Synthèse » mène à `16:R16.1-synthese-tenue-par-mon-cabinet` (« Autre exemple »).
- **Douze pages d'avant le lot** : la première entrée du menu mène ailleurs, et le rôle est gardé.
- **« Rechercher »** : la palette s'ouvre sur la page (N13.2 × 3), ou mène à la palette de la partie 26 (N13.1).
- **T3c** :
  - « Confirmer le crédit » mène à `14:N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti` ;
  - « Corriger » mène à `14:N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob`.
- **T3m** :
  - « Paie et DSN » de W26a-26 mène à `18:R18.1-onglets-lettre-de-mission-sans-paie` ;
  - « Synthèse » de la page 0731 mène à `16:R16.1-synthese-lien-termine`.

## `a-commiter.txt` (`o-listes.txt`)

- **Lignes** : 1 902, toutes uniques et toutes sur le disque. Aucune n'est gelée.
- **Contrôle inverse** (`git status --porcelain -uall`) :
  - les 1 595 fichiers suivis modifiés sont tous dans la liste ;
  - les nouveaux fichiers hors de la liste sont :
    - les 21 du prototype `essai-factures-recues` ;
    - 3 fichiers de cache des contrôles ;
    - des copies de sauvegarde sous `etudes/travail-en-cours/`, dont 555 écrites pendant ma vérification par une
      sauvegarde d'un autre travail.
- **Les 40 fichiers du tour 3** (10 et 30) sont dans la liste, avec 156 captures toutes plus récentes que leur page et
  toutes listées ; aucune page du tour 3 n'a de capture plus vieille. Les 81 pages du tour 2 (avec C5) n'ont aucun
  problème non plus.
- **Pages aux captures plus vieilles que la page** : 319, hors de ce tour, reste accepté.
  - Le tour 2 en comptait 323. L'écart de 4 correspond aux quatre pages N17.12 recapturées à ce tour.
- **Aucune ligne de la liste** n'est plus récente que `corrections-tour3.md`.

## `a-publier-v21.json` et fraîcheur

- **Liste** : 45 entrées, exactement les fichiers de `publie-tout` dont le sha256 diffère de
  `etat-publie-publie-tout.json`, dans les deux sens.
  - S'y ajoutent `page.html`, `essai.html` et `fichiers.json`, que l'état ne suit pas, comme aux tours 1 et 2.
- **Fraîcheur**, contrôlée à la fin de la vérification (00:03, `o-controles-fin.txt`) : l'assemblage est à 10:24:30.
  Aucune des 3 676 sources des `sources.json`, ni aucune des 35 galeries `images-module-*/index.html`, n'est plus
  récente.
- **Contenu servi** (`o-fraicheur.txt`, `o-non-servies.txt`) : 119 entrées des listes des tours 2 et 3 comparées.
  - 94 servies sont égales à leur source (corps et bande).
  - 23 entrées, soit 21 pages distinctes (les deux E14.2 du module 14 sont dans les deux listes), sont servies par leur
    jumelle de `images-module-1d`.
  - 2 ne sont servies sous aucune forme : `R22.1-menu-du-cabinet-api-et-webhooks` et sa copie de 1d (API refusée),
    comme au tour 2 ; non bloquant.
  - Parmi les jumelles, celle de `E14.2-tva-credit-a-verifier` dit -600,00 € quand la page du module 14 dit -613,89 €.
    C'est la question déjà posée à l'éditeur.

## Non bloquants (restes dits, ou d'avant le lot)

- **Liens dans le voile d'une fenêtre : 404 dans `publie-tout`.**
  - Ampleur : 260 liens sur 66 pages (`liens-dans-voile.json`) — partie 12 : 90, 26 : 73, 2c : 30, 07 : 23, 21 : 15,
    04 : 8, 23 : 7, 22 : 5, 14 : 3, 20 : 3, 20b : 3.
  - Cause : quand le voile marqué `data-essai="affichage"` est le premier ancêtre marqué du lien, `gestes()` de
    `page.html` rend `true` sans `preventDefault`. Le navigateur suit alors le `href` brut.
  - Clics réels, sur `essai.html` et `page.html` :
    - sur 077, « Fermer », « Annuler » et « Enregistrer » mènent à `/12/E12.2-livre-societe.html`, en 404 ;
    - sur 206, « Annuler » donne une 404 ;
    - « Annuler » de `07:E7.2-devis-retirer-le-lien-confirmation` donne une 404 ;
    - « Annuler » de `14:E14.1-fenetre-ajouter-une-charge-expert-comptable-declare` donne une 404 ;
    - témoin : « Annuler » de `14:N14.2-fenetre-corriger-credit…`, hors de ce cas, fonctionne.
  - Pas introduit par W26 (`o-voile-avant-apres2.txt`, `o-voile-7.txt`) :
    - 253 des 260 liens, appariés par leur libellé, ont la même décision fusionnée avant le lot
      (`W26/tmp-avant/parties`) et aujourd'hui ;
    - les 7 autres sont des voiles sans texte (trois E7.6 de la partie 07, quatre palettes de la partie 26), dont le
      `href` n'est pas dans la source, ni dans HEAD ni aujourd'hui ;
    - aucun des 260 ne figure dans `ecarts-valeurs.json` ni dans les deux relevés d'écarts effectifs, qui couvrent aussi
      les éléments de fenêtre.
    - Aucune de leurs pages n'est nouvelle. Une seule est parmi les dix `pages_a_corriger`, et ses liens n'ont pas
      changé.
    - `assembler.py` date du 21/12 à 03:53, avant la publication de la version 20 (07:07) et avant le lot.
  - Les essais ne le voient pas. 11 de ces pages sont dans `a-commiter.txt`. À corriger dans `page.html` ou
    `assembler.py`, dans un lot à part, avec un essai qui clique ces liens.
- Puces « Filtrer par dossier » (58 pages, dessin d'avant le lot) : non fait, comme dit.
- Mots du cabinet sur les pages non TVA de Jean P. : pas plus qu'au tour 2. C'est un lot à part.
- Crédit de TVA de départ à 600,00 € ou à 613,89 € : question à l'éditeur.
- « · » de `.piliqi-charges__rien` à 4,20 / 2,10 : contraste de toute la maquette.
- 181 marques avec un mot devant dans sept fichiers d'autres lots : hors du lot.
- Liens de `liens-restants.json` et captures plus vieilles hors de ce tour : restes acceptés.
- La bande de `R15.2-a-faire-du-cabinet` dit encore « 42 lignes » (« de 7 à 42 »), un texte d'avant le lot.

## Contrôle final

- Les 282 fichiers surveillés (`md5-avant.txt` : `publie-tout`, listes, écarts, sorties des portes, moteur, portes,
  outils des finitions) sont inchangés : `md5sum -c`, code 0.
- Les 27 822 fichiers html, md et webp de EC sont inchangés (`md5-ec-avant.txt`, code 0).
- Fichiers plus récents que mon début (23:16:20) :
  - dans `etude-w20`, seulement ceux de W28, W29 et W30, d'autres travaux en cours ;
  - dans `maquette/maquette-et-cahier/etudes/travail-en-cours/`, 555 copies de sauvegarde ;
  - rien dans EC (`en-cours`), `maquette-cliquable`, `travail/W26` hors de `verif-tour3` ni `verif`.
- Je n'ai lancé et arrêté que mes propres programmes : deux serveurs `http.server` (8793 pour les clics, 8765 pour les
  essais) et Chromium. Aucun ne tourne plus.
