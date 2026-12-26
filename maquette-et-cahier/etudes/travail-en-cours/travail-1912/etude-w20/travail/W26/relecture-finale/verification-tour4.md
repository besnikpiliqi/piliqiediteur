# Lot W26 « finitions », tour 4 : vérification indépendante

Vérification faite sans rien changer au lot. Mes outils, sorties et clics sont dans `relecture-finale/verif-tour4/`
(`outils/`, `essais/`, `clics/`, `journal.txt`). Les vues et copies de travail sont dans `/dev/shm/vt4/`. Aucun fichier
de EC, de la maquette cliquable, de `travail/W26/` ni de `verif/` n'a changé pendant la vérification (contrôle final
ci-dessous).

## Verdict

- **Commit : oui. Publication : oui.** Aucun défaut bloquant ne reste.
- Le bloquant du tour 3 est corrigé sur la page, l'image et le lien : l'onglet « Livre de police » s'écrit sans nombre
  sur les huit pages (les sept de B9 et F21b.4), et le filtre « Pièce manquante » y est à 0.
- Le défaut d'avant le lot (liens posés dans le voile d'une fenêtre, en 404) est corrigé dans `assembler.py`, donc dans
  `page.html` et `essai.html` : 0 lien en 404 sur les 260, en clics réels.
- Le reste tient, avec des sorties identiques à celles annoncées :
  - portes W26a et W26b ;
  - `controle-valeurs.py` ;
  - les deux preuves des exceptions étroites ;
  - les essais `essai-v21`, liens dans le voile compris ;
  - `a-commiter.txt` et `a-publier-v21.json` ;
  - la fraîcheur de l'assemblage ;
  - 54 éléments touchés distincts (45 liens et 9 boutons d'onglet), cliqués pour de vrai sur `essai.html` et sur
    `page.html`, avec le même résultat sur les deux.
- À l'envoi, `page.html`, `essai.html` et `fichiers.json` partent avec les 45 fichiers de `a-publier-v21.json` : l'état
  publié ne les suit pas, et `page.html` porte la correction du voile.
- Un reste nouveau, non bloquant : sur F21.1-198, F21.1-202 et F21.1-206, la croix, « Annuler » et « Enregistrer » de la
  fenêtre visent leur propre page. Avant ce tour, ils menaient à une 404. Maintenant, ils ne font plus rien, et seul le
  voile ferme la fenêtre (détail plus bas).

## Points dits corrigés : page, image et lien

| Point | Résultat | Preuve |
|---|---|---|
| Onglet « Livre de police » sans nombre (8 pages) | OK | Diff contre `avant-finitions-tour4/pages/` (dont le md5 est celui de mon instantané du tour 3, 40/40). Sur chaque page, seul change `>Livre de police <span>1</span>` en `>Livre de police</button>`, avec une ligne « Changé » dans la bande. Pages : `F21.1-077`, `F21.1-206`, `N21.1-cloture-livre-police-etablissement`, `F21b.3`, `F21b.4` et les trois `N21b.3-…`. Sur 077, 198, 202 et 206, le filtre « Pièce manquante » est à 0 et aucune ligne n'est « Manquante ». |
| 2027-147 a sa pièce (B9) | OK | CNI n° K4TR8N2PX, 09/05/2022, préfecture du Rhône, sur les huit pages. 2027-147 n'est cité nulle part ailleurs, hors `LISEZMOI-ECH-W26b.md` (F21b.4 ne le cite que dans sa bande). Ni « Pièce manquante 1 » ni « Manquante » pour ce rachat (`o-sans-piece.txt`). |
| Badge « Stock et occasions » | OK | Aucun badge sur les dix pages du livre : menu de la société, onglet du cabinet 0633, 0641 et 0655. |
| Contrôle à part de l'onglet (`outils/onglet_independant.py`, BeautifulSoup) | OK | EC : 63 pages montrent l'onglet, 0 écart. Copies du tour 3 : 8 écarts sur 8, la falsification marche. 47 pages montrent l'onglet sans livre, toutes sans nombre. 16 pages ont un filtre, tous à 0. |
| Images | OK | Vues : F21b.4 clair 1280, sombre 1280 et clair 390 ; F21b.3 clair 1280 ; N21b.3-…-confirmation-apres clair 1280 ; 077 clair 1280 (bande et page). Sur F21b.4, F21b.3 et N21b.3-…-apres, l'onglet « Livre de police » est sans nombre. Sur F21b.3 et N21b.3-…-apres, le filtre « Pièce manquante » est à 0. Les bandes de F21b.4 et de 077 ont leur ligne « Changé ». Sur l'image de 077, l'onglet est caché par la fenêtre « Compléter la pièce d'identité », gardée pour mémoire avec la pièce du livre ; la page source et la page servie le donnent sans nombre. Les 32 captures des huit pages sont plus récentes que leur page et sont dans la liste. |
| Porte W26b, section F renforcée | OK, rien d'affaibli | Diff contre `avant-finitions-tour4/portes/` : le changement n'ajoute que des contrôles, ou les rend plus stricts. `Pièce manquante<span class="n">1` devient `[1-9]`. Chaque page B9 doit avoir `>Livre de police</button>`, et F21b.4 doit être dans B9. Une boucle nouvelle, sur toutes les pages `images-module-*`, compare le nombre de l'onglet au filtre, ou aux lignes du livre « Manquante » ou `lpid`. La porte W26a n'a pas changé. |
| Correction du voile (`assembler.py`) | OK | Seul fichier du moteur changé : les autres `*.py` sont identiques à `moteur-etat.tgz`. La ligne ajoutée est `var lv = t.closest('a[href]'); if (lv && lv !== g && g.contains(lv)) return false;`, juste après la fermeture par un clic sur le voile lui-même. Elle est présente dans `page.html` et `essai.html`, et l'ancienne forme a disparu. `moteur/LISEZMOI.md` la décrit. |
| Onglet « TVA sur marge » des huit pages | OK | Sept pages : lien vers `12:E12.5-globalisation`, marqué « Autre exemple » (classe et titre du lien). F21.1-206, vue du cabinet : « hors », avec la bulle « Cet écran n'est pas encore relié dans la maquette. ». Clics ci-dessous. |
| `LISEZMOI-ECH-W26b.md` | OK | La ligne B9 est à jour : onglet sans nombre, F21b.4. La marque de la décision y est une seule fois et seule entre ses parenthèses. La ligne B7 (vieilles captures, décision du 19/12) vaut telle quelle. `moteur/LISEZMOI.md` : 2 marques. `LISEZMOI-ECH-W26a.md` : inchangé, 6 marques. |
| Décisions de Claude | OK | Les deux exceptions étroites restent avec leur preuve : règle 7 de `moteur/verifier.py` (185 cas) et section E de `porte-lot-w26b.py` (15 cas). B9 suit `livre-de-police-et-occasion.md` l. 34. Les vieilles captures, hors des pages changées, sont laissées telles quelles. |

## Balayage de toutes les pages EC (`outils/balayage.py`, `o-balayage.txt`)

Le balayage porte sur 4 736 pages html et 232 md.
- **Tuile « À faire » ≠ « Tout »** : aucune, sur les 76 pages qui ont un « À faire ».
  - Restent seulement les écarts voulus déjà connus : somme des puces inférieure à « Tous les dossiers », et les deux
    pages filtrées (9 lignes sur 43).
  - Aucune ligne « 0633 Programmer l'approbation ».
- **Parenthèses doublées** : les six mêmes fichiers hors du lot qu'au tour 3 (quatre C9.1, C10.3, N11.14). Ce sont des
  renvois de règle qui contiennent eux-mêmes une parenthèse. Aucun n'est dans `a-commiter.txt`.
- **Texte adressé au propriétaire sur une page de l'expert-comptable déclaré** : 149 pages ont l'en-tête de Jean P., et
  66 ont un mot relevé, comme au tour 3.
- **« Pièce manquante » du rachat 2027-147** : aucune.
  - « 1 rachat à compléter » des synthèses R16.1 et N16.1 : ce sont les dossiers 0655 Troc Multimédia et 0641 Mobile
    Express, pas Lebrun.
  - Les « Manquante » de R14.1 sont des bons et factures de Nantes.
- **Seule différence avec le balayage du tour 3** : la pastille de l'onglet du livre a disparu des huit pages (107
  entrées, puis 106).

## Contrôles relancés (sorties dans `verif-tour4/`)

| Contrôle | Résultat | Annoncé |
|---|---|---|
| Porte W26a (copie, sortie seule redirigée) | code 0 ; 0 problème, 32 avertissements ; identique à `finitions-tour4/portes/o-porte-W26a.txt`, `verif/o-porte-W26a.txt` et au tour 3 | 0 / 32 |
| Porte W26b (idem) | code 0 ; A à F : 0 problème ; 339 avertissements ; identique aux sorties du tour 4 et de `verif/` ; avertissements identiques au tour 3 | 0 / 339 |
| `controle-valeurs.py` (sortie redirigée) | code 0 ; 811 écarts, fichier identique octet pour octet à `travail/W26/ecarts-valeurs.json`. Contre l'état du tour 3 : un seul nouveau, la clé `["contenu","Livre de police 1",0]` de F21b.4 (libellé changé, même élément et même cible), aucun disparu | 811 |
| `essai_regle7.py` | sortie identique octet pour octet à celle du tour 1 (185 / 185, chaque trait refusé 185 fois, 185 « Autre exemple ») | identique |
| `essai_porte_e.py` | identique au tour 1 (15 branches, 14 refusées par la porte d'avant) | identique |
| Essais `essai-v21` (mon serveur sur 8765, arrêté par son PID) | serveur 200 ; 1 043 pages à fenêtre ; tout : code 0, aucune erreur ; fenêtres : aucune erreur ; 104 sortes, 380 essais ; menu : 0 erreur JS ; gestes : réagit 178, rien 118, introuvable 84, erreur 0 ; en-tête : 0 erreur JS. `tout.txt`, `fenetres.txt`, `fenetres-liste.json`, `menu.txt`, `gestes.txt`, `entete.txt` et `essai-gestes.json` sont identiques octet pour octet à ceux de `essai-v21/` | identique |
| Liens dans le voile (`essai-liens-voile-liste.py` et `essai-liens-voile.js`) | 260 liens sur 66 pages (`liens-voile-liste.json`, identique) ; `essai.html` : 266 clics, 260 « voile · ok » et 6 « palette · ok », 0 erreur, code 0 ; `page.html` : de même. Les deux fichiers json de résultats sont identiques octet pour octet à ceux de `essai-v21/` | 266, 0 erreur |

## Clics réels dans `publie-tout` (Chromium, sans clic forcé ni en JS)

`clics/clics4.js`, avec mon serveur sur 8794 lancé et arrêté par son PID. Chaque cas a un contexte neuf. Chaque cas est
joué sur `essai.html` et sur `page.html`, avec le même résultat sur les deux. Chaque cas relève :
- l'adresse ;
- le rôle « Qui regarde » avant et après ;
- « Écran dessiné pour » et la bulle ;
- la fenêtre ouverte ou fermée ;
- tout document chargé après le premier, toute réponse HTTP ≥ 400 et toute erreur JS.

Il y a 63 cas par page servie (`cas4.json`, `cas4b.json`, `cas4c.json`). Ils cliquent 54 éléments distincts : 45 liens
`<a href>` et 9 boutons d'onglet (« affichage » ou « hors »), sans compter les clics sur le voile (`clics/compter.py`,
`o-compte.txt`). Résultat :
- 0 document chargé, 0 réponse HTTP ≥ 400 et 0 erreur JS ;
- le rôle est gardé partout ;
- arrivée, rôle, fenêtre et bulle sont identiques sur `essai.html` et `page.html` (0 écart, comparés par le script).

- **« Échanges » de Jean P.** (rôle r5) mène à `15:N15.1-echanges-expert-comptable` depuis neuf pages :
  E14.2-tva-credit-a-verifier, F17.4-E14.2-tva-credit-a-verifier, N3.9, E14.1-charges-expert-comptable,
  N18.4-expert-comptable-variables-du-mois, N16.1-justificatifs-expert-comptable-declare,
  N19.1-comptages-et-casses-expert-comptable, F17.12-E14.1-charges-expert-comptable et N15.1-echanges-sans-echange.
  - Sur E14.2-noter-une-ca3, le voile n'est pas un geste d'affichage : la fenêtre est la page. Elle reste donc ouverte,
    et le clic sur « Échanges » est impossible. C'est voulu, comme au tour 3.
- **Onglets des pages sans fenêtre** (F21b.3, N21b.3-…-confirmation-apres, F21b.4), rôle r1 gardé :
  - « Registre des objets 18 » mène à F21b.4 ; sur F21b.4, où il est l'onglet courant, il reste sur la page ;
  - « Livre de police » reste sur la page, ou mène à F21b.3 depuis F21b.4 ;
  - « TVA sur marge » mène à `12:E12.5-globalisation`. Le lien est marqué « Autre exemple », car il passe d'un écran
    dessiné pour N. Lebrun à un écran dessiné pour le rôle r1.
- **Onglets des cinq pages à fenêtre ouverte** (077, N21.1-cloture, N21b.3-apercu, N21b.3-…-confirmation, 206) : on
  clique d'abord le voile lui-même, la fenêtre se ferme, puis on clique l'onglet.
  - « TVA sur marge » mène à `12:E12.5-globalisation` sur quatre pages. Sur 206 (rôle r11, cabinet), il donne la bulle
    « Cet écran n'est pas encore relié dans la maquette. » et reste sur la page.
  - « Livre de police » reste sur la page, sans fenêtre.
- **Liens posés dans le voile d'une fenêtre** (correction de `gestes()`), sans 404 :
  - 077 : la croix « Fermer », « Annuler » et « Enregistrer » mènent à `12:E12.2-livre-societe`, fenêtre fermée.
  - N21b.3-…-confirmation : « Annuler » mène à F21b.3, « Clore le livre » à N21b.3-…-confirmation-apres.
  - `07:E7.2-devis-retirer-le-lien-confirmation` : « Annuler » mène à `07:E7.2-fiche-devis-envoye-envois`.
  - `14:E14.1-fenetre-ajouter-une-charge-…` : « Annuler » mène à `14:E14.1-charges-expert-comptable`, « Ajouter la
    charge » à sa page « -apres ».
  - `12:E12.1-fiche-rachat` : « Imprimer le bon de rachat » mène à `12:E12.1-bon-de-rachat`.
  - `12:E12.6-facture-reprise` : « Encaisser » mène à `06:F6.16-fiche-facture-numero-du-recu`.
  - `23:E23.3-facture-relancer-lien` : « Relancer » mène à `23:N23.3-…-apres-relance`.
  - `2c:PR4-retirer` : « Confirmer » mène à `2c:PR1-postes-reconnus-responsable`.
  - `04:E4.13-101` : « Enregistrer » mène à `04:N4.13-fiche-administrateur-apres-enregistrement-sa-por`.
  - `20:F20.2-E4.12-…-pieces` : « Annuler » mène à `10:E10.1-charges-entete-et-tva-du-mois`.
  - `26:N26.8-palette-…-m-joseph` : « Charges de l'établissement » mène à `10:E10.2-charges-etablissement-ferme`.
- **Clic sur le voile lui-même** (077, 206, 198, 202, E7.2-devis-retirer-le-lien-confirmation et
  E14.1-fenetre-ajouter-une-charge-…) : la fenêtre se ferme sur place, à la même adresse. La correction n'a rien changé
  à ce geste.
- **Liens qui visent leur propre page** :
  - sur 198, 202 et 206, la croix, « Annuler » et « Enregistrer » restent à la même adresse, fenêtre ouverte ;
  - « Annuler » de `04:E4.13-101-comptes-portee-et-autorisations-de-societe` fait de même ;
  - « Reconnaître » de `2c:PR3-reconnaitre-refus-vide` reste sur la page du refus (voir les non bloquants).
- Sur `page.html` servi seul par `http.server`, les textes écrits dans le script s'affichent mal (« Ã‰cran dessinÃ©
  pour »), car `page.html` n'a pas de `<meta charset>` et le serveur local n'envoie pas de jeu de caractères. Ce n'est
  pas un défaut de ce tour : `page.html` est le fragment qui se publie, et les relevés bruts du tour 3 le montrent déjà
  (`verif-tour3/clics/clics-1-page.json`). `essai.html`, qui l'enveloppe avec `<meta charset=utf8>`, s'affiche bien.

## `a-commiter.txt` (`o-listes.txt`)

- 1 907 lignes, non vides, uniques, toutes sur le disque, aucune gelée.
- `git status --porcelain -uall` du dépôt `maquette` :
  - les 1 600 fichiers suivis modifiés sont tous dans la liste ;
  - aucune ligne de la liste n'est inchangée dans git.
- Les 50 897 fichiers non suivis hors de la liste s'expliquent ainsi :
  - 21 du prototype `essai-factures-recues`, d'un autre travail ;
  - 3 du cache des contrôles ;
  - 50 873 copies de sauvegarde sous `maquette-et-cahier/etudes/travail-en-cours/`.
- 635 pages html dans la liste, chacune avec ses quatre captures.
  - Tour 2 (81 pages), tour 3 (40 fichiers, 156 images) et tour 4 (8 pages, 32 images) : toutes les captures sont plus
    récentes que leur page et sont dans la liste.
  - 319 pages d'avant ces tours ont des captures plus vieilles que la page. C'est un reste accepté (décision du 19/12,
    ligne B7).
- `LISEZMOI-ECH-W26b.md` est dans la liste. Aucune ligne n'est plus récente que `corrections-tour4.md`.

## `a-publier-v21.json` et fraîcheur (`o-fraicheur.txt`)

- Les fichiers de `fichiers.json` (188) qui diffèrent de l'état publié sont exactement les 45 de `a-publier-v21.json`,
  `donnees/21.json` et `donnees/22.json` compris.
- `essai.html`, `fichiers.json` et `page.html` sont hors de `fichiers.json`, et l'état publié ne les suit pas. Ils
  doivent partir avec les 45.
- Assemblage :
  - sorties du moteur de 00:32:19 à 00:37:38 ;
  - `donnees/*.json` de 00:37:43 à 00:37:50 ;
  - `page.html`, `essai.html`, `manifeste.json` et `fichiers.json` à 00:37:50.
- Aucune source n'est plus récente que l'assemblage : 3 676 pages de `sources.json`, 35 galeries, les 14
  `moteur/*.py` (`assembler.py` à 00:17:42) et `_reliure.json`.
- Pages servies (décodées de `donnees/NN.json`) :
  - les huit pages du tour 4 sont servies égales à leur source, corps et bande, onglet sans nombre ;
  - 43 onglets « Livre de police » sont servis, aucun avec un nombre ;
  - tour 3 : 37 pages égales ; les deux E14.2 du module 14 ne sont pas servies, ce sont leurs jumelles de 1d qui le
    sont ;
  - tour 2 : 57 pages égales et 23 servies par leurs jumelles, comme avant.

## Non bloquants (restes dits, ou d'avant le lot)

- **Liens de fenêtre qui visent leur propre page.** Les décisions de liens datent d'avant le lot ; ce tour les rend
  visibles.
  - Pages concernées : sur F21.1-198, F21.1-202 et F21.1-206, la croix, « Annuler » et « Enregistrer » (9 liens) ;
    « Annuler » de `04:E4.13-101`.
  - Avant ce tour, ces liens menaient à une 404. Maintenant, ils suivent la navigation de la maquette vers leur propre
    adresse, donc rien ne bouge, et seul le voile ferme la fenêtre.
  - L'essai des liens dans le voile les compte « ok », car il ne demande pas que la fenêtre se ferme.
  - À reprendre dans un lot à part : décision vers la page du livre, comme sur 077, ou fermeture de la fenêtre par
    `gestes()` quand un lien « Fermer » ou « Annuler » vise sa propre page. Il faudrait aussi que l'essai l'exige.
  - Les 13 autres liens qui visent leur propre page sont des boutons d'action :
    - « Reconnaître », « Confirmer », « Encaisser », « Inscrire le rachat », « Ajouter un objet au lot » ;
    - ils restent sur leur page ;
    - un seul a été cliqué (« Reconnaître » de `2c:PR3-reconnaitre-refus-vide`, qui reste sur la page du refus) ;
    - les autres n'ont pas été vérifiés un par un.
- F21b.4 : les puces du registre disent « Tous 46 », « En stock 18 » et « Vendus 26 », dont la somme fait 44. Ce
  tour n'a changé sur cette page que le nombre de l'onglet et la bande, donc l'écart est d'avant le lot. Il est noté,
  sans plus.
- La phrase « Le cabinet contrôle ces registres chaque mois. » reste sur 59 pages, dont 077 (vue sur l'image). Elle est
  déjà dans HEAD ; c'est un lot à part, comme dit.
- Onglet « TVA sur marge » de F21.1-206 (vue du cabinet) : il est maintenant « hors », par la politique des liens.
  C'était un geste d'affichage.
- Section F de la porte W26b : sur une page qui montre l'onglet sans livre, aucun nombre n'est attendu. C'est vrai
  aujourd'hui sur les 47 pages concernées. L'ancienne F21b.4 de HEAD, qui montrait « Livre de police 1 » sans livre,
  aurait été refusée.
- La vue du livre par le cabinet sur F21.1-206 date d'avant le lot.
- Puces « Filtrer par dossier » (58 pages, dessin d'avant le lot) : non fait, comme dit.
- Mots du cabinet sur les pages non TVA de Jean P. : pas plus qu'au tour 3, lot à part.
- Crédit de TVA de départ à 600,00 € ou à 613,89 € : question à l'éditeur.
- « · » de `.piliqi-charges__rien` : contraste de toute la maquette.
- 181 marques avec un mot devant, dans des fichiers d'autres lots : hors du lot.
- La bande de `R15.2-a-faire-du-cabinet` dit encore « 42 lignes » : texte d'avant le lot.
- Liens de `liens-restants.json` et captures plus vieilles hors des pages changées : restes acceptés.
- `page.html` servi seul en local, sans jeu de caractères : voir les clics. Pas un défaut de ce tour.

## Contrôle final

- Les 311 fichiers surveillés sont inchangés : `md5sum -c` de `md5-avant.txt` depuis la racine du scratchpad, code 0.
  Ils comprennent `publie-tout`, les listes, les écarts, les sorties des portes, le moteur, les portes et les outils des
  finitions.
- Les 27 925 fichiers html, md, webp et png de EC sont inchangés (`md5-ec-avant.txt`, code 0).
- Fichiers plus récents que mon début (01:16:10) : rien dans EC (`en-cours`), `maquette-cliquable`, `travail/W26` hors
  de `verif-tour4` et de ce compte rendu, ni `verif`.
- Les seuls autres sont des copies de sauvegarde faites par un autre travail, sous
  `maquette/maquette-et-cahier/etudes/travail-en-cours/travail-1912/` (relevé à 01:49) :
  - 67 copies de mes fichiers de `verif-tour4` ;
  - 3 de W30 ;
  - 23 de `plan-parties`.
- Je n'ai lancé et arrêté que mes propres programmes :
  - le serveur `http.server` des essais (8765), arrêté par le piège de `essais/lancer.sh` ;
  - le serveur des clics (8794), lancé trois fois et arrêté chaque fois par son PID ;
  - Chromium, par Playwright.
  Aucun ne tourne plus.
