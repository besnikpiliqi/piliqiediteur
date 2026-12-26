# Finitions du socle : les sept défauts non bloquants de la vérification 2

Règles au commit 84734c3d. Défauts : `travail/plan-socle/verification-2.md`, section 6, N1 à N7. Chaque fichier
modifié a sa copie d'avant dans `/tmp/claude-0/s/776445562285/scratchpad/retires/plan-finitions/`, sous le même chemin
relatif. Les chemins ci-dessous partent du dossier du plan
(`/tmp/claude-0/s/776445562285/scratchpad/plan-parties/`).

Ce qui reste hors de ce travail :

- les trois parties d'essai (`sortie/societe/charges*`, `sortie/etablissement/factures*`,
  `sortie/etablissement/tableau-de-bord*`) ne sont pas touchées : leurs 45 fichiers gardent leur empreinte
  (`travail/plan-finitions/md5-essais-debut.txt`) ;
- le registre réel n'est pas fusionné ;
- `decoupage/*.json` garde son empreinte (`travail/plan-finitions/md5-decoupage-debut.txt`). État de ce compte rendu : depuis, `autres.json` a changé avec les pages W26 (pages-w26.md), `etablissement.json` et `societe.json` avec corrections-1.md, points 3 et 5.

## N1. Factures : le C21 dans `a-realigner.md`

- **Fait.**
- **Comment.** Dans les « Écarts de forme » de factures, une ligne entre C14 et C22
  (`travail/plan-socle/a-realigner.md:265`) : « C21 (3) : section 9, les 24 points sans règle citée fichier.md:N,
  les 24 sans « Recommandation : », 21 sans « Option (a), appliquée en attendant » (tous sauf 12, 14 et 22) ».
- **Preuve.** Les trois lignes C21 de la porte de factures : `travail/plan-socle/porte-essais-2.txt:59` à `:61`.

## N2. Tableau de bord : lectures sans plan, points (a) (b) (c), `dossiers_cabinet`

- **Fait.**
- **Comment.**
  - `travail/plan-socle/a-realigner.md:378` : 79 lectures sur 81 ont leur plan. Les deux sans plan sont nommées :
    - B21, qui ne montre que ses lignes ;
    - F07, « non essayé ».

    La source citée est `travail/tableau-de-bord-verif-2/verification.md:102`.
  - `travail/plan-socle/a-realigner.md:388` à `:394` : les points (a), (b) et (c), chacun avec sa source,
    `verification.md:96`, `:102` et `:129`. Pour (c), il n'y a rien à reprendre au réalignement.
  - Dans l'essai, le squelette `dossiers` devient
    `dossiers_cabinet (id, societe_id, UNIQUE (societe_id, id))`, et la clé de `reprises_totaux_societe` vise
    `dossiers_cabinet (societe_id, id)`. Les fichiers touchés sont dans `travail/tableau-de-bord-correction-2/tour2/` :
    - `faire_essai.py` : le commentaire, la table, la clé et les lignes posées ;
    - `maj_tables_proposees.py:75`, qui n'est pas lancé, car il écrit dans `sortie/` ;
    - `essai.sql`, régénéré : 81 lectures.
  - Le commun et les données nommaient déjà `dossiers_cabinet`. Aucun `` `dossiers` `` seul n'y reste, ni dans
    `sortie/etablissement/tableau-de-bord*`, `sortie/commun/*`, `donnees/*.tsv` ou `donnees/*.json`.
- **Preuve.** L'essai est relancé sur une grappe jetable : `travail/plan-finitions/tableau-de-bord/lancer-essai.sh`,
  port 55214, dans `/dev/shm`, effacée.
  - Codes : psql, arrêt, effacement, tous à 0.
  - 30 ERROR : ce sont les refus attendus, les mêmes qu'avant. Le refus de clé nomme maintenant `dossiers_cabinet`.
  - 81 blocs, aucun `Seq Scan`. B21 et F07 restent sans plan.
  - Résumé : `travail/plan-finitions/tableau-de-bord/essai.resume.txt`, recopié dans `tour2/`.
  - G05 et G05c y lisent `totaux_produits_jour_cle_unique`, et non plus `totaux_produits_jour_produit_idx`. Ce
    changement vient du planificateur, pas du renommage :
    - l'ancien SQL, relancé avec le même lanceur, donne le même plan (`tableau-de-bord/passe-sql-precedent/`) ;
    - une deuxième passe du nouveau SQL est identique à la première (`tableau-de-bord/passe-2/`).

    `a-realigner.md:378` demande au réalignement de recopier les lignes EXPLAIN de cet essai.

## N3. Une seule forme de citation

- **Fait.** La forme est fichier.md:N tel quel, jamais entre accents graves (décision de Claude). Elle ne contredit
  aucune autre consigne :
  - les communs n'utilisaient déjà que cette forme ;
  - les noms de fichiers, de tables et de colonnes gardent leurs accents graves (C26) ;
  - seul l'identifiant d'une règle ou de `cahier/2` les perd.
- **Comment.**
  - `CONSIGNES.md` :
    - `:63` : la forme, marquée « (décision de Claude) » ;
    - `:65` : `--citations-en-blocs` liste un identifiant entre accents graves comme forme refusée ;
    - `:114`, `:140` et `:203` : les exemples sont écrits sans accents graves, et l'identifiant de
      `organisation-du-travail.md:54` est donné avec sa ligne ;
    - `:237` : la ligne C11 du tableau.
  - `outils/assembler.py` :
    - `citations()` marque `accents=True` un identifiant pris dans un passage entre accents graves. Dans un bloc de
      code, seuls les commentaires SQL comptent ;
    - C11 le refuse : « identifiant entre accents graves (`fichier.md:N`) au lieu de fichier.md:N » ;
    - `reecrire_citations()` ne le réécrit plus en ôtant les accents graves : il le liste parmi les citations non
      réécrites.
- **Preuve.** Les essais tournent sur une copie, `travail/plan-finitions/copie-n3/` ; les sorties sont dans
  `travail/plan-finitions/n3/`.
  - Communs, nouvel outil : 0 problème (`communs-nouvel-outil.txt`).
  - Deux identifiants mis entre accents graves dans la copie :
    - le nouvel outil lève C11, avec les deux endroits ;
    - l'outil d'avant ne voit rien (`injection-nouvel-outil.txt`, `injection-outil-precedent.txt`) ;
    - `--citations-en-blocs` les laisse tels quels et les liste « entre accents graves, forme refusée par C11 »
      (`injection-citations-en-blocs.txt`, `blocs/`).
  - Les trois essais, mesurés sur la copie : chacun gagne un C11.

    | Partie | Identifiants entre accents graves | Problèmes avant | Problèmes après |
    |---|---|---|---|
    | factures | 159 | 100 | 101 |
    | tableau de bord | 178 | 67 | 68 |
    | charges | 196 | 73 | 74 |

    Sorties : `essais-outil-precedent.txt` et `essais-nouvel-outil.txt`. Le différentiel ne montre que ces trois
    lignes. `travail/plan-socle/a-realigner.md:109` à `:115` le note pour le réalignement.
  - Suite des altérations de la porte, relancée sur les outils des finitions (`travail/plan-finitions/mutations/`) :
    - le témoin de `travail/plan-socle/racine-essai` écrivait ses 26 identifiants entre accents graves. Sa copie
      `mutations/temoin-sans-accents/` les écrit sans (`preparer_temoin_sans_accents.py`). Chaque altération est lue
      de même, et une 46e s'ajoute : un identifiant remis entre accents graves ;
    - départ et fin : 0 problème ;
    - 46 altérations trouvées sur 46, chacune par son contrôle : les mêmes 45 que `travail/plan-socle/mutations.txt`,
      plus la nouvelle, trouvée par C11 (`mutations/mutations.txt`).
  - Ce qui produit encore la forme refusée :
    - outils : aucun identifiant entre accents graves, hors les messages de C11 ;
    - `donnees/noms-partages.tsv` et `donnees/contrats-communs.tsv` : aucun, donc aucune signature à recopier ne
      coince une partie entre C08 et C11 ;
    - `decoupage/etablissement.json` en garde 49, recopiés dans `donnees/parties.json` : 46 dans les remarques, 2 dans
      une raison et 1 dans la description de etablissement/retenues-a-encaisser.

      Ce sont des textes de travail du découpage, que la porte des parties ne lit pas et qu'aucune partie ne recopie
      telle quelle. Une partie qui les reprendrait serait arrêtée par C11. Ils ne sont pas touchés ici, puisque le
      découpage garde son empreinte : ils seront ôtés quand le découpage sera rouvert. Ce reste n'est pas bloquant. État de ce compte rendu : depuis, ces 49 identifiants et les 122 lignes abrégées sont ôtés, et la porte du découpage refuse cette forme (corrections-1.md, point 3).

## N4. Forme des tables techniques de Laravel

- **Fait.**
- **Comment.** L'annexe 1 a une nouvelle section, « Tables techniques de Laravel »
  (`sortie/commun/tables-de-la-base.donnees.md:302`), avec un bloc SQL pour `jobs`, `failed_jobs`, `job_batches`,
  `cache`, `cache_locks` et `sessions`.
  - Clés : `jobs` et `failed_jobs` ont un `id` `GENERATED ALWAYS AS IDENTITY` ; les autres, une clé texte de 1 à
    255 caractères (`tables-de-la-base.md:44`).
  - `failed_jobs` :
    - `uuid uuid NOT NULL DEFAULT uuidv7()`, unique ;
    - `failed_at timestamptz(0) NOT NULL`, sans défaut ;
    - les textes ont une longueur bornée.
  - Instants en secondes : colonnes `bigint` au moins égales à 0. Laravel y écrit `time()`, et un `int` déborde en 2038.
    Cet écart à `tables-de-la-base.md:78` et `:80` est posé en section 9, point 17
    (`sortie/commun/tables-de-la-base.md:109`, option (a) appliquée en attendant).
  - Droits « Technique » : `SELECT, INSERT, UPDATE, DELETE` à `piliqi_app`, rien à `PUBLIC`. Pas de RLS : ces tables
    n'ont ni société ni établissement (`tables-de-la-base.md:32`).
  - Index : file et `id` ; `failed_at` ; fin et création des lots ; `expiration` ; `user_id` et `last_activity` des
    sessions (`connexion-et-securite.md:58`).
  - La colonne du poste de `sessions` reste à acces/connexion (`connexion-et-securite.md:77`).
- **Cohérence avec V06, V08, V09 et V10.**
  - Le bloc est recopié mot pour mot dans la section 2 de `travail/plan-socle/essai-socle.sql`, et
    `outils/essai_annexes.py` vérifie qu'il y est à l'identique.
  - La liste d'exclusion de V01 (`ReglesDIsolation`) prend les six tables.
  - V06 et V10 parcourent toutes les tables du schéma `public`, les six tables techniques comprises, qui y restent
    jusqu'à la fin de l'essai :
    - V06 contrôle les droits : `piliqi_app` sans `TRUNCATE`, `REFERENCES`, `TRIGGER` ni séquence, et
      `piliqi_controle` en lecture seule ;
    - V10 contrôle que chaque contrainte, index, déclencheur et politique commence par le nom de sa table.

    Leur « zéro faute » (`essai-socle.sortie.txt:1918` et `:2121`) porte donc aussi sur les six tables. Lignes de ce compte rendu : aujourd'hui `:1927` et `:2185` (corrections-2.md, point 1).
  - V08 et V09 ne sont pas changés. La section 9 de l'essai pose la forme que Laravel crée seul pour `failed_jobs` et
    prouve que les deux contrôles la refusent :
    - V08 : instant sans fuseau ; heure ou jour par défaut en base ;
    - V09 : `id` sans `GENERATED ALWAYS AS IDENTITY` ; `uuid` sans `NOT NULL DEFAULT uuidv7()`.
- **Essai T21.** Il porte sur ce que Laravel fait de ces tables : lire, écrire, modifier, vider par `DELETE`, sans
  contexte. Il vérifie aussi les refus :
  - file vide ;
  - `uuid` en double ou mal formé ;
  - `failed_at` absent ;
  - nombre de tâches négatif ;
  - verrou déjà pris ;
  - navigateur au-delà de 500 caractères ;
  - `TRUNCATE`.

  Une échéance de cache au-delà de 2038 est acceptée.
- **Preuve.**
  - Essai du socle (`PORT=55241 travail/plan-socle/lancer-essai-socle.sh`) :
    - codes à 0 ;
    - 238 lignes « OK » (213 avant), aucun « ÉCHEC », « ESSAI DU SOCLE : TOUT EST PASSÉ » (état de ce compte rendu : depuis 242, corrections-1.md, point 4, puis 247, corrections-2.md, point 1)
      (`travail/plan-socle/essai-socle.sortie.txt:2126`) ; aujourd'hui `:2190` (corrections-2.md, point 1) ;
    - « V01 à V14 : zéro faute », et chaque contrôle trouve sa faute.
  - Essai des annexes, relancé après la dernière retouche (`PORT=55287 travail/plan-socle/lancer-essai-annexes.sh`) :
    - codes à 0, 0 erreur ;
    - « tous les blocs des annexes sont passés tels quels » (`travail/plan-socle/essai-annexes.sortie.txt:387`). Aujourd'hui `:396` (corrections-2.md, point 1).
  - Aucune grappe ne reste dans `/dev/shm`.
- **Annexes régénérées** par `travail/plan-socle/outils/faire_annexes.py` :
  - annexe 1 : 33 859 caractères ; annexe 2 : 32 633 ; annexe 3 : 29 798 (limite 40 000) ;
  - l'annexe 3 porte le nouveau V01 (`travail/plan-socle/extraits/V01.sql`).
  - Retouche de l'annexe 2 : la porte des communs relevait un C20, `CompteursDesListes` déclenché par le mot
    « compteur » de la puce T21. La puce dit maintenant « nombre de tâches négatif ».
- **Hors des six tables, pour leur propriétaire.** Deux tables restent hors du bloc : `password_reset_tokens`
  (`cahier/2` : `created_at` nullable, ce que V08 relèvera) et `migrations`. Elles se règlent avec leur partie,
  acces/connexion et commun/outillage. Ce défaut n'est pas bloquant.

## N5. W30, place des documents : qui décide quoi

- **Fait.**
- **Comment.** L'effet W30 « place des documents » de `donnees/decisions-annoncees.tsv` est coupé en deux :
  - le cabinet lié relève d'une décision de l'éditeur ;
  - l'expert-comptable déclaré suit la même règle, par décision de Claude, option recommandée.

  Seule la colonne 2 est changée ; le fichier a toujours 3 colonnes sur ses 4 lignes. La même coupe est faite dans
  `travail/plan-socle/a-realigner.md:103` à `:105` (les trois parties) et `:200` à `:202` (charges).
- **Preuve.** C23 cherche le code de la décision et ses déclencheurs (colonne 3) ; le texte de l'effet ne sert qu'à
  son message (`outils/assembler.py:948`). Les points W30 manquants des trois essais restent relevés :
  `travail/plan-finitions/n3/essais-nouvel-outil.txt`.

## N6. Relecture : chercher les gardes omises

- **Fait.**
- **Comment.** `CONSIGNES.md:256`, avec « Ce que la porte ne peut pas voir se relit », dit maintenant : chaque
  relecture cherche aussi les gardes que les gestes de la partie doivent prendre (propriétaire de la société,
  fonction prise ce jour-là, lien du cabinet), car C16 ne voit qu'une garde nommée, jamais une garde omise. Chaque
  garde trouvée s'ajoute avec son étape et son test de concurrence qui la nomme.
- **Preuve.** L'outil n'est pas changé pour ce point : le différentiel de `outils/assembler.py` avec sa copie d'avant
  ne touche que les citations (N3).

## N7. La fusion écrit les sources dès la première passe

- **Fait.**
- **Comment.** Cause : à l'ajout d'un nom, `outils/fusionner_propositions.py` prenait la source déclarée seule
  (`y[6] = src or d`). La partie qui déclarait le nom ne s'ajoutait qu'à la passe suivante.
  - Correction (`outils/fusionner_propositions.py:222` et `:223`) : la partie qui déclare le nom est sa source dès
    l'ajout.
  - Ligne : `y[6] = src if d in src else (src + ' ; ' if src else '') + d`.
- **Preuve.** Les sorties sont dans `travail/plan-finitions/n7/` ; le registre réel n'est pas touché.
  - Préparation : deux copies du plan, `racine-outil-precedent/` (outil d'avant) et `racine-outil-nouveau/`. Dans
    chacune, les 29 noms que déclarent commun/tables-de-la-base et societe/charges sont ôtés du registre.
  - Fusion lancée trois fois avec `--ecrire` sur commun/tables-de-la-base, commun/securite-de-la-base et
    societe/charges, sous-ensemble sans conflit :

    | Outil | Passe 1 | Passe 2 | Passe 3 |
    |---|---|---|---|
    | d'avant | écrit 29 noms et 4 sources | écrit encore 16 sources | « 0 fichier(s) écrit(s) » |
    | nouveau | écrit 29 noms et 4 sources | « 0 fichier(s) écrit(s) : registres déjà à jour » | 0 fichier écrit |

    Sorties : `outil-*-passe-*.txt` et `registre-outil-*-passe-*.tsv`.
  - Le registre de la passe 1 du nouvel outil a les mêmes 87 noms que celui de la passe 3 de l'outil d'avant :
    - même ordre, mêmes colonnes 1 à 6 et mêmes sources, prises comme ensemble ;
    - seul l'ordre des sources change pour deux noms, `sans_casse_ni_accents` et `forme_compacte` : la partie qui
      déclare le nom vient maintenant avant celles qui l'ajoutent (`comparaison-registres.txt`).
  - La porte du découpage, lancée sur les deux copies, est à 0 problème (`decoupage-outil-*.txt`).
  - Conflits : la tâche en annonce 32, la mesure en trouve 3. La fusion à blanc du plan réel dit 3 conflits sur 5
    parties, et rien n'est écrit (`fusion-a-blanc-racine-reelle.txt`) : ce sont les trois conflits de `a-realigner.md`,
    qui attendent le réalignement. Les 32 viennent de `travail/plan-socle/essai-outils.txt:98`, fusion à blanc écrite
    le 24/12 à 02:34 sur les 3 parties d'essai seules, avant les corrections du socle : 32 conflits, dont 21 refus
    d'une table proposée par une partie qui n'en est pas propriétaire.
  - Suite des altérations de la fusion, relancée sur les outils des finitions
    (`travail/plan-finitions/mutations/essai_mutations_fusion.py`) : 12 sur 12 comme attendu, les mêmes que
    `travail/plan-socle/mutations-fusion.txt` (`mutations/mutations-fusion.txt`).
  - `travail/plan-socle/a-realigner.md:28` dit : une passe écrit les registres, la suivante dit « 0 fichier(s)
    écrit(s) ».

## Portes finales

- **Porte d'assemblage des communs**, `python3 -I outils/assembler.py commun/tables-de-la-base
  commun/securite-de-la-base` :
  - 0 problème, 0 avis ;
  - tables-de-la-base : 29 260 caractères, 104 citations ; securite-de-la-base : 20 594 ;
  - assemblées dans `parties/commun/` (`travail/plan-finitions/porte-assemblage-communs.txt`,
    `donnees/porte-assemblage.txt`).
- **Porte du découpage**, `python3 -I outils/appliquer_decoupage.py` : 151 parties, 48 fichiers communs,
  0 problème (`travail/plan-finitions/porte-decoupage.txt`, `donnees/porte-decoupage.txt`, inchangé).
