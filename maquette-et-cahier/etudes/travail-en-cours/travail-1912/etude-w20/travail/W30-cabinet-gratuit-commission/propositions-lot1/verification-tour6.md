# W30 · lot 1 · vérification indépendante du tour 6

Rôle : vérifier les cinq corrections du tour 6 (défauts T5-1 à T5-5 de `verification-tour5.md`), refaire les contrôles mécaniques par des scripts à moi, puis chercher les défauts nouveaux sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d (HEAD), arbre propre (`git status --short` vide avant et après) ;
- `proposition.json` (140 entrées), `proposition.md`, `questions-lot1.md`, `reponses-tour6.md` et la copie `avant-correction-tour6/` (dont `reponses-tour5.md`) ;
- `verification-tour5.md` ;
- `decision-editeur-23-12-gratuit-et-commission.md` (début, puis les sections à partir de « Réponse de l'éditeur (23/12) : tout est gratuit pour le cabinet… ») ;
- dans l'arbre final : admin l. 31, 33, 46 et 91 ; tables l. 99, 123, 141 et 147 ; commission l. 21, 24, 29, 30, 33, 34 et 37 ; vitesse l. 88, 89 et 96 ; `isolation-et-lectures.md` l. 81 ; `demandes-repetees.md` l. 31 ;
- la documentation officielle de Stripe : les pages « The Application Fee object » et « Advanced error handling », ouvertes et lues (adresses génériques, sans nom du projet).

Les numéros de ligne sont ceux des fichiers **après** application des entrées. « Commission » renvoie à `commission-paiement-en-ligne.md`, « admin » à `administration-de-l-editeur.md`, « tables » à `tables-de-la-base.md`, « vitesse » à `vitesse-et-tables-de-totaux.md`.

**Verdict : aucun défaut bloquant.**
- Les cinq défauts du tour 5 sont corrigés, chacun par le texte que demandait sa correction (T5-1 par l'option a).
- Un point nouveau, non bloquant (T6-1), en deux parts :
  - le test de concurrence ajouté pour T5-3 ne dit pas ce qu'attend la paire « une note et un remboursement de PILIQI noté » quand la note passe la première et que les deux sommes dépassent ensemble le reste ; écrit tel quel, il dépendrait de l'ordre des deux transactions ;
  - ce cas est rare mais atteignable, par un chemin plus ancien que le tour 6 (commission l. 24). Un remboursement qui reçoit une erreur 500 est noté en échec alors que Stripe a pu le faire ; l'en-tête peut alors passer à « à traiter » sans relecture. Si le virement du reste est noté avant ce `fr_`, la contrainte de commission l. 30 refuse ensuite de noter le `fr_` à chaque passage, et quelques centimes sont rendus deux fois.
- Aucun défaut ne fait lire une autre société ni ne contient d'erreur de droit. Le seul double remboursement possible est celui de T6-1 : rare, de quelques centimes, jamais automatique (il demande un virement noté par deux opérateurs).

**Marges restantes** (len() du texte, égal à `wc -m` sous `LC_ALL=C.UTF-8`, sous 40 000) :

| Fichier | Tour 5 | Tour 6 | Marge |
|---|---|---|---|
| `commission-paiement-en-ligne.md` | 39 954 | 39 998 | 2 |
| `administration-de-l-editeur.md` | 39 849 | 39 913 | 87 |
| `vitesse-et-tables-de-totaux.md` | 39 817 | 39 817 | 183 |
| `tables-de-la-base.md` | 39 154 | 39 526 | 474 |

Ce sont les tailles que donnent `reponses-tour6.md` et le tableau de `proposition.md`.

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t6/`, tous écrits pour ce tour :
- `appliquer.py` applique les entrées à `git show HEAD:<fichier>`, vérifie chaque « avant » mot pour mot à son numéro, et écrit l'état final dans `final/` (celui d'avant le tour 6 dans `avant/`) ; `full/` est l'arbre complet du commit (CLAUDE.md et `.claude`), avec `final/` par-dessus ;
- `diffmots.py` compare mot à mot les lignes finales d'avant et d'après le tour 6 ;
- `balayer.py` contrôle les clés, les sortes, les doublons, les retraits et puces, les lignes vidées, la présence de chaque « avant », « apres » et « raison » dans `proposition.md`, les adresses e-mail et identifiants de modèle, les QW30-n cités, les « Tour 6 » des raisons et le tableau des tailles ;
- `cequichange.py` vérifie que chaque fragment « + « … » » de « Ce qui change » des quatre entrées changées est dans leur « apres » ;
- `marques.py` compare les marques entrée par entrée avec la copie d'avant le tour 6 ;
- `formules.py` cherche, dans l'arbre final complet, les formules que le tour 6 remplace et les formules interdites.

| Contrôle | Résultat |
|---|---|
| Application des 140 entrées au commit 84734c3d, chaque « avant » égal mot pour mot à la ligne du dépôt | 0 erreur, pour l'état final comme pour la copie d'avant le tour 6 |
| Clés ; doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; fichier nouveau qui existe déjà ou sans `paths` en tête ; « fin » dans `lois-a-relire.md` | 0 |
| Ligne vidée ou ligne vide remplie ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Saut de ligne dans un « apres » | 2, voulus : CLAUDE.md l. 84 et l. 90 (lignes du tableau) |
| Sortes d'entrées | 137 numérotées, 2 « nouveau », 1 « fin », sur 30 fichiers |
| Entrées changées par le tour 6 | 4, aucune ajoutée ni retirée : admin l. 91 (« apres », « raison ») ; le fichier nouveau de la commission (« apres », « raison ») ; tables l. 147 (« apres », « raison ») ; vitesse l. 88 (« raison » seule). `diff -rq avant final` ne montre que les trois fichiers dont le texte change. |
| Mots changés (`diffmots.py`) | Admin l. 91 : « et d'un écart » dans l'exception générale ; « le `fee_` de sa commission, » dans l'entrée d'un écart ; « , d'un paiement illisible ou d'un écart » dans la référence de l'alerte ; « , d'un paiement illisible et d'un écart » dans le test. Commission l. 29 : « et celui de « Vitesse et tables de totaux » » inséré. Tables l. 147 : les deux propositions de T5-2 et T5-3 insérées avant « (voir « Administration de l'éditeur »… ». Rien d'autre. |
| « Tour 6 » dans les raisons | présent dans les 4 raisons changées, absent des 136 autres |
| Tailles finales | les 30 fichiers sous 40 000 ; plus grand : 39 998 ; le tableau de `proposition.md` est juste sur ses 30 lignes (entrées, avant, après) |
| Chaque « avant », « apres » et « raison » dans `proposition.md` | 140/140, 0 absent |
| « Ce qui change » des entrées changées | les 3 entrées qui en ont un (admin l. 91, tables l. 147, vitesse l. 88) : chaque fragment ajouté est dans son « apres » ; le fichier nouveau n'a pas de « Ce qui change », son « Après » portant tout le fichier |
| `proposition.md` contre sa copie d'avant | seuls changent : le paragraphe « Tour 6 de la relecture », 3 lignes du tableau des tailles, les sections des 4 entrées (« Ce qui change », « Après », « Raison »), et 6 lignes de « Écrans, tables et tests » (5 changées, 1 ajoutée) (écart avec son `fee_`, fonction de l'alerte, table des alertes, tests des entrées, test de l'écart, ligne de concurrence ajoutée) |
| `questions-lot1.md` | identique à sa copie d'avant le tour 6 |
| `reponses-tour5.md` | une seule phrase changée (défaut 3), celle que demande T5-5 |
| Formules remplacées, dans l'arbre final complet et `proposition.md` | 0 : ni « d'une commission sans passage et d'un paiement illisible » (exception du `fee_`), ni « sans passage ou d'un paiement illisible, uniques », ni « ces deux derniers lus », ni « au plus tard, au rapprochement ». Le « sans passage ou d'un paiement illisible » d'`isolation-et-lectures.md` l. 81 parle de la société de ces entrées, non du `fee_` : juste. |
| « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 €, adresse e-mail, identifiant de modèle, codes de l'étude (P, Q, K, C, PO, DROIT) dans les fichiers touchés | 0 (seule fausse alerte : « 0,20 € », `abonnements-formules.md` l. 20) |
| QW30-n cités, comparés à la liste `questions` de chaque entrée | 0 écart |
| Marques | aucune entrée dont le nombre de marques change (« décision de Claude, option recommandée », « décision de Claude » seule, « décision de l'éditeur ») ; chaque texte ajouté se range sous une marque déjà présente sur sa ligne |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur) | « AUCUNE ERREUR » |
| `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| Rien d'écrit dans le dépôt | `git status --short` vide |

## 2. Les cinq défauts du tour 5

| # | Ligne finale lue | Verdict |
|---|---|---|
| T5-1 · `fee_` de l'entrée d'un écart (admin l. 91) | Exception générale : « jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage, d'un paiement illisible et d'un écart ». Entrée d'un écart : « …jamais par celle du compte connecté, le `fee_` de sa commission, la date du paiement et les sommes retenues par PILIQI et par Stripe ». Référence de l'alerte : « jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart ». Test : « le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart, chacune le sien, et dans aucune autre ». « Dans aucune autre » ne vise plus que le trop retenu et le remboursement fait hors de PILIQI, deux entrées dont l'éditeur n'a pas à retrouver la commission chez Stripe (il rend le trop retenu par virement, et il a fait lui-même le remboursement hors de PILIQI, dont l'entrée donne la date et le montant). Le `fee_` de l'écart est toujours connu : le rapprochement « complète `ch_` et `fee_` » avant de « compare[r] la somme retenue » (commission l. 33), et un déclencheur ne le laisse s'écrire qu'une fois (commission l. 29) ; l'entrée garde donc « ce qui n'y change plus ». C'est déjà la référence de l'alerte (« `fr_` ou `fee_` ») : aucune lecture nouvelle. Le « jamais un identifiant de Stripe » d'admin l. 46, de commission l. 32 et d'`isolation-et-lectures.md` l. 81 ne vise que l'onglet « Commissions » : pas de contradiction. Aucune règle des e-mails (`emails-audit-fichiers.md`, admin) ne limite le contenu des e-mails de l'éditeur autrement qu'admin l. 91 elle-même. | corrigé (option a) |
| T5-2 · fermeture demandée pour le seul en-tête qui a son entrée (tables l. 147) | « ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé », mot pour mot. Le code le sait par l'uuid de l'entrée de l'en-tête (commission l. 30). Seule la fermeture est visée ; la création de l'entrée par la même fonction ne change pas. Le test est aussi dans `proposition.md` (« un en-tête sans entrée passé à « rendu » sans elle ni refus »). La course entre la création de l'entrée et un remboursement de PILIQI noté a été suivie : les deux verrouillent d'abord l'en-tête, le même `fr_` ne se note qu'une fois (unicité (societe_id, `fr_`)), et la présence de l'entrée se lit sous ce verrou. Un `fr_` de PILIQI noté après « à traiter » (chemin de T6-1) trouve donc l'entrée et la ferme s'il solde le reste. Aucune lecture périmée ne peut faire passer un en-tête à « rendu » sans fermer une entrée créée entre-temps. | corrigé |
| T5-3 · test de concurrence de l'ordre des verrous (tables l. 147) | « ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, ou une note et un remboursement de PILIQI noté, ferment son entrée une seule fois, sans interblocage, la note qui dépasse le reste refusée », mot pour mot, avant le renvoi et la marque. La ligne de « Concurrence » de `proposition.md` suit. Les deux chemins verrouillent l'en-tête en premier (commission l. 30 : « chaque ajout verrouillant d'abord la ligne de son en-tête »), donc pas d'interblocage. | corrigé ; un cas d'ordre non dit (T6-1) |
| T5-4 · index partiel nommé dans « Tables de la commission » (commission l. 29) | « (identifiant du compte connecté, payment_intent) et, partiel, (identifiant du compte connecté, `fee_`), ces deux derniers et celui de « Vitesse et tables de totaux » lus par la seule fonction de « Naissance » ». Vitesse nomme trois index de cette table (l. 88, 89 et 96), mais seul celui de l. 88 est « lu par la seule fonction de « Naissance » » : le renvoi désigne un seul index. Le fichier passe à 39 998 caractères. | corrigé |
| T5-5 · raison de vitesse l. 88 et `reponses-tour5.md` | Raison : « petit puisque seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement », plus une partie « Tour 6 » qui le dit. `reponses-tour5.md`, défaut 3 : la même phrase. La règle ne change pas. | corrigé |

`reponses-tour6.md` reconnaît aussi que `reponses-tour5.md` se trompait sur le renvoi de commission l. 21 : c'est exact.

## 3. Défaut nouveau (non bloquant)

**T6-1 · La paire « une note et un remboursement de PILIQI noté » n'a pas d'issue écrite quand la note passe la première (tables l. 147), et commission l. 24 laisse ce cas se produire.**

*Le texte du test.*
- Le texte ajouté au tour 6 dit : « deux notes du même en-tête approuvées en même temps, ou une note et un remboursement de PILIQI noté, ferment son entrée une seule fois, sans interblocage, la note qui dépasse le reste refusée ». Seule la note est dite refusée.
- Rien ne dit ce qu'on attend quand c'est le remboursement de PILIQI noté qui dépasse. Or commission l. 30 a la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu » : elle refuse alors de noter un `fr_` que Stripe a déjà fait.
- Un test qui monte un reste de 0,31 €, une note de virement de 0,31 € et un `fr_` de PILIQI de 0,31 € non noté, puis attend « la note qui dépasse le reste refusée », réussit si la notification prend la première le verrou de l'en-tête. Il échoue si c'est la note. Le test est donc instable, et le point 4 du protocole interdit de l'affaiblir.

*Le chemin qui rend le cas atteignable (plus ancien que le tour 6).*
- Commission l. 24 : l'en-tête ne passe à « à traiter » « qu'une fois finie la tentative en cours : son résultat noté ou, au bout d'une heure, une relecture faite, qui note chaque `fr_` de PILIQI ». Quand le résultat noté est un échec, aucune relecture n'est donc demandée avant « à traiter ».
- Commission l. 37 traite l'« erreur 500 rejouée sous la même clé » comme un échec, suivi d'une « tentative de rang suivant ». La documentation de Stripe (« Advanced error handling », ouverte et lue) dit pourtant :
  - « Treat the outcome of a request that returns `500` as indeterminate: the operation might have produced side effects even though you received an error » ;
  - « Stripe caches `500` responses from `POST` requests that use an idempotency key », de sorte que le rejeu sous la même clé rend la même erreur ;
  - « During incident recovery, Stripe attempts to reconcile failed operations and send webhook events for any objects created during reconciliation ».
- La suite :
  1. une tentative reçoit une erreur 500, rejouée sous la même clé avec la même réponse. Elle est notée en échec, alors que Stripe a fait (ou fera, à sa réconciliation) le remboursement ;
  2. cet échec atteint les trente jours, le compte se déconnecte, ou un `fr_` fait hors de PILIQI est vu. L'en-tête passe à « à traiter » sans relecture, car le résultat est noté ;
  3. le `fr_` de PILIQI n'est pas encore noté : la notification est perdue, ou l'objet n'est créé qu'à la réconciliation de Stripe, plus tard. Les deux opérateurs notent le virement du reste entier, l'en-tête passe à « rendu » et son entrée se ferme ;
  4. la notification `application_fee.refunded`, ou le rapprochement de la nuit, veut noter le `fr_`. La contrainte de commission l. 30 le refuse, à chaque passage. La société a reçu ce reste deux fois, par Stripe et par le virement. Aucune entrée de « À traiter » ne le dit, et la vérification de `commissions_mois` ne voit pas ce `fr_`.
- C'est rare : il faut une erreur 500 au remboursement, l'un des trois déclencheurs de « à traiter », puis un virement noté avant le `fr_`. Les sommes sont de quelques centimes. Ce n'est pas bloquant, et cela vient des tours précédents (commission l. 24 et l. 37).

*Correction.*
- (a) Dans tables l. 147 (marge 474), remplacer « deux notes du même en-tête approuvées en même temps, ou une note et un remboursement de PILIQI noté, ferment son entrée une seule fois, sans interblocage, la note qui dépasse le reste refusée » par « deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage ».
  - Coût : +30 caractères ; `tables-de-la-base.md` passe à 39 556.
  - La ligne de « Concurrence » de `proposition.md` change de même.
- (b) Dans commission l. 24, remplacer « qu'une fois finie la tentative en cours : son résultat noté ou, au bout d'une heure, une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser » par « qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser ».
  - Coût : −16 caractères ; le fichier passe à 39 982.
  - Cela ajoute une lecture et ne change aucune règle d'argent.
  - Le test de commission l. 37 peut s'étendre dans la marge gagnée : « erreur 500 puis « à traiter » seulement après la relecture, son `fr_` noté ».
  - La relecture ne couvre pas un remboursement que Stripe ne crée qu'à sa réconciliation, plus tard.
- (c) Ce que devient un `fr_` de PILIQI vu après que le reste est déjà soldé est une règle d'argent : le noter au-delà du trop retenu, le faire entrer dans « À traiter », reprendre ou non le trop rendu. Elle se soumet à l'éditeur. En attendant sa réponse, la part sans argent peut s'écrire, en décision de Claude, option recommandée, là où la place le permet (admin l. 91, marge 87 ; tables l. 147, marge 474), faute de place dans commission : ce `fr_` entre une seule fois dans « À traiter », sans rien changer aux sommes, au lieu d'échouer à chaque passage.

L'option qui consistait à garder la ligne en disant le cas inatteignable n'est pas proposée : la raison serait fausse.

## 4. Points examinés sans défaut

- **Ordre des verrous et T5-2.** Une note verrouille l'en-tête, puis l'entrée. Un remboursement de PILIQI noté verrouille l'en-tête, l'entrée s'il y en a une, la commission, puis `commissions_mois` (admin l. 91, commission l. 29 et 30). Les deux commencent par l'en-tête, il n'y a donc pas de cycle. La question « l'en-tête a-t-il son entrée ? » se lit dans la transaction qui tient ce verrou. Le principe « relit avant toute écriture » de CLAUDE.md (point 2) et admin l. 33 (« l'action relit tout et refait chacun de ses contrôles à l'approbation ») le demandent déjà.
- **Test de fermeture d'admin l. 91 par un remboursement de PILIQI noté.** Le chemin de T6-1 le rend atteignable : un `fr_` de PILIQI noté après « à traiter », qui solde le reste, ferme l'entrée. Ce test est sans concurrence et son issue est sûre ; il ne contredit rien.
- **Base.** La fonction de l'alerte lit et verrouille `trop_retenus_commissions`. Il lui faut ses politiques `FOR SELECT` et `FOR UPDATE` (`WITH CHECK (false)`) du rôle des migrations (tables l. 141), que la fiche nommera (tables l. 123). C'est inchangé depuis le tour 5. L'index partiel (compte connecté, date) entre dans l'exception de tables l. 99, et commission l. 29 le nomme maintenant.
- **Isolation.** Le `fee_` montré est un objet du compte de la plateforme et la référence d'une alerte de l'éditeur. Aucune lecture d'une société ne s'ajoute. L'entrée d'un écart garde sa société « trouvée par la fonction de « Naissance », jamais par celle du compte connecté ».
- **Marge de `commission-paiement-en-ligne.md` (2 caractères).** Ce n'est pas un défaut, mais toute correction future de ce fichier devra soit retirer autant qu'elle ajoute, soit partager le fichier, avec sa ligne du tableau de CLAUDE.md et ses `paths`. Le plus simple est de mettre ces ajouts dans tables (marge 474) ou dans vitesse (marge 183).

## 5. Les deux angles

**Mots de l'éditeur.** Les corrections du tour 6 ne touchent à rien de ce que l'éditeur a décidé :
- ni au prix de 0,20 € HT par paiement Stripe, ni à la règle « pour tout le monde » ;
- ni à « toutes les commissions s'affichent dans l'espace de l'éditeur » : l'onglet « Commissions » ne change pas, et l'écart montre seulement en plus le `fee_` de sa commission ;
- ni au forfait de « Paiement par lien » et à sa bulle ;
- ni à la gratuité du cabinet, à sa place, à ses dépôts chez le client, ou à ceux de l'expert-comptable déclaré.

Aucun texte ajouté ne cite l'éditeur, ne date une décision, ne garde d'historique, n'écrit un prix ni ne crée une marque.

**Droit, Stripe, base, isolation.**
- **Droit.** Aucune règle fiscale ne change au tour 6.
- **Stripe.** Seule la page « The Application Fee object » a été ouverte et lue. Elle établit ceci :
  - l'objet `application_fee` a un identifiant `fee_…` ;
  - `amount` est la somme gagnée (« Amount earned ») et reste distinct de `amount_refunded`. La somme retenue par Stripe que montre l'entrée d'un écart est donc fixe ;
  - `refunds` est une liste d'objets `fee_refund` d'identifiant `fr_…`, avec `has_more`.

  La page « Advanced error handling » a aussi été ouverte et lue. Elle dit qu'une réponse `500` est d'issue indéterminée, que Stripe garde la réponse `500` d'un `POST` sous sa clé d'idempotence, et qu'à la reprise d'un incident Stripe peut créer l'objet plus tard et en envoyer l'événement (voir T6-1). Je n'affirme rien sur la recherche d'une commission dans le tableau de bord de Stripe : aucune de ces pages n'en dit rien.
- **Observation hors du tour, sans correction demandée.** La relecture de commission l. 24 lit `refunds` sur l'objet. Une liste à `has_more` vrai demanderait la lecture de la page suivante. Une commission de quelques dizaines de centimes n'a pas plus de quelques remboursements, donc le cas ne se produit pas.
- **Base et isolation.** Voir la partie 4.
