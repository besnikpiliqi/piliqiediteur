# W30 · lot 2 bis · réponses à la vérification du tour 2

J'ai corrigé les trois défauts, V2-1 à V2-3, mot pour mot comme le proposait la vérification. Aucun ne m'a semblé faux.

- V2-1 retire 63 caractères d'une liste de tests.
- V2-2 remplace des mots par des mots plus courts (18 et 10 caractères de moins).
- V2-3 ajoute 15 caractères à une liste de tests (« fin d'un lien, »). Aucune clause ne s'ajoute à une règle.

Numéro d'une entrée : son rang dans `proposition.json`, compté à partir de 0, comme dans `simplification.md`.

## Ce que j'ai touché

- **Copies d'avant.** Elles sont dans `avant-correction-tour2/` : `proposition.json`, `couverture-lot2.tsv`, `questions-lot2.md` et `simplification.md`.
- **Script.** Les corrections sont faites par `outils/corriger_tour2.py`.
  - Il relit `avant-correction-tour2/proposition.json` et écrit `proposition.json`.
  - Chaque texte remplacé doit se lire une seule fois, sinon le script s'arrête sans rien écrire.
  - La chaîne reste rejouable : `simplifier.py`, puis `corriger_tour1.py`, puis `corriger_tour2.py`. Une copie de `corriger_tour1.py` qui écrit à part redonne, octet pour octet, `avant-correction-tour2/proposition.json` : la copie et sa sortie sont dans `avant-correction-tour2/chaine/`.
- **Ce qui change dans `proposition.json`.**
  - Seules les entrées 12 et 87 changent, dans « apres » et « raison ».
  - Fichier, ligne, avant et questions restent les mêmes partout. Les 87 autres entrées sont identiques.
  - Dans l'entrée 12, seule la l. 66 du fichier nouveau change.
  - Les « apres » des 89 entrées sont identiques à ceux de l'essai du vérificateur (`verif-lot2bis-2/essai-corrections/proposition.json`). Seules les raisons des entrées 12 et 87 diffèrent : elles sont de ma main.
- **Fichiers liés.**
  - `couverture-lot2.tsv` et `questions-lot2.md` restent identiques à leurs copies d'avant.
    - Les lignes 28, 241 et 842 de la couverture (`missions-du-cabinet.md` l. 15) ne citent pas les mots corrigés.
    - Aucune ligne ne cite les deux paires corrigées de la l. 66 de `cabinets-suite.md` : le mot « concurrence » ne s'y lit nulle part.
  - `simplification.md` est mis à jour : introduction, § 2, 3, 6, 7, 8, 9 et 10, et un § 12 nouveau qui résume les corrections.
  - `reponses-tour1.md` ne bouge pas : c'est le journal du tour 1.

## Défaut par défaut

### V2-1 · Un bras de la paire « tâche du départ et naissance d'un lien » jugeait selon l'ordre

Le défaut est juste.

- La l. 50 de `cabinets-suite.md` juge le cabinet actif par la seule date d'effet, que la tâche soit passée ou non.
- La paire voisine juge la facture « selon l'instant où elle est jugée, que la tâche soit passée ou non ».
- Le second bras jugeait la naissance selon l'ordre face au passage « Résiliée ». Deux gestes jugés au même instant auraient donc eu deux issues opposées.
- Si « jugée » désigne la relecture sous verrou, ce bras décrivait un cas impossible.
- C'était la dernière mention d'un « passage « Résiliée » » dans l'état complet : un reste de la fenêtre. Selon le point 6, il se retire.

Ce que j'ai fait :

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 66 | « , ce lien fini par la tâche, ou qui ne l'obtient qu'après le passage « Résiliée », refusée, fin du lien et fermeture » | « , ce lien fini par la tâche, fin du lien et fermeture » |

La naissance refusée au premier instant du lendemain, la tâche pas encore passée, reste testée à la l. 64 (« la naissance refusée par chaque chemin »).

Hors règles :

- Dans la raison de l'entrée 12, « , ou qui ne l'obtient qu'après le passage, refusée » est retiré.
- Un paragraphe « Lot 2 bis, tour 2 de la vérification » s'ajoute à la fin de cette raison et dit pourquoi.

### V2-2 · Le propriétaire du cabinet sans rôle perdait l'onglet d'une mission non prévue

Le défaut est juste.

- Lue à la lettre, la ligne montrait au propriétaire « ceux qu'il lit (ci-dessous) ». Il les lit sous conditions : mission prévue et, pour un client lié, partage accordé.
- L'onglet qui dit ce qui manque n'était « montré [qu']aux rôles qui le liraient ». Le propriétaire sans rôle n'est pas l'un de ces rôles.
- Il ne voyait donc plus l'onglet d'une mission non prévue ou d'un partage non accordé. À 348f0bf0, il le voyait, avec sa page « ne prévoit pas ».
- Le point 7 veut qu'il garde ce qu'il lit aujourd'hui.

Ce que j'ai fait :

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 87 | `missions-du-cabinet.md` l. 15 | « et le propriétaire du cabinet ceux qu'il lit (ci-dessous) ; » | « et le propriétaire du cabinet les trois ; » |
| 87 | `missions-du-cabinet.md` l. 15 | « Sinon l'onglet, montré aux rôles qui le liraient, dit ce qui manque » | « Sinon l'onglet, montré à qui le lirait, dit ce qui manque » |

Relue après correction, la ligne garde tout ce que demande le point 7 :

- un membre ne voit que les onglets que son rôle ouvre ;
- l'adresse tapée à la main par un autre rôle ouvre « Cette page n'est pas ouverte à votre compte. » ;
- l'onglet d'une mission non prévue reste montré à qui le lirait, propriétaire compris, avec sa page ;
- le propriétaire voit les trois onglets, et la dernière phrase, inchangée, dit ce qu'il y lit.

La marque « (barre selon le rôle : décision de Claude) » reste sur la seule part changée.

Hors règles :

- Dans la raison de l'entrée 87 :
  - « (« et le propriétaire du cabinet ceux qu'il lit (ci-dessous) », … inchangée) » devient « (« et le propriétaire du cabinet les trois », … inchangée) » ;
  - « reste montré, comme aujourd'hui, aux rôles qui le liraient » devient « reste montré, comme aujourd'hui, à qui le lirait » ;
  - une phrase « Lot 2 bis, tour 2 de la vérification (V2-2) » s'ajoute à la fin.
- Dans `simplification.md`, la ligne de l'entrée 87 au § 3 et la taille de `missions-du-cabinet.md` au § 9 sont mises en accord.

### V2-3 · La paire « tâche du départ et fin d'un lien par le cabinet » manquait

Le défaut est juste.

- Le propriétaire d'un cabinet parti peut encore mettre fin à ses liens après l'effet du départ, la tâche pas encore passée. `cabinets.md` l. 31, règle de l'éditeur, et l. 35 le lui permettent.
- Sa fin du lien et celle de la tâche se croisent sur les mêmes verrous : société cliente, lien, dossier.
- La seconde doit trouver le lien déjà fini. Le montant à régler ne doit être ni compté deux fois, ni écrasé, et le client ne doit être prévenu qu'une fois.
- Le protocole (n° 3) veut la concurrence de chaque cas. Aucune autre liste de tests n'avait cette paire : j'ai cherché « deux fins », « même lien », « fin du lien et fin », « fin d'un lien par le cabinet » dans tout l'état complet, sans résultat.
- Ce cas ne se règle pas en retirant : le geste vient d'une règle de l'éditeur. Il ne demande qu'un test.

Ce que j'ai fait :

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 66 | « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet » | « tâche du départ et fin d'un lien, retrait d'une invitation ou refus d'une demande par le cabinet » |

C'est une liste de tests allongée de 15 caractères. Aucune règle ne change.

Hors règles :

- La raison de l'entrée 12 nomme cette paire, dans son paragraphe « Lot 2 bis, tour 2 de la vérification ».
- Au § 6 de `simplification.md`, la puce « Liste des liens actifs du propriétaire » dit que la paire est testée.
- Le point que `reponses-tour1.md` signalait sans rien ajouter est donc réglé.

## Remarques R1 à R6

Ce ne sont pas des défauts : je n'ai rien changé.

- **R1.** Les écarts D1 (point 2 : la réactivation attend la fin de la tâche) et D2 (point 1 : la lecture seule ne ferme que les gestes que permet un lien fini) restent à accepter par le coordinateur. Ils sont dits dans `simplification.md` § 11 et `reponses-tour1.md`.
- **R2.** Aucune règle ne dit où s'écrit la fin de la tâche du départ. Selon le point 6, rien ne s'ajoute. Le lot qui code le départ doit la prévoir sur la société du cabinet, sous son verrou, sans lire la table des liens d'autres sociétés (`simplification.md` § 6).
- **R3.** La révocation d'un cabinet dont le départ est confirmé : ce manque vaut pour toute société, et ce lot ne l'a pas créé.
- **R4.** « toute garde qui lit » (`cabinets-suite.md` l. 50) se lit déjà juste, à la lettre. Le vérificateur dit le changement facultatif : je n'y ai pas touché, pour que seuls les défauts changent.
- **R5.** Le contrôle « cabinet actif » et la date d'une facture viennent du même instant. C'est à écrire dans la fiche du geste.
- **R6.** Les tests en navigateur de la barre d'onglets selon le rôle sont déjà exigés par le protocole (n° 3 et 8). Le lot qui code les dossiers les écrira.

## Contrôles

- **`outils/appliquer.py`** : 89 entrées, 31 fichiers touchés, **0 erreur**, aucun fichier à 40 000 caractères ou plus.
- **`outils/controle.py proposition.json`** : **AUCUNE ERREUR**, avec le dépôt par défaut comme avec `--depot regles-w30`.
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`). Elles sont égales à celles qu'annonçait la vérification.

  | Fichier | Avant le tour 2 | Après le tour 2 |
  |---|---|---|
  | `cabinets-suite.md` | 23 628 | 23 580 |
  | `missions-du-cabinet.md` | 20 523 | 20 495 |

  Les plus gros fichiers de l'état complet ne bougent pas :
  - `tables-de-la-base.md` : 39 991, non touché ;
  - `administration-de-l-editeur.md` : 39 989, non touché ;
  - `commission-paiement-en-ligne.md` : 39 981 ;
  - `cabinets.md` : 39 944.
- **Anciennes formules.** Ces formules donnent **0** occurrence dans l'état complet (`CLAUDE.md` et `.claude/`) : « passage « Résiliée » », « ne l'obtient qu'après », « ceux qu'il lit (ci-dessous) », « aux rôles qui le liraient ».
- **Nouvelles formules.** Chacune se lit une fois : « tâche du départ et fin d'un lien, retrait », « le propriétaire du cabinet les trois », « montré à qui le lirait ».
- **Sources intactes.**
  - `regles-w30` est au commit 348f0bf0, sans aucune modification (`git status` vide).
  - Le dépôt réel n'a aucune modification.
- **Interdits.** Il n'y a ni adresse e-mail ni identifiant de modèle d'IA dans les fichiers du lot 2 bis.
