# Lot W26 : corrections du tour 4 (après la vérification indépendante du tour 3)

Source : `relecture-finale/verification-tour3.md` (un bloquant, puis les points non bloquants). Chaque page changée est
toujours sa copie d'avant plus les étapes de `travail/W26/finitions/finitions.py`, rejouées et vérifiées
(`finitions.py verifier` : 263 pages, 0 problème, `finitions-tour4/o-finitions-verifier-final.txt`).

Copies d'avant ce tour : `travail/W26/avant-finitions-tour4/`.
- `pages/` : les 8 pages du tour (« / » devenu « __ ») ; `captures/` : leurs 32 images d'avant ;
- `outils/` : `finitions.py`, `registre.json`, `avant-git.json`, `preuve_conditions.py`, `capturer_tour3.py`,
  `essais-finitions.sh` d'avant ce tour ; `portes/` : les deux portes ;
- `lisezmoi/` : `LISEZMOI-ECH-W26a.md`, `LISEZMOI-ECH-W26b.md`, `moteur/LISEZMOI.md` ;
- `listes/` : `a-commiter.txt` et `a-publier-v21.json` ;
- `moteur/moteur-etat.tgz` (les `*.py` et le LISEZMOI du moteur, `_reliure.json`, les `w20.json`, `decisions.json`,
  `sources.json` et `inventaire.json` de chaque partie, `parties/13/outils/contexte.txt`) et `moteur/publie-tout.tgz`
  (l'assemblage d'avant) ;
- `finitions-sorties/` : sorties de `liens_finitions.py` et de la réindexation, et `ecarts-valeurs.json` ;
- `essai-v21.tgz` : les sorties des essais d'avant.
- F21b.4, propre dans HEAD, a sa copie d'avant en blob git, notée dans `avant-finitions/avant-git.json` (27 entrées :
  page, commit, blob, sha256, relu par `git cat-file` avec contrôle du sha256).

Preuves de ce tour : `travail/W26/finitions-tour4/` (sorties `o-*.txt`, `portes/`, `clics/`, `voile/`, `outils/`,
`rapport-captures.json`, `comparaison-assemblages.json`).

## Décisions de Claude appliquées

- Les deux exceptions étroites du tour 1 restent telles quelles : la règle 7 de `moteur/verifier.py` (185 cas) et la
  section E de la porte W26b (15 cas), écrites avec leur preuve dans `maquette-cliquable/moteur/LISEZMOI.md` et dans
  `images-module-1d/LISEZMOI-ECH-W26b.md`. Preuves relancées sur l'état final, sorties identiques octet pour octet à
  celles du tour 1 : `finitions-tour4/o-essai-regle7.txt` et `finitions-tour4/o-essai-porte-e.txt`.
- B9 : `livre-de-police-et-occasion.md` l. 34 prime (décision de Claude, option recommandée). Le rachat 2027-147 a sa
  pièce : carte nationale d'identité n° K4TR8N2PX, du 09/05/2022, préfecture du Rhône.
- Les captures plus anciennes que leur page, hors des pages que je change, restent telles quelles (décision du 19/12).

## Points 1 à 7 de la consigne

Déjà faits au tour 2 et vérifiés OK par `verification-tour3.md` : tableau « Points dits corrigés », ligne « Points 1 à 7
de la consigne (déjà faits au tour 2) », OK, avec le balayage et les clics réels de la même vérification. Ce tour ne
touche à aucune de leurs pages (les 41 fichiers de EC changés depuis la vérification sont listés au contrôle final).

## Bloquant · onglet « Livre de police 1 » alors qu'aucun rachat n'est sans pièce — fait

Chaque point du « À faire » de la vérification :

1. **Nombre retiré de l'onglet sur les huit pages, ligne « Changé » dans la bande de chacune** — fait par
   `finitions.py`, étape B9 du tour 4 (`rempl('>Livre de police <span>1</span></button>', '>Livre de police</button>')`
   puis `bande(...)`) :
   - les sept pages B9 : `images-module-21/F21.1-077-…`, `F21.1-206-…`, `N21.1-cloture-livre-police-etablissement`,
     `images-module-22/F21b.3-livre-de-police-phrase-du-cabinet`, `N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph`,
     `N21b.3-cloture-livre-police-etablissement-confirmation` et `…-confirmation-apres` ;
   - et `images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet` (onglet seul, page propre dans HEAD).
   - Bande ajoutée : « Changé · l'onglet « Livre de police » n'a plus de nombre : ce nombre compte les rachats sans pièce
     d'identité, et le livre n'en a plus aucun, le rachat 2027-147 ayant sa pièce ; l'onglet s'écrit sans nombre, comme
     sur F21.1-198 et F21.1-202 (livre-de-police-et-occasion.md l. 34). » ; sur F21b.4, la même avec la pièce
     (K4TR8N2PX, 09/05/2022, préfecture du Rhône).
   - Preuve : `finitions.py essai` puis `appliquer` (263 pages, 8 écrites, 0 erreur), `verifier` (263 pages, 0 problème) ;
     seules ces 8 pages ont changé de HTML ; le diff de chacune ne porte que sur l'onglet et la nouvelle ligne de bande.
   - Balayage de toute la maquette (`finitions-tour4/outils/onglet_lp.py`, `o-onglet-lp.txt`) : 63 pages de EC (hors
     `depart-*` et galeries) montrent l'onglet, 0 écart entre son nombre et les rachats sans pièce de la page. Les huit
     états d'avant sont refusés ; l'état de HEAD (onglet 1, filtre 1) est accepté ; deux états faussés (onglet sans
     nombre avec un filtre à 1, onglet 2) sont refusés.
   - Le nombre de l'onglet vient de la démonstration gelée (`maquette/demo/app-fin3.js` l. 582, lue seulement) : les
     rachats sans pièce d'identité ni professionnel, `lp.filter(y => !(y.v && (y.v.pid || y.v.pro))).length || null`.
     Toutes les autres valeurs tirées de « rachat sans pièce » (alerte de stock, contrôle « Livre de police », question,
     étape « À faire », filtre, alerte, « Compléter », fiche) ont été cherchées dans EC hors `depart-*` : seul l'onglet
     restait faux. Les « Manquante » qui restent sont des pièces de factures d'achat ou de charges.
2. **F21b.4 dans l'étape B9 de `finitions.py`, la boucle B9 de la section F en tenant compte** — fait : F21b.4 est une
   page B9 pour l'onglet seul ; elle n'a ni filtre ni livre, et la boucle ne lui demande que l'onglet sans nombre.
3. **Recapture des huit pages** — fait : 32 images (clair et sombre, 1280 et 390) par
   `finitions-tour4/outils/capturer_tour4.py` (copie de l'outil du tour 3, dossiers du tour 4 : sorties dans
   `finitions-tour4/`, PNG dans `/dev/shm/t4/png/`), qui lance Chromium complet avec `LANG=fr_FR.UTF-8`,
   `LANGUAGE=fr_FR:fr` et `--lang=fr-FR` (`dessin-26b/outils/cap.js`). 32 écrites, 0 manquante, chacune plus récente que
   sa page (`o-captures.txt`, `rapport-captures.json`). Seule alerte : à 390 px, le filtre « lpfl-b » sort de l'écran dans
   la rangée de filtres qui défile, comme au tour 3 pour F21.1-077. Images vues : F21b.3 et F21b.4 en clair 1280 ; sur
   chacune, l'onglet est sans nombre et la nouvelle ligne « Changé » est en tête de la bande.
4. **F21b.4 et ses quatre captures dans `a-commiter.txt`, ligne B9 de `LISEZMOI-ECH-W26b.md`** — fait (listes et
   LISEZMOI ci-dessous).
5. **Section F de la porte W26b durcie** — fait (`etude-w20/verif/porte-lot-w26b.py`), rien n'est affaibli :
   - le filtre « Pièce manquante » d'une page B9 est refusé à tout nombre non nul (seulement 1 avant) ;
   - chaque page B9 doit avoir l'onglet exactement « Livre de police », sans nombre ;
   - F21b.4 doit être dans les finitions B9 ;
   - sur toute page `images-module-*` de EC (hors `depart-*` et galeries) qui montre l'onglet, son nombre doit être
     celui des rachats sans pièce : le nombre du filtre « Pièce manquante » si la page l'a, sinon les lignes du livre
     montrées sans pièce (« Manquante » ou « Compléter ») ; aucun nombre s'il n'y en a pas, ni si la page ne montre pas
     le livre.
   - Preuve que la condition n'est pas plus faible (`finitions-tour4/outils/preuve_conditions.py`,
     `o-preuve-conditions.txt`) : 51 cas, les 43 du tour 3 et 8 du tour 4, et dans chacun l'état d'avant est refusé et la
     page actuelle acceptée.
6. **Chaîne de la maquette cliquable, essais et `a-publier-v21.json` relancés** — fait (ci-dessous).

## Non bloquant · liens dans le voile d'une fenêtre : page 404 dans `publie-tout` — fait

- Cause : dans `gestes()` de `maquette-cliquable/moteur/assembler.py`, quand le voile marqué `data-essai="affichage"`
  était le premier ancêtre marqué du lien, la fonction rendait `true` sans `preventDefault` ; le navigateur suivait le
  `href` brut, hors de la maquette.
- Correction :
  ```
  if (t === g){ e.preventDefault(); fermerFenetre(g); return true; }
  var lv = t.closest('a[href]'); if (lv && lv !== g && g.contains(lv)) return false;
  return true;
  ```
  Un clic sur le voile lui-même ferme toujours la fenêtre sur place ; un lien posé dans la fenêtre passe à la navigation
  de la maquette (adresse `#p-NN-i` de sa page, ou la bulle « Cette page n'est pas dans la maquette »). Écrite dans
  `maquette-cliquable/moteur/LISEZMOI.md`.
- Nouvel essai, qui clique pour de vrai : `maquette-cliquable/essai-liens-voile-liste.py` (liste des 260 liens, même
  règle que la vérification) et `maquette-cliquable/essai-liens-voile.js`. Il ouvre un contexte neuf par lien, clique le
  lien sans clic forcé ni clic en JS, puis exige : aucun chargement d'un autre document, aucune réponse HTTP ≥ 400, aucune
  erreur JS, l'adresse `#p-NN-i` de la page visée (ou la bulle si elle n'est pas dans la maquette). S'y ajoutent six
  résultats de la palette « Rechercher » ouverte depuis l'en-tête de `04:E4.1-…` et de `11:E11.1-…` (fenêtre `.ov`).
  Il est lancé par `finitions/essais-finitions.sh` sur `essai.html` et sur `page.html` (`essai-v21/liens-voile-*`) ; les
  essais d'avant n'ont pas changé.
- Falsification sur l'assemblage d'avant la correction (`finitions-tour4/voile/essai-avant.txt`) : 260 erreurs sur 260,
  toutes « sortie de la maquette » vers une page 404 (partie 12 : 90, 26 : 73, 2c : 30, 07 : 23, 21 : 15, 04 : 8, 23 : 7,
  22 : 5, 14 : 3, 20 : 3, 20b : 3, comme la vérification).
- Après la correction et la chaîne : `essai.html`, 266 clics, 260 liens « ok », 6 de la palette « ok », 0 erreur ;
  `page.html`, 266 clics, 260 et 6 « ok », 0 erreur (`essai-v21/liens-voile-essai.txt` et `liens-voile-page.txt`). La liste des 260 liens est identique avant et après.
- La palette n'était pas touchée par le défaut : ses résultats sont des boutons d'affichage, pas des liens ; ils restent
  dans la maquette avant et après.
- Seul `page.html` change dans le code de l'assemblage (le diff ne porte que sur ces lignes), et `essai.html` qui
  l'enveloppe.

## Chaîne de la maquette cliquable (une seule fois, mêmes étapes qu'au tour 1)

`finitions-tour4/outils/prechaine-1.sh` puis `prechaine-2.sh`, une seule chaîne, aucune autre en cours (contrôlé par
`ps` avant chaque partie) ; ni `faire-decisions.py` ni « suite ».
- `finitions/etape1-inventaires.sh` (index global et 23 inventaires, dont 21 et 22) : code 0.
- `reindexer_finitions.py` : analyse puis `--ecrire`, code 0 ; 192 pages appariées (191 au tour 3, plus F21b.4) ;
  éléments disparus 56, nouveaux 290, entrées retirées 54, entrées laissées 55, les mêmes qu'au tour 3 : aucun élément
  n'a disparu ; seul changement, une entrée de la partie 22 voit son libellé « Livre de police 1 » suivre la page
  (« Livre de police »).
- `reindexer_contexte.py --ecrire` : déjà à jour, 721 gardées, 100 remises, 4 retirées, 2 laissées, comme au tour 3.
- `liens_finitions.py --explicites` : 119 ; `integrer.py appliquer` : code 0 ; `relier.py` : code 0 ;
  `liens_finitions.py --generiques` : 1 999, même répartition qu'au tour 3.
- `finitions/chaine-finitions.sh` : `appliquer` ok, 36 parties « RÉSULTAT : OK », `relier` 36 545 reliés (comme au
  tour 3), `refaire-tout` code 0, `assembler` 36 parties, 3 676 pages, 189 fichiers, 77,7 Mo.

Effet sur l'assemblage (`finitions-tour4/outils/comparer_assemblages.py`, `comparaison-assemblages.json`), page par
page contre l'assemblage d'avant : 3 676 pages des deux côtés, HTML différent sur les 8 pages du tour seulement. Dans
`publie-tout`, seuls changent `donnees/21.json`, `donnees/22.json`, `page.html` et `essai.html`.
- L'onglet « Livre de police » garde sa cible sur les 8 pages : geste d'affichage sur sept, lien vers
  `22:F21b.3-livre-de-police-phrase-du-cabinet` sur F21b.4.
- L'onglet voisin « TVA sur marge » change sur ces 8 pages, par la règle 3 du moteur, sans décision à la main : sa barre
  d'onglets (« Registre des objets 18 · Livre de police · TVA sur marge ») est maintenant celle de
  `12:E12.5-globalisation`, où « TVA sur marge » est l'onglet courant. L'index global y trouve donc l'état dessiné, comme
  il le trouvait déjà dans l'inventaire de F21.1-198, dont l'onglet était sans nombre. Dans l'assemblage, F21.1-198 garde
  « sans effet » sur cet onglet, par une décision posée avant ce tour, qui ne change pas.
  - Sur sept pages, c'était un geste d'affichage ; c'est maintenant un lien vers `12:E12.5-globalisation`, marqué
    « Autre exemple ».
  - Sur F21.1-206, vue du cabinet, il passe de geste d'affichage à « hors » (« Cet écran n'est pas encore relié dans la
    maquette »), la politique des liens refusant un lien d'un cabinet vers une société.
  - `verifier.py` : 36 parties OK.
- Clics réels (`finitions-tour4/outils/clics_onglets.js`, `clics/onglets-essai.txt` et `clics/onglets-page.txt`), sur
  `essai.html` et `page.html`, un contexte neuf par clic, sans clic forcé ni clic en JS : les 3 onglets « Registre des
  objets », « Livre de police » et « TVA sur marge » des 8 pages, soit 24 onglets par page servie. 9 clics aboutis,
  15 impossibles (fenêtre ouverte), 0 erreur, à l'identique sur `essai.html` et `page.html`.
  - Clics aboutis, sur F21b.3, N21b.3-…-confirmation-apres et F21b.4 :
    - « Livre de police » reste sur la page, ou mène à F21b.3 depuis F21b.4 ;
    - « TVA sur marge » mène à `#p-12-43` (`12:E12.5-globalisation`) ;
    - « Registre des objets » mène à F21b.4 depuis F21b.3 et N21b.3-…-confirmation-apres, et reste sur F21b.4, où il est
      l'onglet courant.
  - Clics impossibles, sur les cinq pages à fenêtre ouverte (077, 206, N21.1-cloture, N21b.3-apercu,
    N21b.3-…-confirmation). Playwright refuse le clic parce qu'un autre élément le reçoit. Un clic refusé n'est accepté
    que si l'onglet, mis au milieu de l'écran, est couvert par la fenêtre de la page. Ici, il l'est dans les 15 cas : le
    point est recouvert par un élément de `DIV.mod[role=dialog]`, dans `DIV.ov`. La chaîne de ses ancêtres est dans
    `clics/onglets-*.json`. C'est voulu : la vérification du tour 3 le dit aussi de `E14.2-noter-une-ca3` (l. 122).
- `controle-valeurs.py` (`o-controle-valeurs.txt`) : 811 écarts au lieu de 810. Le seul nouveau est la clé
  (contenu, « Livre de police 1 », 0) de F21b.4, dite absente parce que l'outil apparie par libellé. L'élément est le
  même, libellé « Livre de police », et sa cible est la même (`F21b.3-livre-de-police-phrase-du-cabinet`, dans
  l'assemblage avant et après). Aucun écart n'a disparu.

## Contrôles

| Contrôle | Résultat |
|---|---|
| Porte W26a (sous `flock`) | code 0 ; 0 problème, 32 avertissements ; sortie identique à celle du tour 3 (`finitions-tour3/portes/o-porte-W26a-final.txt`) |
| Porte W26b (sous `flock`) | code 0 ; A à F : 0 problème ; 339 avertissements, liste identique à celle du tour 3 : aucun avertissement nouveau |
| `finitions.py verifier` | 263 pages, 0 problème |
| `onglet_lp.py` | 63 pages, 0 écart |
| `preuve_conditions.py` | 51 cas sur 51 |
| Exceptions étroites | `essai_regle7.py` et `essai_porte_e.py` : sorties identiques à celles du tour 1 |
| `controle-valeurs.py` | 811, l'écart de plus expliqué ci-dessus |
| Essais `essai-v21` (serveur sur 8765 lancé et arrêté par le script) | serveur 200 ; 1 043 pages à fenêtre ; tout : code 0, aucune erreur ; fenêtres : aucune erreur ; 104 sortes, 380 essais ; menu : 0 erreur JS ; gestes : réagit 178, rien 118, introuvable 84, erreur 0 ; en-tête : 0 erreur JS ; ces sorties et `essai-gestes.json` sont identiques octet pour octet à celles du tour 3 |
| Liens dans le voile (nouveau) | `essai.html` : 266 clics, 0 erreur ; `page.html` : 266 clics, 0 erreur |

## Listes et LISEZMOI

- `travail/W26/a-commiter.txt` (par `liste-commit.py`) : 1 907 lignes (1 902 avant). Les 5 de plus sont F21b.4 et ses 4
  captures. Toutes les lignes sont uniques, sur le disque, relatives au dépôt `maquette`, et aucune n'est gelée. Chacune
  des 8 pages y est avec ses 4 captures, plus récentes qu'elle. `LISEZMOI-ECH-W26b.md` y est. Les 21 fichiers hors
  liste sont le prototype `essai-factures-recues`, d'un autre travail.
- `maquette-cliquable/a-publier-v21.json` (par `moteur/a_publier.py`, sans `--publie`) : 45 fichiers, identique octet
  pour octet à celui du tour 3. `donnees/21.json` et `donnees/22.json`, qui changent, y étaient déjà. `page.html` (avec
  la correction du voile), `essai.html` et `fichiers.json` ne sont pas suivis par l'état publié et s'ajoutent à l'envoi,
  comme aux tours 1 à 3.
- `LISEZMOI-ECH-W26b.md`, ligne B9 : le nombre de l'onglet « Livre de police » disparaît des sept pages, et l'onglet
  s'écrit aussi sans nombre sur F21b.4, dont rien d'autre ne change ; la porte compare ce nombre aux rachats sans pièce
  sur toute page qui montre l'onglet. La marque de la décision y reste une seule fois. La ligne B7 (captures des pages
  des finitions) vaut telle quelle.
- `maquette-cliquable/moteur/LISEZMOI.md` : correction de `gestes()` et l'essai des liens dans le voile.
- `LISEZMOI-ECH-W26a.md` : rien de ce tour ne le concerne, inchangé.

## Restes et non faits

- Restes acceptés par la vérification : liens sans page juste (`liens-restants.json`) et captures plus vieilles que leur
  page hors des pages de ce tour.
- Puces « Filtrer par dossier » (58 pages) : non fait. Dessin d'avant le lot, hors des pages du lot.
- Mots du cabinet sur les pages non TVA de Jean P. : non fait, lot à part (la vérification n'en trouve pas plus qu'au
  tour 2).
- Crédit de TVA de départ, 600,00 € ou 613,89 € : question à l'éditeur, règle de calcul que je ne tranche pas.
- « · » de `.piliqi-charges__rien` à 4,20 / 2,10 : contraste de toute la maquette, hors du lot.
- 181 marques avec un mot devant dans sept fichiers d'autres lots : hors du lot, fichiers non touchés.
- Phrase « Le cabinet contrôle ces registres chaque mois. » : elle reste hors bande sur 59 pages, toutes ainsi dans
  HEAD, sans fichier `depart-*` (`finitions-tour4/o-phrase-cabinet-controle.txt` : 28 dans images-module-12, 20 dans
  1d, 4 dans 22, 2 dans 05, 19 et 21, 1 dans 10). Six d'entre elles sont des pages de ce tour : 077, N21.1-cloture,
  F21b.3 et les trois N21b.3.
  - F21b.4 propose de la remplacer par « Le cabinet ne voit pas ces registres : il lit chaque rachat sous « Factures
    d'achat », avec son bon de rachat signé. », marqué « Correction proposée » (cabinets.md l. 21).
  - La vérification ne l'a pas relevée, et le report sur les 59 pages est un lot à part. Non fait dans ce tour.
- Bande de `R15.2-a-faire-du-cabinet` (« 42 lignes », « de 7 à 42 ») : laissée telle quelle. C'est un texte d'avant le
  lot, et une ligne plus bas de la même bande dit qu'il « ne vaut plus » et donne 43 ; HEAD avait la même forme (43/44).

## Contrôle final

- EC depuis la vérification du tour 3 (`verif-tour3/md5-ec-avant.txt`) : 41 fichiers changés, exactement les 8 pages du
  tour, leurs 32 captures et `images-module-1d/LISEZMOI-ECH-W26b.md` ; aucun fichier nouveau dans EC.
- Hors EC, ce tour change :
  - `finitions/finitions.py`, `registre.json`, `avant-finitions/avant-git.json`, `finitions/essais-finitions.sh` ;
  - `verif/porte-lot-w26b.py` ;
  - `moteur/assembler.py`, `moteur/LISEZMOI.md` ;
  - les deux fichiers de l'essai du voile ;
  - les sorties de la chaîne (`moteur/parties`, `_reliure.json`, `publie-tout`, `verif/o-*.txt`) et des essais
    (`essai-v21`) ;
  - `a-commiter.txt`, `ecarts-valeurs.json` et `a-publier-v21.json`, ce dernier réécrit à l'identique.
- Rien n'est commité, poussé ni publié. Aucun fichier gelé n'est touché. Aucun fichier n'est effacé. Les serveurs que
  j'ai lancés (8765, 8771, 8772, 8773) sont arrêtés.
