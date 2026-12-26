# Lot 2 bis de W30 : départ d'un cabinet simplifié et onglets du dossier selon le rôle

Ce dossier reprend les 89 entrées du lot 2 (`propositions-lot2/proposition.json`), écrites sur les règles du commit 348f0bf0. Il applique deux décisions de Claude :

- le départ d'un cabinet n'a plus de fenêtre à régler entre la date d'effet et le passage de la tâche ;
- dans un dossier, un membre ne voit que les onglets que son rôle ouvre (question QW26).

Les copies d'avant sont dans `avant-simplification/`, en lecture seule, et ne bougent plus.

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
- Sa société est alors en lecture seule pour tout geste du cabinet. Les gestes que permet un lien fini sont compris : avoir, paiement noté, lien de paiement, relance, note de la répartition, avoir d'acompte, emploi ou remboursement noté d'un crédit.
- Toute lecture chez un client lui est fermée, même si la ligne du lien dit encore « actif » parce que la tâche n'est pas passée.
- Toute garde qui lit que le cabinet est actif, ou que sa société est en lecture seule, lit cette date. Le déclencheur de la répartition en fait partie (`tables-de-la-base-suite.md` l. 23).
- La paire de concurrence « départ et facture au jour d'effet » se juge donc par l'instant de la facture, plus par son ordre face à la tâche (`cabinets-suite.md` l. 66).

### La tâche du départ écrit seulement l'état

Elle est décrite à `cabinets-suite.md` l. 48. Dans l'ordre :

1. Elle passe la société du cabinet « Résiliée ».
2. Elle rend « Close » ses invitations et demandes ouvertes.
3. Elle met fin à chacun de ses liens encore actifs, chacun dans sa propre transaction.

L'ordre des verrous ne change pas : société cliente, puis lien, puis dossier. La tâche se reprend toujours jusqu'au bout.

### La réactivation attend la fin du départ

Elle est décrite à `cabinets-suite.md` l. 53.

- Elle verrouille en écriture la société du cabinet.
- Elle est refusée tant que la tâche n'a pas passé cette société « Résiliée », ou tant qu'un lien du cabinet est encore actif.
- Le refus s'affiche ainsi : « Le départ de votre cabinet se termine encore : réessayez dans quelques minutes. »
- Après une réactivation, tout lien est donc neuf. Un cabinet réactivé ne retrouve aucun lien : cette règle existait déjà et reste.
- `abonnements.md` l. 81 et `isolation-cabinets.md` l. 81 renvoient à cette règle.

### Deux lectures nommées à `isolation-cabinets.md` l. 81 (défaut V7-4)

- La date du départ est lue aussi après son effet, par toute naissance d'un lien et par toute garde « cabinet actif ».
- À la réactivation d'un cabinet parti, seule l'existence d'un de ses liens encore actif est lue.

## 3. Entrée par entrée

### Entrées changées (5)

| N° | Fichier | Ligne | Ce qui change | Pourquoi |
|---|---|---|---|---|
| 12 | `cabinets-suite.md` (nouveau) | l. 48, 50, 53, 64, 66 | l. 48 : la tâche passe « Résiliée », ferme invitations et demandes, puis finit chaque lien dans sa transaction et se reprend jusqu'au bout. Les instants et la naissance qui « met d'abord fin » sont retirés. l. 50 : le critère de la date d'effet, avec tout geste et toute lecture chez un client fermés au cabinet. l. 53 : la réactivation refusée tant que le départ n'est pas fini, avec son message. l. 64 et 66 : tests et concurrence ramenés au nouveau critère ; dans la paire « départ et facture au jour d'effet », la facture est émise ou refusée selon l'instant où elle est jugée, que la tâche soit passée ou non, et non plus selon l'ordre. Raison : les passages des tours 4 à 7 qui ne servaient qu'à la fenêtre sont retirés, un paragraphe « Simplification » s'ajoute. | Points 1, 2 et 3. Défaut V7-2 réglé. V7-1, V7-3 et V7-5 n'ont plus d'objet. |
| 16 | `isolation-cabinets.md` | 39 | La lecture de l'instant de la naissance du lien est retirée. La garde « client lié » relit seulement l'état du lien. Le texte redevient celui d'avant le tour 6, vérifié par le script. | Point 3. |
| 22 | `isolation-cabinets.md` | 81 | Les instants lus par la tâche et par la naissance sont retirés. La date du départ est lue même après son effet, et l'existence d'un lien actif est lue à la réactivation. La partie nouvelle porte la marque « lectures après l'effet du départ : décision de Claude ». | Point 4 (V7-4), et la lecture qu'exige la réactivation (`isolation-et-lectures.md` l. 57). |
| 26 | `tables-de-la-base-suite.md` (nouveau) | l. 16, 23, ancienne l. 27 | l. 16 : la clause du déclencheur « Dossier au lien terminé » sur un dossier lié né avant le dernier passage est retirée. l. 23 : « départ du cabinet ayant pris effet compris » s'ajoute au cas « en lecture seule ». La puce « Instants du départ d'un cabinet » est retirée : le fichier passe de 27 à 26 lignes. C'est un fichier nouveau, donc aucun numéro de ligne d'un fichier existant ne bouge. | Point 3. V7-2 réglé dans la table de la répartition. V7-1 et V7-3 n'ont plus d'objet. |
| 84 | `nouveau-piliqi.md` (fin) | fin | Le titre devient « Écrans du cabinet en attente d'image ». La liste nomme aussi le refus de la réactivation d'un cabinet dont le départ se termine encore, et la barre d'onglets d'un dossier selon le rôle du membre, la maquette n'en gardant qu'une page de refus, en exemple. Ce sont les 46 pages de refus du lot W26a, dont une seule reste. Cette part porte la marque « (barre selon le rôle et page de refus gardée : décision de Claude) ». La ligne 42 (commission) n'est pas touchée : le lot 1 bis la réécrit. | Point 7, et protocole n° 8 : un écran ne se code qu'une fois son image acceptée. |

### Entrées retirées (2)

| Ancien n° | Fichier | Ligne | Pourquoi |
|---|---|---|---|
| 87 | `isolation-et-lectures.md` | 51 | Elle ne faisait qu'ajouter l'instant de la naissance du lien et le dernier passage « Résiliée » (tour 6, T6-1 et T6-4). Sans eux, la ligne redevient celle de 348f0bf0 : comparée octet par octet, elle est identique. |
| 88 | `isolation-cabinets.md` | 44 | Elle ne faisait qu'ajouter l'instant de la naissance à la liste des liens actifs du propriétaire (tour 7, T7-1). Sans lui, la ligne redevient celle de 348f0bf0 : comparée octet par octet, elle est identique. |

Ces deux entrées étaient les dernières de la liste. Leur retrait ne décale donc aucun autre numéro.

### Entrées ajoutées (2)

| N° | Fichier | Ligne | Ce qu'elle dit | Pourquoi |
|---|---|---|---|---|
| 87 | `missions-du-cabinet.md` | 15 | Dans la barre d'onglets d'un dossier, un membre ne voit que les onglets que son rôle ouvre : « Paie et DSN » au gestionnaire de paie et au signataire, « Juridique » au juriste et au signataire, « Conseil et IS » aux rôles qui tiennent la comptabilité du dossier. Le propriétaire du cabinet voit ceux qu'il lit. Un autre rôle qui tape à la main l'adresse d'un onglet ouvre seulement « Cette page n'est pas ouverte à votre compte. ». L'onglet d'une mission que la lettre ne prévoit pas reste montré aux rôles qui le liraient, avec sa page « mission non prévue ». Le propriétaire sans rôle garde ce qu'il lit aujourd'hui. Seule la partie changée porte la marque « (barre selon le rôle : décision de Claude) ». | Point 7 (QW26). « onglet » et « Cette page n'est pas ouverte à votre compte. » ont été cherchés dans tous les fichiers de règles : aucune autre ligne ne disait le contraire. `equipe-du-cabinet.md` l. 25 et 48 et `ecrans.md` l. 71 et 80 vont dans le même sens. `equipe-du-cabinet.md` l. 44 et 64, `isolation-cabinets.md` l. 27 et 40 et `echanges-cabinet-client.md` l. 25 disent ce qu'un onglet lit ou où mène une carte. `missions-du-cabinet.md` l. 50 parle du menu de l'espace, pas de la barre. |
| 88 | `abonnements.md` | 81 | Un court renvoi : un cabinet parti se réactive seulement une fois son départ terminé (voir `cabinets-suite.md`). La marque de l'éditeur de la ligne reste, et la partie nouvelle porte « cabinet parti : décision de Claude ». | La ligne disait sans réserve « reprend son abonnement le jour même ». Le renvoi évite la contradiction avec le refus de `cabinets-suite.md` l. 53. |

### Entrées inchangées (82)

Les 82 autres entrées sont identiques à `avant-simplification/proposition.json` pour chaque clé (fichier, ligne, avant, après, raison, questions). Le script l'a vérifié en les comparant une à une.

## 4. Recherche du point 5

La recherche a porté sur le texte « après » de chaque entrée, avant et après la simplification.

| Mot cherché | Entrées avant | Entrées après |
|---|---|---|
| « dernier passage « Résiliée » » | 12, 22, 26, 87 | aucune |
| « instant de la naissance » | 12, 16, 22, 26, 87, 88 | aucune |

Pour les autres mots, voici où ils restent et pourquoi :

- **« réactiv »** reste aux entrées 12, 17, 22, 26, 29, 41, 75, 77, 84 et 88. Aux entrées 17, 26 et 29, c'est le montant à régler recalculé, le verrou `FOR NO KEY UPDATE` et « réactiver ne fait revivre aucun lien ». Aux entrées 41, 75 et 77, il s'agit des comptes des membres et des méthodes du cabinet. Rien n'y utilise une pièce retirée.
- **« révocation »** et **« radiation »** restent aux entrées 4, 12, 20, 22, 26, 52, 59 et 64. Ni la révocation ni la radiation n'utilisaient les instants. Une société révoquée ne se réactive jamais, et la radiation ne lit aucun instant. Rien n'est à réécrire.
- **« suspension »** reste aux entrées 3, 4, 12, 17, 26, 28, 63 et 75. La levée de la suspension garde son verrou et le recalcul du montant à régler. Rien n'y tenait à la fenêtre du départ.

## 5. Défauts de la vérification du tour 7

| Défaut | État |
|---|---|
| V7-1 | N'a plus d'objet : l'instant de la naissance et sa copie sur le dossier sont retirés. |
| V7-2 | Réglé par le critère de la date d'effet : `cabinets-suite.md` l. 50, `tables-de-la-base-suite.md` l. 23, tests de `cabinets-suite.md` l. 64. Une facture, une lecture chez le client, un paiement noté, un avoir et une note de la répartition sont permis au dernier instant du jour d'effet et refusés au premier instant du lendemain, même si la tâche n'est pas encore passée. |
| V7-3 | N'a plus d'objet : la clause du déclencheur sur un dossier lié né avant le dernier passage est retirée. |
| V7-4 | Réglé à `isolation-cabinets.md` l. 81 : la date du départ est lue aussi après son effet, par toute naissance d'un lien et toute garde « cabinet actif ». |
| V7-5 | N'a plus d'objet : la naissance d'un lien ne met plus d'abord fin au lien du départ, et la tâche n'est plus reprise après une réactivation. |

Ce qui est gardé des tours précédents :

- l'avis au client quand un lien naît, dû seulement pour un départ confirmé qui n'a pas encore pris effet (T5-3) ;
- le verrou `FOR NO KEY UPDATE` de la société du cabinet (T5-1) ;
- l'ordre des verrous avec l'invitation et la demande (T6-5).

## 6. Cas limites notés, sans clause ajoutée

Selon le point 6, un défaut de ce domaine se corrige en retirant, jamais en ajoutant une clause. Ces cas sont donc notés ici pour le lot qui codera le départ. Les règles n'en disent pas plus.

- **Tâche reprise après une réactivation.** La réactivation n'est permise qu'après « Résiliée » et sans aucun lien actif. Si la tâche tombe en panne après son dernier lien puis repart après la réactivation, elle n'a plus rien à faire. Qu'elle ne touche pas à un cabinet réactivé relève de son caractère rejouable, à coder et tester par ce lot.
- **Gestes du client entre l'effet et la tâche.** Le critère vise les gestes du cabinet. Le client garde les siens sur le lien jusqu'à ce que la tâche le finisse, quelques minutes plus tard, et les gestes de fin du lien côté client restent les mêmes.
- **Lien né le jour d'effet.** Le client est prévenu à la naissance. Dès le lendemain, la naissance est refusée par la relecture sous verrou, même si la tâche n'est pas passée.
- **Liste des liens actifs du propriétaire** (`isolation-cabinets.md` l. 44, revenue à la base). Elle reste lisible quand le cabinet n'est plus actif, pour que le propriétaire mette fin à ses liens. C'est une lecture dans le cabinet, pas chez un client. Après l'effet du départ, sa société est en lecture seule, et c'est la tâche qui finit ces liens.
- **Garde « client lié »** (`isolation-et-lectures.md` l. 51, revenue à la base). Elle vérifie que le lien est actif. Entre l'effet et la tâche, la lecture chez le client est fermée par le critère de `cabinets-suite.md` l. 50 : le lot qui code le départ la fait lire aussi la date du départ.

## 7. Couverture et questions

`couverture-lot2.tsv` est mis à jour par `outils/couverture.py` depuis sa copie d'avant. Le fichier passe de 988 à 987 lignes de données.

- Lignes 76 et 796 (`isolation-et-lectures.md` l. 51) : elles reprennent le texte d'avant le tour 6, « laissée : verrou partagé de la ligne du lien… ».
- Lignes 28, 241 et 842 (`missions-du-cabinet.md` l. 15) : elles citent la nouvelle entrée 87, les onglets selon le rôle.
- Ligne 385 (`abonnements.md` l. 81) : elle cite la nouvelle entrée 88.
- Ligne 989 (T7-1, `isolation-cabinets.md` l. 44) : retirée.

`questions-lot2.md` reste identique à sa copie d'avant. QW30-7 et QW30-8 restent, et leur texte reste juste : la société du cabinet passe en lecture seule au départ. Aucune règle de l'éditeur n'est en jeu, donc aucune question ne s'ajoute. Les deux nouvelles entrées ont `questions` vide.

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
- « met d'abord fin », « recopie l'instant », « clock_timestamp », « lien du départ », « jamais touché ».

Les restes trouvés n'ont rien à voir avec le départ :

- « selon l'ordre », qui ne reste qu'à la fin d'un lien (`cabinets-suite.md` l. 66, envoi d'un document) et aux dépôts (`place-des-documents.md` l. 26) ;
- « dernier passage » à `commission-paiement-en-ligne.md` l. 33, la tâche de rapprochement Stripe ;
- « nés avant » et « née avant », qui ne sont en fait que les mots « signés avant » et « publie chaque année avant » ;
- « copie du dossier » dans les échanges.

**Comparaison avec l'état complet du tour 7** (`verif7/etat-complet`). Seuls diffèrent les fichiers attendus : `cabinets-suite.md`, `tables-de-la-base-suite.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`, `missions-du-cabinet.md`, `nouveau-piliqi.md` et `abonnements.md`. `CLAUDE.md` et `feuille-de-route.md` sont identiques.

**Lignes revenues à la base.** `isolation-cabinets.md` l. 44 et `isolation-et-lectures.md` l. 51 sont identiques, octet par octet, à celles de 348f0bf0.

**Sources intactes.** `regles-w30` est toujours au commit 348f0bf0, sans aucune modification. Le dépôt réel n'a aucune modification.

**Fichiers du lot 2 bis.** Ils ne contiennent aucune adresse e-mail ni aucun identifiant de modèle d'IA.

## 9. Tailles des fichiers touchés

Mesurées avec `LC_ALL=C.UTF-8 wc -m`.

| Fichier | Après le lot 2 | Après le lot 2 bis |
|---|---|---|
| `cabinets-suite.md` | 25 121 | 23 677 |
| `tables-de-la-base-suite.md` | 19 257 | 16 314 |
| `isolation-cabinets.md` | 34 824 | 34 416 |
| `isolation-et-lectures.md` | 30 291 | 30 010 |
| `missions-du-cabinet.md` | 20 350 | 20 523 |
| `nouveau-piliqi.md` | 18 934 | 19 159 |
| `abonnements.md` | 38 412 | 38 559 |
| `cabinets.md` | 39 989 | 39 989 (non touché) |
| `tables-de-la-base.md` | 39 991 | 39 991 (non touché) |

Les plus gros fichiers de l'état complet, aucun n'étant touché par la simplification :

| Fichier | Taille |
|---|---|
| `tables-de-la-base.md` | 39 991 |
| `cabinets.md` | 39 989 |
| `administration-de-l-editeur.md` | 39 989 |
| `commission-paiement-en-ligne.md` | 39 981 |
| `vitesse-et-tables-de-totaux.md` | 39 907 |

## 10. Refaire le lot

Toutes les commandes se lancent avec `python3 -I`, depuis n'importe quel dossier.

1. `outils/simplifier.py` : il relit `avant-simplification/proposition.json` et écrit `proposition.json`.
2. `outils/appliquer.py` : il recopie `regles-w30` sans `.git` dans `etat-complet/`, applique les entrées et vérifie chaque texte « avant ».
3. `outils/controle.py proposition.json`.
4. `outils/couverture.py` : il relit `avant-simplification/couverture-lot2.tsv` et écrit `couverture-lot2.tsv`.
