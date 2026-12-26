# Vérification 3 des finitions du socle et du rangement des pages W26

Vérificateur indépendant. Rien n'a été corrigé. Les essais ont tourné sur des copies, et chaque sortie est dans
`verif-plan-finitions-3/` (dossier de travail du vérificateur, à côté de `plan-parties`). Le seul fichier écrit dans
`plan-parties` est celui-ci.

- Règles lues au commit 84734c3d.
- Maquette lue au commit 9e5a6807, par `git show` ou `git archive`. L'arbre de travail de la maquette n'a pas été lu
  (241 pages modifiées par un autre travail).
- Instantané du début : 2026-12-24T07:33:04. Le plan avait alors 12 917 fichiers, et `retires/plan-finitions` en
  avait 237.

## Verdict

**Aucun défaut bloquant.** N1 à N7 sont corrigés à leur cause, la correction 2 (id uuid de `notifications` dans V09)
aussi, et aucun nouveau défaut n'apparaît. Les 96 pages sont traitées :

- 61 sont rangées une seule fois, dans la bonne partie ;
- 35 `index.html` restent hors du plan, pour une raison vraie.

Les portes et les essais donnent 0. Seule la passe à blanc de la fusion sort en 1, à cause de ses 3 conflits connus,
qui attendent le réalignement des parties d'essai (section 2, N7). Restent trois remarques non bloquantes, plus bas.

## 1. État du plan face aux instantanés de la correction 2

- Le plan est identique à `corrections-2/instantane-apres.md5`, sauf `corrections-2/` et `corrections-2.md`. Rien n'a
  donc bougé depuis la correction 2.
- La correction 2 a changé 21 fichiers, et chacun a sa copie dans `retires/plan-finitions/`, au même chemin.
- Les instantanés avant et après de la correction 2 ont le même ensemble de 10 611 chemins : aucun n'a disparu, aucun
  n'est apparu.
- `retires/plan-finitions` est identique à `corrections-2/instantane-retires-apres.md5`.

## 2. N1 à N7, relus et refaits

**N1. C21 des factures.** `a-realigner.md:265-266` porte la ligne du C21 de la partie des factures.

**N2. Tableau de bord.**

- `a-realigner.md:378-382` couvre B21 et F07, et `:388-398` couvre les points (a), (b) et (c).
- Le squelette `dossiers_cabinet` a l'unicité `dossiers_cabinet_societe_id_id_unique`. La clé étrangère
  `reprises_totaux_societe_dossier_fk` vise `dossiers_cabinet (societe_id, id)`, comme `donnees/tables-par-partie.tsv`
  (`dossiers_cabinet` est à cabinet/dossiers) et `tables-proposees.json`.
- L'essai `tour2/essai.sql` a été relancé avec une copie du lanceur. Seuls le dossier de sortie (`verif-plan-finitions-3/tdb`),
  la grappe et le port 55394 changent.
  - psql, l'arrêt et l'effacement rendent 0.
  - Les 30 ERROR attendus sont identiques à ceux de la sortie réelle.
  - Le résumé donne les mêmes requêtes, sans aucun Seq Scan.
  - Hors temps et tampons, un seul plan diffère : F15c. C'est la forme de F15 mesurée avant les index partiels
    proposés, que F15b ajoute (`essai.sql:821-832`). Le planificateur y prend d'autres index, toujours sans Seq Scan.
    Cause probable : l'échantillon d'ANALYZE (`essai.sql:814`) est tiré au hasard. Ce n'est pas un défaut.

**N3. Une seule forme de citation.**

- `CONSIGNES.md:63` fixe la forme unique `fichier.md:N`. `CONSIGNES.md:32` demande `python3 -I -B`.
- Mutation sur une copie : une citation de `sortie/commun/tables-de-la-base.md` a été mise entre accents graves.
  - C11 la refuse (code 1).
  - `--citations-en-blocs` la liste comme « entre accents graves, forme refusée par C11 ».
  - Le fichier a ensuite été rétabli, identique au réel.

**N4. Tables techniques de Laravel.** La section se trouve à `sortie/commun/tables-de-la-base.donnees.md:302`.

- `jobs` et `failed_jobs` ont une clé d'identité.
- `failed_jobs.uuid` est `uuid NOT NULL DEFAULT uuidv7()` et unique.
- `failed_at` est `timestamptz(0) NOT NULL`.
- Les instants à la seconde de Laravel sont des `bigint >= 0`.
- `piliqi_app` reçoit SELECT, INSERT, UPDATE et DELETE, et PUBLIC n'a rien.

**N5. W30, place des documents.**

- `a-realigner.md:103-106` et `:200-203` séparent la décision de l'éditeur (cabinet lié) de la décision de Claude
  (expert-comptable déclaré, natures qui ne comptent jamais).
- `donnees/decisions-annoncees.tsv` a 4 lignes de 3 colonnes.
- `place-des-documents.md:13`, `:14` et `:25` ont été relus au commit 84734c3d.

**N6. Gardes omises.** `CONSIGNES.md:256` demande à chaque relecture de chercher les gardes omises.

**N7. La fusion écrit tout dès la première passe.** Les essais ont tourné sur des copies.

- Passe à blanc : code 1, 5 parties, 37 actions, 0 défaut de forme, 35 avis et les 3 conflits connus. Rien n'est écrit.
  La tâche parlait de 32 conflits. `finitions-socle.md:225-228` montre qu'ils venaient d'une fusion à blanc plus
  ancienne (`travail/plan-socle/essai-outils.txt:98`, 02:34, faite avant les corrections du socle).
- Essai en deux passes : les 29 noms déclarés par commun/tables-de-la-base et societe/charges ont été retirés.
  - La passe 1 écrit 1 fichier.
  - Les passes 2 et 3 disent « 0 fichier(s) écrit(s) : registres déjà à jour ».
  - Le registre obtenu a les 87 noms du registre réel, colonnes 1 à 6 identiques.
- L'ancien outil (copie de `retires/`) avait besoin d'une deuxième passe, qui ajoutait 16 sources. Après trois passes,
  il rejoint le nouvel outil après une seule, à l'ordre des sources près sur deux noms.
- La porte du découpage, passée sur la copie après l'écriture, donne 0 problème.

## 3. Correction 2 : `notifications` et V09

- La forme suit `tables-de-la-base.md:44` (clé primaire) et `:58` (`notifications` seule garde son `id uuid`).
  - `extraits/V09.sql` garde la liste des clés texte de Laravel (`sessions`, `cache`, `cache_locks`, `job_batches`).
  - Il ajoute `notifications` à la seule exception de « id hors bigint ».
  - Il ajoute la faute « id hors uuid » pour `notifications` seule.
- Une recherche dans les règles au commit 84734c3d ne trouve que `:44` et `:58` pour fixer une forme de clé primaire.
- Contrôle indépendant sur cahier/2 (9e5a6807) : 32 tables n'ont pas leur clé sur `id bigint`. Chacune est traitée
  (23 + 2 + 4 + 1 + 1 + 1) :
  - 23 au point 19 de `sortie/commun/tables-de-la-base.md:111`, chacune chez sa partie propriétaire, comme le dit
    `tables-par-partie.tsv` ;
  - 2 retirées du découpage ;
  - les 4 clés texte de Laravel ;
  - `notifications` ;
  - `password_reset_tokens` au point 18 (`:110`, lu en entier). Sa clé sur `email` devient `id bigint` et `email` passe
    dans une unicité. Le point 18 traite aussi `migrations`, qui n'est pas dans cette liste ;
  - `sessions_editeur` au point 20, une question ouverte qu'aucune règle ne tranche.
- Essai du socle sur une grappe PostgreSQL 18 jetable dans /dev/shm (port 55391) :
  - initdb, démarrage, psql, arrêt et effacement rendent 0 ;
  - le journal du serveur a 0 ERROR et 0 nom tronqué ;
  - 247 « OK : », 0 ÉCHEC, puis « zéro faute », « muets : aucun » et « TOUT EST PASSÉ » ;
  - la sortie est identique à `essai-socle.sortie.txt`, aux chemins et aux temps près.
- Annexes :
  - `essai-annexes.sql`, refait par une copie de `essai_annexes.py`, est identique au réel (22 blocs, 820 pièces).
  - Il passe sur une grappe jetable (port 55392) : V01 à V14 rendent 0 ligne chacune, et « tous les blocs des annexes
    sont passés tels quels ».
  - Les extraits V01 à V14 sont recopiés mot pour mot dans l'essai et dans l'annexe 3, titres compris.
- Mutations de V09, sur une copie de l'essai et une grappe jetable (port 55393). Chacune fait échouer l'essai avec
  psql = 3 :
  - sans `notifications` dans l'exception de « id hors bigint », l'essai rend « ÉCHEC », avec la ligne
    `notifications : id hors bigint` ;
  - sans la clause « id hors uuid », l'essai rend « ÉCHEC : V09 refuse notifications avec un id texte » ;
  - avec `notifications.id` en `varchar(36)` dès sa création, l'essai rend « ÉCHEC », avec la ligne
    `notifications : id hors uuid`.
- Contre-épreuves sur une copie de `essai_annexes.py` :
  - une table de trop dans la liste de V09 fait échouer l'assertion (code 1) ;
  - « id hors uuid » porté sur une autre table la fait échouer aussi (code 1) ;
  - le témoin rend 0.

## 4. Portes et outils, sur des copies

- **Porte d'assemblage des communs** (commun/tables-de-la-base et commun/securite-de-la-base) :
  - code 0, 0 problème, 0 avis ;
  - tailles assemblées : tables-de-la-base 33 479, annexes 32 868, 31 390 et 33 859, securite-de-la-base 20 594 ;
  - les fichiers assemblés et les trois `porte-*.txt` sont identiques aux réels, aux chemins près.
- **Porte du découpage**, lue sur l'extrait de la maquette au commit 9e5a6807 :
  - 151 parties, 48 communs, 4 451 lignes de règles, 3 641 écrans, 78 pages hors relevé, 330 tables ;
  - 0 problème, code 0 ;
  - `parties.json`, les trois `.tsv` et `porte-decoupage.txt` sont identiques aux réels.
- **`boutons_hors_releve.py --racine`** (copie) :
  - code 0, 61 pages construites lues, 258 lignes ;
  - 17 pages du site public sans page construite, comme prévu ;
  - le fichier est identique au réel.
  - Le cache de `historique/parties/outils/__pycache__` n'a pas été réécrit (date inchangée, 06:33:24).
- **`fiche_ecrans.py`**, dans une copie qui pointe sur la copie du plan :
  - code 0, 146 parties, 3 558 pages ;
  - les 146 fiches et `parties-taille.tsv` sont identiques aux réels.
- `donnees_ecrans.py` n'a pas tourné, pour ne pas lire l'arbre de travail de la maquette.

## 5. Les 96 pages de `pages-nouvelles-hors-releve.txt`

- **61 pages sont rangées.** Chacune est une seule fois dans `ecrans-par-partie.tsv`, à l'état « hors relevé », avec
  une seule entrée `ecrans_hors_releve` dans `autres.json` qui vise la même partie, et cette partie existe. Répartition :
  - 22 à cabinet/paie-et-dsn ;
  - 23 à cabinet/juridique ;
  - 11 à cabinet/conseil-et-is ;
  - 2 à cabinet/ventes-et-achats ;
  - 1 à societe/impots-et-taxes ;
  - 1 à societe/charges ;
  - 1 à acces/inscription.
- **35 pages sont hors du plan.** Ce sont toutes des `index.html`, et aucune n'est citée ailleurs. Sept ont été
  ouvertes : modules 03, 09, 09-exemples, 15, 2, 26 et 2d. Ce sont bien des galeries, sans `id="app"`, avec de 108 à
  596 images et des liens vers les pages. La raison donnée dans `pages-w26.md:158-170` est donc vraie.
- **Les 61 pages rangées ont toutes été ouvertes** au commit 9e5a6807 (`verif-plan-finitions-3/pages-ouvertes.txt`).
  Chacune a été comparée à deux pages sœurs déjà rangées de sa partie, sur le titre, h1/h2, le menu actif, l'onglet
  actif (`filtre--actif`) et le fil d'Ariane.
  - Pour les 56 pages des onglets R18.1, l'onglet actif est celui de la partie : « Paie et DSN », « Juridique » ou
    « Conseil et IS ». Le menu est celui du dossier, comme les sœurs rangées (`lettre-de-mission-sans-*`,
    `partage-ferme-*`, `dossier-sans-signataire`).
  - Cela comprend les refus des trois onglets, les trois pages « sans mission », les pages « propriétaire »,
    `lien-termine-paie-0731` et les deux aperçus `juridique-0641` (décision et récépissé).
  - Les deux fenêtres R14.1 sont sur l'onglet « Ventes et achats », comme `R14.1-fenetre-cloture-de-caisse` et
    `R14.1-fenetre-encaissements`, qui sont rangées à cabinet/ventes-et-achats.
  - N17.10 `depot-note-expert-comptable-declare` a le menu « Impôts et taxes » et le h1 « Impôts et taxes », comme ses
    sœurs `N17.10-impots-et-taxes-*`.
  - J'ai aussi ouvert la page déplacée, la fenêtre N17.10 `noter-un-depot-fenetre-expert-comptable-declare` (remarque 1).
  - N17.12 `charge-validee-collaboratrice` a l'onglet « Charges » du dossier 0633, comme les deux N17.12
    `modification-charge-*`, qui sont rangées à societe/charges.
  - X1 `telecharger-mes-donnees` est la fenêtre posée sur « Inscription close », comme `X1-inscription-close*` à
    acces/inscription.
- **Aucune page déjà rangée n'a perdu sa ligne.** Les 3 580 lignes d'avant W26 sont toutes là, dans le même ordre.
  - Une seule a changé : `N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` passe de societe/tva à
    societe/impots-et-taxes (remarque 1).
  - `ecrans-par-partie.tsv` a 3 641 lignes, sans chemin en double ni `index.html`.

## 6. Parties d'essai, registre, périmètre d'écriture

- **Les trois parties d'essai sont inchangées.**
  - `md5sum -c md5-essais-debut.txt` passe sur les 45 fichiers.
  - Les 45 fichiers de `sortie/societe/charges*`, `sortie/etablissement/factures*` et
    `sortie/etablissement/tableau-de-bord*` sont identiques à la copie prise à 04:43, avant les finitions.
- **Le registre réel n'a pas été fusionné.** Le dossier `retires/fusion` n'a rien reçu.
- **Périmètre d'écriture.** Les finitions ont commencé à 05:12. Depuis, tout ce qui a été écrit dans le dossier de
  travail hors de `plan-parties` et `retires/plan-finitions` vient d'autres travaux (W29, W30, vague A, dessins), à une
  exception près :
  - **l'exception est `historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc`** (06:33:24, remarque 2) ;
  - `verif-plan-finitions-1/` et `-2/` sont les dossiers des vérifications précédentes ;
  - `maquette-cliquable` n'a rien reçu depuis 05:00 ;
  - la seule écriture dans `notes` est `REPRISE-2026-11-23.md`, faite par un autre travail ;
  - le dépôt `/home/user/piliqiediteur` est propre, à 84734c3d ;
  - le plan qui se trouve dans l'arbre de travail de la maquette (`travail-1912/plan-parties/`) date de 05:00:23,
    avant les finitions.
- **Fin de la vérification.** Le plan est identique à l'instantané du début, ce fichier mis à part.
  `retires/plan-finitions` est inchangé. /dev/shm contient la même chose qu'au début, toutes les grappes jetables
  étant effacées.

## Remarques non bloquantes

1. **N17.10 changée de partie.** La fenêtre `N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` passe de
   societe/tva à societe/impots-et-taxes.
   - Ce changement est voulu : point 5 de la correction 1. Il a été signalé par la vérification 2, puis mis de côté
     avec sa raison par la correction 2.
   - J'ai ouvert la page au commit 9e5a6807 (`verif-plan-finitions-3/n1710.txt`) :
     - la fenêtre « Noter un dépôt » propose les natures « Liasse fiscale 2027 (2065 et annexes) », « Déclaration de
       résultats (2031 ou 2035) » et « Comptes déposés au greffe » ;
     - le texte dit « PILIQI ne transmet pas la liasse » ;
     - la page du fond a le h1 « Impôts et taxes » ;
     - seul le menu allumé est « TVA ».
   - Le dépôt d'impôt est donc bien à societe/impots-et-taxes, et le menu « TVA » est une erreur de dessin, à reprendre
     au prochain lot de dessin.
   - Le rangement est juste et rien n'est perdu, mais c'est bien une ligne déjà rangée qui a changé de partie.
2. **Fichier `.pyc` dans `historique/`.** `base_ecrans.cpython-313.pyc` a été écrit dans `historique/parties/outils/__pycache__/`
   pendant les finitions.
   - L'écriture est déclarée, sans effet sur le plan, et ne s'est pas répétée.
   - `boutons_hors_releve.py` fixe `sys.dont_write_bytecode`.
   - Le fichier reste à effacer quand l'éditeur le voudra, puisque rien ne s'efface sans son accord.
3. **Numéro de ligne de C11.** C11 donne le numéro de ligne sans compter l'en-tête de 8 lignes : il signale
   `tables-de-la-base.md:101` pour la ligne 109 du fichier source. La faute est bien trouvée. Seul le repère est décalé.

## Notes de méthode

- **Mon premier lanceur.** Il relevait mal le code de psql : il lisait celui de `basename`, appelé dans la même ligne.
  Je l'ai corrigé dans ma copie et j'ai tout relancé, et les codes ci-dessus sont les bons. Les lanceurs du plan
  (`travail/plan-socle/lancer-essai-socle.sh`, `lancer-essai-annexes.sh` et
  `travail/plan-finitions/tableau-de-bord/lancer-essai.sh`) écrivent `$?` seul sur sa ligne : ils n'ont pas ce défaut.
- **Copies de `retires/plan-finitions/`.** Celles des quatre `parties/commun/tables-de-la-base*` et de
  `donnees/porte-assemblage.txt` datent de 04:42:29 : c'est l'état réel d'avant les finitions. Elles diffèrent de la
  copie de la vérification 2 du socle, prise à 04:43, parce que ce vérificateur a réassemblé ces fichiers dans sa
  propre copie (04:51, et 04:58 pour la porte). Ce sont des fichiers produits, et leurs sources `sortie/commun/*`
  sont identiques à 04:43.
