# etablissement/factures : corrections, tour 4

Réponse, point par point, au rapport du vérificateur indépendant (tour 3 de la passe de corrections). Chaque fichier de la partie a été copié avant tout changement dans `plan-parties/travail/factures-correction-2/avant/tour-4/`. Aucune règle n'est réécrite et l'affectation des lignes ne change pas.

## Défaut bloquant : deux contrôles de la nuit de cahier/2 manquaient

Constat : « Compte cité : un membre l'est de cet établissement » (`factures`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`) et « Ventes et encaissements » (`factures`) n'étaient ni repris ni portés aux écarts.

Corrigé, une seule fois, dans la garde commune et les requêtes communes :

1. Refus à l'écriture (`comptes-et-equipe.md:72`) : `garde_auteur_de_l_etablissement(colonne)` (règles communes de `factures.donnees.md`, signature demandée dans `factures.noms.tsv`, ligne 45) verrouille d'abord le compte de l'auteur `FOR KEY SHARE`, puis n'accepte que le membre affecté à cet établissement, l'administrateur qui l'a dans sa portée, le membre du cabinet affecté à cet établissement de son cabinet (`cabinets.md:25`) ou le propriétaire. Tout autre compte est refusé, dont l'expert-comptable déclaré et le compte d'une autre société. La vérification est positive : une affectation cachée vaut refus. La case « Je vends moi-même ici » reste dans `factures_garde_emission`, le seul geste qui vend. `factures_auteur` passe à `BEFORE INSERT OR UPDATE OF cree_par`, pour que l'auteur d'un brouillon ne se change pas.
2. Requête de la nuit compatible avec `comptes-et-equipe.md:77` : la requête commune datée, pour chacune des six tables qui nomment un auteur, est `SELECT t.id FROM t JOIN affectations af ON af.societe_id = t.societe_id AND af.user_id = t.a AND af.role IS NOT NULL WHERE af.etablissement_id <> t.etablissement_id AND t.created_at >= af.created_at;` (`factures.donnees.md`, requêtes communes ; renvoi dans chaque fiche de `factures.donnees-2.md`). Elle ne signale pas ce qu'un administrateur devenu membre a écrit avant son changement.
3. « Ventes et encaissements » n'est pas reprise et passe aux écarts (`factures.donnees-4.md`, « Écarts avec cahier/2 »). Elle juge des documents passés sur les rôles d'aujourd'hui, et signalerait donc à tort :
   - l'administrateur devenu membre (`:77`) ;
   - l'administrateur dont la portée a changé (`:37`) ;
   - le propriétaire qui vend (`:32`), cas que cahier/2 (`0-controle-verifier-isolation.md`, section « Ventes et encaissements ») laisse lui-même « à revoir » ;
   - l'ancien propriétaire (`:107`).
   
   Elle est remplacée par la garde à l'écriture et par la requête datée.
4. Tests écrits :
   - `factures.donnees-4.md`, éléments « Auteur » et « Concurrence » ;
   - les règles communes de `factures.donnees.md`, la liste des tests de `factures`, et les tests de chaque fiche de `factures.donnees-2.md`.
   
   Ils couvrent :
   - refusés : vendeur de A2 cité dans A (sur les six tables), vendeur de A cité dans B (autre société), administrateur de A seul dans A2, membre du cabinet sans affectation ;
   - acceptés : vendeur de A, administrateur de tous ou de A, propriétaire qui vend là où il a coché la case ;
   - administrateur devenu membre : ses anciens documents ne sont pas signalés, puis il est refusé hors de son établissement ;
   - un défaut glissé exprès est trouvé par chaque requête ;
   - concurrence avec un changement de rôle.

Preuve, essai du tour 4 (grappe neuve dans `/dev/shm`, port 55112) :

- fichiers dans `plan-parties/travail/factures-correction-2/tour-4/` : le script `essai-factures.sql` (2 299 lignes ; changements par `patch_essai_4.py`, `patch_essai_4b.py` et `patch_essai_4c.py`), la sortie `essai-factures.sortie.txt` et le lanceur `lancer.sh`. Le premier passage, avant la seconde relecture, est gardé à côté (`essai-factures.premier-passage.sql` et `.sortie.txt`) ;
- codes de sortie : `psql=0`, arrêt de la grappe 0, code de l'essai 0, effacement du dossier 0, dossier encore présent : non ;
- dernière ligne : « === Essais : tous passés === » ;
- 101 refus attendus (85 au tour 3), 144 vérifications réussies (117), 18 plans (18) ;
- motifs des refus comparés à ceux du tour 3 (`diff` des lignes « REFUS ATTENDU » triées) : chaque refus d'avant garde son motif. Quatre essais ont changé d'intitulé : « A2 vise un client de A », « B prend un vendeur de A », « B écrit une facture dans A » et « expert-comptable déclaré qui vend ». Les déclencheurs `BEFORE` passant avant les clés et la sécurité des lignes, la garde de l'auteur refuse maintenant en premier dans trois d'entre eux. Leur motif d'origine est donc essayé à part, garde ôtée dans une transaction annulée : `factures_cree_par_fk`, la sécurité des lignes, et `factures_garde_emission` (« ne vend jamais »). Pour « A2 vise un client de A », l'auteur est maintenant le vendeur de A2, et `factures_client_fk` refuse seul.

Les cas nouveaux, relevés dans la sortie :

- Refus par la garde (« ce compte n'écrit pas dans cet établissement ») :
  - vendeur de A2 cité dans A, sur `factures`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe` et `visas_detaxe` ;
  - administrateur de A seul, dans A2 ;
  - auteur d'un brouillon changé pour le vendeur de A2 ;
  - membre du cabinet sans affectation ;
  - vendeur de la société 1 dans B. Une fois la garde ôtée, ce cas est refusé par `factures_cree_par_fk`.
- Acceptés :
  - quatre brouillons : vendeur de A ; administrateur de tous, dans A puis dans A2 ; administrateur de A, dans A ;
  - propriétaire : facture dans A2 (case cochée) et preuve dans A (sans la case) ;
  - chef de mission affecté à l'établissement de son cabinet.
- Administrateur X devenu vendeur de A :
  - requête datée : 0 ;
  - contre-essai avec la requête de cahier/2 sans date : 1, une fausse alerte ;
  - X est ensuite refusé dans A2 et accepté dans A.
- Défauts glissés exprès (superutilisateur, déclencheurs et clés ôtés, transaction annulée) : chaque requête trouve son défaut.
  - la requête datée trouve 1 défaut sur chacune des six tables. L'annulation d'un vendeur dans son propre établissement donne 0 ;
  - « Visa d'un bordereau annulé » : 1 ;
  - auteur expert-comptable : 1 ;
  - « Clé de sa portée », sur une table privée de sa clé : 1.
- Concurrence, par une seconde connexion (`dblink`) :
  - le changement de rôle d'Y tient le verrou : l'écriture d'Y attend (« lock timeout »), puis est refusée après le changement ;
  - l'écriture de Z tient le verrou : le changement de rôle attend (« lock timeout »), et l'écriture n'est pas signalée la nuit ;
  - course W1 : l'affectation datée par `now()` d'une transaction ouverte avant l'écriture signale celle-ci à tort (1) ;
  - course W2 : avec `clock_timestamp()` pris après le verrou, rien n'est signalé (0).
- Course d'une annulation de bordereau commencée avant son visa (elle attend le verrou des tickets, vu dans `pg_stat_activity`) : sa date est prise après le verrou, donc elle suit le visa, et « Visa d'un bordereau annulé » ne signale rien (0). Avec `now()`, elle aurait été datée d'avant le visa, une fausse alerte. L'annulation d'un bordereau visé est permise : un avoir sur un ticket visé fait annuler son bordereau (`territoires-et-ventes-hors-de-france.md:109`).
- Contre-essai sous la sécurité des lignes : sans la politique UPDATE de `users`, le verrou de la garde ne voit pas le compte, et même le vendeur de A est refusé.
- Contrôle final sur toute la base : requête datée des six tables 0, requête du visa 0.

Ce que l'essai a ajouté aux fiches :

- le verrou `FOR KEY SHARE` demande à `piliqi_app` le droit `UPDATE` d'une colonne de `users`. Il passe aussi par la politique UPDATE de `users`, et non seulement par sa politique de lecture : l'essai pose sous sécurité des lignes forcée les squelettes `users` et `affectations`, avec une lecture par société qui montre les affectations sans établissement. C'est noté aux lignes `users` et `affectations` des tables lues (`factures.donnees-3.md`) et dans la description de la garde (`factures.donnees.md`) ;
- `annulations_bordereau_detaxe_garde` prend `created_at = clock_timestamp()` après le verrou des tickets (fiche dans `factures.donnees-2.md`) ;
- factures répétées : la règle couvre déjà l'auteur d'un modèle qui ne peut plus émettre dans l'établissement (« Modèle répété à revoir », `documents-de-vente.md:120`). Le test nomme maintenant le membre passé à un autre établissement, que la garde refuserait ;
- nouveau point 24 de la section 9 : etablissement/equipe-de-l-etablissement doit écrire l'affectation d'un changement de rôle avec un `created_at` non nul (cahier/2 le laisse nul, ce qui cacherait un défaut), pris par `clock_timestamp()` après le verrou du compte ;
- la ligne `affectations` des tables lues nomme maintenant les colonnes que lisent la garde et la requête datée.

## Points non bloquants

| Point du rapport | Suite donnée |
|---|---|
| « Clé de sa portée » et « Visa d'un bordereau annulé par l'établissement » | Repris. « Clé de sa portée » devient une requête commune aux treize tables (`factures.donnees.md`). « Visa d'un bordereau annulé » va dans la fiche d'`annulations_bordereau_detaxe` (`factures.donnees-2.md`), comme dans cahier/2. Les deux sont essayées : chaque défaut glissé est trouvé, et le résultat est 0 sur une base propre. Ils sont aussi notés dans les écarts. |
| Valeur de `type_client` sans fiche nominative | Corrigé : `particulier` pour une vente sans fiche nominative (`client_id` vide, `donnees-personnelles.md:46`). L'action l'écrit et `factures_sans_fiche_nominative` le tient (ligne `type_client` de la fiche `factures`). |
| Le filtre de l'assembleur attrape `*.corrections-N.md` | Pour l'orchestrateur, rien à faire ici. À l'assemblage de ce tour, seuls les sept fichiers de la partie sont sortis. |
| Décisions de l'éditeur en attente (le propriétaire vend par défaut ; paiement par lien Stripe au forfait à 0,20 € HT par transaction, commission montrée dans l'espace de l'éditeur ; cabinet gratuit) | Rien à faire avant le changement des règles. La section 9, point 21, les porte déjà. Effets prévus quand les règles changeront : la garde de l'auteur ne change pas (le propriétaire y passe déjà) ; le refus du propriétaire sans « Je vends moi-même ici » sortira de `factures_garde_emission` et de ses tests. |

## Autre correction trouvée en chemin

- « Je vends moi-même ici » est `etablissements.proprietaire_vend` (cahier/2, `etablissements.md:42`, table de societe/etablissements), pas une colonne d'`affectations` : cahier/2 refuse une affectation du propriétaire (`affectations.md:49`).
- Corrigé à trois endroits :
  - la section 9, point 19 ;
  - le texte de `factures_garde_emission` (`factures.donnees.md`) ;
  - les lignes `etablissements` et `affectations` des tables lues (`factures.donnees-3.md`).
- etablissement/tableau-de-bord la place aussi dans `affectations`, ce que l'orchestrateur peut aligner.
- Le squelette de l'essai suit cahier/2 : les comptes du cabinet ont le rôle `membre_cabinet`, au lieu de `membre`.

## Vérifications des étapes

- Tailles en caractères, sortie puis assemblé, avant puis après :

| Fichier | Sortie, avant | Sortie, après | Assemblé, avant | Assemblé, après |
|---|---:|---:|---:|---:|
| `factures.md` | 23 857 | 24 245 | 35 440 | 35 828 |
| `factures.ecrans.md` | 22 451 | 22 451 | 22 905 | 22 905 |
| `factures.ecrans-2.md` | 29 472 | 29 472 | 29 926 | 29 926 |
| `factures.donnees.md` | 32 814 | 34 719 | 33 194 | 35 099 |
| `factures.donnees-2.md` | 31 623 | 32 920 | 33 903 | 35 200 |
| `factures.donnees-3.md` | 31 628 | 32 373 | 33 099 | 33 844 |
| `factures.donnees-4.md` | 22 979 | 27 315 | 24 450 | 28 786 |

  Tous les fichiers restent à 36 000 au plus.
- Section 9 : 24 points, chacun commence par « Trou : » ou « Question : ».
- « ### Noms partagés » reste avant « ### Champs des écrans ».
- `factures.tables-proposees.json` est inchangé. `affectations` appartient à une autre partie, et cahier/2 lui donne déjà `created_at`. Le besoin d'une valeur non nulle passe par la section 9, point 24.
- `factures.noms.tsv` : seule la signature de `garde_auteur_de_l_etablissement` change (ligne 45). `donnees/noms-partages.tsv` n'est pas touché.
- Fiches : chacune des treize tables a une seule fiche « ### <table> », avec sa ligne « - Modèle : ».
- Relecture (`factures.relecture.md`, `.json`, F01 à F18) et `factures.corrections.md` à `-3` : les passages touchés ce tour ont été relus, et aucune correction antérieure n'est défaite.
- Assembleur (`python3 -I outils/assembler.py etablissement/factures`, lancé après la dernière modification) :
  - à l'écran : « 1 partie(s) assemblée(s) ; 47 problème(s) ; 1 avis », code de sortie 1 ;
  - les 47 problèmes sont tous « nom absent de donnees/noms-partages.tsv », chacun pour un nom demandé dans `factures.noms.tsv` (comparaison sur la copie du fichier de la porte, `tour-4/porte-assemblage.copie.txt`, qui commence comme l'écran) ;
  - l'avis : « paths du fichier remplacés par ceux du découpage ».
