# W30 · lot 1 · vérification indépendante du tour 3

Rôle : vérifier les neuf corrections du tour 3, refaire les contrôles mécaniques par des scripts à moi et chercher les défauts nouveaux, sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d, arbre propre (`git status` vide, avant et après la vérification) ;
- `proposition.json` (140 entrées), `proposition.md`, `questions-lot1.md` et `reponses-tour3.md` ;
- la copie `avant-correction-tour3/`, pour comparer ;
- `decision-editeur-23-12-gratuit-et-commission.md` (mots de l'éditeur) ;
- la documentation officielle de Stripe : « List all events » et « Types of events ».

Les numéros de ligne cités sont ceux des fichiers **après** application des entrées. « Commission l. n » renvoie à `commission-paiement-en-ligne.md` : la l. 21 y est « Naissance », la l. 24 « Arrondi et trop retenu », la l. 33 « Rapprochement de chaque nuit » et la l. 37 « Tests ».

**Verdict : aucun défaut bloquant.**
- Huit des neuf défauts du tour 3 sont corrigés ; le n° 4 l'est en partie, la fin « d'elle-même » de l'entrée d'un trop retenu restant sans mécanisme (T3-1). Le refus d'écrire « 92 marques » (défaut 9) est fondé : le total recompté est bien de 94.
- Cinq défauts non bloquants restent (T3-1 à T3-5) :
  - T3-1 et T3-2 viennent des corrections du tour 3 (défauts 4 et 2) ;
  - T3-3 vient de la correction du défaut 8, qui fait maintenant voir le cas ;
  - T3-4 touche une ligne que le tour 3 a changée sans la compléter ;
  - T3-5 est un écart de tenue de `proposition.md`, présent depuis le tour 1.
- Aucun n'ouvre de fuite d'isolation, ne contient d'erreur de droit ni ne crée de double remboursement démontré. Ce sont des lacunes de règle : un mécanisme non écrit ou une entrée qu'on ne peut pas traiter.

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t3/`. Chacun est écrit pour ce tour :
- `appliquer3.py` applique les entrées à `git show HEAD:<fichier>` et écrit l'état final dans `final/`. L'état d'avant le tour 3 va dans `avant/`. `full/` est l'arbre complet : CLAUDE.md et tout `.claude` du commit, avec `final/` par-dessus ;
- `comparer.py` compare les entrées d'avant et d'après le tour 3 ;
- `balayer.py` contrôle le contenu, les questions et la présence dans `proposition.md` ;
- `marques.py` recompte le tableau des marques et les listes « QW30-n est appliquée » ;
- `tailles.py` contrôle le tableau des tailles de `proposition.md` ;
- `chercher.py` cherche les formules anciennes dans l'arbre complet.

| Contrôle | Résultat |
|---|---|
| Clés de chaque entrée ; « avant » égal, mot pour mot, à la ligne du dépôt à son numéro (137 entrées numérotées) | 0 écart |
| Doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; fichier nouveau qui existe déjà, ou sans clé `paths` en tête ; « fin » dans `lois-a-relire.md` | 0 |
| Ligne vidée ou ligne vide remplie ; saut de ligne hors du tableau de CLAUDE.md ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Sortes d'entrées | 137 numérotées, 2 « nouveau », 1 « fin » (`nouveau-piliqi.md`), sur 30 fichiers : mêmes nombres que `proposition.md` (140, 137, 30) |
| Entrées changées par le tour 3 | 11 changées et 2 nouvelles (`administration-de-l-editeur.md` l. 31, `tables-de-la-base.md` l. 147), comme le dit `reponses-tour3.md` |
| Taille finale, len() du texte UTF-8, égale sur les 30 fichiers à `wc -m` sous `LC_ALL=C.UTF-8` (sous la locale POSIX de la machine, `wc -m` compte des octets) | tous sous 40 000 ; les plus proches : `commission-paiement-en-ligne.md` 39 890, `lois-a-relire.md` 39 657, `vitesse-et-tables-de-totaux.md` 39 516, `cabinets.md` 39 452, `integrations-et-paiement-en-ligne.md` 38 875, `tables-de-la-base.md` 38 739, `administration-de-l-editeur.md` 36 771 ; le tableau des tailles de `proposition.md` est juste sur ses 30 lignes (entrées, avant, après) |
| Arbre final complet : « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 € | 0 (le seul passage trouvé est la commission de 0,20 €, à tort) |
| Arbre final complet : formules que le tour 3 remplace (« née avant le paiement », `created_at` du compte, « chaque commission à rendre », « ne se notant jamais » sans suite, « pièce jointe d'un échange « Paie » », « nouvel essai d'un remboursement ») | 0 |
| Adresse e-mail, identifiant de modèle d'IA (entrées, raisons, `proposition.md`, questions, réponses) | 0 |
| Marque perdue (« décision de » dans « avant », plus rien dans « apres ») ; date de décision ; citation de l'éditeur dans un « apres » | 0 |
| Chaque ligne d'« avant », d'« apres » et de « raison » dans `proposition.md` | 140/140 |
| Copie des questions dans `proposition.md` | QW30-1 à QW30-4 identiques, en entier, à `questions-lot1.md` ; chacune a son « **a) (recommandée)** » |
| QW30-n cité dans un « apres » ou une raison, et présent dans la liste `questions` de l'entrée ; question de la liste jamais citée | 0 écart ; `integrations-et-paiement-en-ligne.md` l. 39 porte `["QW30-1", "QW30-3"]` |
| Listes « QW30-n est appliquée » de `proposition.md` comparées aux listes `questions` du JSON | QW30-1 : 16, QW30-2 : 8, QW30-3 : 2, QW30-4 : 2, mêmes entrées |
| Tableau des marques (recompté) | 94 lignes, 58 parts « décision de l'éditeur », 83 « décision de Claude, option recommandée », 12 « décision de Claude » seule. Chaque marque du tableau se retrouve dans sa ligne finale. La ligne de `place-des-documents.md` l. 26 est retirée |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur, relancé) | « AUCUNE ERREUR » |
| CLAUDE.md : ligne de `commission-paiement-en-ligne.md` et de `lois-a-relire-suite.md` dans le tableau, `lois-a-relire-suite.md` dans la phrase « au début de chaque lot » | oui, inchangé depuis le tour 2 |
| Partie « Écrans, tables et tests que ces règles demanderont » de `proposition.md` | elle reprend le tour 3 : « Marquer traitée » et son jeton, la contrainte « à traiter » sans tentative en cours, les événements `application_fee.refunded` du rapprochement, la tentative en cours, la concurrence de deux « Marquer traitée » |
| Rien d'écrit dans le dépôt | oui |

## 2. Les neuf défauts du tour 3

| # | Ligne finale lue | Verdict |
|---|---|---|
| 1 · `created_at` et reconnexion | Commission l. 33 : la fonction du compte connecté ne rend la société que « si ce compte n'est pas « à confirmer » et que sa dernière confirmation, que seule une reconnexion confirmée renouvelle, précède le paiement, sinon « compte inconnu » ». `isolation-et-lectures.md` l. 81 dit de même, avec « jamais d'après la date de création de sa ligne ». Tests l. 37 : la suite B, A, B est écrite en entier, avec le compte « à confirmer ». La confirmation et son instant sont gardés sur la ligne du compte (`integrations-et-paiement-en-ligne.md` l. 25 et 26). Une reconnexion repasse par « à confirmer » : une reconnexion abandonnée « rend au compte son état d'avant ». Dans la suite B, A, B, la reconnexion de B se confirme après le paiement : la réponse est « compte inconnu ». Aucune suite ne donne une confirmation antérieure au paiement à une société qui n'avait pas le compte à ce moment : l'unicité d'un compte « encore connecté » l'interdit. | corrigé |
| 2 · paiement illisible | Admin l. 91 : deux textes, « Aucun passage » et « Paiement illisible, compte déconnecté : une commission de ce paiement peut déjà être née et facturée ; vérifiez-le avant tout remboursement. ». Commission l. 33 les nomme, l. 37 a le test de chaque texte. Admin l. 46, `isolation-et-lectures.md` l. 81, la ligne de fin de `nouveau-piliqi.md` et « Écrans » (l. 38) nomment le cas. | corrigé ; mais la vérification demandée ne se peut pas : T3-2 |
| 3 · `fr_` hors de PILIQI pendant une tentative | Commission l. 24 : « dans ces trois cas, le reste n'entre dans la file, et l'en-tête ne passe à « à traiter », qu'une fois finie la tentative en cours : son résultat noté ou, au bout d'une heure, une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser ». l. 30 : contrainte « état « à traiter » seulement avec son entrée et sans tentative en cours ». La note des deux opérateurs ne vise qu'« un en-tête « à traiter » » (l. 24), et plus aucune tentative ne part une fois l'en-tête « à traiter ». La note ne peut donc jamais se croiser avec une tentative. Tests l. 37 : la suite demandée, la note refusée hors de « à traiter », la contrainte. QW30-1, option a, le dit (`questions-lot1.md`, recopiée à l'identique). La relecture se fait sur le compte de la plateforme, ce que permet la lecture d'une commission. | corrigé |
| 4 · fin des entrées et référence | Admin l. 31 : « Marquer traitée », par un seul opérateur, sous son jeton, au journal de l'éditeur. La règle générale du jeton (admin l. 35) la couvre, et un compte limité à l'approbation ne lit pas la file (admin l. 34). Admin l. 91 : nature et référence dans deux colonnes de la table des alertes, jamais montrées, uniques ensemble, fermées comprises. L'entrée d'un trop retenu se ferme d'elle-même à « rendu », les autres par « Marquer traitée ». Tables l. 147 : la fonction rend l'uuid de l'alerte qui existe. Tests l. 37 : fermeture, entrée restée ouverte, unicité, deux « Marquer traitée » en concurrence, gestes en navigateur. | corrigé en partie : la fermeture « d'elle-même » n'a aucun mécanisme écrit (T3-1) |
| 5 · `demandes-repetees.md` l. 31 | « un remboursement fait hors de PILIQI ne se notant jamais comme un remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` ». Le point 3 de « Le sens du lot » suit. | corrigé |
| 6 · `integrations-et-paiement-en-ligne.md` l. 64 | « chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture ». La ligne nomme aussi les événements `application_fee.refunded` du rapprochement. | corrigé |
| 7 · `place-des-documents.md` l. 14 et 26 | l. 14 : « jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte ». l. 26 : « la pièce jointe du cabinet dans un échange « Paie » (un bulletin), jamais comptée chez le client, comptée dans la place du cabinet ». C'est cohérent avec l. 25 (« les pièces jointes de ses échanges, jamais celles qu'y mettent ses clients »). | corrigé |
| 8 · fenêtre du rapprochement | Commission l. 33 : le rapprochement lit aussi « celles que nomme un événement `application_fee.refunded` de ce compte créé depuis ce passage, avec la même marge (`GET /v1/events`, gardés trente jours par Stripe), car elle ne voit les remboursements que des commissions qu'elle lit ». Ces lectures sont nommées par l. 34, `integrations-et-paiement-en-ligne.md` l. 64 et W30-1. Le test d'un `fr_` vu par l'événement, notification perdue, sur une commission plus ancienne que la marge, est écrit (l. 37). La clé restreinte a déjà les événements en lecture (admin l. 73). La documentation de Stripe confirme chaque point (§ 4). | corrigé |
| 9 · tenue | La liste de l. 39 porte QW30-3 ; « QW30-3 est appliquée » compte 2 entrées ; la ligne de `place-des-documents.md` l. 26 a quitté le tableau. Le total recompté est 94 et non 92 : les deux marques du tour 3 (admin l. 91 en fin de ligne, tables l. 147) entrent au tableau, et les parts deviennent 58, 83 et 12. | corrigé ; le refus de « 92 » est fondé |

## 3. Défauts nouveaux ou restants (tous non bloquants)

**Contrainte pour toute correction.** `commission-paiement-en-ligne.md` est à 39 890 caractères, soit 110 de marge. Chaque correction ci-dessous doit donc aller dans `administration-de-l-editeur.md` (36 771, environ 3 200 de marge) ou dans `tables-de-la-base.md` (38 739, environ 1 260), ou se compenser mot pour mot dans le fichier de la commission.

**T3-1 · L'entrée d'un trop retenu « se ferme d'elle-même » sans aucun mécanisme écrit (admin l. 91 ; commission l. 24 et 30 ; tables l. 31, 147 et 174).**
- Admin l. 91 dit : « l'entrée d'un trop retenu se ferme d'elle-même quand son en-tête est « rendu » ». Rien ne dit qui la ferme, ni dans quelle transaction.
- La suite qui échoue :
  1. un en-tête « à traiter » a un reste de 0,31 € ;
  2. deux opérateurs notent le virement de ce reste, et l'en-tête passe à « rendu », dans le contexte de la société.
  3. Cette note « n'écrit que `trop_retenus_commissions` et `trop_retenus_mouvements` » (commission l. 24). Un geste de l'éditeur sur une société « n'écrit que les tables que sa fiche nomme » (tables l. 174).
  4. La table des alertes est une table de l'éditeur, « ouverte au seul contexte de cet espace » (tables l. 31). La fonction de tables l. 147 crée une alerte ou rend l'uuid de celle qui existe : elle ne ferme rien.
  5. La file « À traiter » ne lit que « les codes saisis, les pièces, les procédures, les gestes et les alertes » (admin l. 91), jamais l'en-tête d'un trop retenu.
  6. Résultat : l'entrée reste ouverte alors que tout est rendu, ou bien elle se ferme par un chemin qu'aucune règle ne nomme et qu'aucun test ne vise (une note annulée ou refusée, par exemple).
- La même lacune touche le « reste à rendre » que montre l'entrée (admin l. 91 ; lecture déjà nommée par admin l. 46 au tour 2) :
  - copié à la naissance de l'entrée, il devient faux après une note partielle : 0,10 € de part rendue hors de PILIQI, puis le virement du reste, que l'entrée montre encore à 0,31 € ;
  - lu à chaque affichage, c'est une lecture hors portée qu'aucune fonction de tables l. 146 ne nomme.
- Un test manque : « Marquer traitée » refusé sur l'entrée d'un trop retenu, qu'admin l. 31 exclut.
- Correction :
  - admin l. 91 : la note des deux opérateurs ferme, dans sa transaction, l'entrée dont l'en-tête garde l'uuid, par la fonction de la base qui écrit une alerte de l'éditeur. L'entrée lit le reste à rendre de son en-tête par cette même fonction, ou ne le montre plus, l'écran de la note le lisant ;
  - tables l. 147 : « et la ferme » ;
  - tests : entrée fermée dans la même transaction que « rendu », jamais sans lui ; entrée restée ouverte après une note refusée ; reste juste après une note partielle ; « Marquer traitée » refusé sur l'entrée d'un trop retenu.

**T3-2 · « vérifiez-le avant tout remboursement » : l'éditeur n'a aucun moyen de le vérifier (admin l. 91 ; commission l. 33).**
- La fonction du compte connecté ne cherche qu'un compte « encore connecté », confirmé avant le paiement. Pour un paiement illisible parce que le compte est déconnecté, l'entrée dit donc presque toujours « compte inconnu ».
- L'entrée ne dit alors que la date du paiement et la somme retenue. Elle ne donne ni la référence PILIQI du paiement ni le `fee_` (« jamais un identifiant de Stripe »).
- L'onglet « Commissions » ne montre ni le `fee_` ni le compte connecté (commission l. 32). La fiche de la société ne montre pas le compte Stripe (admin l. 46).
- Le tableau de bord Stripe de l'éditeur montre bien les commissions avec leur compte (admin l. 73), mais rien ne les relie à une ligne de PILIQI. Avec des dizaines de commissions à 0,24 € le même jour, l'éditeur ne peut ni retrouver le bon `fee_` chez Stripe, ni savoir si sa commission est née.
- `reponses-tour3.md` dit que « l'éditeur la traite par le paiement que l'entrée désigne ». Or l'entrée n'en désigne aucun.
- La suite qui échoue :
  1. la commission est née de `checkout.session.completed`, `fee_` nul ;
  2. le compte se déconnecte avant que `application_fee.created` ne lise le paiement ;
  3. le rapprochement écrit « Paiement illisible… vérifiez-le » ;
  4. faute de pouvoir vérifier, l'éditeur rembourse la commission chez Stripe, si Stripe l'accepte encore pour un compte déconnecté (non vérifié ici ; commission l. 24 arrête les tentatives de PILIQI dès la déconnexion) ;
  5. le `fr_` n'est jamais rattaché : la notification et le rapprochement cherchent par le `fee_`, resté nul, puis par le paiement, illisible ;
  6. la commission reste « facturée » et sa facture « payée », alors que la société a reçu l'argent en retour. Aucune entrée ne le signale.
- Le défaut tient même sans les étapes 4 à 6 : l'entrée demande une vérification que l'éditeur ne peut pas faire.
- Correction, dans admin l. 91 et tables l. 146 ou l. 147 :
  - pour un paiement illisible, le rapprochement cherche dans la base, par la seule fonction de la base `SECURITY DEFINER` du rapprochement, les commissions de l'identifiant du compte connecté que nomme la commission de Stripe (déjà gardé sur chaque commission), au `fee_` nul, du jour du paiement. L'index existant (identifiant du compte connecté, `payment_intent`) de commission l. 29 permet déjà de chercher par compte : aucun index nouveau n'est à écrire dans le fichier de la commission, qui n'a que 110 caractères de marge ;
  - l'entrée dit alors la référence PILIQI et la société de chacune, ou « Aucune commission de ce compte ce jour-là » ;
  - ou bien, à soumettre comme option, l'entrée montre le `fee_`, objet du compte de plateforme de l'éditeur que son tableau de bord Stripe montre déjà ;
  - tests : chaque réponse (une commission, plusieurs, aucune) ; aucune référence d'une autre société rendue hors de l'entrée.

**T3-3 · Un `fr_` fait hors de PILIQI sur une commission que PILIQI n'a pas (admin l. 91 ; commission l. 24 et 33).**
- Le geste naturel de l'éditeur devant une entrée « Aucun passage » est de rembourser cette commission chez Stripe.
- Depuis la correction du défaut 8, l'événement `application_fee.refunded` ramène toujours cette commission au rapprochement :
  1. elle reste introuvable ;
  2. aucun passage ne se trouve ;
  3. l'entrée « Aucun passage » existe déjà, et l'unicité ne la refait pas ;
  4. reste le `fr_`.
- Commission l. 24 définit le `fr_` hors de PILIQI par « l'uuid de l'en-tête de la facture de sa commission ». Admin l. 91 veut que son entrée dise « la référence PILIQI du paiement ». Ici il n'y a ni commission, ni facture, ni référence.
- Aucune règle ne dit si une entrée naît, ni ce qu'elle dit. Il en va de même pour un paiement illisible dont la commission a un `fee_` resté nul (T3-2).
- Correction, dans admin l. 91 : un `fr_` sur une commission dont PILIQI n'a pas la ligne ne fait aucune entrée à lui, l'entrée de son `fee_` suffisant, ou fait une entrée « Aucune référence PILIQI ». Tests : remboursement chez Stripe d'une commission sans passage, puis rapprochement par l'événement, sans seconde entrée ni texte vide.

**T3-4 · L'entrée d'un écart manque à la liste fermée d'admin l. 46 (admin l. 46 et 91 ; commission l. 33).**
- Admin l. 46 dit « rien de l'activité d'une société ne se lit, hors… », puis nomme les entrées d'un remboursement fait hors de PILIQI, d'une commission sans passage et d'un paiement illisible. Le tour 3 a ajouté le paiement illisible, mais pas l'écart.
- Admin l. 91 décrit pourtant l'entrée d'un écart, avec la société, la date et la somme retenue. Le défaut est ancien (la l. 46 du tour 2 ne nommait pas non plus l'écart), mais le tour 3 a récrit cette ligne sans la compléter.
- Commission l. 33 dit « … le cas entre dans la file […], comme une somme retenue qui diffère, avec la société que rend la seule fonction […] du compte connecté ». On peut y lire que l'écart passe aussi par cette fonction. Or sa commission est trouvée, et sa société connue par la fonction de « Naissance ».
- L'entrée d'un écart ne donne pas non plus la référence PILIQI du paiement, qui existe ici : l'éditeur ne peut pas retrouver la commission dans l'onglet « Commissions ».
- Correction :
  - admin l. 46 : ajouter « et d'un écart » ;
  - admin l. 91 : l'entrée d'un écart dit la société de sa commission et sa référence PILIQI, jamais par la fonction du compte connecté ;
  - test : une entrée d'écart qui nomme sa société et sa référence, même pour un compte connecté depuis à une autre société.

**T3-5 · Tenue de `proposition.md` (présent depuis le tour 1).**
- « Codes cités dans les raisons » dit : « QW30-1 et W30-1 à W30-8 y apparaissent ». Or QW30-2, QW30-3 et QW30-4 apparaissent aussi dans les règles :
  - QW30-2 dans `place-des-documents.md` l. 13, 17 et 25, `conservation-et-effacements.md` l. 41 et `isolation-cabinets.md` l. 58 ;
  - QW30-3 une fois l. 22 (« Montant et retenue ») et une fois l. 23 (« Facture du mois ») de `commission-paiement-en-ligne.md` ;
  - QW30-4 dans `place-des-documents.md` l. 16.
- Correction : « QW30-1 à QW30-4 et W30-1 à W30-8 y apparaissent ».

## 4. Stripe, relu dans sa documentation officielle (requêtes génériques, sans nom du projet)

- **« List all events »** (`GET /v1/events`) dit :
  - « List events, going back up to 30 days. » ;
  - « The list includes only events for the account that makes the request. A platform's list doesn't include events from its connected accounts. » ;
  - filtres `created`, `type` (avec `*`) ou `types` (jusqu'à 20 noms, jamais avec `type`), et pagination `starting_after` / `ending_before`.

  Les données de chaque événement suivent la version de l'API du jour de sa création. Les citations de `reponses-tour3.md` sont exactes.
- **`application_fee.refunded`** : « Occurs whenever an application fee is refunded, whether from refunding a charge or from refunding the application fee directly. This includes partial refunds. » ; `data.object` est l'objet `application_fee`.
  - L'événement n'est pas marqué « Selection required » : il se crée sans qu'un point d'arrivée l'écoute, et la liste le rend donc même quand la notification s'est perdue.
  - `application_fee.created` contient aussi l'objet `application_fee`, et `application_fee.refund.updated` un `fee_refund`.
- **Conclusion** : la lecture des événements de la plateforme voit tout remboursement de commission des trente derniers jours, quelle que soit la date de la commission. Le défaut 8 est donc corrigé. Si la tâche manque plus de trente jours, ce qui précède est perdu : c'est une limite connue, que W30-1 fait relire au lot.

## 5. Mots de l'éditeur

- **Commission.** « un paiement par lien Stripe, s'il en fait, porte la commission de 0,20 € HT, comme pour tout le monde ». Aucune correction du tour 3 ne touche au prix, à la retenue, au plafond ni au cabinet (commission l. 20, 22 et 36 inchangées sur ces points).
- **« tous ces comission doit etre afficher dans l'escpace editeur ».** L'onglet « Commissions » est inchangé. Les entrées de « À traiter » s'y ajoutent sans rien retirer.
- **Dépôts.**
  - « le comptable peut mettre toujours » et « le client peux pas mettre trop de document si la limite atteint » : la correction de `place-des-documents.md` l. 14 et 26 ne change pas ce qui compte. La pièce jointe d'un compte de la société dans un échange « Paie » compte et se refuse place pleine (QW30-2, option a).
  - La pièce jointe du cabinet dans un échange « Paie » compte chez le cabinet, sans limite.
  - Les pièces de paie déposées chez le client par le cabinet ne comptent jamais (K8).
- Aucune règle nouvelle ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix qu'il n'a pas donné.
