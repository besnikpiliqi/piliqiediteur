# Vérification 2 des finitions : corrections de la vérification 1, pages W26, écritures

Règles au commit 84734c3d. Maquette lue au commit 9e5a6807 par `git show`, jamais dans son arbre de travail. Comptes
rendus vérifiés : `travail/plan-finitions/finitions-socle.md`, `travail/plan-finitions/pages-w26.md`,
`travail/plan-finitions/verification-1.md` et `travail/plan-finitions/corrections-1.md`. Les chemins partent du dossier
du plan (`/tmp/claude-0/s/776445562285/scratchpad/plan-parties/`). Mes essais et leurs sorties sont dans
`/tmp/claude-0/s/776445562285/scratchpad/verif-plan-finitions-2/` (ci-dessous `VERIF/`). Je n'ai rien corrigé : ce fichier
est le seul que j'écris dans le plan.

## Verdict

**Pas bon : un défaut bloquant.** La correction 4 (V01 et V09) introduit un nouveau défaut. La nouvelle vérification
« id hors bigint » de V09 refuse la forme de `notifications` que fixe `tables-de-la-base.md:58` (`id uuid` donné par
Laravel). Je l'ai essayée sur une grappe jetable : `notifications : id hors bigint`. Une fois la table créée par
commun/cloche, la vérification de chaque nuit (`app:verifier-isolation`) ne pourrait plus être à zéro sans contredire
la règle. Et `essai_annexes.py` verrouille la liste des exceptions de V09 « ni plus ni moins » sur les quatre tables de
`tables-de-la-base.md:44`.

Le reste tient :

- **Corrections 1, 2, 3, 5, 6 et 7.** Elles sont faites à leur cause, et chaque essai refait donne le résultat annoncé.
- **Le reste de la correction 4.** V01 avec `migrations` et `password_reset_tokens`, PK sur `id` seul, identité aussi pour `serial`.
- **Socle N1 à N7.** Ils tiennent encore.
- **Les 96 pages.**
  - 61 sont rangées une seule fois, dans la bonne partie.
  - 35 `index.html` sont hors, avec une raison vraie.
- **Parties d'essai.** Elles sont intactes.
- **Écritures.** Une seule écriture tombe hors des deux dossiers permis, un cache de Python, déclaré.

## Méthode

- **Instantané.** À 06:51:08, avant tout essai, j'ai pris les empreintes de tout le plan (10 610 fichiers) et de `retires/plan-finitions/` (236 fichiers). En fin de vérification, rien n'a changé dans l'un ni dans l'autre (`VERIF/instantane-*.md5`).
- **Comparaisons.**
  - Je compare à l'état d'avant les corrections : `travail/plan-finitions/corrections-1/avant/` et `verif-plan-finitions-1/racine`. Les deux sont égaux, hors les `porte-*.txt` de la vérification 1.
  - Je compare aussi aux copies de `retires/plan-finitions/`.
- **Essais sur une copie du plan** (`VERIF/racine/`), jamais sur le plan :
  - outils lancés avec `python3 -I -B` ;
  - un outil qui écrit dans le plan est copié dans `VERIF/outils-copie/`, avec son seul chemin changé ;
  - la maquette est lue à 9e5a6807 : `VERIF/maquette-9e5a6807/` est un extrait par `git archive` du cahier et des seules pages que lit la porte du découpage, 1 039 fichiers, et les pages ouvertes se lisent par `git show`.
- **Effacements, seulement dans `VERIF/`.** Mes scripts d'altération et de découpage (`VERIF/scripts/mut_decoupage.py`, `VERIF/mutations/essai_mutations.py`, `VERIF/mutations-fusion/essai_mutations_fusion.py`) effacent leurs propres copies temporaires, toutes dans `VERIF/`. Rien n'est effacé ailleurs.
- **Essai SQL.** Il tourne sur des grappes PostgreSQL 18 jetables :
  - dans `/dev/shm`, sous `postgres` par `runuser`, ports 55341 et 55342 ;
  - chaque grappe est arrêtée puis effacée, et `/dev/shm` n'en garde rien (`VERIF/essai/lancer.sh`, `*.lancer.txt`).
  - Les lanceurs du plan écrivent dans `travail/plan-socle/` : je ne les ai pas lancés.

## 1. Les sept défauts de la vérification 1

### Point 1 : fusion, source par sous-chaîne

- **Fait.**
  - `outils/fusionner_propositions.py:92` (`source_nommee`) borne l'identifiant de part et d'autre.
  - Il sert aux deux endroits fautifs (`:230`, `:247`).
- **Essai** (`VERIF/fusion/sous-chaine.txt`). Le registre porte comme sources `societe/charges-d-achat (renvoi)`, puis `xsociete/charges ; societe/charges-bis`.
  - L'ancien outil n'y ajoute pas `societe/charges`.
  - Le nouveau l'ajoute dès la passe 1. La passe 2 écrit « 0 fichier(s) écrit(s) : registres déjà à jour ».
- **Fusion en deux passes** sur une copie (commun ×2 et societe/charges, sans les 19 noms que déclarent les propriétaires) :
  - la passe 1 écrit 1 fichier ;
  - les passes 2 et 3 n'écrivent rien ;
  - le registre obtenu a les mêmes 87 noms et les mêmes colonnes 1 à 6 que le réel (`VERIF/fusion/passe-*.txt`).
- **Fusion à blanc sur une copie entière** (`VERIF/fusion/a-blanc.txt`) : 5 parties, 37 actions, 0 défaut de forme, 35 avis, 3 conflits. Ce sont les trois conflits du réalignement, et rien n'est écrit.
- **Altérations de la fusion** : 12 sur 12 (`VERIF/mutations-fusion/mutations-fusion.txt`).

### Point 2 : C11 selon les segments de code de CommonMark

- **Fait.**
  - Dans `outils/plan_commun.py` : `segments_de_code` (`:396`), `segments_par_ligne` (`:436`), `dans_un_segment` (`:479`).
  - Lu par `outils/assembler.py`, `citations()` (`:307` à `:348`).
- **Altérations de la porte** : 50 sur 50, chacune trouvée par son propre contrôle. Le départ et la fin sont à 0 problème (`VERIF/mutations/mutations-verif.txt`).
- **Mes 18 cas** (`VERIF/c11-cas.txt`, `VERIF/scripts/c11_cas.py`) : tous suivent la règle écrite.
  - Les cas : triple accent grave, cellule de tableau, éléments de liste séparés, ligne de suite, coupure par une ligne vide, accents échappés, commentaire SQL dans un bloc, deux citations sur une ligne, suites de longueurs différentes, titre.
  - Le seul « ÉCART » du fichier est une attente fausse de ma part : hors des commentaires SQL, un bloc de code n'est pas lu.
- **Porte des communs** (`assembler.py --racine` sur la copie, `VERIF/porte-communs.out`) : commun/tables-de-la-base et commun/securite-de-la-base sont à 0 problème et 0 avis.
  - Tailles : 30 501, puis les annexes à 33 859, 32 710 et 30 929, et 20 594.
  - Les 5 fichiers assemblés sont identiques aux réels.
- **Portes des trois parties d'essai sur la copie** : charges 74, factures 101, tableau de bord 68. Ce sont les nombres de `a-realigner.md:115`, identiques à `corrections-1/finale` hors la ligne d'en-tête.

### Point 3 : accents graves du découpage

- **Fait.**
  - `decoupage/etablissement.json` : 18 chaînes changées, 342 accents graves retirés, tous autour des 171 segments de citation. Aucun autre changement (`VERIF/scripts/diff_accents.py`).
  - Il ne reste aucune citation entre accents graves.
  - `autres.json` et `cabinet.json` sont inchangés. `societe.json` gagne la seule entrée `ecrans` de N17.10 (point 5).
- **Porte du découpage** (`appliquer_decoupage.py`, avec `citations_a_accents` `:70`, sur la copie ; cahier et pages lus à 9e5a6807) : code de sortie 0.
  - Comptes : 151 parties, 48 communs, 4 451 lignes de règles, 3 641 écrans, 78 hors relevé, 330 tables, 0 problème.
  - `parties.json`, les trois `.tsv` et `porte-decoupage.txt` sont identiques aux réels.
- **Altérations** (`VERIF/dec-mut/sortie.txt`) :
  - un problème chacune, attendu : citation simple, `:N` abrégé, `cahier/2/…`, double accent grave, identifiant collé (`` `f.md`:N ``) ;
  - aucun problème, attendu : sans accent, accent isolé plus tôt, segment de code sans citation ;
  - l'ancien `etablissement.json` sous la nouvelle porte donne 171 problèmes, code de sortie 1.

### Point 4 : `migrations`, `password_reset_tokens`, V01 et V09

- **Fait pour V01 et pour les deux tables.**
  - La liste de V01 est `taux_du_site` plus les 8 `tables_techniques` du découpage. `essai_annexes.py:49` le contrôle.
  - `sortie/commun/tables-de-la-base.md:110` (section 9, point 18) demande les deux formes à commun/outillage et à acces/connexion.
- **Essai du socle** (copie, grappe jetable sur le port 55341, `VERIF/essai/socle.sortie-1.txt`) :
  - 242 « OK : », 0 « ÉCHEC », 0 ERROR ;
  - « V01 à V14 : chaque contrôle trouve sa faute (muets : aucun) » et « ESSAI DU SOCLE : TOUT EST PASSÉ » ;
  - la sortie égale `travail/plan-socle/essai-socle.sortie.txt`, hors le chemin de la grappe et les durées.
- **Essai des annexes.** `essai-annexes.sql` est régénéré sur la copie (`VERIF/outils-copie/essai_annexes.py`, seul `P` changé), identique au réel. Il passe sur le port 55342 (`VERIF/essai/annexes.sortie-1.txt`) : 0 ERROR, V01 à V14 à 0 ligne, « tous les blocs des annexes sont passés tels quels ».
- **Les 14 extraits `travail/plan-socle/extraits/V*.sql`** sont mot pour mot dans l'essai et dans l'annexe 3.
- **Nouveau défaut : `notifications`** (voir « Défaut bloquant »).
  - Après l'essai, sur la même grappe, j'ai créé `notifications` dans la forme de `tables-de-la-base.md:58` et de `cahier/2/notifications.md` (`VERIF/essai/notifications.sql`) : `id uuid` en clé primaire, unicité (societe_id, id), sécurité des lignes activée et forcée.
  - `essai.controler()` filtré sur V09 rend `V09 | notifications : id hors bigint`. L'extrait V09 de l'annexe 3 rend la même ligne (`VERIF/essai/socle.sortie-2.txt`).
  - Le V09 d'avant (`corrections-1/avant/travail/plan-socle/extraits/V09.sql`) n'avait pas cette vérification.
- **Clés de `cahier/2`.** La nouvelle vérification « clé primaire hors de la seule colonne id » suit `tables-de-la-base.md:44`. Elle refuse pourtant la clé de 26 tables de `cahier/2`, qui ont une clé composée, une clé texte ou une clé sur une autre colonne que `id` (`VERIF/cahier2-sans-id-bigint.txt`, hors les quatre clés texte, `password_reset_tokens` et `notifications`).
  - Pour 25 d'entre elles, les règles priment sur le cahier. J'ai vérifié deux squelettes de l'essai, et tous deux leur donnent déjà un `id` : `autorisations_cabinet` (`essai-socle.sql:404`) et `etablissements_cabinet` (`:415`).
  - La 26e, `sessions_editeur`, est la table des sessions que Laravel écrit pour la garde `editeur` (`cahier/2/sessions_editeur.md` : « table du cadre Laravel », `id` varchar(255)). Son `id` ne peut pas devenir un `bigint`, mais `tables-de-la-base.md:44` ne la compte pas parmi les clés texte.
  - Voir le défaut non bloquant 4.

### Point 5 : boutons des pages W26, fiches, page N17.10

- **Boutons.**
  - `outils/boutons_hors_releve.py --racine` sur la copie rend un fichier identique à `donnees/boutons-hors-releve.tsv` : 258 lignes, 61 pages construites lues, 1 193 gestes, et 17 pages du site public sans page construite, nommées dans la ligne de contrôle.
  - J'en ai relu les lignes sur les pages ouvertes à 9e5a6807 : R18.1 paie 0702 Sarah V., R18.1 juridique 0641 décision, R14.1 règlement du déposant, N17.12 charge validée, X1 télécharger mes données. Exemples : « Noter le dépôt de la DSN » ouvre N18.2 dans cabinet/paie-et-dsn ; les onglets mènent aux parties du dossier ; « Ouvrir la décision » et « Ouvrir le récépissé » restent dans cabinet/juridique.
- **Fiches.**
  - `fiche_ecrans.py` sur la copie (`VERIF/fiche_ecrans.out`) rend 146 fiches et `parties-taille.tsv` identiques aux réels.
  - Comptes : 5 539 cibles déjà justes, 2 048 remplacées, 0 titre inconnu, 40 gardées sur plusieurs parties.
  - Avant et après (`VERIF/partie-cible-echantillon.txt`) : sur 13 400 boutons communs, 2 008 changent de `partie_cible` et aucun autre champ ne change. Chacun des 2 008 suit la partie unique que le découpage donne à sa cible : 0 incohérent.
  - Un tirage de 25 est relu (par exemple F17.12 contrôles vers cabinet/controles, N9 mentions légales vers site-public/mentions-legales).
  - Les 7 écrans dont le nombre de boutons change sont ceux des pages hors relevé.
- **Page N17.10, déplacée** de societe/tva vers societe/impots-et-taxes. Ouverte à 9e5a6807, avec ses jumelles et ses pages d'ouverture :
  - h1 « Impôts et taxes » ;
  - la fenêtre « Noter un dépôt » porte sur la liasse fiscale, la déclaration de résultats et les comptes déposés au greffe ;
  - la jumelle du propriétaire est dans impots-et-taxes ;
  - elle est ouverte depuis « F18.8 · Impôts et taxes (083) » et « N17.10 · Impôts et taxes · dépôt noté » ;
  - « Annuler » et « Fermer » mènent à « N17.10 · Impôts et taxes · expert-comptable déclaré ».
  - Seul le menu de gauche marque « TVA » actif, une erreur du dessin que `corrections-1.md:118` signale.
  - Le déplacement est juste. C'est la seule page déjà rangée qui bouge : une seule ligne de `donnees/ecrans-par-partie.tsv` change, la 3523. Voir le défaut non bloquant 1.

### Point 6 : origine des « 32 conflits »

- **Fait** (`finitions-socle.md:225-229`) : seul ce passage change par rapport à la copie de `retires`.
- `travail/plan-socle/essai-outils.txt:98` dit bien « 32 conflits, dont 21 refus », dans un fichier de 02:34.

### Point 7 : W30, place des documents

- **Fait.**
  - `donnees/decisions-annoncees.tsv:3` ajoute que les autres natures de `place-des-documents.md:14` ne comptent pas non plus déposées par le cabinet lié ou l'expert-comptable déclaré (décision de Claude, option recommandée).
  - Le sens est juste à 84734c3d : `place-des-documents.md:14` nomme bien « déclarations et accusés, paie, décisions des associés ».
- `travail/plan-socle/a-realigner.md:103-106` et `:200-203` disent la même chose. Seules ces lignes et `:408-414` changent dans ce fichier depuis `corrections-1/avant`.

## 2. N1 à N7 du socle, toujours tenus

- **N1.** La ligne C21 de factures est en `a-realigner.md:265-266`.
- **N2.** Les points (a), (b) et (c) du tableau de bord sont en `a-realigner.md:388-398`, et B21 et F07 en `:378-382`.
- **N3.** La forme unique fichier.md:N est en `CONSIGNES.md` et dans C11, renforcée par le point 2.
- **N4.** Les tables techniques passent l'essai T21. L'annexe 1 est égale à la section 2 de l'essai : c'est une assertion de `essai_annexes.py`, qui passe.
- **N5.** W30 : point 7.
- **N6.** La relecture des gardes est en `CONSIGNES.md:256`.
- **N7.** La fusion écrit tout en une passe (point 1, passes 2 et 3 à 0).

## 3. Pages

- **Liste.** `travail/pages-nouvelles-hors-releve.txt` compte 96 pages (`VERIF/pages-rangement.txt`).
  - 61 sont rangées chacune une seule fois, dans la même partie dans « ecrans_hors_releve » de `decoupage/autres.json` et dans `donnees/ecrans-par-partie.tsv` (état « hors relevé »). Aucune n'est nommée ailleurs dans le découpage, et chaque partie existe dans `parties.json`.
  - Répartition : cabinet/juridique 23, cabinet/paie-et-dsn 22, cabinet/conseil-et-is 11, cabinet/ventes-et-achats 2, acces/inscription 1, societe/charges 1, societe/impots-et-taxes 1.
- **Les 35 `index.html` sont hors**, avec une raison vraie : ce sont des galeries, pas des écrans.
  - Titres lus à 9e5a6807 : « Partie 18 · images », « Module 3 · images », « Partie 14 · images ».
  - Aucune ligne de `ecrans-par-partie.tsv` n'en est une.
- **Pages ouvertes** à 9e5a6807 (`VERIF/pages-ouvertes.txt`, `VERIF/scripts/ouvrir_pages.py`) : les 61 pages rangées, chacune avec deux pages sœurs de sa partie (titre, h1, onglet `filtre--actif`, élément actif du menu, fil d'Ariane).
  - Toutes concordent :
    - l'onglet actif « Conseil et IS », « Juridique » ou « Paie et DSN » rejoint la partie du même nom, sœurs comprises ;
    - R14.1 rejoint cabinet/ventes-et-achats (onglet « Ventes et achats ») ;
    - X1 rejoint acces/inscription, avec ses deux jumelles X1 ;
    - N17.10 rejoint impots-et-taxes (ci-dessus).
  - N17.12 : charge validée vue par la collaboratrice depuis le dossier 0633, onglet « Charges ». Elle va dans societe/charges, comme les 20 pages R14.2 de l'onglet « Charges » du dossier. Il n'y a pas de partie cabinet/charges.
- **Résultats des outils** :
  - porte du découpage, porte des communs, altérations de C11 (départ et fin) : 0 ;
  - `boutons_hors_releve.py` et `fiche_ecrans.py` relancés : sorties identiques ;
  - les portes des parties d'essai et les 3 conflits de la fusion attendent le réalignement, comme `a-realigner.md` le déclare.

## 4. Écritures et parties d'essai

- **Parties d'essai.** Leurs 45 fichiers passent `md5sum -c travail/plan-finitions/md5-essais-debut.txt`. Leurs fiches de `donnees/parties/` ont été refaites : l'interdit ne nomme que `sortie/`.
- **Changements dans le plan depuis 06:19** (hors `travail/plan-finitions`) : 205 fichiers.
  - Chacun a sa copie d'avant dans `retires/plan-finitions/` sous le même chemin.
  - La seule exception est `outils/boutons_hors_releve.py`, créé.
  - Rien n'est effacé.
- **Hors des deux dossiers permis.** La seule écriture des finitions est `historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc` (et son dossier), à 06:33:24. `corrections-1.md` le déclare. Voir le défaut non bloquant 2.
  - Les finitions n'ont rien écrit d'autre dans `historique/` ni dans `maquette-cliquable/`.
  - D'autres travaux changent `notes/` et la maquette pendant ce temps : la note de reprise, avec le commit de pilotage 3c2c1cb5 « Reprise : W30 lot 1, tour 5 », et l'arbre de travail de la maquette, réécrit par le travail W29. Je ne les compte pas parmi les finitions.
  - Le dépôt `/home/user/piliqiediteur` est propre, à HEAD 84734c3d.
- **Registre réel.** Il n'est pas fusionné.
- **Adresses e-mail et identifiants de modèle d'IA** (`VERIF/fichiers-a-scruter.txt` : les 205 fichiers changés, l'outil créé et les comptes rendus de `travail/plan-finitions/`).
  - Les finitions n'en introduisent aucun.
  - Deux sortes de touches existaient déjà, à l'identique avant et après :
    - les adresses fictives de la maquette (domaines `exemple.fr` et `.example`) dans 18 fiches de `donnees/parties/`, mêmes adresses et mêmes nombres que dans `retires/` ;
    - le texte recopié des règles dans `donnees/regles-par-partie.tsv`, identique octet pour octet à `corrections-1/avant`.

## Défaut bloquant

1. **V09 refuse la forme de `notifications` que fixe la règle.**
   - Fichiers :
     - `travail/plan-socle/extraits/V09.sql:9-11`, `travail/plan-socle/essai-socle.sql:2187-2189` ;
     - `sortie/commun/tables-de-la-base.donnees-3.md:328-330` ;
     - `travail/plan-socle/outils/essai_annexes.py:36-37` et `:54-56`.
   - La vérification « id hors bigint » n'excepte que `sessions`, `cache`, `cache_locks` et `job_batches`. Or `tables-de-la-base.md:58` dit : « Seule `notifications` […] garde la forme de Laravel : `id uuid` donné par Laravel, unicité (societe_id, id) ». `cahier/2/notifications.md` dit de même, et `donnees/tables-par-partie.tsv:178` range la table à commun/cloche.
   - Essai : `notifications : id hors bigint` (`VERIF/essai/socle.sortie-2.txt`).
   - Conséquence : le commun, que chaque partie recopie et que L03 porte dans `app:verifier-isolation` (point 6 du protocole : tenue à zéro), contredit une règle. Pour commun/cloche, il ne reste que trois voies :
     - désobéir à `tables-de-la-base.md:58` ;
     - voir la vérification de chaque nuit tomber ;
     - élargir V09. Or la liste de V09 est figée à quatre tables par `essai_annexes.py:55-56`, et le titre de V09 la limite aux « clés texte de Laravel », que `notifications` n'est pas.
   - Pourquoi bloquant, alors que la vérification 1 a laissé non bloquant le cas voisin de V01 (`migrations`, `password_reset_tokens`) :
     - là, `tables-de-la-base.donnees.md:402` donnait la voie, l'inscription de chaque table dans la liste « Technique » de `ReglesDIsolation`, que lit V01 ;
     - ici, une règle nomme la table et sa forme, et la correction elle-même a créé la contradiction : le V09 d'avant laissait passer cette forme ;
     - enfin, l'outil du commun refuse la seule voie qui la lèverait.
   - Correction :
     - dans V09, n'appliquer « id hors bigint » à `notifications` que si son `id` n'est pas un `uuid`, en citant tables-de-la-base.md:58 dans le titre de V09 ;
     - faire lire cette exception à `essai_annexes.py`, depuis la ligne 58 des règles, comme il lit la ligne 44 ;
     - ajouter à la section 9 de l'essai du socle `notifications` dans la forme de la règle, que V09 laisse passer, et la même table avec un `id` texte, que V09 refuse ;
     - régénérer les annexes et repasser les deux essais.

## Défauts non bloquants

1. **Une page déjà rangée a bougé** (`decoupage/societe.json`, `donnees/ecrans-par-partie.tsv:3523`).
   - `N17.10-noter-un-depot-fenetre-expert-comptable-declare` passe de societe/tva à societe/impots-et-taxes. Le critère « aucune page déjà rangée n'a bougé » n'est donc pas tenu à la lettre.
   - Le déplacement est déclaré (`corrections-1.md:110-119`), prouvé par les pages, et c'est le seul. Le menu « TVA » actif de la page est une erreur du dessin, non corrigée ici.
   - Correction : aucune dans le plan. Porter l'erreur du menu au prochain lot de dessin.
2. **Cache de Python écrit dans `historique/`** (`historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc`, 06:33:24).
   - Il est déclaré et sans effet sur les données.
   - Il ne s'efface pas ici, puisque rien ne s'efface. `boutons_hors_releve.py` pose maintenant `sys.dont_write_bytecode`.
   - Correction : le retirer avec l'accord de l'éditeur, et lancer les outils avec `-B`.
3. **Comptes rendus devenus inexacts.**
   - `finitions-socle.md:14` dit que le découpage garde son empreinte, `:105-110` que 49 identifiants restent entre accents graves, et `:161` « 238 lignes OK ».
   - `pages-w26.md:27` et `:277` disent qu'aucune page déjà rangée n'a changé de partie. Le déplacement de N17.10 les contredit, même si `corrections-1.md:149` les garde comme ce que W26 a fait.
   - `pages-w26.md:281` dit les fiches des parties d'essai inchangées.
   - `corrections-1.md` dit l'état actuel, mais ces lignes ne le renvoient pas.
   - Correction : à chacune, ajouter que c'était l'état de ce compte rendu et renvoyer aux points 3, 4 et 5 de `corrections-1.md`.
4. **Clés primaires de `cahier/2` que V09 refuse, sans liste dans le commun, et un trou de règle.**
   - 25 tables de `cahier/2` ont une clé composée, une clé texte ou une clé sur une autre colonne que `id` : `autorisations_*`, `etablissements_cabinet`, `pcg_comptes`, `taux_tva_territoires`, `traces_audit`…
   - Le nouveau V09 les refuse, à bon droit (`tables-de-la-base.md:44`), mais la section 9 du commun ne les nomme pas.
   - `sessions_editeur` est à part. C'est la table des sessions de la garde `editeur`, écrite par Laravel avec un `id` texte (`cahier/2/sessions_editeur.md`), et V09 la refuserait.
     - Elle ne peut pas changer de clé.
     - `tables-de-la-base.md:44` ne la nomme pas parmi les clés texte, et elle n'est pas non plus dans les `tables_techniques` du découpage (liste de V01).
   - Correction :
     - un point de la section 9, « clés primaires de cahier/2 à changer », qui renvoie la liste des 25 (`VERIF/cahier2-sans-id-bigint.txt`) à chaque partie propriétaire ;
     - pour `sessions_editeur`, un point « Question » à soumettre à l'éditeur : l'ajouter aux clés texte de `tables-de-la-base.md:44` et à la liste « Technique ».

## Fichiers de la vérification

Tous dans `VERIF/` :

- **Instantanés** : `instantane-plan-parties.md5`, `instantane-plan-parties-fin.md5`, `instantane-retires*.md5`, `instantane-heure.txt`, `changes-depuis-0619.txt`, `fichiers-a-scruter.txt`.
- **Essai SQL** : `essai/lancer.sh`, `essai/notifications.sql`, `essai/socle.*`, `essai/annexes.*`.
- **Portes et outils** : `porte-decoupage.out`, `porte-communs.out`, `porte-essai-*.out`, `boutons-hors-releve.out`, `fiche_ecrans.out`, `outils-copie/`.
- **Altérations** : `mutations/`, `mutations-fusion/`, `dec-mut/sortie.txt`, `c11-cas.txt`.
- **Fusion** : `fusion/`.
- **Pages** : `pages-rangement.txt`, `pages-ouvertes.txt`, `pages-ouvertes.json`, `partie-cible-echantillon.txt`.
- **Tables** : `cahier2-sans-id-bigint.txt`.
- **Scripts** : `scripts/`.
