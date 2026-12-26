# W30 · lot 2 · notes du groupe G2

Fichier : `proposition-G2.json`. Il contient 43 entrées :
- les 42 points G2 du plan : 39 lignes remplacées sur place et 3 lignes ajoutées en fin de fichier (pr-fin-1, dp-fin-1, np-fin-1) ;
- une ligne de titre en plus, juste avant dp-fin-1 (voir plus bas).

`python3 -I outils/controle.py --partiel proposition-G2.json` : **AUCUNE ERREUR**.

Les « restes, autre groupe » qui restent sont tous dans des fichiers de G1 : `abonnements-formules.md`, `cabinet-hors-des-etablissements.md`, `cabinets.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`. Les autres sont des cibles que G1 crée : `cabinets-suite.md` et « Tables de la base, suite ».

Essai fait sans rien écrire, par l'entrée standard : on ajoute un `cabinets-suite.md` qui porte « Seulement ses clients liés » et « Départ d'un cabinet », et un `tables-de-la-base-suite.md` au titre « Tables de la base, suite ». Chaque renvoi de G2 se lit alors. Il ne reste que les lignes du tableau de CLAUDE.md, qui sont à G1.

Taille après les propositions : le plus gros fichier touché est `facture-electronique.md`, avec 36 190 caractères. Tous restent sous 40 000.

## Ce que G2 attend de G1 (mots exacts)

- **`cabinets-suite.md`** doit porter, hors d'un renvoi :
  - « Seulement ses clients liés », cité par `equipe-du-cabinet.md`, l. 65 ;
  - « Départ d'un cabinet », cité par `production-comptable-du-cabinet.md`, ligne nouvelle « Fin du lien et honoraires ».
- **`tables-de-la-base-suite.md`** doit avoir pour titre « # Tables de la base, suite ». Il est cité par `equipe-du-cabinet.md`, l. 61 et 64.
- **Texte de l'« À faire »** : « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. ». Il est écrit mot pour mot dans pr-fin-1. Il doit rester le même dans ic40 et dans `tables-de-la-base-suite.md` (8).
- **Unicité** : « l'unicité (cabinet, SIREN) » d'eq61 et de dr23 est l'unicité (societe_id, siren) des dossiers de `tables-de-la-base-suite.md` (4).

## Écarts avec le plan, et leur raison

- **Marques**
  - **eq65 et ca75.** « Aucune nouvelle fiche ni facture sans dossier lié » et « une fiche ne naît que du dossier d'un client lié » sont la décision de l'éditeur. `cabinets.md` (cb26) les marque déjà ainsi. Elles portent donc « décision de l'éditeur » : dans eq65, sur cette seule partie ; dans ca75, « (décision de l'éditeur, précisée par Claude, option recommandée) ». Le plan disait « décision de Claude, option recommandée ».
  - **eq30, eq60, eq61, pr27, td50, dr23, dp49.** La marque de Claude est nommée sur la seule partie nouvelle. Ainsi, une marque de fin de ligne ne fait pas passer pour une règle de Claude une ligne restée décision de l'éditeur (eq60, eq61). eq60 dit en plus « le reste : décision de l'éditeur » : `controle.py` le demande quand la raison cite l'éditeur.
  - **pr30.** « même après la fin du lien » porte « (décision de Claude, option recommandée) », comme cb71 dans `cabinets.md`. Le plan ne demandait pas de marque.
  - **pd14 et ex29.** Le renvoi à QW30-6 s'ajoute à la marque. pd14 ne reçoit que « (QW30-6) », puisque sa ligne est déjà entière « option recommandée ».
- **Placements et formes**
  - **dp49.** L'ajout sur le cabinet qui part se place après les deux choix (« Effacer maintenant », « Garder jusqu'aux délais légaux ») et non après « Résiliée · conservation légale », pour que « Effacer maintenant » soit nommé avant d'être repris.
  - **dp49 (suite).** « avec ses dates » vient de l'option a de QW30-8. « ne s'ouvre qu'une fois la copie de fin de lien remise à chaque client » suit co52 et `cabinets-suite.md` (9).
  - **dp-fin-1.** La dernière section de `donnees-personnelles.md` est « Lectures permises hors portée » : chacune de ses lignes y est une lecture permise hors de l'établissement ou de la société. Ajoutée seule en fin de fichier, la règle « Clients d'un cabinet » s'y lirait comme une lecture hors portée. Une entrée « fin » la précède donc, avec le titre « ## Décisions de l'éditeur (suite) », de même forme que le titre « (suite) » de `lois-a-relire-suite.md` et que le titre ajouté par ls-fin-0. L'essai `bon-fins` mettait cette ligne en retrait ; elle est ici au premier niveau, comme les autres règles. Il en va de même pour pr-fin-1.
- **Précisions de texte**
  - **eq63.** « Son premier établissement ouvert » devient « le plus ancien de ses établissements ouverts ». Un dossier relié dont l'établissement est fermé prend celui du nouveau lien : l'option a de K4 ne le disait pas.
  - **eq72.** « dossier de révision » est gardé. L'« À faire » est limité à l'espace du cabinet, puisque les factures émises restent relançables (pr30). Les gestes permis sont ceux de K7 corrigé.
  - **eq76.** « revues annuelles » devient « les revues ». Leur délai se règle en mois par le cabinet, sans défaut (l. 51).
  - **eq59.** « une société qui est ou a été son client lié » rend vrai « au lien terminé » avec « ne tient de dossier que de… ».
  - **mi18.** Le « en » du plan, ambigu, est remplacé par « ne lit plus rien de la paie ni de la vie sociale de la société ». Le cabinet garde en lecture ses propres travaux, comme le dit eq72.
  - **mi46.** La phrase est reprise en propositions courtes. Les mots gardés restent : « Foyer fiscal d'un dirigeant », la marque, « est une donnée du cabinet » et la phrase des lectures. Le renvoi « Équipe et dossiers du cabinet », « Dossiers du cabinet » se lit encore.
  - **fe28.** La règle est limitée aux factures du client. Le cabinet dépose lui-même d'autres pièces dans un dossier : relevé importé, lettre papier. La ligne n'avait aucune marque ; elle prend « (décision de l'éditeur) », comme le demande le plan.
  - **ca80.** On écrit « ne s'y recrée que depuis son dossier lié », puisque l'import n'y est pas permis (ca76).
  - **dr23.** La liste commence par « la composition de l'équipe d'un dossier d'un cabinet » : « son établissement » et « sa mission », qui suivent, gardent ainsi leur sens.
  - **dr27.** On écrit « dans ce dossier de foyer », pour ne pas le confondre avec le dossier du client.
  - **pr-fin-1.** Qui note la répartition : le propriétaire, ou un membre qui a « Facturer » dans l'établissement de l'acompte, comme pour toute facture du cabinet (eq65).
  - **pr-fin-1 (suite).** « à facturer » reste sans guillemets, faute d'onglet de ce nom. « À préciser » et « Mises de côté » sont les onglets de pr28.
  - **pr-fin-1 (ordre).** « les factures déjà émises restent corrigeables par avoir, payables et relançables » vient avant la phrase du départ ou de la révocation. Celle-ci met la société du cabinet en lecture seule et l'emporte donc sur elle.
  - **dp-fin-1 (texte).** « des sociétés qui sont ou ont été ses clients liés, et de leurs dossiers » garde dans la règle les dossiers au lien terminé, gardés dix ans. La dernière phrase devient « hors son invitation, un cabinet n'ajoute dans PILIQI aucune donnée d'une société qui ne lui est pas liée » : elle vise ce que le cabinet ajoute, jamais ce qui se conserve.
  - **dp-fin-1 (fusion).** Les deux entrées « fin » de `donnees-personnelles.md` (titre, puis « Clients d'un cabinet ») restent dans cet ordre à la fusion, sinon le titre passe après sa règle.
- **Questions ajoutées aux entrées**
  - QW30-9 à eq59 et à dr27 ;
  - E1 à pr30 ;
  - QW30-7 à pr-fin-1 : la phrase du départ suit son option a.

## Points à trancher hors de G2 (non bloquants, rien n'est écrit pour eux)

1. **Départ d'un cabinet et fin de la relation.** Après « Quitter PILIQI », la société du cabinet est en lecture seule. Personne ne peut donc plus noter « La relation a pris fin le JJ/MM/AAAA » (eq76). Les cinq ans de la vigilance ne partent alors jamais dans PILIQI, et son effacement à terme n'a pas de date. À régler dans `cabinets-suite.md` (9) ou à la fusion. Voici deux voies, qui ne sont pas écrites : la date d'effet du départ sert de fin pour l'effacement par PILIQI ; ou la fenêtre de « Quitter PILIQI » liste les fins de relation à noter avant la date d'effet. L'export du départ porte déjà la vigilance (QW30-8).
2. **Radiation de l'Ordre.** pr-fin-1 ne met en lecture seule que le départ et la révocation, comme le plan. Un cabinet radié n'est plus vérifié : d'après `cabinets.md`, l. 35, son propriétaire ne fait plus, envers ses clients, que mettre fin aux liens et retirer ses invitations. Il faut dire si la note de la répartition et l'avoir d'acompte, gestes de son propre établissement, lui restent permis (`cabinets-suite.md` (2) ou (6)).
3. **Lignes « Close » de « Honoraires à facturer ».** Dans la transaction de la fin du lien, les lignes à facturer, « À préciser » et « Mises de côté » passent « Close » (pr-fin-1). Le déclencheur de `tables-de-la-base-suite.md` (3) refuse toute écriture de production dans un dossier « au lien terminé ». Il doit donc permettre ce passage, ou le faire avant le changement d'état du dossier. La contrainte des états de la ligne doit aussi nommer « Close ».
