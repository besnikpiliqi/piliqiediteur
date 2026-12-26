# Lot W26 « finitions », tour 2 : vérification indépendante

Vérification faite sans rien changer au lot. Mes outils, sorties et clics sont dans `relecture-finale/verif-tour2/` ; les
sorties lourdes et les vues sont dans `/dev/shm/verif-tour2/` (disque plein : environ 27 Mo libres à la fin).

## Verdict

- **Commit : non. Publication : non.** Il reste trois défauts bloquants, sur six pages.
- Tout le reste du tour 2 tient : portes W26a et W26b, `controle-valeurs`, essais, listes, contenu publié, et 40 clics réels
  arrivés au bon endroit.

## Bloquants

### 1. « À faire » filtré par dossier : compteurs restés à 44 (introduit par Q2)

- **Pages** (inchangées depuis HEAD, absentes de `a-commiter.txt`, servies par la maquette cliquable en partie 15 et 18,
  rôle r11) :
  - `images-module-15/R15.2-a-faire-filtre-par-dossier.html` ;
  - sa copie `images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html`.
- **Ce qu'elles montrent** pour Claire D. le vendredi 3 décembre 2027 : « Tout 44 », « Pour information 14 »,
  « Tous les dossiers 44 », « Lebrun Mobile 6 ». Image clair 1280 vue (`vues/planche-c.png`, à droite).
- **Ce que dit leur bande** : « compteurs seuls : « Tout » 44, « Tous les dossiers » 44, « Pour information » 14 et
  « Lebrun Mobile » 6, comme R15.2-a-faire-du-cabinet, qui a l'entrée « Pour information » de 0633 ».
- **Pourquoi c'est faux** :
  - Q2 a retiré cette entrée de 0633 de `R15.2-a-faire-du-cabinet`, qui montre maintenant 43, 13, 43 et 5.
  - Sa liste « À faire » compte 43 lignes, et l'accueil R13.1 a une tuile à 43 (image vue).
  - La phrase de la bande ne vaut donc plus, et les deux pages contredisent la page dont elles se disent le filtre.
  - C'est le même défaut que le point 2 de la vérification 1, jugé bloquant.
- **Balayage texte de toutes les pages, bandes comprises** (`o-compteurs2.txt`, qui admet le « » » entre le mot et le
  nombre) :
  - Aucune autre page n'est restée à l'ancien compte.
  - Les pages à 44 (R24.2 et sa copie, N24.2) et à 46 (R25.2, N26.x, R26.x et leurs copies) ajoutent des lignes. Leur
    bande le dit, ou, pour N24.2 et N26.1, la bande de leur page de fond.
- **À faire** :
  - Dans les deux pages, mettre « Tout » à 43, « Tous les dossiers » à 43, « Pour information » à 13 et « Lebrun Mobile » à
    5, et récrire la ligne de bande. « Urgent 8 », « En attente 22 », les autres puces et les 9 lignes de 0427 ne changent
    pas.
  - Pour chaque page, faire quatre captures neuves.
  - Ajouter les deux pages et leurs huit captures à `a-commiter.txt`.
  - Relancer la chaîne de la maquette cliquable, puis `a-publier-v21.json`.
- **Lien** : la puce « Atelier Morel 9 » de `15:R15.2-a-faire-du-cabinet` (et de sa copie 18) n'est pas un lien. Le clic
  réel ne change rien (`clics/clic-puce.json`). La page filtrée ne s'ouvre que par « Tous les écrans ».

### 2. F21.1-077 : le rachat 2027-147 y est encore « Manquante »

- **Page** : `images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html`. Elle est dans
  `a-commiter.txt` et servie (partie 21, N. Lebrun). Le lot y a écrit la « Note » au tour 1.
- **Ce que montre le corps**, en HTML brut et sur l'image clair 1280 (`vues/apercu-F21.1-077.png`) :
  - la ligne 2027-147 avec la pastille « Manquante » et le bouton « Compléter » ;
  - le filtre « Pièce manquante 1 » ;
  - l'alerte « 1 rachat sans pièce d'identité … Ajoutez-la en mention datée » ;
  - une fenêtre « Pièce d'identité : Manquante », pré-remplie avec n° `F4KZR29T7` et la date 12/06/2019
    (`<input autocomplete="off" name="num" value="F4KZR29T7"/>`).
- **Ce que dit la Note du lot** sur la même page : « … le livre donne au rachat 2027-147 sa pièce d'identité ». C'est faux
  sur la page elle-même.
- **Contradiction avec les autres pages** : partout ailleurs, la pièce de 2027-147 est la CNI n° K4TR8N2PX du 09/05/2022,
  préfecture du Rhône, « Contrôlé ». C'est le cas sur F21.1-206, N21.1, F21b.3 et les trois N21b.3. K4TR8N2PX ne paraît
  nulle part sur 077.
- **Pourquoi c'est bloquant maintenant** :
  - La vérification 1 rangeait B9 en « non bloquant », avec « F21.1-077 garde sa fenêtre et sa Note ».
  - Ce tour change cela de deux façons. La décision B9 fait primer `livre-de-police-et-occasion.md` l. 34 : un rachat sans
    pièce est refusé, une pièce ne se complète pas après coup. Et la consigne demande de balayer « Pièce manquante » sur
    2027-147 dans toutes les pages.
  - Le tour 2 a retiré de six pages cette même alerte, comme « contraire à la l. 34 » : les cinq pages B9 et F21.1-206.
    Il ne l'a pas retirée de 077.
  - « Sa Note est gardée » (corrections-tour2.md) et la ligne B9 du LISEZMOI disent que la fenêtre reste. Ils ne disent
    pas que le corps garde « Manquante », « Pièce manquante 1 » et l'alerte, ni que la Note contredit la page.
  - La porte W26b (section F) passe à 0 avec ce défaut. Elle ne couvre donc pas 077.
- **À faire, comme pour F21.1-198, -202 et -206** :
  - La ligne 2027-147 prend K4TR8N2PX, 09/05/2022, préfecture du Rhône, « Contrôlé ».
  - « Compléter » disparaît, le filtre « Pièce manquante » passe à 0, et l'alerte disparaît.
  - La fenêtre est gardée pour mémoire, avec sa Note. Elle montre la pièce que le livre donne au rachat ouvert au lieu de
    « Manquante », et son formulaire est vide (n° et date vidés, « jj/mm/aaaa »), comme sur 206.
  - La bande est mise à jour, avec quatre captures neuves.
  - La ligne B9 de `LISEZMOI-ECH-W26b.md` est mise à jour : elle dit « six pages » et « F21.1-077 garde sa fenêtre ».
  - La porte W26b (section F) est étendue à 077, puis relancée, avec la chaîne et `a-publier-v21.json`.

### 3. Trois pages créées par le lot sont figées sans fenêtre : rien ne s'y clique

- **Pages** (nouvelles, `??` dans git, dans `a-commiter.txt`, servies en partie 18 pour Sarah V., rôle r12) :
  - `images-module-18/R18.1-onglets-paie-0702-sarah-v.html` ;
  - `images-module-18/R18.1-onglets-role-sans-acces-conseil-0702-sarah-v.html` ;
  - `images-module-18/R18.1-onglets-role-sans-acces-juridique-0702-sarah-v.html`.
- **Le défaut** : `<header class="top" inert>` et `<div class="shell" inert>`, sans fenêtre, sans voile ni rien
  au-dessus. Toute la page est inerte, et la bande ne le dit pas.
- **Clics réels** (`clics/clics-3.json`) : sur les trois pages, « Dossiers » du menu et l'onglet « Synthèse » ne se
  cliquent pas. C'est `#app` qui reçoit le clic, et la page ne change pas.
- **C'est le défaut B6** que le lot a corrigé sur C3, dont la bande dit « la page n'est plus figée ». La vérification 1
  n'avait regardé B6 que sur les pages qui ont une fenêtre ou un voile.
- **À faire** :
  - Ôter `inert` de `header.top` et de `div.shell` dans les trois pages.
  - Faire quatre captures neuves par page (les captures montrent le même rendu, mais elles doivent être plus récentes que
    la page).
  - Relancer la chaîne de la maquette cliquable, les essais et `a-publier-v21.json`.

## Points dits corrigés : page, image et lien

| Point (vérif. 1) | Résultat | Preuve |
|---|---|---|
| 1 · Q2, tuile « À faire » | OK sur les 50 pages | Tuile = « Tout » = carte = « Tous les dossiers » = lignes de la liste (43 sur R15.2-a-faire-du-cabinet). Image R13.1 clair 1280 : « 43 · 8 urgentes », « Tout 43 », « Pour information 13 ». Aucune ligne « 0633 Programmer l'approbation ». **Sauf la page filtrée : bloquant 1.** |
| 2 · « À traiter » retiré | OK | R15.2-a-traiter-retire et sa copie F18.2 : 5 dossiers, « Cinq lignes », 29 lignes (4 + 15 + 10). Image clair 1280 vue. |
| 3 · R18.4 juriste | OK | « quatre dossiers », ni 2777 ni IFU, 4 lignes (0427, 0512, 0641, 0702). Image sombre 1280 vue. |
| 4 et 6 · TVA de Jean P. (16 pages) | OK | Texte de l'expert-comptable déclaré (« déposée par vous hors de PILIQI et notée ici », « Crédit de TVA saisi par la société … à vérifier »). Image de C3 vue. Clic « TVA » depuis 3 pages → `14:E14.2-tva-credit-a-verifier`, et depuis F17.12 → `17:F17.4-E14.2-tva-credit-a-verifier`. |
| 5 · « Échanges » de Jean P. | OK | 14 pages de départ (parties 03, 14, 15, 16, 17, 18, 19, 26b) → `15:N15.1-echanges-expert-comptable`, rôle r5 gardé, 0 erreur JS. |
| 7 · C5, dates | OK | Champ vide « jj/mm/aaaa », « 01/12/2027 », « décembre 2027 » (image clair 1280). Captures plus récentes que la page. |
| 8 · B9, F21.1-198, -202 et -206 | OK | La fenêtre montre la pièce du livre (PAR-041, 2027-801, 2027-127), formulaire vide. Sur 206, 2027-147 est K4TR8N2PX « Contrôlé », filtre 0, sans alerte. Images vues : 206 clair 1280 ; 198 sombre 390, où la fenêtre montre PAR-041, DAVID Amine, passeport n° PL5RZVPFE du 18/03/2021, et « jj/mm/aaaa ». **Sauf F21.1-077 : bloquant 2.** |
| Alerte retirée (tour 2) | OK | N21.1-cloture-livre-police-etablissement (image vue) : 2027-147 « Contrôlé », plus d'alerte, filtre « Pièce manquante 0 ». |
| 9 · liens sans page juste | Reste accepté | `liens-restants.json`. |
| 10 · vieilles captures | Reste accepté | 323 pages aux captures plus vieilles que la page. Aucune n'a été changée depuis la vérification 1, et aucune n'est du tour 2. Dit dans le LISEZMOI (B7, décision du 19/12). |
| 11 · « Banque » d'Inès B. | OK | Les 3 clics → `16:F16.17-banque-etat-de-rapprochement`. |
| Parenthèses doublées | OK | Aucune dans les html ni les md. Seule N11.14 a une marque dans une parenthèse : c'est le titre cité d'une règle, d'avant le lot. |
| Exceptions étroites | OK | Règle 7 (185 cas) et section E (15 cas) écrites avec leur preuve dans `moteur/LISEZMOI.md` (l. 112-121) et `LISEZMOI-ECH-W26b.md`. Outils comparés à `avant-finitions-tour2/` : rien d'affaibli. |

## Balayage de toutes les pages EC

4 736 pages html hors `depart-*` et 232 fichiers md. Sorties : `o-balayage.txt`, `o-compteurs2.txt` et
`o-parentheses.txt`.

- **A · « À faire »** : sur 76 pages lues, aucune n'a une tuile différente de « Tout », hors la paire filtrée (bloquant 1).
  - Sur les autres pages, la somme des puces est inférieure à « Tous les dossiers » : de 2 sur les pages à 43, de 3 à 44
    et de 5 à 46. L'écart de 2 existe déjà dans HEAD (42 contre 44) ; les lignes ajoutées n'ont pas de puce.
- **B · parenthèses doublées** : aucune.
- **C · pages de l'expert-comptable déclaré** (rôle lu dans l'en-tête) : 149 pages, dont 66 avec un mot relevé.
  - Mots relevés : « par le cabinet », « cabinet lié », « votre expert-comptable » sur N18.x, « votre TVA ».
  - Aucune page n'en a plus que dans HEAD. Les 16 pages TVA sont justes.
- **D · « Pièce manquante » sur le rachat 2027-147** :
  - Seule F21.1-077 l'a encore (bloquant 2).
  - F21.1-206, N21.1, F21b.3 et les trois N21b.3 ont la pièce K4TR8N2PX.
  - Les filtres « Pièce manquante 1 » des listes d'achats (modules 05, 09, 15, 22, 26) concernent la facture d'achat, pas
    le livre de police.
- **E · pages au fond inerte sans fenêtre** : 24.
  - 3 sont du lot (bloquant 3).
  - 4 pages N17.12 sont changées par le lot, mais leur `inert` est déjà dans HEAD.
  - Les 17 autres sont inchangées depuis HEAD.

## Contrôles relancés (sorties dans `verif-tour2/`)

- **Porte W26a** : code 0 ; 0 problème, 32 avertissements. Identique à la sortie officielle.
- **Porte W26b** : code 0 ; sections A à F à 0 problème, 343 avertissements. Identique à la sortie officielle.
  - Par rapport à la vérification 1, seuls les 3 avertissements « fichier suivi changé » de F21.1-198, -202 et -206 sont
    partis.
- **`controle-valeurs`** : 810 écarts, identiques à `ecarts-valeurs.json`.
  - 46 sont nouveaux depuis la vérification 1, et aucun n'est parti.
  - Les nouveaux sont 36 « Synthèse » (repli « Autre exemple ») et 10 « Échanges », tous `W26-finitions`.
- **Essais de `essai-v21`** (copie à mes chemins, port 8765, de 08:32:59 à 08:46:49) :

  | Essai | Résultat |
  |---|---|
  | serveur | 200 |
  | pages à fenêtre | 1 043 |
  | tout | code 0, aucune erreur |
  | fenêtres | aucune erreur |
  | sortes | 104 sortes, 380 essais |
  | menu | 0 erreur JS |
  | gestes | réagit 178, rien 118, introuvable 84, erreur 0 |
  | en-tête | 0 erreur JS |

  Cette sortie est identique à `finitions-tour2/o-essais-finitions-2.txt`. Les essais ne voient pas les pages figées sans
  fenêtre.
- **md5** des 199 fichiers surveillés (`publie-tout`, listes, sorties officielles) : inchangés du début à la fin de ma
  vérification.

## Clics réels dans `publie-tout` (Chromium, sans clic forcé ni en JS)

Les cas sont tirés des 199 liens changés au tour 2 (`clics/cas.json`, `cas-2.json`) et des pages figées (`cas-3.json`) ; les
résultats sont dans `clics/clics.json`, `clics-2.json`, `clics-3.json` et `clic-puce.json`.

- **60 clics**, dont **40 arrivés sur la page attendue**, tous sans erreur JS :
  - « Échanges » de Jean P. : 14 pages de départ ;
  - « Banque » d'Inès B. : 3 ;
  - « Synthèse » : 17 replis, tous avec la classe `essai-exemple`, et la bande « Qui regarde » nomme l'autre compte
    (« Écran dessiné pour Paul R. · chef de mission … », « … pour Inès B. … ») ;
  - onglets W26a « Juridique » : 2 ;
  - « TVA » de Jean P. : 4.
- **5 « Échanges » non cliquables** : une fenêtre est ouverte sur la page de départ (le voile prend le clic). Les pages sont
  `N16.1-classer-sans-ecriture`, `N16.1-joindre-a-une-ecriture`, `N16.1-joindre-a-une-operation-bancaire`,
  `E19.13-etat-du-stock-expert-comptable` et `E20.10-n14-1-…`. C'est voulu, comme les liens au fond des fenêtres.
- **2 « Synthèse » non cliquables** : `N20.1-fil-comptable-clos` et `N20.1-relance-envoyee-demande-comptable`. Elles sont
  figées sans fenêtre, mais déjà ainsi dans HEAD.
- **7 clics sur des pages figées** : 6 sur les pages du bloquant 3, impossibles, et 1 témoin sur N17.12, impossible aussi,
  `inert` déjà dans HEAD.
- **2 « TVA »** du premier passage ont été mal ciblés par moi (entrée allumée, donc bouton) et refaits depuis d'autres
  pages.
- **2 clics** sur la puce « Atelier Morel 9 » : ce n'est pas un lien (voir bloquant 1).

## `a-commiter.txt`

- **Les lignes** : 1 750, toutes uniques. Toutes existent sur le disque, aucune n'est gelée (`depart-*`, `m01.js`,
  `piliqi-demo.html`, `maquette-et-cahier/maquette/`, cahiers 6 et 7), et toutes sont changées dans git.
- **`git status --porcelain -uall`** : 17 370 fichiers changés.
  - Les 1 443 fichiers suivis modifiés sont tous dans la liste.
  - 15 620 fichiers nouveaux sont hors de la liste, tous expliqués : 15 596 copies de sauvegarde
    (`etudes/travail-en-cours`), 21 du prototype `essai-factures-recues` et 3 caches des contrôles.
- **Captures** :
  - les 607 pages html de la liste ont leurs quatre captures ;
  - les 80 pages du tour 2 et C5 ont quatre captures plus récentes que la page, toutes dans la liste ;
  - 323 pages ont des captures plus vieilles que la page (reste accepté, voir le point 10).

## `a-publier-v21.json`

- **Fraîcheur des sources** : aucune page source de la maquette cliquable (`sources.json` des parties) n'est plus récente
  que l'assemblage (07:53:14).
  - Seule `images-module-18/index.html` (08:27:16) l'est. C'est la galerie : aucun `sources.json` ne la sert, et ses 1 200
    références existent.
- **Liste** : les 45 entrées sont exactement les fichiers de `publie-tout` dont le sha256 diffère de
  `etat-publie-publie-tout.json` (recalcul, même ordre).
- **Contenu servi** : pour les 80 pages du tour 2 et C5, j'ai comparé le texte servi dans `donnees/*.json` au texte de la
  source (corps hors bande, et bande à part), hors la ligne « ← Index de la partie … » ajoutée par l'assemblage.
  - Les 58 pages servies sont égales.
  - 21 sources sont servies par leur copie de 1d (comprise dans les 58).
  - `R22.1-menu-du-cabinet-api-et-webhooks` et sa copie de 1d ne sont servies sous aucune forme (API refusée, non
    bloquant).
- **Après les corrections bloquantes**, `publie-tout` sera plus vieux que ses sources : la chaîne et
  `a-publier-v21.json` sont à refaire.

## Non bloquants (restes dits ou d'avant le lot)

- **Liens** : `liens-restants.json` (3 110 liens, dont 2 981 encore sans page juste, par exemple Paul R. 0641 vers 0427).
  Reste accepté.
- **Vieilles captures** : 323 pages, hors des pages de ce tour (décision du 19/12, dit dans le LISEZMOI).
- **Liens inaccessibles** : les 5 « Échanges » derrière une fenêtre ouverte, et les 21 pages figées sans fenêtre dont
  l'`inert` est déjà dans HEAD (N20.1 ×2, N17.12 ×4, et d'autres).
- **Mots du cabinet** sur les pages non TVA de Jean P. (« par le cabinet » 81, « cabinet lié » 10,
  « votre expert-comptable » 8, « votre TVA » 1) : pas plus que dans HEAD.
- **Montants d'avant le lot** :
  - `module-14/E14.2-tva-credit-a-verifier` affiche -613,89 €, alors que sa copie de 1d et le jumeau F17.4 affichent
    -600,00 €.
  - Sur C3 (dans HEAD avec les mêmes montants), le crédit est de 600,00 € et le report de la ligne 22 de 613,89 €.
- **Puces « À faire »** : leur somme est inférieure à « Tous les dossiers » (2 déjà dans HEAD).
- **Forme des marques** : « (B9, décision de Claude, option recommandée : … ) » dans `LISEZMOI-ECH-W26b.md` et
  « (exception étroite, décision de Claude, option recommandée) » dans `moteur/LISEZMOI.md`. La marque y est écrite une
  fois, sans parenthèses doublées, mais avec un mot devant.
- **Galerie** : `images-module-18/index.html` est plus récente que l'assemblage, mais elle n'est pas servie.
- **Déjà dits** : la galerie du module 15 annonce 30 lignes, et un contraste de 3,77 reste.
