# Corrections de la vérification 1 des finitions

Source : `travail/plan-finitions/verification-1.md` : aucun défaut bloquant, sept défauts non bloquants. Les sept sont corrigés à leur cause. Seule une partie du point 5 est laissée, avec ses preuves : les 17 pages du site public, qui n'ont aucune page construite.

Chemins relatifs à `/tmp/claude-0/s/776445562285/scratchpad/plan-parties`. Preuves : `travail/plan-finitions/corrections-1/`, appelé `C1/` plus bas.

## Avant de commencer

- État de départ copié dans `C1/avant/` : outils, découpage, données, CONSIGNES.md, communs et fichiers du socle. Toutes les comparaisons « avant » se font contre cette copie.
- Chaque fichier existant que j'ai modifié a été copié dans `../retires/plan-finitions/` sous le même chemin relatif, sauf s'il y était déjà. Le script `C1/outils/garder.sh` a fait ces copies.
  - `donnees/boutons-hors-releve.tsv` y a aussi été copié. C'est un fichier que j'ai créé ; sa copie est celle de ma première version.
- Rien n'a été effacé, et rien n'a été écrit dans le dépôt, la maquette ou les notes. Aucun test de PILIQI n'a été lancé.
- Les trois parties d'essai n'ont pas bougé : les 45 fichiers de `sortie/` notés dans `C1/md5-essais-debut.txt` ont les mêmes empreintes à la fin (`md5sum -c`).
- Le registre réel n'a pas été fusionné : la fusion à blanc finale n'écrit rien.

## 1. La fusion reconnaissait une source par sous-chaîne — fait

- **Cause.** `outils/fusionner_propositions.py` testait `partie in source`, ancienne ligne 223/240. Ainsi « etablissement/avoirs » était pris pour déjà présent dans « etablissement/avoirs-fournisseur ».
- **Correction.** Nouvelle fonction `source_nommee(partie, source)`, ligne 92. Elle reconnaît le nom de la partie seulement s'il est entier : il ne doit être ni précédé ni suivi d'une lettre, d'un chiffre, de « _ », « / » ou « - ». Elle sert aux lignes 230 et 247.
- **Preuves.**
  - `C1/fusion/essai_sources.py` lance trois cas sur l'outil d'avant et sur le nouveau : sous-chaîne, préfixe et suffixe (`C1/fusion/sources.txt`).
    - L'outil d'avant perd la source « etablissement/avoirs » de nom_essai_b.
    - Le nouveau l'ajoute, et sa deuxième passe écrit 0 fichier.
    - La relance finale donne le même résultat (`C1/finale/sources.txt`).
  - `--ecrire-dans` sur le plan réel donne des registres et des actions identiques avec l'outil d'avant et le nouveau (`C1/fusion/ecrire-dans-avant*`, `ecrire-dans-nouveau*`). Les deux sortent en 1 à cause des 3 conflits connus, et rien n'est écrit dans `donnees/`.
  - Les altérations de la fusion sont relancées sur une copie (`C1/mutations-fusion/`) : 12 sur 12, comme attendu.

## 2. C11 détectait les accents graves par parité — fait

- **Cause.** `outils/assembler.py` testait `l[:m.start()].count('`') % 2 == 1`. Ce test ne voit pas une citation dans un double accent grave ni dans un segment qui continue à la ligne suivante. Il signale à tort une citation qui suit un accent grave isolé.
- **Correction.**
  - Dans `outils/plan_commun.py` :
    - `segments_de_code`, ligne 396, lit les segments de code comme CommonMark : une suite d'accents graves se ferme par une suite de même longueur, et une suite sans fermeture reste du texte ;
    - `segments_par_ligne`, ligne 436, découpe le texte en blocs (ligne vide, clôture ```, titre, liste, tableau, `<!--`, `---`), pour qu'un segment puisse continuer à la ligne suivante dans un même bloc ;
    - `dans_un_segment`, ligne 479.
  - `outils/assembler.py` (`citations()`, lignes 307 à 348) teste `accents=pc.dans_un_segment(segs, m.start())`, plus l'accent grave collé de part et d'autre de la citation. Dans un bloc de code, chaque ligne est lue seule, après la coupe des commentaires SQL.
- **Preuves.**
  - Les portes de l'outil d'avant et du nouveau, lancées sur des copies (`C1/c11/porte-avant-*`, `porte-nouveau-*`), donnent :
    - pour commun/tables-de-la-base et commun/securite-de-la-base, 0 problème avec les deux ;
    - pour charges, factures et tableau-de-bord, les mêmes problèmes ligne pour ligne.
  - Altérations de C11 (`C1/mutations/essai_mutations.py`) : quatre cas sont ajoutés (double accent grave, accent grave isolé collé, segment qui continue à la ligne suivante, accent grave isolé plus tôt dans la ligne).
    - Nouvel outil : 50 sur 50 (`mutations-nouveau.txt`). La relance finale `mutations-final.txt` donne le même relevé.
    - Outil d'avant : 47 sur 50 (`mutations-avant.txt`). Il manque le double accent grave et le segment sur deux lignes, et il signale à tort l'accent grave isolé.

## 3. Citations entre accents graves dans le découpage — fait

- **Cause.** `decoupage/etablissement.json` contenait 49 identifiants `fichier.md:N` et 122 lignes abrégées `:N` entre accents graves, dans 18 chaînes. `donnees/parties.json` les recopiait, et la porte du découpage ne les regardait pas.
- **Correction.**
  - `C1/decoupage/oter_accents_des_citations.py` ôte les accents graves des seuls segments dont tout le contenu est une citation (`[cahier/2/]fichier.md:N` ou `:N`). Il vérifie que le JSON se relit à l'identique (indentation 1, fin de ligne).
    - Dans `decoupage/etablissement.json`, 342 accents graves sont ôtés dans 18 chaînes, et rien d'autre ne change.
    - Les autres fichiers du découpage n'en avaient pas.
  - `outils/appliquer_decoupage.py` gagne `citations_a_accents`, ligne 70. La porte refuse désormais toute citation entre accents graves dans `decoupage/*.json`. L'en-tête de l'outil explique pourquoi les autres formes de C11 restent permises dans le découpage : ce sont des notes de travail, et la porte des parties les refuse quand elles sont recopiées.
- **Preuves** (`C1/decoupage/porte/`) :
  - avec l'ancien découpage, la nouvelle porte trouve 171 problèmes et sort en 1 ;
  - avec le nouveau, 0 problème ;
  - `regles-par-partie.tsv`, `ecrans-par-partie.tsv`, `tables-par-partie.tsv` et `porte-decoupage.txt` sont identiques à ceux d'avant ;
  - `parties.json` ne diffère que par les 342 accents graves.

## 4. Formes de `migrations` et `password_reset_tokens` ; V09 ne voyait qu'un id bigint — fait

- **Cause.** V01 n'exceptait que six tables techniques, et V09 ne refusait que l'id bigint sans identité. Les deux tables que Laravel crée seul passaient donc inaperçues :
  - `migrations` (id serial) ;
  - `password_reset_tokens` (clé primaire sur email, created_at sans fuseau et nul).
- **Correction** dans `travail/plan-socle/essai-socle.sql`, source des extraits :
  - V01 excepte aussi `migrations` et `password_reset_tokens`.
  - V09 dit « clé primaire sur id seul, en bigint GENERATED ALWAYS AS IDENTITY (hors les clés texte de Laravel, liste de ReglesDIsolation) … ». Il refuse :
    - une clé primaire qui n'est pas la seule colonne id ;
    - un id qui n'est pas bigint (état de ce compte rendu : depuis, `notifications` garde son `id uuid` et V09 refuse chez elle tout autre type, tables-de-la-base.md:58, corrections-2.md, point 1) ;
    - un id entier (smallint, integer ou bigint) sans identité.
  - Les quatre tables à clé texte de tables-de-la-base.md:44 sont hors de V09 : `sessions`, `cache`, `cache_locks` et `job_batches`.
  - La section 9 crée les deux tables sous leur forme de Laravel et ajoute 4 vérifications, ancrées sur des lignes entières du détail :
    - V01 excepte les deux tables ;
    - V08 trouve `password_reset_tokens.created_at` sans fuseau et nul ;
    - V09 trouve l'id de `migrations` et la clé primaire de `password_reset_tokens` ;
    - V09 ne signale aucune des quatre tables à clé texte.
  - Fichiers régénérés : `extraire_sql.py` (seuls V01.sql et V09.sql changent) et `faire_annexes.py`.
    - Les annexes 2 et 3 nomment les deux tables. L'annexe 2 fait 32 710 caractères, l'annexe 3 en fait 30 929. État de ce compte rendu : depuis 32 868 et 31 390 (corrections-2.md, point 1).
    - Le compte des vérifications passe de 238 à 242, dans `sortie/commun/tables-de-la-base.donnees.md:8`. État de ce compte rendu : depuis 247 (corrections-2.md, point 1).
  - `essai_annexes.py` vérifie trois choses :
    - la liste de V01 égale `taux_du_site` plus les `tables_techniques` du découpage ;
    - la liste à clé texte de V09 égale celle de tables-de-la-base.md:44, lue au commit de la partie ;
    - cette liste paraît deux fois (état de ce compte rendu : depuis, la seconde porte aussi `notifications`, et l'outil lit aussi tables-de-la-base.md:58 : corrections-2.md, point 1).
    Ses essais négatifs échouent comme il faut (`C1/essai-annexes-negatif/`).
  - `sortie/commun/tables-de-la-base.md`, section 9, point 18 : trou « formes de `migrations` et `password_reset_tokens` ». La recommandation dit que commun/outillage écrit la forme de `migrations` et acces/connexion celle de `password_reset_tokens`. L'option (a) est appliquée en attendant.
- **Preuves.**
  - Essai du socle sur une grappe PostgreSQL 18 jetable (/dev/shm, port 55321) : « TOUT EST PASSÉ ». Il compte 242 « OK : » et aucun ÉCHEC, soit exactement 4 OK de plus que `C1/avant` (`C1/lancer-essai-socle.txt`). État de ce compte rendu : depuis 247 (corrections-2.md, point 1).
  - Essai des annexes (port 55322) : V01 à V14 trouvent 0 ligne, et il n'y a aucune erreur dans le journal du serveur (`C1/lancer-essai-annexes.txt`).
  - Les deux grappes ont été arrêtées et effacées. `/dev/shm` ne garde que les dossiers qui y étaient avant moi.
  - Porte des communs, relancée à la fin : 0 problème, 0 avis, sortie identique au premier passage (`C1/finale/porte-communs.txt`).

## 5. Fiches non refaites, boutons des pages W26, page N17.10 — fait, sauf les pages du site public (écartées)

- **Cause.** `outils/fiche_ecrans.py` ne lisait que `historique/parties/boutons-par-ecran.tsv`, relevé daté du 21/12 et antérieur à W26. L'outil qui l'a écrit, `historique/parties/outils/boutons.py`, réécrit l'historique : il ne peut pas se relancer sur place. Par ailleurs, la partie de la cible de chaque bouton y est celle de l'ancien découpage.
- **Nouvel outil `outils/boutons_hors_releve.py`.**
  - Il reprend la lecture (classe `Lecteur`) et le classement de `boutons.py`, recopiés et non importés. Il lit les pages « hors relevé » de `donnees/ecrans-par-partie.tsv` dans les pages construites de la maquette cliquable (`sources.json`, `inventaire.json`). Les parties de l'écran et de la cible sont celles du découpage du moment.
  - Il écrit `donnees/boutons-hors-releve.tsv`, avec les mêmes colonnes et une ligne de contrôle : 78 pages hors relevé, 61 pages construites lues, 258 lignes, 17 pages sans page construite.
  - Il fixe `sys.dont_write_bytecode` avant d'importer `base_ecrans`, et n'écrit jamais dans `historique/`.
  - Son option `--essai-releve FICHIER` classe de même les pages du relevé, sans rien écrire dans le plan.
- **Validation de l'outil** (`C1/boutons/`).
  - Une copie non modifiée de `boutons.py` a été lancée dans `C1/boutons/historique-copie/`. Le nouvel outil a tourné sur la même partition (`racine-partition-historique/`) et sur les mêmes 3 477 pages. 15 630 lignes sont identiques.
  - Les 367 lignes propres à `boutons.py` se répartissent ainsi :
    - 337 mènent à une page hors relevé, que `boutons.py` classe en « ? » ;
    - 30 ne diffèrent que par la ligne gardée parmi des doublons. `boutons.py` donne la partie « ? » aux cibles hors relevé, qui ont donc leur propre clé de doublon. Le nouvel outil leur donne leur vrai code et leur vraie partie : elles prennent la clé en premier, et la ligne suivante qui a la même clé n'est pas gardée. Vérifié pour les 30 : la ligne gardée à leur place a toujours pour cible une page hors relevé.
  - Les 189 lignes propres au nouvel outil ont toutes pour cible une page hors relevé.
- **`outils/fiche_ecrans.py`.**
  - Il lit aussi `donnees/boutons-hors-releve.tsv`, et s'arrête si ce fichier manque.
  - Il relit la partie de chaque cible dans le découpage du moment : la cible « code · titre » désigne des pages, et leur partie d'aujourd'hui remplace celle du relevé. Une cible inconnue, ou qui désigne plusieurs parties, garde sa valeur et l'outil la compte.
  - Comptes de la passe complète : 5 539 cibles déjà justes, 2 048 remplacées, 0 titre inconnu, 40 gardées sur plusieurs parties. Ces 40 tiennent en trois titres : « E10.3 · TVA », « E12.6 · L’occasion dans les autres écrans » et « N7.3 · Aperçu de l’e-mail ».
  - Contrôle : aucune `partie_cible` des 146 fiches ne nomme une partie absente de `donnees/parties.json`, et aucune ne vaut « ? ».
- **Page N17.10 de l'expert-comptable déclaré : déplacée dans societe/impots-et-taxes.**
  - Je l'ai déplacée par une entrée `ecrans` de `decoupage/societe.json`. Seule la ligne de cette page change dans `donnees/ecrans-par-partie.tsv`. Seuls les `_ecrans` de tva (59 → 58) et d'impots-et-taxes (14 → 15) changent dans `parties.json`.
  - Preuves pour ce déplacement :
    - le h1 de la page est « Impôts et taxes », et son contenu est « Impôt sur les sociétés 2027 » et « Échéances fiscales » ;
    - la fenêtre jumelle du propriétaire est dans impots-et-taxes, avec le menu « Impôts et taxes » actif ;
    - les deux pages qui ouvrent la fenêtre (relevé, lignes 13752 et 13755) sont des pages « Impôts et taxes » ;
    - « Annuler » et « Fermer » de la fenêtre (lignes 15584 et 15585) y ramènent ;
    - après le déplacement, « Noter un dépôt » de la page hors relevé devient « affiche · autre état du même écran », au lieu de « mène à societe/tva ».
  - Contre ce déplacement : `inventaire.json` de la maquette cliquable donne `menu_actif = ['TVA']` pour cette seule page. C'est sans doute ce qui l'avait rangée dans societe/tva. Je le tiens pour une erreur du dessin et je la signale sans la corriger : la maquette ne s'écrit pas ici.
  - « Aucune page rangée ne bouge » était une consigne de la tâche W26. Elle n'est ni dans CONSIGNES.md ni dans les interdits de cette tâche.
- **Fiches.**
  - Les 146 fiches et `donnees/parties-taille.tsv` sont refaites, chacune copiée d'abord dans `retires`.
  - Comparées à `C1/avant` (`C1/fiches/comparaison-avant-apres.txt`) :
    - 44 fiches sont identiques ;
    - 94 ne changent que par `partie_cible` (1 788 boutons) ;
    - 8 changent de contenu, en n'ajoutant que des boutons, sauf societe/tva qui perd les 5 boutons de la page N17.10 déplacée.
  - Détail des 8 fiches dont le contenu change :

    | Fiche | Changement |
    |---|---|
    | acces/inscription | +5 boutons |
    | cabinet/conseil-et-is | +26 boutons |
    | cabinet/juridique | +49 boutons |
    | cabinet/paie-et-dsn | +47 boutons |
    | cabinet/ventes-et-achats | +17 boutons |
    | societe/charges | +1 page, la N17.12 attendue, et +7 boutons |
    | societe/impots-et-taxes | +1 page (N17.10) et +5 boutons |
    | societe/tva | −1 page et −5 boutons |

  - Les trois `lignes_regles` anciennes sont justes : honoraires-a-facturer 4 → 7, abonnement 74 → 75, fonctions-et-options 39 → 26.
  - Les fiches des parties d'essai dans `donnees/parties/` (charges, factures, tableau-de-bord) sont refaites aussi. L'interdit vise `sortie/`, et la vérification demandait de refaire la fiche de charges.
- **Relances.** Chacune donne un résultat identique à la passe précédente (`C1/finale/`) :
  - la porte du découpage dit 0 problème ;
  - `boutons_hors_releve.py` réécrit le même fichier ;
  - `fiche_ecrans.py` réécrit les mêmes fiches et les mêmes tailles.
- **Consignes et liste du réalignement.**
  - `CONSIGNES.md:120` nomme `donnees/boutons-hors-releve.tsv` et les fiches.
  - `CONSIGNES.md:260` fixe l'ordre `appliquer_decoupage.py` → `boutons_hors_releve.py` → `fiche_ecrans.py`. Une page qui change de partie change la partie de la cible des boutons qui y mènent.
  - `travail/plan-socle/a-realigner.md:408-414` ne demande plus de relancer `fiche_ecrans.py` pour charges. Le passage dit que la page et ses gestes sont dans la fiche, et qu'il reste à les porter en section 3 et dans les tests.
  - `travail/plan-finitions/pages-w26.md:305-307`, `:325-326` et `:340` (§ 9) disent que ses trois remarques sont corrigées depuis : boutons des 61 pages, page N17.10 et `lignes_regles`. Ses lignes 27 et 277, qui disent ce que W26 a fait, restent telles quelles.
  - Le même nombre de lignes est gardé dans ces trois fichiers (CONSIGNES.md, `a-realigner.md`, `pages-w26.md`).
- **Écartées, preuves à l'appui.**
  - Les 17 pages du site public hors relevé (`en-cours/site-public/SP*.html`) n'ont aucune page construite dans la maquette cliquable : aucune entrée de `sources.json` ne les nomme. L'outil les liste dans sa ligne de contrôle. Il faudrait construire ces pages dans la maquette cliquable, ce qui est hors de cette tâche.
- **Limite connue.** Les pages du relevé gardent les gestes de `historique/parties/boutons-par-ecran.tsv`, écrit le 21/12. Les liens que la maquette cliquable a gagnés depuis, dont les 337 vers des pages W26, n'y sont pas. Un relevé complet refait pour toutes les pages serait un autre travail.
- **Écart à signaler.** Avant que je fixe `sys.dont_write_bytecode`, l'import de `base_ecrans` a écrit le cache `historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc` (24/12 à 06:33).
  - Je l'ai laissé, puisque rien ne s'efface.
  - Ce cache ne change aucune donnée et n'a plus été réécrit : son heure est la même avant et après la relance finale.
  - Par la même précaution, `outils/appliquer_decoupage.py` fixe aussi `sys.dont_write_bytecode`.

## 6. Origine des « 32 conflits » — fait

- **Cause.** `finitions-socle.md:225-228` supposait qu'ils venaient de `a-realigner.md:4`, sans certitude.
- **Correction** dans `travail/plan-finitions/finitions-socle.md:225-229` : les 32 viennent de `travail/plan-socle/essai-outils.txt:98`. C'est une fusion à blanc écrite le 24/12 à 02:34, d'après l'heure du fichier. Elle portait sur les 3 parties d'essai seules et précédait les corrections du socle, dont les vérifications 1 et 2 sont datées de 03:51 et 05:00. Elle comptait 32 conflits, dont 21 refus d'une table proposée par une partie qui n'en est pas propriétaire.
  - La mesure actuelle, 3 conflits sur 5 parties, reste citée.
  - Une ligne est ajoutée à la fin du passage. Aucun fichier ne cite de ligne de `finitions-socle.md` après la ligne 228.
- **Preuve.** La fusion à blanc finale trouve 3 conflits sur 5 parties et n'écrit rien : les empreintes de `donnees/` et `decoupage/` sont les mêmes avant et après (`C1/finale/fusion-a-blanc.txt`).

## 7. W30, place des documents : l'exception manquait — fait

- **Correction.** Dans `donnees/decisions-annoncees.tsv`, colonne « effet » de la ligne W30 de la place, deux ajouts.
  - Le premier dit que les autres natures de place-des-documents.md:14, qui ne comptent jamais (déclarations et accusés, paie, décisions des associés…), ne comptent pas non plus quand le cabinet lié ou l'expert-comptable déclaré les dépose. Marque : décision de Claude, option recommandée.
  - Sources, dans `etude-w20/travail/W30-cabinet-gratuit-commission/` :
    - K8 de `decisions-de-claude.md:106`, `propositions-lot1/proposition.md:13` et `:378` ne disent l'exception que pour le cabinet ;
    - la proposition de W30 pour place-des-documents.md l'étend à l'expert-comptable déclaré : « hors les natures qui ne comptent jamais, même déposées par eux » (`proposition.md:2256`, texte « Après » `:2264`), « même déposés par son cabinet lié ou son expert-comptable déclaré » (`:2274`, texte « Après » `:2284`). Sa raison (`:2266`) marque ce point décision de Claude, option recommandée.
  - Le second dit que place-des-documents.md:14 range encore parmi ce qui ne compte jamais tout ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré. C'est la règle que W30 change, relue au commit 84734c3d.
  - Les déclencheurs (colonne 3) ne changent pas. Les 160 premiers caractères de l'effet ne changent pas non plus : C23 les affiche dans ses messages.
- **Même changement** sur place dans `travail/plan-socle/a-realigner.md:103-106` et `:200-203`, en clair : ce qui ne compte jamais ne compte pas non plus quand le cabinet lié ou l'expert-comptable déclaré le dépose. Le nombre de lignes est gardé.
- **Preuve.** Les portes des trois parties d'essai, lancées sur une copie de l'état final (`C1/finale/racine`), sont identiques en entier à celles de `C1/c11/porte-nouveau-*` :

  | Partie | Problèmes | Citations id |
  |---|---|---|
  | societe/charges | 74 | 196 |
  | etablissement/factures | 101 | 174 |
  | etablissement/tableau-de-bord | 68 | 178 |

## Contrôles finaux

Les fichiers sont dans `C1/finale/`.

| Contrôle | Résultat |
|---|---|
| Porte du découpage | 151 parties, 0 problème |
| Porte des communs | 0 problème, 0 avis |
| Fusion à blanc | 3 conflits, rien d'écrit |
| Altérations de C11 | 50 sur 50 |
| Altérations de la fusion | 12 sur 12 |
| Essai des sources | identique |
| Portes des parties d'essai | inchangées |
| 45 empreintes des parties d'essai | inchangées |
| Fichiers Python des outils et des essais | relus sans erreur de syntaxe |
| `/dev/shm` | aucun dossier à moi |
| Adresses e-mail et identifiants de modèle d'IA | voir ci-dessous |

- **Adresses e-mail et identifiants de modèle d'IA.** Aucun dans les fichiers que j'ai écrits ou changés : outils, `donnees/boutons-hors-releve.tsv`, `essai-socle.sql`, scripts de `C1/`, CONSIGNES.md, `decisions-annoncees.tsv`, `a-realigner.md`, `finitions-socle.md`, `pages-w26.md`, découpage, `sortie/commun/tables-de-la-base*` et ce compte rendu.
  - Les fiches refaites gardent, comme avant, les adresses fictives des écrans de la maquette, en domaines `.example`. Elles viennent de `donnees/donnees-par-ecran.jsonl`.
  - Ce sont les 18 mêmes fiches et le même ensemble d'adresses que dans `C1/avant` : je n'en ai ajouté aucune.
