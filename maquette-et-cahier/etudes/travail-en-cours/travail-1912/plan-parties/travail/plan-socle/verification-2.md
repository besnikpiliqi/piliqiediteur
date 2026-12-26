# Vérification 2 du socle avant les parties

Vérificateur indépendant, tour 2. Je n'ai rien corrigé. Chaque essai a tourné sur une copie, dans
`/tmp/claude-0/s/776445562285/scratchpad/verif-plan-socle-2/` (racine copiée à 04:43:40 UTC). Aucun fichier de
`plan-parties` n'a changé après cette heure ; le seul fichier que j'y écris est celui-ci.

## Verdict

**OK : aucun défaut bloquant.**

- Les outils font ce que la critique demande, y compris sur les faux cas.
- Les deux communs passent la porte à 0, chaque ligne de règle est rendue mot pour mot, et les deux essais SQL passent sans aucune ERROR.
- Le registre est réglé : un nom, une signature, un propriétaire et un lot.
- La porte du découpage est à 0.

Sept défauts non bloquants restent (section 6). Le plus utile à corriger avant le réalignement est le premier :
`a-realigner.md` oublie le C21 de factures.

## 1. CONSIGNES.md

La section D de la critique compte **17** consignes, pas 16. Elles sont toutes dans `CONSIGNES.md`, et la porte
contrôle chacune d'elles quand un code est cité :

| D | Consigne | CONSIGNES.md | Porte |
|---|---|---|---|
| 1 | Ordre de lancement | l. 34 à 39 | — |
| 2 | Format des `.noms.tsv` | l. 187 à 189 | C07 |
| 3 | Contrôle de la fusion | l. 190, 191, 200, 219 | fusion |
| 4 | Propriétaire d'une action d'écriture | l. 116 | C15 |
| 5 | Registre des tables proposées | l. 202 | fusion |
| 6 | Registre des index demandés | l. 208 | C25, fusion |
| 7 | Colonnes lues | l. 114 | C26 |
| 8 | Commit des règles | l. 57 à 59 | C10, C13 |
| 9 | Citations | l. 61 à 66 | C11, C12 |
| 10 | Section 8 | l. 146 à 149 | C18 |
| 11 | Étapes d'un geste qui écrit | l. 107 | C16 |
| 12 | Droits | l. 158 à 182 | C19, C22 |
| 13 | Section 9 | l. 151 à 155 | C21, C23 |
| 14 | Plan des annexes, fixé | l. 68 à 79 | C04, C14, C27 |
| 15 | Essais SQL | l. 212 à 215 | — |
| 16 | Outils | l. 70, 219, 220 | — |
| 17 | Contrats communs | l. 193 à 196 | C20 |

Les consignes sont claires. Je n'ai trouvé qu'une contradiction, et elle n'est pas bloquante. Elle oppose la l. 63 au
commun, qui sert de modèle (défaut N3).

## 2. Outils essayés sur la copie, avec des faux cas

### Porte d'assemblage (`assembler.py --racine <copie> --porte-seule`)

| Essai | Résultat |
|---|---|
| Section 9 : point sans « Option (a) », sans règle citée, de sorte inconnue | C21 trouvé ×3 |
| Citation d'une ligne vide, au-delà de la fin, dans un commentaire SQL d'une annexe | C12 trouvé ×3 |
| Plage `:120-125`, `:120 à :125`, `(:125)`, fichier de thème sans ligne | C11 trouvé ×4 |
| « Je facture moi-même ici » dans une annexe, « Je vends moi-même ici » dans charges | C22 trouvé ×2 |
| « Paiement par lien » et cabinet gratuit nommés sans point « Décision annoncée » | C23 trouvé ×2 |
| Lot d'un nom pris différent du registre ; nom pris sans sa ligne de lot | C18 trouvé ×2 |
| Nom absent du registre ; partie fausse d'un nom pris | C07 trouvé ×2 |
| Rôle `P+` ; tableau « Compte × bloc » | C19 trouvé ×2 |
| Annexe au-dessus de 34 500 caractères | C04 trouvé |
| Section 7 absente ; commit inconnu ; commit ancien | C09, C10, C13 trouvés |
| Dans charges, nom de L35 dit « déjà là » | C18 trouvé |
| Faux positifs : nom de L90 dit « déjà là » (L90 vient avant L34 au § 3.1) ; « Règles communes » dans le commun | rien, comme attendu |

Ce premier jeu donne **27 cas conformes sur 28**. Le cas manqué est un C15, et la faute venait de mon essai : j'avais
ajouté la ligne dans la liste à puces de charges, que la porte ne lit pas comme le tableau « Tables écrites » et
qu'elle signale déjà en C14.

J'ai refait ces cas avec le tableau fixé. Ils passent **5 sur 5** :

- partie propriétaire fausse (C15) ;
- action d'une autre partie que la table (C15) ;
- table retirée du découpage (C15) ;
- action sans étape numérotée (C16) ;
- table « Cabinet » écrite hors du cabinet (C17).

D'autres cas passent **4 sur 4** :

- fiche absente (C06) ;
- fiche écrite deux fois (C06) ;
- colonne lue inventée sur `factures` (C26) ;
- index nouveau sans EXPLAIN (C28 : 49 index manquants avant, 50 après).

Ce qu'a donné l'assembleur sans argument :

- il passe sans rien dire les `.corrections-N.md` et les `.relecture.*`, et ne signale par un AVIS que les autres fichiers
  pointés ;
- il écrit la porte de chaque partie dans `donnees/porte-<espace>-<nom>.txt` (5 fichiers), en plus de
  `porte-assemblage.txt` ;
- il compte factures 100, tableau de bord 67, charges 73 et les deux communs 0, les chiffres que donne `a-realigner.md:110`.

`--citations-en-blocs` réécrit les citations, et liste en AVIS les 23 qu'il ne peut pas réécrire, faute du
`.regles.json` des parties qui ne sont pas encore écrites.

### Fusion (`fusionner_propositions.py --racine <copie>`)

À blanc : code 1, 5 parties, 37 actions, 0 défaut de forme, 35 avis et 3 conflits. C'est l'état de
`fusion-a-blanc-2.txt`.

Faux cas, **9 sur 9** trouvés :

- nom absent du registre avec deux signatures, aucune fixée ;
- nom fixé par son propriétaire et appelé autrement ailleurs ;
- deux propriétaires ;
- signature fixée au registre différente de celle du propriétaire ;
- table proposée par une partie qui n'en est pas propriétaire ;
- table du découpage proposée par une autre partie ;
- index demandé avec ses colonnes inversées (« différent ») ;
- index demandé absent de la fiche ;
- extrait absent de la règle citée.

`--ecrire` avec des conflits : rien n'est écrit, `donnees/` et `decoupage/` restent identiques (même empreinte) et
aucune copie n'est faite.

`--ecrire` sans conflit, sur le commun et charges :

- **Nom ajouté.**
  - La 1re passe écrit le registre, puis la 2e y ajoute la source.
  - La 3e dit « 0 fichier écrit ».
  - Il faut donc trois passes, comme le dit `a-realigner.md`.
- **Table proposée par son propriétaire.**
  - Elle entre dans `tables-proposees.tsv`, dans la liste de `decoupage/societe.json`, dans `autres.json` et dans
    `cles-des-parties.tsv`.
  - La passe suivante dit « 0 fichier écrit ».
- **Copies et découpage.**
  - Les copies numérotées vont dans `<racine>/retires-fusion/`, jamais dans le vrai dossier des retraits.
  - La porte du découpage reste à 0.

J'ai ensuite remis la copie dans son état de départ ; les 3 mêmes conflits y reviennent.

### Porte du découpage (`appliquer_decoupage.py <copie>`)

Au départ : 151 parties, 48 communs, 4 451 lignes, 3 580 écrans, 330 tables, **0 problème**.

Faux cas :

- une table donnée à deux parties : 2 problèmes ;
- une table sans place : 3 problèmes ;
- un lot inconnu : 1 problème.

Une fois la copie remise, la porte revient à 0, et `parties.json` et les trois `.tsv` sont identiques à l'original.

## 3. `sortie/commun/tables-de-la-base*` et `securite-de-la-base`

- **Fidélité des règles.** 89 + 93 = 182 identifiants, égaux à `regles-par-partie.tsv`, sans manque ni surplus.
  Chaque ligne se retrouve mot pour mot, dans l'ordre, au commit `84734c3d`, et la section 2 ne contient aucune
  ligne qui ne soit pas une règle. Seule l'introduction de `tables-de-la-base.md:10` est hors des communs, ce qui est voulu.
- **Citations.** Les 58 citations distinctes existent, ne sont pas vides et vont au sujet.
- **Conventions.** J'ai comparé les communs, au commit `84734c3d`, à `tables-de-la-base.md`, `securite-du-code.md`,
  `isolation-et-lectures.md`, `isolation-cabinets.md` et au protocole 2. Je n'y ai trouvé aucune convention contraire :
  - Clés composées vers (etablissement_id, …) et (societe_id, …) : V07 et V13.
  - Sécurité des lignes activée et forcée, politiques par niveau : V01 et V02.
  - Huit réglages `piliqi.*` sous `NULLIF` : V03.
  - Rôles : V04.
  - `PUBLIC` sans EXECUTE, `acldefault` compris : V05. La seule exception, pour le propriétaire, est celle de `pg_trgm` et `btree_gin` (V11).
  - Une ligne se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md:22`). Le uuid est unique dans
    l'établissement ou la société ; `UNIQUE (uuid)` seul ne vaut que pour une table sans société.
  - Une table lue par un lien secret avant tout contexte a un index `<t>_uuid_idx` sans unicité, et le secret n'a aucune
    unicité (`isolation-et-lectures.md:98`, `tables-de-la-base.donnees.md:175`).
  - Les unicités voulues dans tout le logiciel (`isolation-et-lectures.md:91` et `:96`) ne sont pas détaillées dans les
    communs, qui les laissent aux parties de leurs tables : le commun se tait, sans rien contredire.
  - Rien dans `securite-du-code.md` ne touche aux conventions des tables (connexion chiffrée, session chiffrée,
    compartiments) ; les communs ne le contredisent pas.
- **Gardes.** `garde_auteur_de_l_etablissement` (L04) suit `cahier/2/affectations.md` : `etablissement_id`
  vide veut dire « tous les établissements », et seulement pour un administrateur. Elle suit aussi `comptes-et-equipe.md:37`.
  Un changement d'affectation prend d'abord `FOR UPDATE` sur le compte (`tables-de-la-base.donnees-2.md:370`), en face
  du `FOR SHARE` de la garde. `garde_auteur_avec_expert_comptable` (L50) suit `comptes-et-equipe.md:58`,
  `cabinets.md:61` et `charges-et-tva.md:19`.
- **Contrôle de chaque nuit.** Chaque point exigé par `tables-de-la-base.md`, de la l. 149 à la l. 152, a son V :
  - sécurité des lignes activée et forcée, avec ses politiques, aucune sans `FOR` : V01 et V02 ;
  - rôles : V04 ;
  - `PUBLIC` sans droit d'exécuter : V05.
- **Essai du socle.** Grappe PostgreSQL 18 jetable dans `/dev/shm`, port 55291, effacée à la fin.
  - initdb, démarrage, psql et arrêt sortent tous en 0.
  - Aucune ERROR, ni dans le journal du serveur ni dans la sortie, et aucun nom tronqué.
  - 217 lignes OK, 0 ÉCHEC, et l'essai finit par « ESSAI DU SOCLE : TOUT EST PASSÉ ».
  - V01 à V14 trouvent chacun leur faute (« muets : aucun »).
- **Essai des annexes.** Grappe jetable, port 55292, effacée à la fin.
  - `essai-annexes.sql` régénéré depuis les annexes actuelles est identique à celui du dossier.
  - Aucune ERROR.
  - V01 à V14 rendent chacun 0 ligne.

## 4. Registre et `a-realigner.md`

- **`noms-partages.tsv`.**
  - 87 lignes de 7 colonnes, en-tête exact, chaque nom une seule fois.
  - Un seul propriétaire et un lot pour chaque nom : 46 « fixé », 41 « demandé », aucun « à confirmer » ni « conflit ».
- **Points réglés.**
  - A2 : `GenererLesEcritures` à societe/ecritures, L37 ; `GenererEcriture` a disparu.
  - A3 : un seul contrat, `TvaDeLaPeriode`, à societe/tva, L35.
  - B1 : `EnregistrerJeton` L08, `InscrireAuJournal` L05, `TableDeTotaux` et `RegistreDesTotaux` L91 fixés,
    `GardeDesFonctions` L90, `factures_chercher_par_nom` L21.
  - B3 : `factures_client_ouvertes_idx` est conforme ; `etats_preuve_facture` est proposée par factures.
  - B4 : `attestations_assurance` (Société) et `attestations_assurance_etablissements` (Établissement) sont demandées à societe/identite.
  - B5 : l'unicité de `totaux_ventes_taux_jour` sur 8 colonnes est conforme.
  - B8 : `verrouiller_lien_du_cabinet` a sa signature et son `RETURNS TABLE`, en L48.
- **`.noms.tsv` comparés au registre.**
  - Aucun écart pour le commun (19 noms), le tableau de bord (27) ni charges (14).
  - Factures (48 noms) a un écart : l'ancienne signature de `garde_auteur_de_l_etablissement`, conflit connu.
  - Les 3 conflits de la fusion viennent tous du réalignement de factures, et `a-realigner.md` les liste.
- **Porte du découpage** : 0.
- **`a-realigner.md`.**
  - Il couvre, pour chaque partie, les codes de sa porte actuelle, sauf le C21 de factures (N1). C03 n'est qu'un avis
    que l'assembleur corrige lui-même.
  - Il couvre aussi ce que la porte ne voit pas :
    - A5 : la caisse du propriétaire, et P+ et P− ;
    - A6 et W29 : `verrouiller_proprietaire_de_la_societe`, en étape 0 avec son test de concurrence ;
    - B6, B7, B9 et B11 ;
    - les trois effets de W30 ;
    - les restes de la critique C pour charges et factures.
  - Il lui manque ce que disent N1 et N2.

## 5. Ce que la vérification 1 demandait

Ce que j'ai essayé moi-même :

- L'annexe SQL extraite (`extraire_sql.py`) est identique une fois régénérée, et elle passe sans erreur (B1).
- La fusion signale une signature du registre différente de celle du propriétaire (B2, mon essai 4 de la fusion).
- Le script d'installation crée `pg_trgm` et `btree_gin` et leur retire EXECUTE. V05 et V11 trouvent leur faute et
  elles seules (B4, essai du socle).
- La seconde garde, `garde_auteur_avec_expert_comptable` (L50), est essayée par T19 : l'expert-comptable hors de sa
  déclaration est refusé, une charge de « Toute la société » est acceptée (B5).
- V02 refuse `USING (true)` sous un autre nom que `<t>_fn_recherche_lecture` (N6, essai du socle).
- C11 refuse un fichier inconnu et un fichier du cahier sans `cahier/2/` (N1) : la porte de factures le relève sur
  `etablissements.md:42`.
- La porte des deux communs est à 0, section 9 comprise (N5 : 16 points).

Ce que j'ai lu sans l'essayer :

- `a-realigner.md`, mis à jour pour B3, sauf les défauts N1 et N2 de la section 6.
- La plage dans les commentaires SQL (N2).
- `users.statut` relu sous le verrou (N3).
- Le partage en `commun/securite-de-la-base` (N4).
- Les formes des clés (N7), la portée « Société et établissement » (N8), les trois effets de W30 (N9), les lots (N10)
  et l'ordre de lancement (N11).

## 6. Défauts non bloquants

- **N1. `a-realigner.md`, factures : le C21 est oublié.** La porte de factures relève 3 problèmes C21 :
  - les 24 points de la section 9 sont sans règle citée ;
  - les 24 sont sans « Recommandation : » ;
  - 21 sont sans « Option (a) ».

  La section « Écarts de la porte (97) » de factures ne les nomme pas, alors que charges (`a-realigner.md:163`) et le
  tableau de bord (`:348`) ont leur ligne C21. La porte les rendra de toute façon au réalignement, donc rien n'est perdu.
  Correction : ajouter « C21 (3) : section 9, 24 points sans règle citée, sans « Recommandation : », 21 sans option (a) »
  aux écarts de factures.
- **N2. `a-realigner.md:371` et `:378`, tableau de bord.**
  - La l. 371 parle d'« une » lecture sans plan. `travail/tableau-de-bord-verif-2/verification.md` en compte
    deux (79 sur 81, `verification.md:102`) : B21, qui ne montre que ses lignes, et F07, « non essayé ».
  - La l. 378 renvoie aux « trois points non bloquants » sans les nommer. Le point (a) de cette vérification
    (`verification.md:96`) n'est écrit nulle part : B02, B07 et G02 lisent deux index de la fiche `factures`, mais `donnees-2.md:63` les range sous « unicités »
    et `donnees.md:58` et `:59` ne donnent que la clé unique.
  - Pour le point (c), seul le JSON a été corrigé (l. 321) : `essai.sql` crée encore un squelette `dossiers`, contre D15.

  Correction : nommer les trois points et y renvoyer.
- **N3. `CONSIGNES.md:63` contre le commun.** La consigne veut l'identifiant `fichier.md:N` « entre accents graves ».
  Or aucune des 66 lignes de citations des communs n'en porte, et C11 comme `--citations-en-blocs` acceptent les deux
  formes : un agent qui prend le commun pour modèle ne suivra pas la consigne.
  Correction : retirer « entre accents graves » de la l. 63, ou l'exiger en C11 et mettre les accents graves dans le commun.
- **N4. Tables techniques sans forme écrite dans le commun.** V06, V08, V09 et V10 s'appliquent à toutes les tables
  de `public`, et l'essai n'a aucune table technique. Les migrations de Laravel par défaut échoueraient :
  - V08 refuse `failed_jobs.failed_at` en `timestamp ... useCurrent()` ;
  - V09 refuse `failed_jobs.uuid` en `string`, sans type `uuid` ni `DEFAULT uuidv7()`.

  La CI de L01 et L02 le verrait, mais tard.
  Correction : écrire dans l'annexe 1 la forme de `jobs`, `failed_jobs`, `sessions`, `cache`, `cache_locks` et
  `job_batches` (`tables-de-la-base.md:32` et `:44`). Pour `failed_jobs`, `uuid uuid NOT NULL DEFAULT uuidv7()` unique
  et `failed_at timestamptz(0) NOT NULL` sans défaut. Sinon, faire lire à V08 et V09 la liste Technique de
  `ReglesDIsolation`, comme V01. Dans les deux cas, ajouter `failed_jobs` à l'essai.
- **N5. `donnees/decisions-annoncees.tsv`, effet « place des documents ».** Il range l'expert-comptable déclaré dans la
  décision. La proposition W30 l'écrit pourtant « décision de Claude, option recommandée » ; seul le cabinet lié est une
  décision de l'éditeur. Correction : séparer les deux dans l'effet annoncé.
- **N6. C16 ne voit pas une garde que la partie omet.** C'est une limite connue : `CONSIGNES.md:256` s'en remet à la
  relecture, et `a-realigner.md` nomme la garde du propriétaire pour factures. Rien à corriger dans l'outil ; la
  relecture de chaque partie doit le chercher.
- **N7. Fusion : il faut deux à trois passes de `--ecrire` pour converger.** La 2e passe ajoute encore des sources.
  `a-realigner.md` le documente, et le résultat est juste. Correction possible : écrire les sources dès la première
  passe.

Hors défaut : le contrôle de chaque nuit ne vérifie pas qu'une unicité porte sa colonne de portée (protocole 2), et la
règle ne le lui demande pas. Ce sont les tests de chaque table qui en ont la charge.

## 7. Fichiers de cette vérification

Tous sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-plan-socle-2/` :

- `racine/` : la copie de travail, remise en état ;
- `scripts/` : `verif_regles.py`, `citations_commun.py`, `mut_porte.py`, `mut_porte2.py`, `mut_porte3.py`, `mut_fusion.py`, `lancer.sh`, `essai_annexes.py` ;
- `mut-porte.txt`, `mut-fusion.txt` ;
- `fusion-a-blanc.txt`, `fusion-ecrire-b1.txt` à `b3`, `fusion-ecrire-c1.txt` à `c3`, `fusion-remise.txt` ;
- `essai-retires-fusion/`, les copies faites par `--ecrire` ;
- `essai/` : SQL, sorties et journaux des deux grappes ;
- `porte-decoupage.out`, `decoupage-apres-ecrire.txt`, `tout.txt`, `blocs.txt`, `citations-commun.txt`.
