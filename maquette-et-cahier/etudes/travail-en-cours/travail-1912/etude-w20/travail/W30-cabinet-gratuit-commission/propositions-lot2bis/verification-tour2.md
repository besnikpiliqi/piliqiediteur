# W30 · lot 2 bis · vérification du tour 2

Je suis un vérificateur indépendant : je n'ai rien écrit de ce que je relis, et je ne corrige rien ici.

**Verdict : pas ok.** Je relève trois défauts, V2-1 à V2-3, tous non bloquants (§ 3).

- Chaque correction raccourcit une règle ou allonge seulement une liste de tests.
  - V2-1 retire des mots.
  - V2-2 remplace des mots par des mots plus courts.
  - V2-3 ajoute 15 caractères à une liste de tests, sans toucher une règle.
- Appliquées ensemble sur une copie (`/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-2/essai-corrections/`), elles donnent :
  - `outils/controle.py` : « AUCUNE ERREUR » ;
  - `cabinets-suite.md` : 23 628 → 23 580 caractères ;
  - `missions-du-cabinet.md` : 20 523 → 20 495 caractères.

Numéro d'une entrée : son rang dans `proposition.json`, compté à partir de 0, comme dans `simplification.md`.

## 1. Contrôles refaits par mes propres scripts

Mes scripts et mes copies sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-2/`. Je n'ai pas réutilisé `etat-complet/` du lot 2 bis.

- **État complet.** `outils/construire.py` copie `regles-w30` sans `.git`, puis applique les entrées.
  - `etat-complet/` : les 89 entrées du lot 2 bis.
  - `etat-avant/` : les 89 entrées de `avant-simplification/`.
  - `etat-tour1/` : les 89 entrées de `avant-correction-tour1/`.

  Les trois fois : 0 erreur.
  - Chaque « avant » d'une ligne numérotée est la ligne exacte de 348f0bf0.
  - Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a ni doublon, ni « après » égal à son « avant ».
- **Aucune ligne insérée au milieu d'un fichier.** Les entrées ne font que :
  - des remplacements en place ;
  - des « fin » ;
  - deux fichiers nouveaux ;
  - les deux lignes du tableau de `CLAUDE.md` (entrées 32 et 33), ajoutées par le lot 2, non touchées ici, et permises par `controle.py`.
- **`regles-w30`** est au commit 348f0bf0, sans aucune modification (`git status` vide).
- **Comparaison des entrées une à une** (`outils/comparer.py`).
  - Avec `avant-simplification/proposition.json`, qui est identique au `proposition.json` du lot 2 :
    - 7 entrées changent (5, 12, 16, 22, 26, 59, 84), seulement dans « apres » et « raison » ;
    - 2 entrées sont retirées (`isolation-et-lectures.md` l. 51, `isolation-cabinets.md` l. 44) ;
    - 2 entrées sont ajoutées (87 : `missions-du-cabinet.md` l. 15 ; 88 : `abonnements.md` l. 81) ;
    - les 80 autres sont identiques sur les six clés.
  - Avec `avant-correction-tour1/proposition.json`, seules changent les entrées 5, 12, 22, 59 et 84 (« apres » et « raison ») et 88 (« raison »).

  C'est exactement ce qu'annoncent `simplification.md` (§ 3 et § 11) et `reponses-tour1.md`.
- **Différences mot à mot des entrées 5, 12, 16, 22, 26 et 59** avec `avant-simplification` : chaque écart est annoncé et fondé.
  - L'« après » de l'entrée 16 et la l. 16 de `tables-de-la-base-suite.md` sont identiques à leur texte de `propositions-lot2/avant-correction-tour6/`, comme le disent leurs raisons.
  - `isolation-cabinets.md` l. 44 et `isolation-et-lectures.md` l. 51 sont identiques, octet pour octet, à 348f0bf0.
- **`outils/controle.py proposition.json`** donne « AUCUNE ERREUR », avec le dépôt par défaut comme avec `--depot regles-w30`.
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`).
  - Les 61 fichiers de règles et `CLAUDE.md` sont tous sous 40 000.
  - Les plus gros : `tables-de-la-base.md` 39 991 (non touché), `administration-de-l-editeur.md` 39 989, `commission-paiement-en-ligne.md` 39 981, `cabinets.md` 39 944.
  - Les chiffres du § 9 de `simplification.md` sont justes.
- **Typographie des entrées 5, 12, 16, 22, 26, 59, 84, 87 et 88.**
  - Guillemets, parenthèses et accents graves sont équilibrés.
  - Il n'y a ni double espace, ni espace final, ni apostrophe courbe, ni mot doublé, ni espace insécable (la base n'en a pas non plus).
  - Les marques suivent les formes existantes : « (barre selon le rôle : décision de Claude) », « (lectures après l'effet du départ : décision de Claude) », « (cabinet parti : décision de Claude) ».
- **Interdits.** Il n'y a ni adresse e-mail ni identifiant de modèle d'IA dans `proposition.json`, `simplification.md`, `reponses-tour1.md`, `couverture-lot2.tsv` et `questions-lot2.md`. Les seules adresses de l'état complet sont celles de 348f0bf0 (`connexion-et-securite.md`, `.claude/skills/`).
- **`couverture-lot2.tsv`.**
  - Ses lignes changées sont les seules qu'annonce le § 7 de `simplification.md` (28, 76, 241, 385, 796, 842, et 989 retirée).
  - Il n'y reste ni « dernier passage », ni « instant de la naissance », ni « Instants du départ », ni « T7- ».
  - **`questions-lot2.md`** est identique, octet pour octet, à sa copie d'avant.
- **Lignes de « réactivation » des autres thèmes.** J'ai relu :
  - `societe-et-etablissements.md` l. 55 ;
  - `comptes-et-equipe.md` l. 86 ;
  - `vitesse-et-tables-de-totaux.md` l. 90 ;
  - `emails-audit-fichiers.md` l. 49 ;
  - `abonnements-formules.md` l. 15 ;
  - `abonnements.md` l. 20 ;
  - `demandes-repetees.md` l. 27.

  Aucune ne rend sans condition la réactivation d'un cabinet parti, ni ne lie la lecture seule au seul état « Résiliée ».

## 2. Les points 1 à 7 de la décision

1. **Un seul critère, la date d'effet.**
   - Il est écrit à `cabinets-suite.md` l. 50 : dès la fin du jour d'effet, en instants UTC au calendrier du siège, que la tâche soit passée ou non.
   - `cabinets.md` l. 35 nomme le cabinet parti parmi ceux qui ne sont pas actifs.
   - Le déclencheur de la répartition lit cette date (`tables-de-la-base-suite.md` l. 23).
   - La tâche ne fait qu'écrire l'état (l. 48), l'ordre des verrous gardé.
   - Un reste contredit ce critère dans la liste de concurrence : V2-1.
2. **Réactivation refusée tant que le départ se termine.**
   - Elle est écrite à la l. 53 : verrou en écriture et message court, en français clair.
   - Elle a ses tests à la l. 64, sa paire à la l. 66 et son test en navigateur à la l. 68.
   - `abonnements.md` l. 81 y renvoie.
   - La condition est « tant que la tâche du départ n'est pas finie », et non « qu'aucun lien actif ne reste » (D1 du tour 1) : voir R1.
3. **Retraits : faits partout.**
   - Dans l'état complet (`CLAUDE.md`, `.claude/rules/`, `feuille-de-route.md`), aucune occurrence de ces mots : « instant de la naissance », « instant du passage », « Instants du départ », « né avant », « né après », « clock_timestamp », « met d'abord fin », « lien du départ », « liens du départ », « jamais touché », « tient pour fini », « ne s'ouvre plus au cabinet », « lien nouveau », « après une réactivation », « horloge de la base ».
   - Les occurrences proches sont étrangères au départ :
     - « dernier passage » : la tâche Stripe de `commission-paiement-en-ligne.md` l. 33 ;
     - « nés avant » et « née avant » : en fait « signés avant » et « publie chaque année avant » ;
     - « reprise après » : `demandes-repetees.md` l. 26 et `feuille-de-route.md` l. 30.
   - La seule mention restante d'un « passage « Résiliée » » est le bras de V2-1.
   - V7-1, V7-3 et V7-5 n'ont plus d'objet.
4. **V7-4.** C'est écrit à `isolation-cabinets.md` l. 81, sans « pour les refuser ».
5. **Recherche du point 5.**
   - Dans `avant-simplification`, les instants retirés ne se trouvaient qu'aux entrées 12, 16, 22, 26, 87 et 88.
   - Partout, ils ne servaient qu'au départ.
   - La révocation, la radiation et la suspension n'en utilisaient rien : rien n'est à garder.
6. **Consigne de retrait.** Elle est respectée par les entrées changées. Mes corrections la suivent aussi.
7. **Onglets du dossier** (`missions-du-cabinet.md` l. 15, entrée 87).
   - La règle est écrite et s'accorde avec :
     - `equipe-du-cabinet.md` l. 25 et 48 ;
     - `ecrans.md` l. 71 et 80 ;
     - `isolation-et-lectures.md` l. 26 ;
     - `nouveau-piliqi.md` l. 43, qui nomme la barre selon le rôle, sans insertion au milieu.
   - Aucune ligne de `cabinets.md`, `isolation-cabinets.md`, `equipe-du-cabinet.md`, `ecrans.md` ni aucune liste de tests ne dit le contraire.
   - Lue à la lettre, une tournure retire au propriétaire sans rôle un onglet qu'il voit aujourd'hui : V2-2.

## 3. Défauts

### V2-1 · Un bras de la paire « tâche du départ et naissance d'un lien » juge selon l'ordre face à la tâche (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 66 (entrée 12).
- **Lecture à la lettre.**
  - La paire dit : « tâche du départ et naissance d'un lien, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche, ou qui ne l'obtient qu'après le passage « Résiliée », refusée ».
  - Dans le second bras, une naissance jugée au dernier instant du jour d'effet est refusée parce que la tâche est passée avant elle.
  - Cela contredit le critère unique de la l. 50, « que la tâche du départ soit passée ou non ».
  - Cela contredit aussi la paire voisine de la même ligne : « la facture émise ou refusée selon l'instant où elle est jugée, que la tâche soit passée ou non ».
  - Deux gestes jugés au même instant auraient donc deux issues opposées.
  - Et si « jugée » désigne l'instant de la relecture sous verrou, le second bras décrit un cas impossible : la relecture suit le verrou, et le passage « Résiliée » vient après la fin du jour d'effet.
  - C'est la dernière mention d'un « passage « Résiliée » » dans l'état complet : un reste de la fenêtre.
- **Correction (retrait).** Dans l'« après » de l'entrée 12, l. 66, remplacer :

  « , ce lien fini par la tâche, ou qui ne l'obtient qu'après le passage « Résiliée », refusée, fin du lien et fermeture »

  par :

  « , ce lien fini par la tâche, fin du lien et fermeture »

  La naissance refusée au premier instant du lendemain, la tâche pas encore passée, reste testée à la l. 64 (« la naissance refusée par chaque chemin »).
- **Hors règles.**
  - Dans la raison de l'entrée 12, retirer « , ou qui ne l'obtient qu'après le passage, refusée ».
  - Dans `simplification.md` § 9, la taille de `cabinets-suite.md` devient 23 580 avec V2-3.

### V2-2 · Le propriétaire du cabinet sans rôle perd l'onglet d'une mission non prévue (non bloquant)

- **Fichier :** `missions-du-cabinet.md` l. 15 (entrée 87).
- **Lecture à la lettre.**
  - La barre montre au propriétaire « ceux qu'il lit (ci-dessous) ».
  - La dernière phrase dit qu'il les lit « aux mêmes conditions (mission prévue et, pour un client lié, partage accordé) ».
  - L'onglet qui dit ce qui manque n'est « montré [qu']aux rôles qui le liraient ». Le propriétaire sans rôle n'est pas l'un de ces rôles.
  - Quand la lettre ne prévoit pas la mission, ou que le client n'accorde pas le partage, le propriétaire sans rôle ne lit donc pas l'onglet, et la barre ne le lui montre pas.
  - À 348f0bf0, il voyait cet onglet, avec sa page « La lettre de mission de ce dossier ne prévoit pas […]. ».
  - Le point 7 veut qu'il garde ce qu'il lit aujourd'hui.
- **Correction (deux remplacements plus courts)** dans l'« après » de l'entrée 87 :
  1. remplacer « et le propriétaire du cabinet ceux qu'il lit (ci-dessous) ; » par « et le propriétaire du cabinet les trois ; » ;
  2. remplacer « Sinon l'onglet, montré aux rôles qui le liraient, dit ce qui manque » par « Sinon l'onglet, montré à qui le lirait, dit ce qui manque ».

  Relue après correction, la ligne garde tout ce que demande le point 7 :
  - chaque membre ne voit que les onglets que son rôle ouvre ;
  - l'adresse tapée à la main par un autre rôle ouvre « Cette page n'est pas ouverte à votre compte. » ;
  - l'onglet d'une mission non prévue reste montré à qui le lirait, propriétaire compris, avec sa page ;
  - le propriétaire sans rôle garde les trois onglets, et la dernière phrase, inchangée, dit ce qu'il y lit.
- **Hors règles.**
  - Dans la raison de l'entrée 87, remplacer « (« et le propriétaire du cabinet ceux qu'il lit (ci-dessous) », et la dernière phrase de la ligne, inchangée) » par « (« et le propriétaire du cabinet les trois », et la dernière phrase de la ligne, inchangée) ».
  - Remplacer aussi « reste montré, comme aujourd'hui, aux rôles qui le liraient » par « reste montré, comme aujourd'hui, à qui le lirait ».
  - Dans `simplification.md`, mettre en accord la ligne de l'entrée 87 au § 3 et la taille de `missions-du-cabinet.md` au § 9, qui devient 20 495.

### V2-3 · La paire « tâche du départ et fin d'un lien par le cabinet » manque (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 66 (entrée 12). Voir `cabinets.md` l. 31 et 35, `cabinets-suite.md` l. 50, et `isolation-cabinets.md` l. 44.
- **Ce qui manque.**
  - Depuis D2 (tour 1), le propriétaire d'un cabinet parti peut, après l'effet du départ et avant la tâche, mettre fin à ses liens.
  - Ce geste est permis par `cabinets.md` l. 31, règle de l'éditeur, et l. 35, comme pour un cabinet suspendu, lui aussi en lecture seule.
  - C'est un cas nouveau : avant la simplification, un lien du départ était tenu pour fini au cabinet dès le passage « Résiliée ».
  - La fin de ce lien par le cabinet et celle de la tâche se croisent sur les mêmes verrous (société cliente, lien, dossier). La seconde doit trouver le lien déjà fini : son montant à régler ne doit être ni compté deux fois, ni écrasé, et le client ne doit pas recevoir deux fois l'avis de fin.
  - `reponses-tour1.md` le relève lui-même (« Un point à signaler »), mais n'a rien ajouté.
  - Le protocole (n° 3) veut la concurrence de chaque cas.
- **Correction (liste de tests seulement).** Dans l'« après » de l'entrée 12, l. 66, remplacer :

  « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet »

  par :

  « tâche du départ et fin d'un lien, retrait d'une invitation ou refus d'une demande par le cabinet »

  La paire suppose elle-même que ces gestes restent permis après l'effet, la tâche pas encore passée. Aucune règle ne change.
- **Hors règles.**
  - Dans la raison de l'entrée 12, nommer cette paire.
  - Dans `reponses-tour2.md`, dire qu'elle est ajoutée. `reponses-tour1.md` est le journal du tour 1 et ne se touche pas.

## 4. Remarques (pas des défauts)

- **R1 · Deux écarts à la lettre de la décision, à accepter par le coordinateur.** Ils sont annoncés et fondés dans `simplification.md` § 11 et `reponses-tour1.md`.
  - **D1, point 2.** La réactivation attend que la tâche du départ soit finie, au lieu de vérifier qu'aucun lien actif ne reste.
    - Cette condition est plus stricte : une tâche finie ne laisse aucun lien actif.
    - Elle ferme le cas de la tâche reprise après une réactivation.
    - Elle évite aussi une lecture hors portée de la table des liens.
  - **D2, point 1.** Après l'effet, la société du cabinet est en lecture seule, « même pour les gestes que permet un lien fini », au lieu de « tout geste et toute lecture ».
    - Ce choix vient de `cabinets.md` l. 31, règle de l'éditeur, sans marque à 348f0bf0.
    - La lecture chez le client reste fermée, parce que le cabinet n'est plus actif.
- **R2 · Où s'écrit la fin de la tâche.**
  - La règle dit « tant que la tâche du départ n'est pas finie », mais aucune règle ne dit où cette fin s'écrit.
  - La note de `simplification.md` § 6 (fin écrite sur la société du cabinet, sous son verrou) ne restera pas dans le dépôt.
  - Selon le point 6, rien n'est à ajouter. Le lot qui code le départ doit le prévoir, sans lire la table des liens d'autres sociétés.
- **R3 · Révocation d'un cabinet dont le départ est confirmé.**
  - Le premier pas de la tâche (« passe la société du cabinet « Résiliée » ») n'a pas de condition. Lu à la lettre, il pourrait faire passer « Révoquée » à « Résiliée », et rouvrir une réactivation que `abonnements.md` l. 81 refuse.
  - Ce premier pas était déjà sans condition dans `avant-simplification` : ce lot ne l'a pas créé.
  - À 348f0bf0, je n'ai trouvé, dans `abonnements.md`, `administration-de-l-editeur.md` et `societe-et-etablissements.md`, aucune règle qui dise ce que devient une résiliation à venir quand la société est révoquée (recherche de « révo » avec « résili », « à venir » et « annul »). Le même manque vaut donc pour toute société. Ce n'est pas un défaut de ce lot.
- **R4 · « toute garde qui lit » (l. 50).**
  - L'« À faire » de ce qui reste à régler et le contrôle de chaque nuit lisent aussi la lecture seule (`tables-de-la-base-suite.md` l. 24, `production-comptable-du-cabinet.md` l. 42), sans être des gardes.
  - Comme la l. 50 dit la société en lecture seule dès la fin du jour d'effet, ils la lisent ainsi, à la lettre. Rien n'est à changer.
  - Si le coordinateur veut lever tout doute, « toute garde qui lit » peut devenir « tout ce qui lit », plus court.
- **R5 · Instant de la décision.** La remarque R3 des tours précédents reste à écrire dans la fiche du geste : le contrôle « cabinet actif » et la date d'une facture viennent du même instant.
- **R6 · Tests de la barre d'onglets selon le rôle.**
  - Aucune ligne de règle ne nomme ces tests : `missions-du-cabinet.md`, `equipe-du-cabinet.md` et `ecrans.md` n'ont pas de liste de tests.
  - Le protocole (n° 3 et 8) les exige déjà, en navigateur : les onglets que voit chaque rôle, l'adresse tapée à la main par un autre rôle, le propriétaire sans rôle, la mission non prévue et le partage non accordé.
  - C'est la remarque R1 du tour 1. Ce n'est pas un défaut.

## 5. Fichiers

- Ce rapport : `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis/verification-tour2.md`.
- Mes scripts : `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-2/outils/`.
  - `construire.py` construit l'état complet.
  - `comparer.py` compare les entrées une à une.
  - `corriger.py` applique V2-1 à V2-3 sur une copie, chaque texte remplacé lu une seule fois.
- Les états reconstruits : `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-2/etat-complet/`, `etat-avant/` et `etat-tour1/`.
- L'essai des corrections : `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-2/essai-corrections/` (`proposition.json` et `etat/`).
