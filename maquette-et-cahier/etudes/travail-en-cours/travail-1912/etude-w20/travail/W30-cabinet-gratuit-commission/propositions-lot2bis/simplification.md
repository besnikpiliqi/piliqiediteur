# Lot 2 bis de W30 : départ d'un cabinet simplifié et onglets du dossier selon le rôle

Ce dossier reprend les 89 entrées du lot 2 (`propositions-lot2/proposition.json`), écrites sur les règles du commit 348f0bf0. Il applique deux décisions de Claude :

- le départ d'un cabinet n'a plus de fenêtre à régler entre la date d'effet et le passage de la tâche ;
- dans un dossier, un membre ne voit que les onglets que son rôle ouvre (question QW26).

Les copies d'avant sont dans `avant-simplification/`, en lecture seule, et ne bougent plus.

Les défauts D1 à D8 de la vérification du tour 1 (`verification-tour1.md`) sont corrigés dans `proposition.json` par `outils/corriger_tour1.py`, et ce fichier est mis à jour ; les copies d'avant ces corrections sont dans `avant-correction-tour1/`. Le § 11 les résume, et `reponses-tour1.md` les reprend un à un.

Les défauts V2-1 à V2-3 de la vérification du tour 2 (`verification-tour2.md`) sont corrigés de même par `outils/corriger_tour2.py` ; les copies d'avant ces corrections sont dans `avant-correction-tour2/`. Le § 12 les résume, et `reponses-tour2.md` les reprend un à un.

Numéro d'une entrée : c'est son rang dans `proposition.json`, compté à partir de 0, comme dans `outils/simplifier.py`. `outils/controle.py` compte à partir de 1 : il affiche donc ce numéro plus 1.

## 1. Ce qui est retiré

Le lot 2 avait réglé la fenêtre clause par clause, de la vérification du tour 4 à celle du tour 7, sans arriver au bout. Chaque tour trouvait un nouveau cas. La fenêtre est donc supprimée.

Ces pièces disparaissent partout, avec leurs tests :

- l'instant de la naissance d'un lien, et l'instant du dernier passage « Résiliée » de la société du cabinet ;
- la copie de l'instant de la naissance sur le dossier, avec sa colonne, ses contraintes et ses déclencheurs. C'était la puce « Instants du départ d'un cabinet » de `tables-de-la-base-suite.md` ;
- dans le déclencheur « Dossier au lien terminé », la clause sur un dossier encore lié né avant le dernier passage « Résiliée » ;
- la règle qui fermait au cabinet un lien né avant le dernier passage « Résiliée ». La garde « client lié » la lisait, par `verrouiller_lien_actif`, à `isolation-cabinets.md` l. 39 et l. 44 et à `isolation-et-lectures.md` l. 51 ;
- la naissance d'un nouveau lien qui mettait d'abord fin au lien du départ ;
- la phrase « un lien né après une réactivation n'est jamais touché » ;
- la tâche du départ arrêtée, puis reprise après une réactivation ;
- les tests et les cas de concurrence qui ne servaient qu'à ces pièces : `cabinets-suite.md` l. 64 et l. 66, et les tests de la puce retirée.

## 2. Ce qui les remplace

### Un seul critère, la date d'effet

Il est écrit à `cabinets-suite.md` l. 50.

- Le cabinet n'est plus actif dès la fin du jour d'effet. Le moment se compte en instants UTC, au calendrier du siège.
- Cela vaut que la tâche du départ soit passée ou non, et jusqu'à la réactivation.
- Sa société est alors en lecture seule, même pour les gestes que permet un lien fini : avoir, paiement noté, lien de paiement, relance, note de la répartition, avoir d'acompte, imputation ou remboursement noté d'un crédit.
- Le cabinet n'étant plus actif, toute lecture et tout geste chez un client lui sont fermés (`cabinets.md` l. 35, dont la définition du cabinet actif nomme le cabinet parti), même si la ligne du lien dit encore « actif » parce que la tâche n'est pas passée.
- Son propriétaire garde ce que l'éditeur laisse au cabinet qui n'est pas actif : mettre fin à ses liens et retirer ses invitations et demandes ouvertes (`cabinets.md` l. 31 et 35), avec la liste de ses liens (`isolation-cabinets.md` l. 44).
- Toute garde qui lit que le cabinet est actif, ou que sa société est en lecture seule, lit cette date. Le déclencheur de la répartition en fait partie (`tables-de-la-base-suite.md` l. 23).
- La paire de concurrence « départ et facture au jour d'effet » se juge donc par l'instant de la facture, plus par son ordre face à la tâche (`cabinets-suite.md` l. 66). La paire « tâche du départ et naissance d'un lien » ne garde que la naissance qui tient déjà le verrou partagé, ce lien fini par la tâche (V2-1).

### La tâche du départ écrit seulement l'état

Elle est décrite à `cabinets-suite.md` l. 48. Dans l'ordre :

1. Elle passe la société du cabinet « Résiliée ».
2. Elle rend « Close » ses invitations et demandes ouvertes.
3. Elle met fin à chacun de ses liens encore actifs, chacun dans sa propre transaction.

L'ordre des verrous ne change pas : société cliente, puis lien, puis dossier. La tâche se reprend toujours jusqu'au bout.

### La réactivation attend la fin du départ

Elle est décrite à `cabinets-suite.md` l. 53.

- Elle verrouille en écriture la société du cabinet.
- Elle est refusée tant que la tâche du départ n'est pas finie. La fin de la tâche se lit dans la société du cabinet elle-même.
- Le refus s'affiche ainsi : « Le départ de votre cabinet se termine encore : réessayez dans quelques minutes. »
- Après une réactivation, tout lien est donc neuf. Un cabinet réactivé ne retrouve aucun lien : cette règle existait déjà et reste.
- `abonnements.md` l. 81 renvoie à cette règle.

### Une lecture nommée à `isolation-cabinets.md` l. 81 (défaut V7-4)

La date du départ est lue aussi après son effet, par toute naissance d'un lien et par toute garde « cabinet actif ». La réactivation ne lit aucun lien : la fin de la tâche est dans la société du cabinet.

## 3. Entrée par entrée

### Entrées changées (7)

| N° | Fichier | Ligne | Ce qui change | Pourquoi |
|---|---|---|---|---|
| 5 | `cabinets.md` | 35 | La définition du cabinet actif nomme aussi le cabinet parti, et « même sans établissement ouvert » remplace la fin de la définition, de même sens (D8). `cabinets.md` passe de 39 989 à 39 944 caractères. | Point 1 : la définition disait encore actif, entre l'effet du départ et la tâche, un cabinet que `cabinets-suite.md` l. 50 dit ne plus l'être. |
| 12 | `cabinets-suite.md` (nouveau) | l. 48, 50, 53, 64, 66, 68 | l. 48 : la tâche passe « Résiliée », ferme invitations et demandes, puis finit chaque lien dans sa transaction et se reprend jusqu'au bout. Les instants et la naissance qui « met d'abord fin » sont retirés. l. 50 : le critère de la date d'effet ; la société du cabinet en lecture seule, même pour les gestes que permet un lien fini (D2). l. 53 : la société en lecture seule après l'effet, sans la dire « Résiliée » avant la tâche (D5), et la réactivation refusée tant que la tâche du départ n'est pas finie, avec son message (D1). l. 64 et 66 : tests et concurrence ramenés au nouveau critère (D1, D4) ; l. 68 : le refus de la réactivation testé en navigateur (D6) ; dans la paire « départ et facture au jour d'effet », la facture est émise ou refusée selon l'instant où elle est jugée, que la tâche soit passée ou non, et non plus selon l'ordre. l. 66 encore : dans la paire « tâche du départ et naissance d'un lien », le bras de la naissance qui n'obtient le verrou qu'après le passage « Résiliée » est retiré (V2-1), et la paire « tâche du départ et fin d'un lien par le cabinet » s'ajoute (V2-3). Raison : les passages des tours 4 à 7 qui ne servaient qu'à la fenêtre sont retirés, un paragraphe « Simplification » s'ajoute. | Points 1, 2 et 3. Défaut V7-2 réglé. V7-1, V7-3 et V7-5 n'ont plus d'objet. |
| 16 | `isolation-cabinets.md` | 39 | La lecture de l'instant de la naissance du lien est retirée. La garde « client lié » relit seulement l'état du lien. Le texte redevient celui d'avant le tour 6, vérifié par le script. | Point 3. |
| 22 | `isolation-cabinets.md` | 81 | Les instants lus par la tâche et par la naissance sont retirés. La date du départ est lue même après son effet, par toute naissance d'un lien et toute garde « cabinet actif ». La réactivation ne lit aucun lien (D1), et « pour les refuser » est retiré (D7). La partie nouvelle porte la marque « lectures après l'effet du départ : décision de Claude ». | Point 4 (V7-4). |
| 26 | `tables-de-la-base-suite.md` (nouveau) | l. 16, 23, ancienne l. 27 | l. 16 : la clause du déclencheur « Dossier au lien terminé » sur un dossier lié né avant le dernier passage est retirée. l. 23 : « départ du cabinet ayant pris effet compris » s'ajoute au cas « en lecture seule ». La puce « Instants du départ d'un cabinet » est retirée : le fichier passe de 27 à 26 lignes. C'est un fichier nouveau, donc aucun numéro de ligne d'un fichier existant ne bouge. | Point 3. V7-2 réglé dans la table de la répartition. V7-1 et V7-3 n'ont plus d'objet. |
| 59 | `production-comptable-du-cabinet.md` (fin) | fin | « sa société est en lecture seule », sans « au même instant » (D3). | Point 1 : au départ, le lien finit dans la transaction de la tâche, alors que la lecture seule commence dès la fin du jour d'effet. |
| 84 | `nouveau-piliqi.md` (fin) | fin | Le titre devient « Écrans du cabinet en attente d'image ». La liste nomme aussi le refus de la réactivation d'un cabinet dont le départ se termine encore, et la barre d'onglets d'un dossier selon le rôle du membre, la maquette ne gardant qu'une page de refus d'un onglet, en exemple (D7). Ce sont les 46 pages de refus du lot W26a, dont une seule reste. Cette part porte la marque « (barre selon le rôle et page de refus gardée : décision de Claude) ». La ligne 42 (commission) n'est pas touchée : le lot 1 bis la réécrit. | Point 7, et protocole n° 8 : un écran ne se code qu'une fois son image acceptée. |

### Entrées retirées (2)

| Ancien n° | Fichier | Ligne | Pourquoi |
|---|---|---|---|
| 87 | `isolation-et-lectures.md` | 51 | Elle ne faisait qu'ajouter l'instant de la naissance du lien et le dernier passage « Résiliée » (tour 6, T6-1 et T6-4). Sans eux, la ligne redevient celle de 348f0bf0 : comparée octet par octet, elle est identique. |
| 88 | `isolation-cabinets.md` | 44 | Elle ne faisait qu'ajouter l'instant de la naissance à la liste des liens actifs du propriétaire (tour 7, T7-1). Sans lui, la ligne redevient celle de 348f0bf0 : comparée octet par octet, elle est identique. |

Ces deux entrées étaient les dernières de la liste. Leur retrait ne décale donc aucun autre numéro.

### Entrées ajoutées (2)

| N° | Fichier | Ligne | Ce qu'elle dit | Pourquoi |
|---|---|---|---|---|
| 87 | `missions-du-cabinet.md` | 15 | Dans la barre d'onglets d'un dossier, un membre ne voit que les onglets que son rôle ouvre : « Paie et DSN » au gestionnaire de paie et au signataire, « Juridique » au juriste et au signataire, « Conseil et IS » aux rôles qui tiennent la comptabilité du dossier. Le propriétaire du cabinet voit les trois (V2-2). Un autre rôle qui tape à la main l'adresse d'un onglet ouvre seulement « Cette page n'est pas ouverte à votre compte. ». L'onglet d'une mission que la lettre ne prévoit pas, ou d'un partage que le client n'accorde pas, reste montré à qui le lirait, propriétaire compris, avec sa page qui dit ce qui manque (V2-2). Le propriétaire sans rôle garde ce qu'il lit aujourd'hui. Seule la partie changée porte la marque « (barre selon le rôle : décision de Claude) ». | Point 7 (QW26). « onglet » et « Cette page n'est pas ouverte à votre compte. » ont été cherchés dans tous les fichiers de règles : aucune autre ligne ne disait le contraire. `equipe-du-cabinet.md` l. 25 et 48 et `ecrans.md` l. 71 et 80 vont dans le même sens. `equipe-du-cabinet.md` l. 44 et 64, `isolation-cabinets.md` l. 27 et 40 et `echanges-cabinet-client.md` l. 25 disent ce qu'un onglet lit ou où mène une carte. `missions-du-cabinet.md` l. 50 parle du menu de l'espace, pas de la barre. |
| 88 | `abonnements.md` | 81 | Un court renvoi : un cabinet parti se réactive seulement une fois son départ terminé (voir `cabinets-suite.md`). La marque de l'éditeur de la ligne reste, et la partie nouvelle porte « cabinet parti : décision de Claude ». | La ligne disait sans réserve « reprend son abonnement le jour même ». Le renvoi évite la contradiction avec le refus de `cabinets-suite.md` l. 53. |

### Entrées inchangées (80)

Les 80 autres entrées sont identiques à `avant-simplification/proposition.json` pour chaque clé (fichier, ligne, avant, après, raison, questions). Le script l'a vérifié en les comparant une à une.

## 4. Recherche du point 5

La recherche a porté sur le texte « après » de chaque entrée, avant et après la simplification.

| Mot cherché | Entrées avant | Entrées après |
|---|---|---|
| « dernier passage « Résiliée » » | 12, 22, 26, 87 | aucune |
| « instant de la naissance » | 12, 16, 22, 26, 87, 88 | aucune |

Pour les autres mots, voici où ils restent et pourquoi :

- **« réactiv »** reste aux entrées 12, 17, 26, 29, 41, 75, 77, 84 et 88. Aux entrées 17, 26 et 29, c'est le montant à régler recalculé, le verrou `FOR NO KEY UPDATE` et « réactiver ne fait revivre aucun lien ». Aux entrées 41, 75 et 77, il s'agit des comptes des membres et des méthodes du cabinet. Rien n'y utilise une pièce retirée.
- **« révocation »** et **« radiation »** restent aux entrées 4, 12, 20, 22, 26, 52, 59 et 64. Ni la révocation ni la radiation n'utilisaient les instants. Une société révoquée ne se réactive jamais, et la radiation ne lit aucun instant. Rien n'est à réécrire.
- **« suspension »** reste aux entrées 3, 4, 12, 17, 26, 28, 63 et 75. La levée de la suspension garde son verrou et le recalcul du montant à régler. Rien n'y tenait à la fenêtre du départ.

## 5. Défauts de la vérification du tour 7

| Défaut | État |
|---|---|
| V7-1 | N'a plus d'objet : l'instant de la naissance et sa copie sur le dossier sont retirés. |
| V7-2 | Réglé par le critère de la date d'effet : `cabinets-suite.md` l. 50, `tables-de-la-base-suite.md` l. 23, tests de `cabinets-suite.md` l. 64. Une facture, chaque geste que permet un lien fini, la note de la répartition sur un dossier au lien déjà terminé, et une lecture, un message et un dépôt chez le client sont permis au dernier instant du jour d'effet et refusés au premier instant du lendemain, même si la tâche n'est pas encore passée. |
| V7-3 | N'a plus d'objet : la clause du déclencheur sur un dossier lié né avant le dernier passage est retirée. |
| V7-4 | Réglé à `isolation-cabinets.md` l. 81 : la date du départ est lue aussi après son effet, par toute naissance d'un lien et toute garde « cabinet actif ». |
| V7-5 | N'a plus d'objet : la naissance d'un lien ne met plus d'abord fin au lien du départ, et la tâche n'est plus reprise après une réactivation. |

Ce qui est gardé des tours précédents :

- l'avis au client quand un lien naît, dû seulement pour un départ confirmé qui n'a pas encore pris effet (T5-3) ;
- le verrou `FOR NO KEY UPDATE` de la société du cabinet (T5-1) ;
- l'ordre des verrous avec l'invitation et la demande (T6-5).

## 6. Cas limites notés, sans clause ajoutée

Selon le point 6, un défaut de ce domaine se corrige en retirant, jamais en ajoutant une clause. Ces cas sont donc notés ici pour le lot qui codera le départ. Les règles n'en disent pas plus.

- **Fin de la tâche du départ.** La réactivation attend que la tâche soit finie (`cabinets-suite.md` l. 53). Le lot qui code le départ écrit cette fin sur la société du cabinet, sous son verrou en écriture, dans une transaction à part, après la fin du dernier lien, et la réactivation la lit sous le même verrou. Une tâche finie ne se reprend plus.
- **Gestes du client entre l'effet et la tâche.** Le critère vise les gestes du cabinet. Le client garde les siens sur le lien jusqu'à ce que la tâche le finisse, quelques minutes plus tard, et les gestes de fin du lien côté client restent les mêmes.
- **Lien né le jour d'effet.** Le client est prévenu à la naissance. Dès le lendemain, la naissance est refusée par la relecture sous verrou, même si la tâche n'est pas passée.
- **Liste des liens actifs du propriétaire** (`isolation-cabinets.md` l. 44, revenue à la base). Elle reste lisible quand le cabinet n'est plus actif, pour que le propriétaire mette fin à ses liens et retire ses invitations et demandes (`cabinets.md` l. 31, décision de l'éditeur, et l. 35). Entre l'effet du départ et la tâche, il le peut donc encore : la l. 50 ne ferme, au-delà de la lecture seule, que les gestes que permet un lien fini. Une fin de lien par le propriétaire et celle de la tâche prennent les verrous dans le même ordre (société cliente, lien, dossier) : la seconde trouve le lien déjà fini. Cette paire est testée en concurrence (`cabinets-suite.md` l. 66, V2-3).
- **Garde « client lié »** (`isolation-et-lectures.md` l. 51, revenue à la base). Elle vérifie que le lien est actif. Entre l'effet et la tâche, la lecture chez le client est fermée parce que le cabinet n'est plus actif (`cabinets-suite.md` l. 50, avec `cabinets.md` l. 35, qui exige un cabinet actif et nomme le cabinet parti) : le lot qui code le départ la fait lire aussi la date du départ.

## 7. Couverture et questions

`couverture-lot2.tsv` est mis à jour par `outils/couverture.py` depuis sa copie d'avant. Le fichier passe de 988 à 987 lignes de données.

- Lignes 76 et 796 (`isolation-et-lectures.md` l. 51) : elles reprennent le texte d'avant le tour 6, « laissée : verrou partagé de la ligne du lien… ».
- Lignes 28, 241 et 842 (`missions-du-cabinet.md` l. 15) : elles citent la nouvelle entrée 87, les onglets selon le rôle.
- Ligne 385 (`abonnements.md` l. 81) : elle cite la nouvelle entrée 88.
- Ligne 989 (T7-1, `isolation-cabinets.md` l. 44) : retirée.

`questions-lot2.md` reste identique à sa copie d'avant. QW30-7 et QW30-8 restent, et leur texte reste juste : la société du cabinet passe en lecture seule au départ. Aucune règle de l'éditeur ne change, donc aucune question ne s'ajoute. Les deux nouvelles entrées ont `questions` vide.

Les corrections du tour 1 ne changent ni `couverture-lot2.tsv` ni `questions-lot2.md`, identiques à leurs copies de `avant-correction-tour1/` : aucune de leurs lignes ne cite un texte corrigé, et la ligne 385 de la couverture dit déjà « une fois son départ terminé ».

Les corrections du tour 2 ne les changent pas non plus : ils sont identiques à leurs copies de `avant-correction-tour2/`. Les lignes 28, 241 et 842 de la couverture (`missions-du-cabinet.md` l. 15) ne citent pas les mots corrigés, et aucune ligne ne cite les deux paires corrigées de la l. 66 de `cabinets-suite.md` (le mot « concurrence » ne s'y lit nulle part).

## 8. Contrôles

**Application et contrôle des entrées**

- `outils/appliquer.py` : 89 entrées, 31 fichiers touchés, **0 erreur**. Le script vérifie, pour chaque entrée :
  - que le texte « avant » est bien la ligne actuelle ;
  - que la ligne garde son préfixe (puce, retrait ou tableau) ;
  - qu'aucune ligne n'est vidée ;
  - que « avant » et « après » diffèrent ;
  - qu'il n'y a pas de doublon.
- `outils/controle.py proposition.json` : **AUCUNE ERREUR**. Il vérifie les renvois, l'absence de code d'étude dans le texte ajouté, les questions citées, les marques et les tailles.

**Tailles.** Elles sont mesurées avec `LC_ALL=C.UTF-8 wc -m`. Les 61 fichiers de règles et `CLAUDE.md` sont tous sous 40 000 caractères.

**Restes du mécanisme retiré.** La recherche porte sur `etat-complet/.claude/rules/` et `CLAUDE.md`, avec un délai limite. Ces mots donnent **0** occurrence :

- « dernier passage « Résiliée » », « instant de la naissance », « Instants du départ » ;
- « né avant », « né après une réactivation », « reprise après une réactivation » ;
- « met d'abord fin », « recopie l'instant », « clock_timestamp », « lien du départ », « jamais touché » ;
- après les corrections du tour 1 : « pour tout geste du cabinet », « toute lecture chez un client lui est fermée », « ne l'a pas passée « Résiliée » », « tant qu'un de ses liens est actif », « avant le passage « Résiliée » », « est « Résiliée », en lecture seule », « au même instant en lecture seule », « pour les refuser », « la seule existence d'un de ses liens », « n'en gardant qu'une page », « ne le rendant jamais inactif » ;
- après les corrections du tour 2 : « passage « Résiliée » », « ne l'obtient qu'après », « ceux qu'il lit (ci-dessous) », « aux rôles qui le liraient ».

Les restes trouvés n'ont rien à voir avec le départ :

- « selon l'ordre », qui ne reste qu'à la fin d'un lien (`cabinets-suite.md` l. 66, envoi d'un document) et aux dépôts (`place-des-documents.md` l. 26) ;
- « dernier passage » à `commission-paiement-en-ligne.md` l. 33, la tâche de rapprochement Stripe ;
- « nés avant » et « née avant », qui ne sont en fait que les mots « signés avant » et « publie chaque année avant » ;
- « copie du dossier » dans les échanges.

**Comparaison avec l'état complet du tour 7** (`verif7/etat-complet`). Seuls diffèrent les fichiers attendus : `cabinets-suite.md`, `tables-de-la-base-suite.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`, `missions-du-cabinet.md`, `nouveau-piliqi.md` et `abonnements.md`, et, par les corrections du tour 1, `cabinets.md` (D8) et `production-comptable-du-cabinet.md` (D3). `CLAUDE.md` et `feuille-de-route.md` sont identiques.

**Lignes revenues à la base.** `isolation-cabinets.md` l. 44 et `isolation-et-lectures.md` l. 51 sont identiques, octet par octet, à celles de 348f0bf0.

**Sources intactes.** `regles-w30` est toujours au commit 348f0bf0, sans aucune modification. Le dépôt réel n'a aucune modification.

**Fichiers du lot 2 bis.** Ils ne contiennent aucune adresse e-mail ni aucun identifiant de modèle d'IA.

**Corrections du tour 1.** À la fin du tour 1 (`avant-correction-tour2/proposition.json`), comparé à `avant-correction-tour1/proposition.json`, seules changent les entrées 5, 12, 22, 59 et 84 (« apres » et « raison ») et 88 (« raison ») ; dans l'entrée 12, seules les l. 50, 53, 64, 66 et 68. `outils/simplifier.py` redonne, octet pour octet, `avant-correction-tour1/proposition.json` (vérifié dans `avant-correction-tour1/chaine/`).

**Corrections du tour 2.** Comparé à `avant-correction-tour2/proposition.json`, seules changent les entrées 12 et 87 (« apres » et « raison ») ; dans l'entrée 12, seule la l. 66. Les « apres » sont identiques à ceux de l'essai du vérificateur (`verif-lot2bis-2/essai-corrections/proposition.json`). `outils/corriger_tour1.py` redonne, octet pour octet, `avant-correction-tour2/proposition.json` (vérifié dans `avant-correction-tour2/chaine/`).

## 9. Tailles des fichiers touchés

Mesurées avec `LC_ALL=C.UTF-8 wc -m`.

| Fichier | Après le lot 2 | Après le lot 2 bis, tours 1 et 2 corrigés |
|---|---|---|
| `cabinets-suite.md` | 25 121 | 23 580 |
| `tables-de-la-base-suite.md` | 19 257 | 16 314 |
| `isolation-cabinets.md` | 34 824 | 34 256 |
| `isolation-et-lectures.md` | 30 291 | 30 010 |
| `missions-du-cabinet.md` | 20 350 | 20 495 |
| `nouveau-piliqi.md` | 18 934 | 19 169 |
| `abonnements.md` | 38 412 | 38 559 |
| `cabinets.md` | 39 989 | 39 944 |
| `production-comptable-du-cabinet.md` | 21 057 | 21 039 |
| `tables-de-la-base.md` | 39 991 | 39 991 (non touché) |

Les plus gros fichiers de l'état complet ; seul `cabinets.md` est touché, par la correction D8, qui le raccourcit :

| Fichier | Taille |
|---|---|
| `tables-de-la-base.md` | 39 991 |
| `administration-de-l-editeur.md` | 39 989 |
| `commission-paiement-en-ligne.md` | 39 981 |
| `cabinets.md` | 39 944 |
| `vitesse-et-tables-de-totaux.md` | 39 907 |

## 10. Refaire le lot

Toutes les commandes se lancent avec `python3 -I`, depuis n'importe quel dossier.

1. `outils/simplifier.py` : il relit `avant-simplification/proposition.json` et écrit `proposition.json`, identique à `avant-correction-tour1/proposition.json`.
2. `outils/corriger_tour1.py` : il relit `avant-correction-tour1/proposition.json`, corrige les défauts D1 à D8 et écrit `proposition.json`, identique à `avant-correction-tour2/proposition.json`.
3. `outils/corriger_tour2.py` : il relit `avant-correction-tour2/proposition.json`, corrige les défauts V2-1 à V2-3 et écrit `proposition.json`.
4. `outils/appliquer.py` : il recopie `regles-w30` sans `.git` dans `etat-complet/`, applique les entrées et vérifie chaque texte « avant ».
5. `outils/controle.py proposition.json`.
6. `outils/couverture.py` : il relit `avant-simplification/couverture-lot2.tsv` et écrit `couverture-lot2.tsv`.

## 11. Corrections de la vérification du tour 1

Selon le point 6, chaque correction retire ou remplace des mots. S'allongent seulement deux listes de tests (D4, D6) et la ligne de `nouveau-piliqi.md`, de 10 caractères (D7, « d'un onglet » pour lever l'ambiguïté du pronom) ; D8 ajoute « ni parti » mais raccourcit sa ligne. Détail : `reponses-tour1.md`.

| Défaut | Entrée | Fichier, ligne | Ce qui change |
|---|---|---|---|
| D1 | 12, 22, 88 (raison) | `cabinets-suite.md` l. 53, 64, 66 ; `isolation-cabinets.md` l. 81 | La réactivation est refusée tant que la tâche du départ n'est pas finie, et non plus tant que la société n'est pas « Résiliée » ou qu'un lien est actif ; la lecture d'un lien actif à la réactivation est retirée. |
| D2 | 12 | `cabinets-suite.md` l. 50 | « en lecture seule, même pour les gestes que permet un lien fini » ; « tout geste du cabinet » et « toute lecture chez un client lui est fermée » sont retirés. |
| D3 | 59 | `production-comptable-du-cabinet.md` l. 42 | « sa société est en lecture seule », sans « au même instant ». |
| D4 | 12 | `cabinets-suite.md` l. 64 | Le test du lendemain du jour d'effet couvre chaque geste que permet un lien fini, et un message et un dépôt chez le client. |
| D5 | 12 | `cabinets-suite.md` l. 53 | « Après son effet, la société du cabinet est en lecture seule comme toute société résiliée », sans « est « Résiliée » ». |
| D6 | 12 | `cabinets-suite.md` l. 68 | Le refus de la réactivation a son test en navigateur. |
| D7 | 22, 84 | `isolation-cabinets.md` l. 81 ; `nouveau-piliqi.md` l. 43 | « pour les refuser au cabinet qui n'est plus actif » retiré ; « la maquette ne gardant qu'une page de refus d'un onglet ». |
| D8 | 5 | `cabinets.md` l. 35 | « ni suspendu, ni parti, ni résilié, ni révoqué, ni clos, ni effacé, même sans établissement ouvert ». |

D1 s'écarte de la lettre du point 2 (« vérifie qu'aucun lien actif ne reste ») et D2 de celle du point 1 (« tout geste et toute lecture ») : le coordinateur doit les accepter.

## 12. Corrections de la vérification du tour 2

Selon le point 6, chaque correction retire ou remplace des mots. Seule s'allonge une liste de tests, de 15 caractères (V2-3), sans clause ajoutée à une règle. Détail : `reponses-tour2.md`.

| Défaut | Entrée | Fichier, ligne | Ce qui change |
|---|---|---|---|
| V2-1 | 12 | `cabinets-suite.md` l. 66 | Dans la paire « tâche du départ et naissance d'un lien », le bras « ou qui ne l'obtient qu'après le passage « Résiliée », refusée » est retiré : il jugeait selon l'ordre face à la tâche, contre le critère unique de la l. 50. |
| V2-2 | 87 | `missions-du-cabinet.md` l. 15 | « et le propriétaire du cabinet les trois » et « montré à qui le lirait » : le propriétaire sans rôle garde l'onglet d'une mission non prévue ou d'un partage non accordé, avec sa page. |
| V2-3 | 12 | `cabinets-suite.md` l. 66 | La paire « tâche du départ et fin d'un lien, retrait d'une invitation ou refus d'une demande par le cabinet » nomme aussi la fin d'un lien. |

Tailles : `cabinets-suite.md` passe de 23 628 à 23 580 caractères, `missions-du-cabinet.md` de 20 523 à 20 495.
