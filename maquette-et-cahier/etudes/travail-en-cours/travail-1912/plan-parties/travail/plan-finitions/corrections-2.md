# Corrections 2 des finitions : défauts de la vérification 2

Ce compte rendu traite chaque défaut de `travail/plan-finitions/verification-2.md` : le défaut bloquant et les quatre
non bloquants. `C2/` désigne `travail/plan-finitions/corrections-2/`, où sont toutes les preuves.

Règles lues au commit 84734c3d, cahier et maquette à 9e5a6807 (lus par `git show`, rien n'y est écrit).

## Bilan

| Défaut de la vérification 2 | Sort | Preuve principale |
|---|---|---|
| Bloquant 1 : V09 refuse `notifications` (tables-de-la-base.md:58) | Fait (point 1) | Essai du socle : 247 OK, 0 ÉCHEC ; 5 altérations sur 5 arrêtées ; essai des annexes V01 à V14 à 0 |
| Non bloquant 1 : N17.10 a changé de partie | Écarté (point 2) : aucun changement dans le plan ; menu à porter au prochain lot de dessin | Page lue à 9e5a6807 (`C2/n17-10-lecture.txt`) |
| Non bloquant 2 : cache de Python dans `historique/` | Cause corrigée ; effacement écarté, il attend l'accord de l'éditeur (point 3) | `C2/pyc/essai-prefixe.txt` : l'outil n'écrit aucun cache de `base_ecrans`, son témoin sans la garde en écrit un |
| Non bloquant 3 : comptes rendus devenus inexacts | Fait (point 4) | 15 lignes annotées sur place, nombre de lignes gardé |
| Non bloquant 4 : clés primaires de cahier/2 et `sessions_editeur` | Fait (point 5) : section 9, points 19 et 20 | Porte des communs 0 problème, 0 avis ; 3 altérations de C21 sur 3 trouvées |

## Méthode

- **Copies d'avant.** Chaque fichier existant du plan a été copié avant toute retouche par `C2/outils/garder.sh`, dans `retires/plan-finitions/` (même chemin relatif) s'il n'y était pas déjà, et toujours dans `C2/avant/`.
  - Un seul fichier manquait dans `retires/plan-finitions/` : `travail/plan-finitions/corrections-1.md`, ajouté.
  - Les 20 autres y étaient déjà.
- **Instantanés.** À 07:17:54 (`C2/instantane-heure.txt`), j'ai pris l'empreinte de tout le plan, hors `C2/` (10 611 fichiers, `C2/instantane-avant.md5`), et celle de `retires/plan-finitions/` (237 fichiers, `C2/instantane-retires-avant.md5`).
- **Essais SQL.** Ils tournent sur des grappes PostgreSQL 18 jetables, dans `/dev/shm` :
  - binaires `/usr/lib/postgresql/18/bin`, sous `postgres` par `runuser` ;
  - ports 55361 à 55382 ;
  - chacune est arrêtée puis effacée, code 0.
  - `travail/plan-socle/lancer-essai-annexes.sh` n'est pas exécutable : il se lance par `bash`, sans changer ses droits.
- **Altérations.** Toutes sur des copies dans `C2/`, jamais sur le plan.
- **Python.** Toujours `python3 -I -B`, sauf l'essai du point 3, qui se passe exprès de `-B`.

## Point 1 : V09 et `notifications` (défaut bloquant 1) — fait

- **Cause.** La correction 4 de `corrections-1.md` a ajouté à V09 la faute « id hors bigint », avec pour seules exceptions les quatre clés texte de tables-de-la-base.md:44. Or tables-de-la-base.md:58 garde à `notifications` la forme de Laravel : `id uuid` donné par Laravel, unicité (societe_id, id). `essai_annexes.py` figeait de plus la liste à ces quatre tables.
- **Règles relues** (`git grep` au commit 84734c3d) : seules les lignes 44 et 58 de `tables-de-la-base.md` fixent une forme de clé primaire.
- **Correction de V09** dans `travail/plan-socle/essai-socle.sql`, la source des extraits (`C2/outils/corriger_essai_v09.py`, 2 351 lignes avant, 2 412 après) :
  - titre (`essai-socle.sql:2213`) : « … (hors les clés texte de Laravel, liste de ReglesDIsolation ; id uuid de notifications seule, tables-de-la-base.md:58) … » ;
  - « id hors bigint » excepte `sessions`, `cache`, `cache_locks`, `job_batches` et `notifications` (`essai-socle.sql:2222`) ;
  - « clé primaire hors de la seule colonne id » garde les quatre tables seules ;
  - nouvelle faute « id hors uuid » (`essai-socle.sql:2224`) : elle vaut pour `notifications` seule, quand son `id` n'est pas `uuid`. `notifications` n'échappe donc à rien : un `id` texte, `bigint` ou autre y reste une faute.
- **`notifications` dans l'essai.** La section 2 la crée sous la forme de la règle (`essai-socle.sql:937-939` et suivantes) :
  - `id uuid`, clé primaire (id) et unicité (societe_id, id) ;
  - clés composées vers `etablissements` et `users`, avec leurs index ;
  - sécurité des lignes activée et forcée, et deux politiques ;
  - droits SELECT et INSERT de `piliqi_app`.
- **Nouvelles vérifications de la section 9** (`essai-socle.sql:2319-2388`) :
  - V01 à V14 laissent passer `notifications` sous la forme de la règle ;
  - un `id uuid` sur une autre table (`essai_id_uuid`) : V09 dit « id hors bigint » ;
  - `notifications` avec un `id` texte (varchar(36)) : « id hors uuid », sans « id hors bigint » ;
  - avec un `id` `bigint` : « id hors uuid » ;
  - de retour en `uuid` : V09 ne la nomme plus.
  - `essai_id_uuid` entre dans le DROP final (`essai-socle.sql:2406`).
- **Fichiers régénérés.**
  - `extraire_sql.py` : seul `extraits/V09.sql` change.
  - `faire_annexes.py`, retouché :
    - « 247 vérifications » au lieu de 242 ;
    - la phrase des essais nomme les nouveaux cas ;
    - l'introduction de l'annexe 3 cite tables-de-la-base.md:58.
  - `sortie/commun/tables-de-la-base.donnees-2.md` (32 868 caractères) et `-3.md` (31 390) : le titre de V09 est en `donnees-3.md:318`, la liste à cinq tables en `:329`, la clause « id hors uuid » en `:331`.
  - `sortie/commun/tables-de-la-base.donnees.md:8` passe de « 242 vérifications » à « 247 ».
- **`essai_annexes.py`** lit maintenant la ligne 58 des règles au commit de la partie, comme il lit la ligne 44 :
  - `essai_annexes.py:60` : la table de la règle doit être `notifications` ;
  - `:67` : les deux listes `<> ALL` de V09 doivent valoir, ni plus ni moins, les quatre clés texte, puis ces quatre et `notifications` ;
  - `:68` : la seule clause `c.relname = '…'` doit nommer cette table ;
  - `:69` : la clause « id hors uuid » doit être là, au mot près ;
  - `:73` : le titre de V09 doit citer tables-de-la-base.md:58.
  - L'outil a régénéré `travail/plan-socle/essai-annexes.sql` : 22 blocs, 820 morceaux.
- **Preuves.**
  - **Essai du socle** (`PORT=55361`, `C2/lancer-essai-socle-1.txt`) :
    - initdb, démarrage, psql, arrêt et effacement à 0 ;
    - 247 « OK : », 0 ÉCHEC, 0 ERROR ;
    - « V01 à V14 : zéro faute sur la base de l'essai » (`essai-socle.sortie.txt:1927`), « chaque contrôle trouve sa faute (muets : aucun) » (`:2105`), « TOUT EST PASSÉ » (`:2190`) ;
    - les 5 nouvelles lignes OK sont en `:2129`, `:2133`, `:2140`, `:2147` et `:2154`. Ce sont les seules différences avec les 242 OK d'avant.
  - **Altérations** (`C2/outils/mutations_v09.py`, `C2/mutations/resultats.txt`). Chacune arrête l'essai, psql à 3 :
    - M1, le V09 d'avant : « ÉCHEC : V01 à V14 : zéro faute ». Le détail montre exactement `notifications : id hors bigint`, le défaut de la vérification 2 ;
    - M2, `notifications` exceptée par son seul nom : « ÉCHEC : V09 refuse notifications avec un id texte » ;
    - M3, tout `id uuid` accepté : « ÉCHEC : V09 refuse un id uuid hors de notifications » ;
    - M4, « id hors uuid » qui laisse passer `bigint` : « ÉCHEC : V09 refuse notifications avec un id bigint » ;
    - M5, `notifications` ôtée de la section 2 : l'essai s'arrête (« relation "notifications" does not exist »).
  - **Essai des annexes** (`PORT=55381 bash lancer-essai-annexes.sh`, `C2/lancer-essai-annexes-1.txt`) :
    - tous les codes à 0, `erreurs_journal_serveur=0`, `erreurs_sortie=0` ;
    - V01 à V14 trouvent 0 ligne ;
    - « tous les blocs des annexes sont passés tels quels » (`essai-annexes.sortie.txt:396`).
    - Le même essai, avec l'ancien V09 remis dans une copie (`C2/annexes-v09-avant/`, port 55382), donne `V09 | 1` : l'essai des annexes voit bien `notifications`.
  - **Essais négatifs de `essai_annexes.py`** (`C2/outils/essai_annexes_negatif.py`, `C2/essai-annexes-negatif/resultats.txt`). Ils tournent sur des racines copiées, l'outil copié avec son seul `P` changé :
    - témoin : code 0 ;
    - `notifications` ôtée de la liste : code 1 ;
    - une table de plus (`sessions_editeur`) : code 1 ;
    - « id hors uuid » sur une autre table : code 1 ;
    - « id hors uuid » qui accepte `bigint` : code 1 ;
    - titre sans tables-de-la-base.md:58 : code 1.
    - Second passage identique, à l'ordre d'affichage des ensembles près (`resultats-2.txt`). La première version du script appelait `shutil.rmtree` sur ses dossiers de cas, qui n'existaient pas encore : rien n'a été effacé, et la ligne est retirée avant le second passage.

## Point 2 : N17.10 a changé de partie (défaut non bloquant 1) — écarté

- **Pourquoi écarté.** Le déplacement de `N17.10-noter-un-depot-fenetre-expert-comptable-declare` de societe/tva vers societe/impots-et-taxes est juste.
  - À 9e5a6807, la page a pour titre « Noter un dépôt · expert-comptable déclaré » et pour h1 « Impôts et taxes » (`C2/n17-10-lecture.txt`, `C2/n17-10.html` lu par `git show`).
  - La vérification 2 le confirme par ses pages sœurs.
  - « Aucune page déjà rangée n'a bougé » était le critère du rangement des pages W26 (`pages-w26.md`). Le point 5 de `corrections-1.md` a déplacé cette page à dessein, pour corriger une erreur, et c'est le seul déplacement.
  - Revenir en arrière remettrait la page dans une partie fausse. Aucun changement n'est donc fait dans le plan, et le découpage n'est pas touché.
- **Ce qui reste.** Le menu « TVA » actif de la page est une erreur du dessin, relevée par la vérification 2 (`/tmp/claude-0/s/776445562285/scratchpad/verif-plan-finitions-2/pages-ouvertes.txt:11`, `menu=['TVA']`) ; ma lecture n'a relevé que le titre, le h1 et le h2. Rien ne s'écrit ici dans la maquette : il va au prochain lot de dessin.
- **Comptes rendus.** Ceux qui disaient « aucune page déjà rangée n'a changé » sont annotés (point 4).

## Point 3 : cache de Python dans `historique/` (défaut non bloquant 2) — cause corrigée, effacement écarté

- **Cause corrigée.**
  - `CONSIGNES.md:32` dit maintenant : « Chaque script se lance par `python3 -I -B` ». `-B` n'écrit aucun cache de Python, ni dans le plan ni hors de lui, et un outil qui importe un module hors du plan fixe aussi `sys.dont_write_bytecode` avant l'import.
  - Les quatre commandes que `CONSIGNES.md` donne en exemple sont alignées sur `-B` : `:219`, `:220` et deux sur `:260`. Le fichier garde ses 276 lignes.
  - Aucun fichier du plan ne cite ces lignes. La porte (C12, `outils/assembler.py:468`) contrôle seulement qu'une ligne citée existe et n'est pas vide, et ces lignes restent pleines.
  - Les lignes « Usage » de `outils/assembler.py:18`, `outils/boutons_hors_releve.py:20-22` et `outils/fusionner_propositions.py:33` disent encore `python3 -I`. Elles ne sont pas retouchées : ces outils fixent déjà `sys.dont_write_bytecode` (`assembler.py:37`, `boutons_hors_releve.py:40`, `fusionner_propositions.py:43`), tout comme `appliquer_decoupage.py:47`.
  - `outils/boutons_hors_releve.py` est le seul outil qui importe un module hors du plan (`historique/parties/outils/base_ecrans`). Sa ligne 40 fixe la garde avant cet import.
- **Preuve** (`C2/pyc/essai-prefixe.txt`). Python ne réécrit pas un cache déjà valide : le `.pyc` de 06:33:24 ne prouve donc rien à lui seul. L'essai pose chaque fois un dossier de cache vide (`-X pycache_prefix`), sans `-B`, sur une racine copiée (`--racine C2/pyc/racine`) :
  - l'outil tel quel (préfixe `C2/pyc/prefixe-outil/`) : code 0, aucun `base_ecrans*.pyc` écrit ;
  - un témoin, copie de l'outil sans sa ligne 40 (`C2/pyc/temoin/boutons_hors_releve_sans_l40.py`, préfixe `C2/pyc/prefixe-temoin/`) : code 0, et il écrit `base_ecrans.cpython-313.pyc`.
  - Depuis `C2/pyc/repere-2`, rien n'est écrit dans `historique/` ni dans `maquette-cliquable/`.
  - L'heure du `.pyc` d'`historique/` n'a pas bougé (`C2/pyc/pyc-avant-2.txt`).
  - Le `boutons-hors-releve.tsv` écrit dans la racine copiée est identique au réel.
  - Un premier essai sans préfixe (`C2/pyc/sortie-B.txt`, `sortie-sans-B.txt`, `ecrits-hors-du-plan.txt`) n'a rien écrit non plus, mais il ne pouvait pas trancher, puisque le cache existait déjà.
- **Effacement écarté.** `historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc` (06:33:24) reste en place, puisque rien ne s'efface ici. Il est sans effet sur les données. Son retrait attend l'accord de l'éditeur.

## Point 4 : comptes rendus devenus inexacts (défaut non bloquant 3) — fait

- **Comment.** `C2/outils/annoter_comptes_rendus.py` complète chaque ligne en place, sans ajouter ni retirer de ligne, pour que les citations fichier:ligne de ces comptes rendus restent justes.
  - Le texte ajouté dit « état de ce compte rendu : depuis, … » et renvoie aux points 3, 4 et 5 de `corrections-1.md` et au point 1 de ce compte rendu.
  - L'outil vérifie d'abord la fin exacte de chaque ligne et s'arrête sans rien écrire si elle diffère.
- **`finitions-socle.md`** (246 lignes, gardées) :
  - `:14` : empreinte du découpage. Depuis, `autres.json` a changé avec les pages W26, `etablissement.json` et `societe.json` avec les points 3 et 5 de `corrections-1.md` ;
  - `:110`, fin du passage `:105-110` : les 49 identifiants entre accents graves. Depuis, ils sont ôtés, et la porte du découpage refuse cette forme ;
  - `:142` : les lignes citées `:1918` et `:2121` sont aujourd'hui `:1927` et `:2185` ;
  - `:161` : 238 lignes OK. Depuis 242, puis 247 ;
  - `:162` : `:2126` est aujourd'hui `:2190` ;
  - `:166` : `essai-annexes.sortie.txt:387` est aujourd'hui `:396`.
  - `:116` (`tables-de-la-base.donnees.md:302`) est encore juste.
- **`pages-w26.md`** (361 lignes, gardées) :
  - `:28`, fin de la puce `:27-28` : N17.10 est passée de societe/tva à societe/impots-et-taxes ;
  - `:277` : une ligne a changé, celle de N17.10 ;
  - `:281` : les fiches des parties d'essai ont été refaites ;
  - `:282` : « Seul `autres.json` a changé ». Depuis, `etablissement.json` et `societe.json` aussi.
- **`corrections-1.md`** (206 lignes, gardées) :
  - `:68` : « id qui n'est pas bigint ». Depuis, `notifications` garde son `id uuid` ;
  - `:77` : tailles des annexes. Depuis 32 868 et 31 390 ;
  - `:78` et `:86` : 242. Depuis 247 ;
  - `:82` : « cette liste paraît deux fois ». Depuis, la seconde porte aussi `notifications`.
- **Preuve.** `diff` avec `C2/avant/` : seules ces lignes changent, chacune par un ajout à sa fin, sauf les cellules de tableau et les puces terminées par « ; », où l'ajout précède la fin.

## Point 5 : clés primaires de cahier/2 et `sessions_editeur` (défaut non bloquant 4) — fait

- **Relevé** (`C2/scripts/cles_cahier2.py`, `C2/cles-cahier2.tsv`) : cahier/2 à 9e5a6807 compte 272 fichiers de table, dont 32 hors de tables-de-la-base.md:44.
  - Sur ces 32, il faut ôter :
    - les quatre clés texte ;
    - `password_reset_tokens`, déjà au point 18 de la section 9 ;
    - `notifications`, traitée au point 1.
  - Il reste 26 tables, la même liste que celle de la vérification (`comm -3` vide entre `C2/mes-32.txt` et `C2/verif-liste.txt`) : 25 tables et `sessions_editeur`.
  - Sur les 25, `conventions_collectives` et `parametres_paie` sont rangées « retirée » dans le découpage et ne se créent pas. 23 tables vont donc à une partie propriétaire.
- **Règles.** Aucune règle ne fixe la clé de ces 23 tables autrement que tables-de-la-base.md:44 (`git grep` au commit 84734c3d).
  - L'essai du socle donne déjà `id bigint GENERATED ALWAYS AS IDENTITY` et une unicité nommée à `autorisations_cabinet` et `etablissements_cabinet` (`essai-socle.sql:404-425`).
  - Les fiches des trois parties d'essai, lues sans rien écrire, ont toutes un `id` `bigint` en identité : rien à porter dans `a-realigner.md`.
- **`sortie/commun/tables-de-la-base.md`, section 9.**
  - **Point 19** (`:111`), « Question : « clés primaires de cahier/2 » ».
    - Il donne les 23 tables groupées par partie propriétaire, et les deux tables retirées avec leur raison.
    - Recommandation : la règle prime. Chaque partie propriétaire donne à sa table `id bigint GENERATED ALWAYS AS IDENTITY` pour clé primaire, et fait de la clé du cahier une unicité nommée, précédée de `societe_id` ou `etablissement_id` pour une table d'une société ou d'un établissement (tables-de-la-base.md:59).
    - Option (a), appliquée en attendant : ainsi.
  - **Point 20** (`:112`), « Question : « `sessions_editeur` » », à soumettre à l'éditeur.
    - La table est de niveau Technique (tables-de-la-base.md:32). C'est la table des sessions de la garde `editeur`, avec l'`id` texte de Laravel, et elle ne peut pas changer de clé.
    - Recommandation : l'ajouter aux clés texte de tables-de-la-base.md:44. Le découpage l'ajoute alors aux `tables_techniques`, et editeur/connexion l'inscrit dans `ReglesDIsolation`, en Technique (V01) et parmi les clés texte (V09).
    - Option (a), appliquée en attendant :
      - editeur/connexion écrit sa fiche sous la forme de `sessions` (annexe 1) ;
      - V01, V09, l'essai et l'annexe 3 restent tels quels ;
      - la table ne naît qu'en L84, et la réponse est attendue avant ce lot.
- **Preuves.**
  - **Porte des communs** (`python3 -I -B outils/assembler.py commun/tables-de-la-base commun/securite-de-la-base`, `C2/porte-communs.txt`, relancée à l'identique après la dernière retouche de `CONSIGNES.md` : `C2/porte-communs-2.txt`) : code 0, 0 problème, 0 avis.
    - Taille de tables-de-la-base : 33 479 (cible 34 500, limite 40 000).
    - Annexes : 32 868, 31 390 et 33 859.
    - securite-de-la-base : 20 594.
  - **Altérations de C21** sur des copies du plan (`C2/porte-negatif/`) : chacune donne code 1 et « [C21] … : 20 ».
    - point 20 sans « Recommandation : » ;
    - sans « Option (a), appliquée en attendant » ;
    - sans règle citée.

## Contrôles de fin

- **Porte du découpage**, sur une copie de `decoupage/` et `donnees/` (`C2/racine-decoupage/`) : code 0, « 0 problème(s) ».
  - La sortie est identique à celle de `corrections-1/finale/porte-decoupage-console.txt`.
  - Les fichiers de `donnees/` qu'elle réécrit sont identiques au réel.
- **Fusion à blanc** (`outils/fusionner_propositions.py`, sans `--ecrire`) : 5 parties, 37 actions, 0 défaut de forme, 35 avis, 3 conflits, « rien écrit ».
  - Elle est identique à `corrections-1/finale/fusion-a-blanc.txt`.
  - Les empreintes de `donnees/` et `decoupage/` sont les mêmes avant et après (`C2/md5-avant-fusion.txt`).
  - Le registre réel n'est pas fusionné.
- **Parties d'essai** : `md5sum -c travail/plan-finitions/md5-essais-debut.txt` donne tout OK. Elles ne sont pas touchées.
- **Changements dans le plan** (`C2/changes.txt`). Entre `C2/instantane-avant.md5` et `C2/instantane-apres.md5`, 21 fichiers changent, aucun n'est ajouté ni retiré. `corrections-2.md` et `C2/` sont nouveaux.
  - Chacun des 21 a sa copie d'avant dans `retires/plan-finitions/` et dans `C2/avant/`.
  - `retires/plan-finitions/` n'a pas changé depuis l'instantané (`C2/instantane-retires-apres.md5`).
  - Les 21 fichiers :
    - `CONSIGNES.md` ;
    - les 4 fichiers de `sortie/commun/tables-de-la-base*` et leurs 4 assemblés de `parties/commun/` ;
    - `donnees/porte-assemblage.txt` et `donnees/porte-commun-tables-de-la-base.txt`, écrits par la porte ;
    - `essai-socle.sql`, `essai-socle.sortie.txt`, `essai-annexes.sql`, `essai-annexes.sortie.txt`, `extraits/V09.sql`, `outils/essai_annexes.py` et `outils/faire_annexes.py`, dans `travail/plan-socle/` ;
    - `finitions-socle.md`, `pages-w26.md` et `corrections-1.md`.
- **Copies d'avant.** `retires/plan-finitions/CONSIGNES.md` garde un état plus ancien, d'avant les finitions ; `C2/avant/CONSIGNES.md` garde l'état d'avant cette correction.
- **Rien d'effacé, rien d'écrit ailleurs.**
  - `/home/user/piliqiediteur` est propre, à HEAD 84734c3d.
  - La maquette est seulement lue (`git show`). Rien n'est écrit dans `notes/`.
  - `/dev/shm` ne garde que les dossiers qui y étaient avant moi.
  - Les seuls effacements sont ceux des grappes jetables, par `C2/outils/lancer_sql.sh` et les lanceurs du plan.
- **Adresses e-mail et identifiants de modèle d'IA** : aucun dans les 21 fichiers changés ni dans les fichiers que j'ai écrits dans `C2/` (`C2/fichiers-a-scruter.txt`). La seule touche est le chemin `/tmp/claude-0/…`, qui n'est pas un identifiant de modèle.
  - Les copies du plan prises pour les essais (`C2/racine-decoupage/`, `C2/porte-negatif/`) reprennent deux sortes de touches que le plan porte déjà, sans en ajouter :
    - les adresses fictives de la maquette (domaines `exemple.fr`, `x.fr` et `.example`) ;
    - deux noms de famille de modèles d'IA recopiés du texte des règles (paramètres des agents), que portent déjà 3 fichiers de `donnees/` et `decoupage/` (`donnees/regles-par-partie.tsv`, `donnees/lignes-regles.tsv`, `decoupage/societe-travail/porte/regles-par-partie.tsv`), 4 fois chacun pour chaque nom. Ces fichiers sont recopiés une fois dans `C2/racine-decoupage/` ; `C2/porte-negatif/` porte trois fois, ni plus ni moins, les touches du plan hors `travail/` et `parties/`, qui sont dans 19 fichiers (comparaison faite fichier par fichier).
  - Ces copies sont identiques au plan, hors le fichier altéré et les sorties de la porte. Elles ne sont pas effacées.
