# W30 · lot 1 · vérification indépendante du tour 2

Rôle : vérifier les neuf corrections du tour 2, refaire les contrôles mécaniques par un script à moi et chercher les défauts nouveaux, sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d, arbre propre (`git status` vide) ;
- `proposition.json` (138 entrées), `proposition.md`, `questions-lot1.md` et `reponses-tour2.md` ;
- la copie `avant-correction-tour2/`, pour comparer.

Les numéros de ligne cités sont ceux des fichiers **après** application des entrées. Dans `commission-paiement-en-ligne.md` (« commission l. n »), la l. 21 est « Naissance » et la l. 38 « Écrans », comme dans `reponses-tour2.md`.

**Verdict : aucun défaut bloquant.**
- Les neuf défauts du tour 2 sont corrigés.
- Neuf défauts non bloquants restent (T2-1 à T2-9).
  - Sept viennent des corrections du tour 2 : T2-1 à T2-5, T2-7 et T2-8.
  - Un vient d'une ligne que le tour 2 n'a pas mise à jour : T2-6.
  - T2-9 est un écart de tenue de la proposition, déjà présent au tour 1.

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t2/` :
- `appliquer.py` applique les entrées à `git show HEAD:<fichier>` et écrit l'état final dans `final/` ; `full/` est l'arbre complet, CLAUDE.md et `.claude` du commit, avec ces fichiers par-dessus ;
- `diffent.py` compare les entrées du tour 1 et du tour 2 ;
- `scan.py` fait les recherches de contenu.

| Contrôle | Résultat |
|---|---|
| Clés de chaque entrée ; « avant » égal, mot pour mot, à la ligne du dépôt à son numéro (135 entrées numérotées) | 0 écart |
| Doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; fichier nouveau qui existe déjà | 0 |
| Ligne vidée ou ligne vide remplie ; saut de ligne hors du tableau de CLAUDE.md ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Sortes d'entrées | 135 numérotées, 2 « nouveau » (les deux commencent par leur clé `paths`), 1 « fin » (`nouveau-piliqi.md`) ; `lois-a-relire.md` : une seule ligne remplacée sur place (l. 203), aucune « fin » |
| Entrées changées par le tour 2 (comparées à `avant-correction-tour2/`) | 19 changées et 1 nouvelle (`place-des-documents.md` l. 17, l'entrée de plus que dit `reponses-tour2.md`) |
| Taille finale, len() du texte (30 fichiers) | tous sous 40 000 ; les plus proches : `lois-a-relire.md` 39 657, `vitesse-et-tables-de-totaux.md` 39 516, `cabinets.md` 39 452, `integrations-et-paiement-en-ligne.md` 38 801, `commission-paiement-en-ligne.md` 38 796 ; mêmes chiffres que le tableau de `reponses-tour2.md` |
| « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 € dans l'arbre final complet (`full/` : CLAUDE.md et tout `.claude`) | 0 ; CLAUDE.md l. 68 dit « huit fonctions » |
| Anciennes formules dans l'arbre final : « prochain essai », « rendu par virement », « autant que » | 0 (recherches refaites sans troncature de contexte) |
| Adresse e-mail, identifiant de modèle d'IA (entrées, raisons, `proposition.md`, questions, réponses) | 0 |
| Codes de l'étude dans un « apres » | seuls Q24.5, Q25.7 et Q25.10, déjà dans le « avant » des mêmes lignes ; « 1221-61/62 » et « C-5/17 » ne sont pas des dates |
| Marque perdue (« décision de » dans « avant », plus rien dans « apres ») | 0 |
| Chaque « avant », « apres » et « raison » dans `proposition.md` | 138/138 ; les entrées sur plusieurs lignes (CLAUDE.md l. 84 et 90, les deux fichiers nouveaux) vérifiées ligne par ligne |
| Copie des questions dans `proposition.md` | les quatre blocs QW30-1 à QW30-4 sont identiques, en entier, à `questions-lot1.md` ; chacun a son « **a) (recommandée)** » |
| QW30-n cité dans un « apres » ou une raison, et présent dans la liste « questions » de l'entrée | 1 écart : voir T2-9 |
| Tableau des marques de `proposition.md` (recompté) | 93 lignes, 58 parts « décision de l'éditeur », 81 « décision de Claude, option recommandée », 12 « décision de Claude » seule : chiffres justes, mais une ligne n'est pas une marque (T2-9) |
| `python3 -I outils/controle.py proposition.json` et `outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` (outils de l'auteur, relancés) | « AUCUNE ERREUR » ; « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| CLAUDE.md : ligne de `commission-paiement-en-ligne.md` et de `lois-a-relire-suite.md` dans le tableau ; `lois-a-relire-suite.md` dans la phrase « au début de chaque lot » (l. 22) | oui |
| Rien d'écrit dans le dépôt | oui |

## 2. Les neuf défauts du tour 2

| # | Ligne finale lue | Verdict |
|---|---|---|
| 1 · virement et `commissions_mois` | commission l. 29 : « somme rendue chez Stripe », la table est « tenue dans la transaction de chaque commission et de chaque remboursement de PILIQI noté, jamais par un virement ni par une part rendue hors de PILIQI », puis « recomptée chaque nuit contre les seules commissions de son mois ». l. 30 : « un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête ». l. 24 : la note des deux opérateurs « n'écrit que `trop_retenus_commissions` et `trop_retenus_mouvements`, jamais une commission ni `commissions_mois` ». `isolation-et-lectures.md` l. 81 dit de même. Test « vérification de la nuit sans écart de `commissions_mois` » (l. 37). La vérification de la nuit ne peut plus créer de faux écart : la somme rendue d'une commission ne bouge que par un remboursement de PILIQI. | corrigé |
| 2 · remise taux par taux | l. 22 : « sur ce seul taux ». l. 23 : « chaque taux se compare à ce que Stripe a retenu sur ses seules lignes [...] le TTC d'aucun taux ne dépasse ce que Stripe a retenu sur ses lignes ». l. 24 : trop retenu = somme, taux par taux, jamais négative. Le calcul a été refait : à 21 %, une remise de 0,16 € donne une base de 19,84, une TVA de 4,17 (4,1664) et un TTC de 24,01, au-dessus de 24,00 ; une remise de 0,17 € donne 19,83 + 4,16 (4,1643) = 23,99. Le rendu est donc 0,30 + 0,01 = 0,31 €. Comparer toute la facture (46,00 retenus, 45,90 facturés) ne donne aucune remise et 0,10 € rendus. Test à deux taux (l. 37) ; QW30-3, options a et d. | corrigé |
| 3 · entrée d'une commission sans passage | l. 33 : la référence est inconnue quand il n'y a pas de passage, ou quand le paiement ne se lit plus. L'entrée est unique par son `fee_` ; elle dit la date, la somme et la société, rendue par la fonction du compte connecté, sinon « compte inconnu ». l. 31, 34 et 37, `isolation-et-lectures.md` l. 81 et `administration-de-l-editeur.md` l. 46 et 91 suivent. Le `created_at` existe sur toute table (`tables-de-la-base.md` l. 78). L'unicité lue est celle de `integrations-et-paiement-en-ligne.md` l. 42. Reste un cas que la condition ne couvre pas : T2-1 ; et une entrée qui peut tromper l'éditeur : T2-2. | corrigé, avec T2-1 et T2-2 |
| 4 · « prochain essai » | l. 21 : « n'a jamais de nouvel essai », réponse 2xx, rien gardé dans le journal d'une société, une ligne aux journaux du système, reprise par le rapprochement de la nuit. Le rapprochement tranche seul (l. 33). `abonnements.md` l. 93 et `emails-audit-fichiers.md` l. 46 suivent ; test l. 37. Le choix (rapprochement seul) est l'une des deux voies que le défaut laissait ouvertes. | corrigé |
| 5 · remboursement fait hors de PILIQI | l. 24 : chaque remboursement de PILIQI porte dans `metadata` l'uuid de l'en-tête et le rang de sa tentative. Un `fr_` sans cette marque n'est jamais noté comme un remboursement de PILIQI et entre une seule fois dans « À traiter » ; l'en-tête passe à « à traiter », sans plus aucune tentative. Chaque tentative rembourse au plus le plus petit du reste et de ce que Stripe peut encore rendre. Deux opérateurs notent la part déjà rendue (l. 30 : nouvelle sorte de mouvement, sans commission ni `fr_`). Mêmes textes dans `abonnements.md` l. 85, `administration-de-l-editeur.md` l. 30, 46 et 91, `demandes-repetees.md` l. 31, `emails-audit-fichiers.md` l. 49, la fin de `nouveau-piliqi.md`, W30-1 et QW30-1. Le paramètre `metadata` a été relu dans la documentation de Stripe (§ 4). Restent T2-3 (tentative en cours), T2-5 (mot « jamais ») et T2-8 (fenêtre du rapprochement). | corrigé, avec T2-3, T2-5 et T2-8 |
| 6 · ligne d'envoi gardée | `conservation-et-effacements.md` l. 41 : l'exception est en fin de phrase ; la ligne « s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet ». `place-des-documents.md` l. 17 : cet effacement entre dans la liste fermée des baisses, avec sa marque. l. 13 et `isolation-cabinets.md` l. 58 disent « dix ans après son écriture ». l. 26 : test de la ligne gardée au-delà de 30 jours puis effacée, et test des limites d'envoi (10 Mo et un octet de plus, dix et onze fichiers), pour le comptable comme pour la société. | corrigé |
| 7 · pièce jointe d'un échange « Paie » | l. 13 et `isolation-cabinets.md` l. 58 : « « Paie » compris ». l. 14 : « pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe d'un échange « Paie », qui compte » ; la liste reprend mot pour mot celle de `conservation-et-effacements.md` l. 19 (`missions-du-cabinet.md` l. 20 dit les mêmes pièces, avec « bulletins en PDF » et « fichier de la DSN »). Tests l. 26 : pièce jointe comptée et refusée place pleine ; échange passé en « Paie » après l'envoi, place inchangée. C'est conforme aux mots de l'éditeur : « le client peux pas mettre trop de document si la limite atteint ». Reste une ambiguïté de forme : T2-7. | corrigé |
| 8 · fin du lien dans QW30-2 | QW30-2, option a : « Conséquence à la fin du lien [...] la société paie donc, jusqu'à dix ans après chaque envoi, la place de fichiers qu'elle ne lit plus. Cette copie se tranche au lot 2 ». Le point est repris dans « Ce qui attend le lot 2 » de `proposition.md`. | corrigé |
| 9 · marques partagées | `abonnements.md` l. 82 : « (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ». `place-des-documents.md` l. 21 : « (dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ». Le tableau des marques est à jour. | corrigé |

## 3. Défauts nouveaux ou restants (tous non bloquants)

**T2-1 · Une reconnexion reprend une ligne ancienne : la condition sur `created_at` ne suffit pas (commission l. 33 et 37 ; `isolation-et-lectures.md` l. 81).**
- `integrations-et-paiement-en-ligne.md` l. 23 dit : « la reconnexion du même compte dans la même société reprend sa ligne ».
- Prenons cette suite :
  1. la société B connecte le compte X ;
  2. B le débranche chez Stripe (« à reconnecter ») ;
  3. la société A connecte X sur une ligne nouvelle et reçoit le paiement P ;
  4. A débranche X ;
  5. B reconnecte X : sa vieille ligne revient, avec un `created_at` antérieur à P.
- Pour une commission de P sans passage, la fonction du compte connecté rend alors B : l'entrée de « À traiter » nomme une société qui n'a pas reçu ce paiement.
- Le but écrit par l'auteur (« un compte déconnecté d'une société puis connecté à une autre ne doit jamais nommer la seconde ») n'est pas tenu. Le test « « compte inconnu » pour un compte [...] connecté depuis à une autre société » échouerait sur cette suite.
- Correction :
  - comparer le paiement à l'instant de la dernière connexion confirmée de la ligne, jamais à son `created_at`. Cet instant est déjà gardé (« la confirmation et leurs dates », `integrations-et-paiement-en-ligne.md` l. 26 ; la case « gardée avec la connexion, le nom lu et l'instant », l. 25) et une reconnexion le renouvelle ;
  - écrire la même chose dans `isolation-et-lectures.md` l. 81 ;
  - ajouter le test de la suite B, A, B.

**T2-2 · L'entrée d'un paiement illisible peut tromper l'éditeur (commission l. 33 et 34).**
- La fonction du compte connecté ne cherche que les comptes encore connectés. Pour un paiement devenu illisible parce que le compte est débranché, l'entrée dit donc toujours « compte inconnu ».
- Dans ce cas, la commission est souvent déjà née : elle naît de `checkout.session.completed`, reçu quand le compte était encore connecté. Elle se facture normalement, mais son `fee_` reste nul.
- L'entrée ressemble pourtant à celle d'une somme retenue sans commission. L'éditeur pourrait la rembourser à la main chez Stripe. Ce remboursement ferait un `fr_` hors de PILIQI, donc une nouvelle entrée, pour une commission due et déjà facturée.
- Correction :
  - l'entrée dit son cas : « aucun passage » ou « paiement illisible, compte déconnecté » ;
  - dans le second cas, elle dit qu'une commission de ce paiement peut déjà être née et facturée, et qu'il ne faut rien rembourser sans le vérifier ;
  - ajouter le test de chacun des deux textes.

**T2-3 · Un `fr_` hors de PILIQI pendant une tentative en cours (commission l. 24 et 30).**
- L'en-tête passe à « à traiter » « dès que ce `fr_` est vu », et plus aucune tentative ne part. Une tentative de PILIQI peut pourtant être en cours à ce moment, avec sa réponse perdue.
- Après le passage à « à traiter », aucune relecture n'a lieu : la reprise d'une tentative au bout d'une heure ne joue plus.
- Deux opérateurs peuvent alors noter un virement pour tout le reste. Le `fr_` de PILIQI qui arrive ensuite :
  - soit ne se note pas, la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu » le refusant ;
  - soit n'est jamais vu (notification perdue, commission hors de la fenêtre du rapprochement), et la société est remboursée deux fois.
- Correction :
  - l'en-tête ne passe à « à traiter » qu'une fois finie la tentative en cours, son résultat noté ou une relecture faite ;
  - ou bien la note des deux opérateurs se refuse tant qu'une tentative est en cours, et relit d'abord chez Stripe chaque commission de la facture quand le compte est connecté ;
  - ajouter le test : `fr_` hors de PILIQI pendant une tentative dont la réponse est perdue, puis virement noté.

**T2-4 · Les nouvelles entrées de « À traiter » n'ont aucun geste qui les clôt (commission l. 24, 33, 37 et 38 ; `administration-de-l-editeur.md` l. 91).**
- Seule l'entrée d'un trop retenu a sa fin : l'en-tête soldé par la note des deux opérateurs.
- Les autres entrées n'ont aucun geste ni aucune règle de fin :
  - un `fr_` hors de PILIQI sur une commission sans reste dû ;
  - une commission sans passage ;
  - un paiement illisible ;
  - un écart de somme retenue.
- `administration-de-l-editeur.md` n'a pas de règle générale de clôture d'une entrée ou d'une alerte (recherché sur « À traiter » et sur « alerte »).
- Aucune fiche ne décrit non plus la table des alertes de l'éditeur avec l'unicité par `fr_` ou par `fee_` que demandent commission l. 24 et 33 : `tables-de-la-base.md` l. 147 ne dit que la fonction qui écrit une alerte et rend son uuid.
- Pourtant « Tests » demande « chaque geste en navigateur » de ces entrées, et « Écrans » les met en attente d'image.
- Correction :
  - dire comment chacune finit : par exemple un geste « Marquer traitée » d'un opérateur, sous son jeton, au journal de l'éditeur, ou une fin d'elle-même quand son fait cesse ;
  - dire où se garde la référence qui rend l'entrée unique (colonne de la table des alertes de l'éditeur, jamais montrée), avec son unicité ;
  - ajouter le test de ce geste, de l'entrée qui reste ouverte sans lui, et de l'unicité.

**T2-5 · « ne se notant jamais » contredit la note de la part rendue (`demandes-repetees.md` l. 31).**
- La ligne dit : « un remboursement fait hors de PILIQI ne se notant jamais ».
- Or commission l. 24 et 30, `abonnements.md` l. 85 et `administration-de-l-editeur.md` l. 30 font noter, par deux opérateurs, « la part qu'un remboursement fait hors de PILIQI en a déjà rendue ». Commission l. 24 dit seulement « jamais noté comme un remboursement de PILIQI ».
- Correction : écrire « ne se notant jamais comme un remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` ».

**T2-6 · La ligne des tâches ne suit pas la relecture nouvelle (`integrations-et-paiement-en-ligne.md` l. 64).**
- La ligne dit : « nouvel essai d'un remboursement de trop retenu en échec, qui relit chez Stripe chaque commission à rendre ».
- Commission l. 24 relit désormais « chaque commission de la facture », avant chaque tentative, première comprise. C'est par là qu'un `fr_` fait avant l'émission, sur une commission qu'on ne rembourse pas, se voit au plus tard.
- Correction : écrire « chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture ».

**T2-7 · « jamais la pièce jointe d'un échange « Paie », qui compte » peut viser le cabinet (`place-des-documents.md` l. 14).**
- La ligne 14 commence par « même déposés par son cabinet lié ». La phrase peut donc se lire comme si la pièce jointe que le cabinet met dans un échange « Paie » comptait chez son client. Ce serait le cas d'un bulletin envoyé en pièce jointe.
- l. 25 dit l'inverse : les pièces jointes du cabinet comptent dans la place du cabinet.
- Correction : écrire « jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte ».
- Ajouter à l. 26 le test : pièce jointe du cabinet dans un échange « Paie », jamais comptée chez le client.

**T2-8 · Le rapprochement ne voit les remboursements que des commissions de sa fenêtre (commission l. 24, 33 et 37).**
- Le rapprochement lit les commissions « créées depuis son dernier passage, avec une marge » : `GET /v1/application_fees` filtre par date de création (§ 4). Il ne voit donc les `fr_` que des commissions récentes.
- Un remboursement fait après l'émission de la facture porte presque toujours sur une commission plus ancienne que la fenêtre.
- Sur une commission sans trop retenu, aucune relecture n'a lieu. Un `fr_` hors de PILIQI dont la notification `application_fee.refunded` se perd n'est alors jamais vu, alors que l. 24 dit « où qu'il se voie (relecture, notification, rapprochement) ».
- De même, le test « après elle [...] vu par [...] le rapprochement » ne se fait qu'avec une commission créée dans la marge.
- Correction :
  - dire que le rapprochement ne voit que les remboursements des commissions qu'il relit ;
  - soit accepter ce cas et le dire, soit lui faire relire aussi les commissions des factures du mois passé ;
  - écrire le test en conséquence.

**T2-9 · Tenue de la proposition (non bloquant, déjà présent au tour 1).**
- La raison de `integrations-et-paiement-en-ligne.md` l. 39 cite QW30-3, mais sa liste « questions » ne porte que QW30-1. `proposition.md` dit aussi QW30-3 appliquée à une seule entrée. Le rapport du tour 1 disait « 0 écart » sur ce point : c'était faux.
- Le tableau des marques de `proposition.md` a une ligne « `place-des-documents.md` : 26 » dont la « marque » est la liste d'exemples « (facture électronique reçue, import en charge, [...]) ». Ce n'est pas une marque : celle de la ligne, « (décision de Claude, option recommandée) », ne change pas. Le total « 93 marques » compte donc une ligne de trop ; les parts (58, 81, 12) ne changent pas.
- Correction : ajouter QW30-3 à la liste de cette entrée et à la ligne « QW30-3 est appliquée » ; retirer cette ligne du tableau et écrire 92 marques.

## 4. Stripe, relu dans sa documentation officielle (requêtes génériques, sans nom du projet)

- **Créer le remboursement d'une commission** (`POST /v1/application_fees/{id}/refunds`) :
  - paramètres : `amount`, « Can refund only up to the remaining unrefunded amount of the fee », et `metadata` (« Set of key-value pairs that you can attach to an object ») ;
  - la création se refuse si `amount` dépasse ce qui reste.
  - La marque de l'uuid de l'en-tête (défaut 5) et la limite de chaque tentative sont donc possibles.
- **Objet `application_fee`** :
  - `account`, « ID of the Stripe account this fee was taken from » ;
  - `charge`, `amount_refunded`, `refunded` ;
  - `refunds`, une liste de `fee_refund` (`fr_`, avec `metadata`), présente dans l'objet et dans les listes, avec `has_more` et l'adresse `/v1/application_fees/{id}/refunds` pour la suite.
  - La relecture d'une commission (l. 24) voit donc la marque de chaque `fr_`.
- **Lister les commissions** (`GET /v1/application_fees`) :
  - filtres `created`, `charge`, et pagination `starting_after` / `ending_before` ;
  - tri des plus récentes aux plus anciennes.
  - Le filtre par date de création fonde T2-8 ; le filtre `charge` permettrait de relire une commission par son paiement.
- Le reste de l'objet et des notifications `application_fee.*` (portée « compte de la plateforme ») se relit au lot, comme le dit W30-1.

## 5. Mots de l'éditeur

- **Commission.** « un paiement par lien Stripe, s'il en fait, porte la commission de 0,20 € HT, comme pour tout le monde ». Commission l. 20, 22 et 36 la disent pour toute société, cabinet compris. Aucune correction du tour 2 ne touche au prix, au plafond ni à la gratuité.
- **Dépôts du comptable.** « le comptable peut mettre toujours » : `place-des-documents.md` l. 16 et 23 ne refusent jamais un envoi du comptable. Les limites de chaque envoi (10 Mo, dix fichiers) ne sont pas une limite de place : QW30-4 les soumet à l'éditeur.
- **Dépôts du client.** « le client peux pas mettre trop de document si la limite atteint » : avec l'option a de QW30-2, « Paie » compris, aucun dépôt de la société ne passe outre la place pleine.
- **Place pleine.** « c 'est le compte du client se remplit » : les alertes du client comptent les dépôts du comptable (l. 21, marque de l'éditeur).
- Aucune règle nouvelle ne cite l'éditeur, ne date une décision ni ne garde d'historique.
