# Lectures permises : table 1.7 mise d'accord avec `isolation-et-lectures.md`

## À transmettre d'abord à l'agent qui écrit `cahier/7`

Les numéros sont fixés : aucune ligne n'est renumérotée et les nouvelles entrées prennent les numéros qui suivent. Sa copie a encore l'ancienne table, dont la phrase disait que la numérotation suivait l'ordre de la règle. Il ne doit pas numéroter les nouvelles entrées dans cet ordre (LP-23…), ce qui heurterait les numéros gardés. Les nouveaux numéros sont :
- cumuls de la franchise en base : **LP-62** ;
- encaissements du remboursement forfaitaire agricole : **LP-63** ;
- CA3 notées : **LP-64** ;
- puce « jamais » des graphiques, séparée de LP-29 : **LP-65**.

Dans `tests-generaux.md`, à la ligne 704, « `LP-01` à `LP-61` » devient « `LP-01` à `LP-65` ».

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette` (branche `claude/sauvegarde-maquette-cahier`, tête `7d7df123`). Rien n'est commité. Les changements du coordinateur (règles recopiées, `CLAUDE.md`, branchement de C16) sont gardés tels quels.

## Ce qu'il faut savoir d'abord

La table 1.7 de la tête n'avait pas 53 lignes mais 61 (LP-01 à LP-61). Le nombre 53 était `LECTURES_PERMISES_DE_LA_REGLE`, le compte des feuilles de l'ancienne règle (celle de la branche, du temps des « magasins »). La table avait déjà été écrite d'après une règle plus récente, celle du commit `677ae204` du dépôt principal, qui avait 61 feuilles :
- la TGCA y était déjà, en LP-23 ;
- la puce « jamais » des graphiques y était fondue dans LP-29.

C10 ne compare pas le nombre de lignes de la table au nombre d'entrées de la règle. Aucun contrôle n'a donc vu cet écart (suggestion 1 plus bas).

Entre la base de la table et la règle d'aujourd'hui (65 feuilles), il y a quatre écarts :
- trois entrées nouvelles dans « Société » : franchise en base, remboursement forfaitaire agricole, CA3 notées ;
- la puce « jamais » des graphiques, qui doit avoir sa ligne à elle ;
- deux entrées reformulées : ventes à distance et prorata.

Aucune entrée n'a été retirée depuis la base de la table.

## 1. Correspondance entre la règle et la table

### Les 65 entrées de la règle et leur ligne

Les numéros existants sont tous gardés. Les nouvelles lignes prennent les numéros suivants, LP-62 à LP-65 : insérer dans l'ordre de la règle aurait renuméroté LP-23 à LP-61, cités dans le plan et dans `cahier/7`, qu'un autre agent est en train d'écrire. Les lignes de la table suivent l'ordre de la règle. Le rang de chaque ligne a été vérifié contre les 65 feuilles du registre de `cahier/7`, dans le même ordre.

| Rang dans la règle | Entrée (début) | Ligne | Ancienne ligne | Verdict |
| --- | --- | --- | --- | --- |
| 1 | la liste et le tableau de bord des établissements et des membres | LP-01 | LP-01 | même entrée |
| 2 | factures à encaisser de chaque établissement | LP-02 | LP-02 | même entrée |
| 3 | avoirs non utilisés de chaque établissement | LP-03 | LP-03 | même entrée |
| 4 | nombre des choses à faire de chaque établissement | LP-04 | LP-04 | même entrée |
| 5 | page « Les caisses » | LP-05 | LP-05 | même entrée |
| 6 | page « Fournisseurs » | LP-06 | LP-06 | même entrée |
| 7 | Caisses : caisses encore ouvertes d'un compte | LP-07 | LP-07 | même entrée |
| 8 | à la connexion, le compte, les postes reconnus, la transmission, la confirmation d'adresse | LP-08 | LP-08 | même entrée |
| 9 | codes encore actifs du courrier recommandé | LP-09 | LP-09 | même entrée |
| 10 | déclaration à laquelle est attaché un compte d'expert-comptable | LP-10 | LP-10 | même entrée |
| 11 | invitation d'un cabinet que désigne son lien | LP-11 | LP-11 | même entrée |
| 12 | demande de rattachement que désigne son lien | LP-12 | LP-12 | même entrée |
| 13 | compte d'expert-comptable que désigne le lien de son mot de passe | LP-13 | LP-13 | même entrée |
| 14 | Devis : lien de réponse à un devis | LP-14 | LP-14 | même entrée |
| 15 | existence d'une première vente de la société | LP-15 | LP-15 | même entrée |
| 16 | destinataires des notifications | LP-16 | LP-16 | même entrée |
| 17 | SIRET, adresses SUPER PDP, codes de routage | LP-17 | LP-17 | même entrée |
| 18 | export comptable de la société, à l'étape 5 | LP-18 | LP-18 | même entrée |
| 19 | identifiants de tous les établissements, pour le report du crédit | LP-19 | LP-19 | même entrée |
| 20 | « À faire » : dépassement de 1 000 000 € ou 1 100 000 € HT | LP-20 | LP-20 | même entrée |
| 21 | cumul des ventes à distance | LP-21 | LP-21 | même entrée, reformulée : services électroniques, de télécommunication ou de radiodiffusion compris ; année précédente et année en cours ; case datée du seuil dépassé ; refus de toute vente à distance l'année qui suit un dépassement |
| 22 | prorata de déduction | LP-22 | LP-22 | même entrée, reformulée : bases hors TVA dont la TVA est devenue exigible dans l'année ; arrondi par excès au centième ; prorata prévisionnel |
| 23 | cumuls de la franchise en base | LP-62 | — | entrée nouvelle |
| 24 | remboursement forfaitaire agricole : liste des encaissements | LP-63 | — | entrée nouvelle |
| 25 | CA3 notées par la société | LP-64 | — | entrée nouvelle |
| 26 | état de la TGCA (Saint-Martin) | LP-23 | LP-23 | même entrée |
| 27 | écrans « Ventes » et « Recettes » de l'espace de la société | LP-24 | LP-24 | même entrée |
| 28 | « Ventes et achats » pour l'expert-comptable déclaré | LP-25 | LP-25 | même entrée |
| 29 | téléchargement par période, espace de la société | LP-26 | LP-26 | même entrée |
| 30 | téléchargement par période, expert-comptable déclaré | LP-27 | LP-27 | même entrée |
| 31 | téléchargement par période, espace d'un cabinet | LP-28 | LP-28 | même entrée |
| 32 | graphiques, espace de la société | LP-29 | LP-29 | entrée partagée : LP-29 couvrait les deux puces des graphiques, elle ne garde que celle-ci |
| 33 | graphiques : « jamais, pour un client, à un compte de son cabinet lié ni à son expert-comptable déclaré » | LP-65 | LP-29 (fondue) | entrée partagée : séparée de LP-29 |
| 34 | charges, espace d'un cabinet | LP-30 | LP-30 | même entrée |
| 35 | charges, expert-comptable déclaré | LP-31 | LP-31 | même entrée |
| 36 | seul nom des fournisseurs non archivés | LP-32 | LP-32 | même entrée |
| 37 | charge en doublon | LP-33 | LP-33 | même entrée |
| 38 | crédits de TVA, espace d'un cabinet | LP-34 | LP-34 | même entrée |
| 39 | crédits de TVA, expert-comptable déclaré | LP-35 | LP-35 | même entrée |
| 40 | liste des clients liés et de leurs établissements | LP-36 | LP-36 | même entrée |
| 41 | identité, type, réglages fiscaux et autorisations d'un client lié | LP-37 | LP-37 | même entrée |
| 42 | tableau de bord du cabinet : factures à encaisser | LP-38 | LP-38 | même entrée |
| 43 | « Ventes et achats » du dossier d'un client lié | LP-39 | LP-39 | même entrée |
| 44 | partages du client | LP-40 | LP-40 | même entrée |
| 45 | identité d'un client lié pour sa fiche client | LP-41 | LP-41 | même entrée |
| 46 | demandes de lien reçues | LP-42 | LP-42 | même entrée |
| 47 | SIREN des demandes envoyées | LP-43 | LP-43 | même entrée |
| 48 | liens actifs d'un cabinet non vérifié | LP-44 | LP-44 | même entrée |
| 49 | recherche des cabinets vérifiés | LP-45 | LP-45 | même entrée |
| 50 | cabinet qui demande le lien | LP-46 | LP-46 | même entrée |
| 51 | recherche par le SIREN déclaré | LP-47 | LP-47 | même entrée |
| 52 | « Mon cabinet » : cabinet lié et équipe du dossier | LP-48 | LP-48 | même entrée |
| 53 | « Mon cabinet » : production | LP-49 | LP-49 | même entrée |
| 54 | « Mon cabinet » : paie et foyer fiscal | LP-50 | LP-50 | même entrée |
| 55 | « Mon cabinet » : fils de messages | LP-51 | LP-51 | même entrée |
| 56 | déclarations en attente du SIREN d'un cabinet devenu vérifié | LP-52 | LP-52 | même entrée |
| 57 | événement 130 | LP-53 | LP-53 | même entrée |
| 58 | société qui tient un SIREN invité | LP-54 | LP-54 | même entrée |
| 59 | invitations à rendre caduques | LP-55 | LP-55 | même entrée |
| 60 | dossier du lien terminé par le client | LP-56 | LP-56 | même entrée |
| 61 | liens et demandes d'un cabinet révoqué ou radié | LP-57 | LP-57 | même entrée |
| 62 | Éditeur : examen exceptionnel d'un SIREN | LP-58 | LP-58 | même entrée |
| 63 | autre inscription du même SIREN | LP-59 | LP-59 | même entrée |
| 64 | SIREN d'une société inscrite comme cabinet | LP-60 | LP-60 | même entrée |
| 65 | code d'établissement déjà émis sous ce SIREN | LP-61 | LP-61 | même entrée |

En résumé : 60 entrées sont les mêmes, dont deux reformulées. LP-29 est partagée en deux (LP-29 et LP-65), et LP-62 à LP-64 sont nouvelles. Aucune entrée n'est fusionnée ni retirée.

L'objet de chaque ligne est réécrit en entier d'après la règle : qui lit, ce qui est lu, le filtre et les champs rendus. Les anciennes lignes n'étaient que des étiquettes, sauf LP-01, LP-16 et LP-23.

### Pour mémoire : les 53 feuilles de l'ancienne règle de la branche

C'est ce que montre `git diff 7d7df123` : ce diff part de l'ancienne règle, pas de la table.
- Reformulées, mêmes lignes :
  - feuille 10 (LP-10) : « à l'ouverture d'un magasin » retiré ;
  - feuille 11 (LP-11) : champs de l'invitation, e-mail et téléphone du dossier, adresse déjà prise par un propriétaire ;
  - feuille 18 (LP-18) : le cabinet lié ne produit plus l'export ;
  - feuille 20 (LP-20) : 1 000 000 € l'année précédente, ou 1 100 000 € l'année en cours, et le mois ;
  - feuille 22 (LP-28) : les rôles de l'équipe du dossier ;
  - feuilles 26 et 30 (LP-30 et LP-34) : les rôles ;
  - feuille 34 (LP-38) : case « Factures : voir toutes celles de l'établissement » ;
  - feuille 41 (LP-52) : créer ou relier le dossier ;
  - feuille 51 (LP-59) : jamais quand le cabinet crée un dossier.
- Partagée : feuille 39 (« du cabinet lié ou qui demande le lien… et le nom des personnes du cabinet qui ont accès ») est devenue LP-46 (cabinet qui demande) et LP-48 (« Mon cabinet » : cabinet lié et équipe du dossier).
- Retirées de la règle :
  - feuilles 24 et 25 (graphiques pour l'expert-comptable déclaré et pour le cabinet), remplacées par la puce « jamais » (LP-65) ;
  - feuille 42 (droits des comptes du cabinet au journal des événements), remplacée par l'événement 130 (LP-53) ;
  - feuille 45 (clients confiés effacés à la fin d'un lien), remplacée par le dossier marqué « lien terminé » (LP-56) ;
  - feuilles 48, 49 et 50 (demande de démonstration, registre des copies, « E-mails qui seraient partis ») : le site de démonstration n'existe plus, la maquette le remplace.
- Nouvelles depuis cette ancienne règle :
  - LP-21, LP-22, LP-23, LP-24, LP-25 ;
  - LP-27 ;
  - LP-39, LP-40, LP-41 ;
  - LP-48 (en partie), LP-49, LP-50, LP-51 ;
  - LP-53, LP-56 ;
  - LP-62, LP-63, LP-64, LP-65.

## 2. Table 1.7 mise à jour

`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.7 :
- 65 lignes, LP-01 à LP-65, sans trou ni doublon, chacune avec sa fonction `LP.*`, son objet exact et son module ;
- les modules sont dans la liste des 19, et la colonne commence toujours par un nombre, comme l'exige l'expression de C10 ;
- la phrase de numérotation dit qu'un numéro ne change pas et qu'une entrée nouvelle prend le numéro suivant ;
- le paragraphe de fin décrit ce que fait vraiment C10. L'ancien texte disait que C10 « compare au nombre de fonctions », ce qui était faux.

Lignes nouvelles ou partagées :

| N° | Fonction | Module |
| --- | --- | --- |
| LP-62 | `LP.franchiseEnBaseCumuls()` | 6 (complétée au module 10). Voir la question 1 |
| LP-63 | `LP.encaissementsForfaitAgricole()` | 10 |
| LP-64 | `LP.ca3Notees()` | 10 |
| LP-65 | garde de `LP.graphiquesSociete()`, marquée `/* LP-65 */` à part | 11 (garde vérifiée de nouveau au module 14). Voir la question 2 |

Les autres citations mises à jour dans le plan :
- 1.2 : « LP-01 à LP-61 » devient « LP-01 à LP-65 ».
- 1.16 : ligne C10 décrite comme le code la fait.
- Module 6 :
  - lectures permises : LP-62 (refus de la vente dans un établissement) ;
  - tests : LP-62 (refus, vente qui atteint le plafond exactement, aucun montant ni autre établissement).
- Module 7, pour s'accorder avec LP-21 reformulée :
  - la citation de LP-21 ;
  - la phrase « le cumul ne compte que les ventes de biens », qui contredisait la règle (services électroniques comptés) ;
  - un test : service électronique compté, refus l'année qui suit un dépassement.
- Module 10 :
  - lectures permises : LP-63 et LP-64, et LP-62 complétée ;
  - la page TVA au remboursement forfaitaire agricole dit « encaissements de livraisons de biens à des clients assujettis », comme la règle, au lieu de « ventes » ;
  - trois tests : LP-62, LP-63, LP-64.
- Module 11 :
  - lectures permises : LP-29 et LP-65 séparées ;
  - le test « LP-29 lève `Introuvable` pour tous les comptes de cabinet et pour `EC` » est rattaché à LP-65.
- Module 14 : « LP-29 reste introuvable pour tous (LP-65) ».
- Partie 3, table des agents :
  - module 6 : LP-62 ajoutée ;
  - module 10 : LP-23 ajoutée (elle manquait déjà), avec LP-62 (complétée), LP-63 et LP-64 ;
  - module 11 : LP-65 ajoutée.
- 6.5 : 65 lectures :
  - module 6 : 7 ;
  - module 10 : 8 ;
  - module 11 : 4.

  Le total et le module de chaque LP sont vérifiés par un script contre la table 1.7.

Les tests ajoutés aux modules 6, 7 et 10 sont des ajouts au plan, au-delà de la table 1.7. Le coordinateur les relit, puis les garde ou les retire.

Aucune ligne n'est renumérotée. Les autres citations de LP-NN n'ont donc pas changé : celles du plan, celles de `cahier/2` (LP-16), de `cahier/6` (LP-16), celles de `lectures-permises.js` (LP-01, LP-16) et celles des tests de `maquette/tests/`.

## 3. Fonctions écrites

Aucune. Le module livré est le module 1 (`MODULE_ATTEINT = 1`), et ses deux lectures restent les mêmes :
- LP-01 : le texte de la feuille est le même, au mot « magasins » près, devenu « établissements » ;
- LP-16 : le texte de la feuille est identique.

Les quatre lignes nouvelles ou partagées sont des modules 6, 10 et 11. C10 refuserait leur fonction aujourd'hui.

Seul l'en-tête de `maquette/demo/base/lectures-permises.js` change. Il disait « numérotée dans son ordre » ; il dit maintenant « marquée du numéro que lui donne la table 1.7 du plan ». Les deux pages ont été reconstruites.

Les trois puces nouvelles de « Produit » ne sont pas des entrées feuilles de « Seules lectures permises », et le code et les tests du module 1 les tiennent déjà :
- seul l'uuid sort, jamais l'`id` :
  - `isolation.test.js`, « lectures : ${type} », sous-test « Lire rend ces lignes projetées : uuid, références visibles, ni id, ni *_id, ni secret » ;
  - `serveur.test.js`, « un résultat qui porterait un id, une clé « *_id » ou une colonne secrète : refus.base.structure… » ;
  - `session.test.js`, « la session des écrans … désigne le compte, la société et l'établissement par leur uuid, jamais par un id » ;
- une donnée sur les autres établissements ne sort qu'au propriétaire et à l'administrateur de tous les établissements : `lectures-permises.test.js`, « LP-01 et Lire : est_etablissement_principal ne sort qu'au propriétaire et à l'administrateur de tous les établissements » ;
- une référence invisible sort vide, ou par un rôle :
  - `isolation.test.js`, « une référence d'une valeur json se lit comme une colonne… » et « une liste d'uuid d'une valeur json ne garde que les lignes visibles… » ;
  - `lectures-permises.test.js`, « LP-16 : le propriétaire actif, nommé par le mot proprietaire, jamais par son uuid… ».

## 4. Tests ajoutés

Aucun test Node : aucune fonction n'a été écrite ni changée. `lectures-permises.test.js` vérifie que les marques sont exactement `LP-01` et `LP-16`, et c'est toujours vrai.

Aucun test de `tests/base/verifier.test.js` ne lit `LECTURES_PERMISES_DE_LA_REGLE`, et C10 n'y a pas de test.

## 5. Constante et `cahier/6`, `cahier/2`, `cahier/7`

- `maquette/outils/verifier.py` : `LECTURES_PERMISES_DE_LA_REGLE = 65` (au lieu de 53).
- Aucune entrée nouvelle n'est du module 1. Rien n'est donc reporté dans `cahier/6` ni dans `cahier/2`.
- `cahier/7-tests-de-piliqi/` n'est pas modifié. Ce que les entrées nouvelles demandent à `tests-generaux.md` :
  - `tests/Unit/Tenancy/LecturesPermisesTest` · `test_chaque_lecture_permise_suit_une_regle_et_inversement` :
    - il teste que LP-62 à LP-65 ont chacune leur classe (`REGLE`, `NUMERO`, `CHAMPS`) dès que leur lot est fait ;
    - sa ligne 704 dit « `NUMERO` (`LP-01` à `LP-61`, numéro de la maquette) ». **À changer en « `LP-01` à `LP-65` »** par l'agent qui écrit `cahier/7`.
  - `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise` : les requêtes de LP-62, LP-63 et LP-64, qui lisent tous les établissements de la société, ne pourront contourner le scope que dans `app/Domain/Tenancy/LecturesPermises/`.
  - `tests/Feature/Tenancy/DesignationParUuidTest` · `test_aucune_reponse_ne_porte_d_id`, et `tests/Feature/Tenancy/ReponseDesGestesTest` · `test_seuls_les_champs_declares_sortent` : la liste de LP-63 (document, client) et les CA3 notées de LP-64 (accusé en pièce jointe) ne sortent que par leurs uuid et leurs champs.
  - `tests/Unit/CasDeReference/ProrataTest` · `test_rejoue_chaque_cas_au_centime` : il porte le calcul de LP-22 reformulée (bases dont la TVA est devenue exigible, arrondi par excès au centième).
  - Chaque lecture a ses variantes d'isolation dans le fichier de son module, comme le dit ce test. Le registre range :
    - LP-62 dans `module-03-parametres-fiscaux.md` et `module-10-charges-et-tva.md` ;
    - LP-63 et LP-64 dans `module-10-charges-et-tva.md` ;
    - LP-65 dans `module-11-tableaux-de-bord.md` et `module-14-lectures-du-cabinet.md`.

## 6. Résultats des commandes

- `python3 -B maquette/demo/build.py` : passe C0 à C16 sans échec, page écrite (3 218 408 octets).
- `python3 -B maquette/demo/build.py --publique` : passe C0 à C16 sans échec, page écrite (3 218 407 octets).
- `node --test 'tests/base/*.test.js'`, depuis `maquette/` : 2 703 tests, 2 703 réussis, 0 échec.
- `bash maquette/run-all.sh`, depuis `maquette-et-cahier/` : code de sortie 0, dernière ligne « == TOUT EST VERT ». Pendant la course, quatre cellules de la table ont changé (LP-07, LP-08, LP-11 et LP-12, ramenées aux mots de la règle). J'ai donc relancé :
  - les deux constructions, qui passent toujours C0 à C16, avec des pages identiques octet pour octet (md5), car la page ne contient pas le plan ;
  - `node --test 'tests/base/*.test.js'` : 2 703 réussis, 0 échec.
- Aucun `__pycache__` dans la copie de travail, vérifié après `run-all.sh` et après les dernières constructions.

## 7. Questions

1. **Le module de LP-62 (cumuls de la franchise en base).** Aucun module du plan ne traite les plafonds de la franchise en base : ni le compteur, ni le refus de la vente, ni l'« À faire ». J'ai mis « 6 (complétée au module 10) » :
   - le refus d'une vente ne peut se coder qu'avec les ventes (module 6), comme `garde_regime_tva_*` ;
   - l'« À faire » et la lecture des cumuls rejoignent la TVA de la société (module 10), comme LP-20.

   Le registre de `cahier/7` range ses tests aux modules 3 et 10 (lots L10 et L35). Or le module 3 dit « Lectures : aucune hors portée » et n'a aucune vente. Faut-il garder 6 et 10, ou autre chose ? La case datée de la certification des plafonds et la case « Plafond de la franchise dépassé » (`societe-et-etablissements.md`) n'ont pas non plus de module dans le plan.
2. **LP-65, la puce « jamais » des graphiques.** C'est une interdiction, pas une lecture. J'en ai fait la garde de `LP.graphiquesSociete()`, marquée `/* LP-65 */` à part de `/* LP-29 */`, comme le plan le disait déjà au module 11 (« c'est la puce « jamais » de la règle »). Faut-il plutôt une fonction à son nom ?
3. **Le module de certaines lignes diffère entre la table 1.7 et le registre de `cahier/7`.** C'est peut-être voulu, puisque le registre range les tests de PILIQI et non les fonctions de la maquette, mais à confirmer :
   - LP-04 : 5 dans la table, module-11 dans le registre ;
   - LP-24 : 6 dans la table, module-11 dans le registre ;
   - LP-48 : 13 dans la table, module-15 dans le registre ;
   - LP-49 : 16 dans la table, module-15 dans le registre ;
   - LP-53 : 13 dans la table, module-14 dans le registre ;
   - LP-62 : voir la question 1.
4. **LP-07 : quels champs rendre ?** La règle n'en nomme aucun pour les caisses encore ouvertes d'un compte dans les autres établissements (« une caisse à la fois »). La ligne s'en tient aux mots de la règle. Pour dire au vendeur quelle caisse fermer, faut-il rendre l'établissement de cette caisse, son uuid et son nom ? C'est un établissement où le compte vend.
5. **LP-32 : « le seul nom » des fournisseurs.** Pour proposer le fournisseur d'une charge, la règle ne permet que le nom. Or la charge doit désigner le fournisseur choisi, et toute ligne se désigne par son uuid (« Produit », `isolation-et-lectures.md`) : un nom seul ne désigne pas une fiche. La ligne garde « le seul nom ». Faut-il permettre aussi l'uuid, ou la charge garde-t-elle le nom saisi ?
6. **Les CA3 notées (LP-64) n'ont pas de table dans `cahier/2`, et le module 10 n'en dit rien.** `charges-et-tva.md` leur donne une période, une ligne 27, une TVA nette due, une date de dépôt et un accusé en pièce jointe. Le module 10 devra ajouter cette table. Ce n'est pas du module 1, donc rien n'est écrit dans `cahier/2`.

Suggestion 1, non faite : C10 ne vérifie pas que la table 1.7 a autant de lignes que la règle a d'entrées feuilles. C'est ainsi que 61 lignes ont coexisté avec une constante de 53. Une ligne de plus dans `c10_lectures_permises` (`len(plan) != LECTURES_PERMISES_DE_LA_REGLE`), avec son test dans `verifier.test.js`, fermerait ce trou.

## Fichiers changés (par cet agent)

- `maquette-et-cahier/PLAN-BASE-DANS-LE-NAVIGATEUR.md`
- `maquette-et-cahier/maquette/outils/verifier.py` (la constante seulement)
- `maquette-et-cahier/maquette/demo/base/lectures-permises.js` (l'en-tête seulement)
- `maquette-et-cahier/maquette/piliqi-demo.html` et `maquette-et-cahier/maquette/piliqi-demo-publique.html` (reconstruites)
