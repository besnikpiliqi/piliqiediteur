# W30 · lot 2 bis · vérification du tour 1

Je suis un vérificateur indépendant : je n'ai rien écrit de ce que je relis, et je ne corrige rien ici.

**Verdict : pas ok.** Je relève huit défauts, D1 à D8, tous non bloquants (§ 3).

Aucune correction n'ajoute de clause à une règle :
- six corrections retirent ou remplacent des mots dans une règle : D1, D2, D3, D5, D7 et D8 ;
- D4 et D6 ne touchent que des listes de tests ;
- D7 et D8 reformulent sans rien ajouter au sens.

Toutes les corrections, appliquées ensemble sur une copie (`/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-1/essai-corrections/`), raccourcissent les fichiers, sauf `nouveau-piliqi.md` (+10 caractères) :

| Fichier | Avant | Après |
|---|---|---|
| `cabinets-suite.md` | 23 677 | 23 628 |
| `cabinets.md` | 39 989 | 39 944 |
| `isolation-cabinets.md` | 34 416 | 34 256 |
| `production-comptable-du-cabinet.md` | 21 057 | 21 039 |
| `nouveau-piliqi.md` | 19 159 | 19 169 |

Deux corrections s'écartent de la lettre de la décision, et le coordinateur doit les accepter :
- D1 s'écarte du point 2 (« vérifie qu'aucun lien actif ne reste ») ;
- D2 s'écarte du point 1 (« tout geste et toute lecture »).

Numéro d'une entrée : son rang dans `proposition.json`, compté à partir de 0, comme dans `simplification.md`.

## 1. Contrôles refaits par mes propres scripts

Mes scripts et mes copies sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2bis-1/`. Je n'ai pas réutilisé `etat-complet/` du lot 2 bis.

- **État complet.** `outils/construire.py` copie `regles-w30` sans `.git`, puis applique les entrées :
  - `etat-complet/` : les 89 entrées du lot 2 bis ;
  - `etat-avant/` : les 89 entrées de `avant-simplification/`.

  Les deux fois : 0 erreur.
  - Chaque « avant » d'une ligne numérotée est la ligne exacte de 348f0bf0.
  - Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Aucun doublon, aucun « après » égal à son « avant », aucun saut de ligne hors du tableau de `CLAUDE.md`.
  - Aucune ligne n'est insérée au milieu d'un fichier : seulement des remplacements en place, des « fin » et deux fichiers nouveaux.
- **Comparaison des entrées une à une** avec `avant-simplification/proposition.json` :
  - 82 entrées identiques ;
  - 5 entrées changées (12, 16, 22, 26, 84), où seuls « apres » et « raison » changent ;
  - 2 entrées retirées (`isolation-et-lectures.md` l. 51, `isolation-cabinets.md` l. 44) ;
  - 2 entrées ajoutées (87 : `missions-du-cabinet.md` l. 15 ; 88 : `abonnements.md` l. 81).

  C'est exactement ce qu'annonce le § 3 de `simplification.md`.
- **Différences mot à mot entre les deux états.** Elles se limitent à 7 fichiers : `cabinets-suite.md`, `tables-de-la-base-suite.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`, `missions-du-cabinet.md`, `nouveau-piliqi.md` et `abonnements.md`. `CLAUDE.md` et `feuille-de-route.md` ne changent pas.
- **Lignes revenues à la base.**
  - `isolation-et-lectures.md` l. 51 et `isolation-cabinets.md` l. 44 sont identiques, octet pour octet, à 348f0bf0.
  - L'« après » de l'entrée 16 et la l. 16 de `tables-de-la-base-suite.md` sont identiques à leur texte d'avant le tour 6, comme le dit la raison de l'entrée 16.
- **`outils/controle.py proposition.json`** : « AUCUNE ERREUR ».
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`).
  - Les 61 fichiers de règles, `CLAUDE.md` et `feuille-de-route.md` sont tous sous 40 000.
  - Les plus gros sont `tables-de-la-base.md` (39 991) et `cabinets.md` (39 989).
  - Les chiffres du § 9 de `simplification.md` sont justes.
- **Typographie des lignes changées.**
  - Guillemets, parenthèses et accents graves sont équilibrés.
  - Il n'y a ni double espace, ni espace final, ni guillemet collé, ni mot doublé, et chaque ligne finit par un point.
  - Les codes « QW30-n » des marques existaient déjà avant la simplification.
  - « n'est plus actif » dit un état, pas un historique.
- **Interdits.**
  - Il n'y a ni adresse e-mail ni identifiant de modèle d'IA dans `proposition.json`, `simplification.md`, `couverture-lot2.tsv` et `questions-lot2.md`, ni dans les lignes changées. « claude-0 », dans les outils, n'est que le chemin du dossier de travail.
  - `regles-w30` est propre : `git status` est vide. Le dépôt réel n'a aucune modification.
- **`couverture-lot2.tsv`** passe de 988 à 987 lignes de données.
  - Ses seules lignes changées sont celles qu'annonce le § 7 de `simplification.md`.
  - Il n'y reste aucune mention d'un instant, du dernier passage ou d'un lien « né avant ».
- **`questions-lot2.md`** est identique, octet pour octet, à sa copie d'avant.

## 2. Les points 1 à 7 de la décision

1. **Un seul critère, la date d'effet.**
   - Il est écrit à `cabinets-suite.md` l. 50.
   - Le déclencheur de la répartition le lit (`tables-de-la-base-suite.md` l. 23).
   - La tâche ne fait qu'écrire l'état (l. 48) : la société « Résiliée », les invitations et demandes « Close », puis chaque lien dans sa propre transaction, l'ordre des verrous gardé.
   - Trois défauts restent : la l. 50 va contre une règle de l'éditeur (D2), deux lignes non touchées par la simplification disent encore autrement (D3, D8), et une phrase de la l. 53 se contredit (D5).
2. **Réactivation refusée tant que des liens restent.**
   - Elle est écrite à la l. 53, avec un message court et clair, son test et sa paire de concurrence.
   - Un cas de reprise de la tâche reste ouvert (D1).
   - Le test en navigateur du message manque (D6).
3. **Retraits : faits partout.**
   - Je ne trouve, dans tout l'état complet (`CLAUDE.md`, `.claude/rules/`, `feuille-de-route.md`), aucun des mots suivants : « dernier passage », « instant de la naissance », « instant du passage », « Instants du départ », « né avant », « nés avant », « né après », « clock_timestamp », « met d'abord fin », « lien du départ », « jamais touché », « reprise après une réactivation ». Aucune lecture de ces instants par `verrouiller_lien_actif` ne reste.
   - Les seules occurrences proches sont étrangères au départ : « signés avant », « publie chaque année avant », le « dernier passage » de la tâche Stripe, « Reprise après une panne » et « sa reprise après un rejet ».
   - Dans les tests, « avant le passage « Résiliée » » ne vise que le refus de la réactivation, ce qui est voulu ; D1 le retire de toute façon.
   - V7-1, V7-3 et V7-5 n'ont plus d'objet : la copie de l'instant, la clause du déclencheur et la naissance qui « met d'abord fin » ont disparu.
4. **V7-4 : écrit** à `isolation-cabinets.md` l. 81. La formule « pour les refuser » y est fautive (D7).
5. **Recherche du point 5.**
   - Dans l'état d'avant, la seule ligne qui joignait un instant retiré à la révocation est `isolation-cabinets.md` l. 81, et l'instant n'y servait qu'au départ.
   - La révocation, la radiation et la suspension n'utilisaient rien du mécanisme retiré : rien n'est à garder.
6. **Consigne de retrait : respectée** par les entrées changées. Mes corrections la suivent aussi.
7. **Onglets du dossier** : `missions-du-cabinet.md` l. 15 (entrée 87).
   - La part changée porte sa marque.
   - La règle s'accorde avec :
     - `equipe-du-cabinet.md` l. 25 (« seuls, ils n'ouvrent que la paie ou le juridique ») et l. 48 (« Page introuvable. » pour un dossier sans rôle) ;
     - `ecrans.md` l. 71 et 80 ;
     - `isolation-et-lectures.md` l. 26 (« ne vaut que pour un écran de l'espace courant que le compte n'a pas »).
   - Aucune ligne de `cabinets.md`, `isolation-cabinets.md` ou `nouveau-piliqi.md` ne dit le contraire.
   - `nouveau-piliqi.md` nomme la barre à la fin de sa ligne ajoutée, sans insertion au milieu. Une tournure y est ambiguë (D7).
   - Aucune ligne de règle ne nomme les tests de la barre (remarque R1).

## 3. Défauts

### D1 · Une tâche reprise après une réactivation repasse le cabinet « Résiliée » (non bloquant)

- **Fichiers :** `cabinets-suite.md` l. 53, 64 et 66 (entrée 12) ; `isolation-cabinets.md` l. 81 (entrée 22).
- **Lecture à la lettre.**
  - La tâche « se reprend toujours jusqu'au bout ». Elle « passe la société du cabinet « Résiliée » et rend « Close » ses invitations et demandes ouvertes, puis met fin à chacun de ses liens encore actifs ». Aucun de ces pas n'est soumis à une condition.
  - La réactivation est permise dès que la société est « Résiliée » et qu'aucun lien n'est actif, c'est-à-dire dès la fin du dernier lien. Ce n'est pas la fin de la tâche.
  - Supposons que la tâche tombe en panne après la transaction de son dernier lien, avant d'être notée finie. Le cabinet est alors réactivé, puis la tâche reprend. Elle repasse le cabinet « Résiliée », ferme ses invitations nouvelles et finit les liens nés après la réactivation.
  - `simplification.md` § 6 affirme qu'une tâche reprise après une réactivation « n'a plus rien à faire ». C'est faux à la lettre : son premier pas n'a pas de condition.
- **Correction.** Elle retire du texte. Elle s'écarte de la lettre du point 2 (« vérifie qu'aucun lien actif ne reste ») : le coordinateur doit l'accepter.
  1. `cabinets-suite.md` l. 53 : remplacer « est refusée tant que la tâche du départ ne l'a pas passée « Résiliée » ou qu'un de ses liens est actif » par « est refusée tant que la tâche du départ n'est pas finie ».
  2. `cabinets-suite.md` l. 64 : remplacer « la réactivation refusée avec son message avant le passage « Résiliée » et tant qu'un de ses liens est actif, puis permise sans aucun lien retrouvé » par « la réactivation refusée avec son message tant que la tâche n'est pas finie, puis permise sans aucun lien retrouvé ».
  3. `cabinets-suite.md` l. 66 : remplacer « réactivation d'un cabinet parti pendant la tâche du départ, refusée tant qu'un de ses liens est actif, puis permise » par « réactivation d'un cabinet parti pendant la tâche du départ, refusée tant que la tâche n'est pas finie, puis permise ».
  4. `isolation-cabinets.md` l. 81 : retirer « , et, à la réactivation d'un cabinet parti, la seule existence d'un de ses liens encore actif, pour la refuser ». La fin de la tâche se lit dans la société du cabinet elle-même : ce n'est pas une lecture hors portée. Le texte d'ensemble de la fin de ligne est en D7.
  5. Hors règles :
     - dans `simplification.md` § 6, retirer la puce « Tâche reprise après une réactivation » ;
     - dans les raisons des entrées 12 et 22, retirer la lecture des liens actifs à la réactivation.

### D2 · « Lecture seule pour tout geste du cabinet » contredit la règle de l'éditeur sur un cabinet qui n'est pas actif (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 50 (entrée 12). Voir `cabinets.md` l. 31 et 35, `cabinets-suite.md` l. 66, et `isolation-cabinets.md` l. 44.
- **Lecture à la lettre.**
  - `cabinets.md` l. 31 dit, **sans marque** à 348f0bf0, donc par décision de l'éditeur, qu'un cabinet qui n'est pas actif ne lie ni ne lit aucun client, « et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes ».
  - La l. 35 le redit. `isolation-cabinets.md` l. 44 lui ouvre, pour cela, la liste de ses liens « même quand son cabinet … n'est plus actif ».
  - La l. 50 ferme pourtant, après l'effet et avant la tâche, « tout geste du cabinet », donc aussi la fin d'un lien et le retrait d'une invitation. Elle ferme aussi « toute lecture chez un client », donc aussi la liste de la l. 44 : la ligne d'un lien appartient à la société cliente (`isolation-et-lectures.md` l. 46).
  - Une règle sans marque prime : le code permettrait ces gestes, contre la l. 50.
  - La paire de concurrence de la l. 66, « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet », suppose elle-même qu'un geste du cabinet est permis pendant la tâche.
  - `simplification.md` § 6 dit que cette liste est « une lecture dans le cabinet, pas chez un client » et que « c'est la tâche qui finit ces liens ». Les deux affirmations sont fausses à la lettre.
- **Correction.** C'est un remplacement plus court. Il s'écarte de la lettre du point 1 (« tout geste et toute lecture ») : le coordinateur doit l'accepter.
  1. `cabinets-suite.md` l. 50 : remplacer « sa société est en lecture seule pour tout geste du cabinet, ceux que permet un lien fini compris (ci-dessus, « Seulement ses clients liés »), toute lecture chez un client lui est fermée, et toute garde » par « sa société est en lecture seule, même pour les gestes que permet un lien fini (ci-dessus, « Seulement ses clients liés »), et toute garde ».
     - « Le cabinet n'est plus actif » suffit à fermer toute lecture et tout geste chez un client : `cabinets.md` l. 35 exige pour eux « un lien actif et un cabinet actif ».
     - Restent permis ce que l'éditeur garde au cabinet qui n'est pas actif : la fin de ses liens, le retrait de ses invitations et demandes, et la liste de la l. 44.
     - La paire de la l. 66 garde son objet.
  2. Hors règles : dans `simplification.md` § 6, corriger la puce « Liste des liens actifs du propriétaire ».

### D3 · « Production comptable du cabinet » met la lecture seule « au même instant » que la fin du lien (non bloquant)

- **Fichier :** `production-comptable-du-cabinet.md` l. 42 (entrée 59, « fin »). La simplification ne la touche pas, mais elle la rend fausse.
- **Lecture à la lettre.**
  - La ligne dit : « quand le lien prend fin par le départ ou la révocation du cabinet, sa société passe au même instant en lecture seule ».
  - Pour le départ, le lien finit dans la transaction de la tâche (`cabinets-suite.md` l. 35 et 48). Lue ainsi, la lecture seule ne commencerait qu'à la tâche.
  - Or la l. 50 la fait commencer à la fin du jour d'effet, « que la tâche du départ soit passée ou non ».
- **Correction** (retrait) : remplacer « sa société passe au même instant en lecture seule : tant qu'elle l'est » par « sa société est en lecture seule : tant qu'elle l'est ». Le renvoi à « Départ d'un cabinet », plus loin dans la même phrase, dit à partir de quand.

### D4 · Les tests du lendemain du jour d'effet ne couvrent pas tous les gestes fermés (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 64 (entrée 12).
- **Description.**
  - Dès le lendemain du jour d'effet, même la tâche pas encore passée, le point 1 et la l. 50 ferment chaque geste que permet un lien fini : avoir, paiement noté, lien de paiement, relance, note de la répartition, avoir d'acompte, imputation et remboursement noté d'un crédit.
  - `cabinets.md` l. 35 ferme aussi toute lecture et tout geste chez le client.
  - Le test ne nomme que la facture, une lecture, le paiement noté, l'avoir et la note de la répartition. Il manque :
    - le lien de paiement et la relance ;
    - l'avoir d'acompte ;
    - l'imputation et le remboursement noté d'un crédit ;
    - un message et un dépôt du cabinet chez son client.
- **Correction** : un terme qui couvre tout remplace l'énumération. Remplacer « et une facture, une lecture du cabinet chez son client, un paiement noté, un avoir et, sur un dossier au lien déjà terminé, une note de la répartition permis au dernier instant » par :

  « et une facture, chaque geste que permet un lien fini, la note de la répartition sur un dossier au lien déjà terminé, et une lecture, un message et un dépôt du cabinet chez son client permis au dernier instant »

### D5 · « Après son effet, la société du cabinet est « Résiliée » » contredit la suite de la même ligne (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 53 (entrée 12).
- **Lecture à la lettre.**
  - La phrase dit la société « Résiliée » dès l'effet.
  - La même ligne attend pourtant la tâche pour la réactivation. Les l. 48 et 50 disent que la tâche écrit ce passage plus tard, et qu'il ne compte pas pour la lecture seule.
- **Correction** (retrait) : remplacer « Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ; » par « Après son effet, la société du cabinet est en lecture seule comme toute société résiliée ; ». Le passage « Résiliée » est dit à la l. 48.

### D6 · Le refus de la réactivation, écran nouveau, n'a pas son test en navigateur (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 68 (entrée 12).
- **Description.**
  - La l. 68 nomme chaque écran du départ testé en navigateur, mais pas le message « Le départ de votre cabinet se termine encore : réessayez dans quelques minutes. ».
  - Ce message est pourtant un écran nouveau, nommé dans `nouveau-piliqi.md` parmi ceux qui attendent leur image.
  - Le protocole (n° 3 et 8) veut chaque geste de chaque écran testé en navigateur.
- **Correction** (liste de tests) : remplacer « de « Quitter PILIQI », et la date d'un départ confirmé » par « de « Quitter PILIQI » et du refus de la réactivation d'un cabinet dont le départ se termine encore, et la date d'un départ confirmé ».

### D7 · Deux tournures fautives : « pour les refuser » et « n'en gardant » (non bloquant)

- **`isolation-cabinets.md` l. 81 (entrée 22).**
  - Le texte dit « à toute naissance d'un lien et à toute garde « cabinet actif », pour les refuser au cabinet qui n'est plus actif ». Le pronom « les » reprend la naissance et **la garde**, or on ne refuse pas une garde.
  - Correction (retrait) : retirer « , pour les refuser au cabinet qui n'est plus actif ».
  - Avec la correction 4 de D1, la fin de la ligne devient : « cette date, même après l'effet du départ, à toute naissance d'un lien et à toute garde « cabinet actif » (voir `cabinets-suite.md`, « Départ d'un cabinet ») (départ et client prévenu : décision de Claude, option recommandée ; lectures après l'effet du départ : décision de Claude). »
- **`nouveau-piliqi.md` fin (entrée 84).**
  - Le texte dit « la barre d'onglets d'un dossier selon le rôle du membre, la maquette n'en gardant qu'une page de refus, en exemple ». Le pronom « en » renvoie à la barre, qui n'a pas de page de refus.
  - Correction : remplacer « la maquette n'en gardant qu'une page de refus, en exemple » par « la maquette ne gardant qu'une page de refus d'un onglet, en exemple ».

### D8 · La définition du cabinet actif ne connaît pas le départ (non bloquant)

- **Fichier :** `cabinets.md` l. 35 (entrée 5). Voir `cabinets-suite.md` l. 21 et 50.
- **Lecture à la lettre.**
  - La ligne définit : « un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé ».
  - Entre l'effet du départ et le passage de la tâche, la société n'est pas encore « Résiliée » : à la lettre, ce cabinet est encore actif.
  - La l. 50 dit le contraire, et `cabinets-suite.md` l. 21 renvoie justement la garde « cabinet actif » des fiches et des factures à `cabinets.md`.
- **Correction.** Le fichier, à 39 989, n'a plus de marge : la correction doit le raccourcir. Elle le fait passer à 39 944.
  - Remplacer « ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif » par « ni suspendu, ni parti, ni résilié, ni révoqué, ni clos, ni effacé, même sans établissement ouvert ».
  - « Parti » renvoie au départ, que la puce mère de la l. 34 envoie à `cabinets-suite.md`. « Même sans établissement ouvert » dit la même chose que la tournure qu'il remplace.

## 4. Remarques (pas des défauts)

- **R1 · Tests de la barre d'onglets selon le rôle.**
  - Aucune ligne de règle ne les nomme. `missions-du-cabinet.md`, `equipe-du-cabinet.md` et `ecrans.md` n'ont pas de liste de tests, et le protocole (n° 3 et 8) les exige déjà.
  - Le lot qui code les dossiers devra tester, en navigateur :
    - les onglets que voit chaque rôle ;
    - l'adresse tapée à la main par un autre rôle (« Cette page n'est pas ouverte à votre compte. ») ;
    - le propriétaire sans rôle ;
    - la mission non prévue et le partage non accordé, montrés aux seuls rôles qui les liraient.
- **R2 · « quelques minutes ».** Le message du refus de la réactivation promet quelques minutes. Si la tâche est en panne plus longtemps, la promesse ne tient que parce qu'elle se reprend d'elle-même. Rien n'est à changer dans les règles.
- **R3 · Facture à cheval sur minuit.** La remarque R3 du tour 7 reste valable : le contrôle « cabinet actif » et la date de la facture doivent venir du même instant de la transaction. C'est à écrire dans la fiche du geste.
