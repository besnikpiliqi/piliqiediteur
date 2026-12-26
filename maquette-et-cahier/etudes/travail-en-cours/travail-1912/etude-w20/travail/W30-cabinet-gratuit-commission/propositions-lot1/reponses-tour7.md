# Réponses au tour 7 de la relecture du lot 1

Le défaut T6-1 est fondé : il n'est pas jugé faux. Il est corrigé dans `proposition.json`, `proposition.md` et `questions-lot1.md`.

- Parties (a) et (b) : appliquées mot pour mot.
- Partie (c) : elle touche à l'argent. Elle devient la question QW30-5. Les règles n'en écrivent que la part sans argent, en décision de Claude, option recommandée.

Les fichiers d'avant la correction sont dans `avant-correction-tour7/` : `proposition.json`, `proposition.md` et `questions-lot1.md`.

## Preuve : la documentation de Stripe

La page « Advanced error handling » de la documentation de Stripe a été ouverte et lue. Elle dit, mot pour mot :

- « Treat the outcome of a request that returns `500` as indeterminate: the operation might have produced side effects even though you received an error. Don't retry with a new idempotency key until you've resolved the original outcome. » ;
- « For API v1, Stripe caches `500` responses from `POST` requests that use an idempotency key. Retrying with the same key returns the cached response while Stripe retains it. » ;
- « During incident recovery, Stripe attempts to reconcile failed operations and send webhook events for any objects created during reconciliation. The cached response doesn't change, and reconciliation isn't guaranteed to resolve every operation. »

Le chemin du défaut est donc atteignable. Une relecture ne le ferme pas tout à fait, car Stripe peut créer le remboursement après elle.

## Ce qui change

Aucune entrée ne s'ajoute, et les nombres restent les mêmes : 140 entrées, dont 137 lignes remplacées, 1 ligne de fin et 2 fichiers nouveaux. Six entrées changent. Chaque raison changée finit par « Tour 7 : … ».

| Entrée | Changement |
|---|---|
| `tables-de-la-base.md` l. 147 | (a) ; part sans argent de (c), avec son test |
| `commission-paiement-en-ligne.md` | (b) ; règle sans argent de (c) ; « Rapprochement de chaque nuit », « Tests » et « Écrans » |
| `administration-de-l-editeur.md` l. 91 | entrée nouvelle de « À traiter » |
| `administration-de-l-editeur.md` l. 46 | les entrées de la commission, sans leur liste |
| `demandes-repetees.md` l. 31 | le remboursement qui dépasse le reste ne se note pas |
| `nouveau-piliqi.md`, ligne de fin | l'écran nouveau attend son image |

Tailles après le tour 7, len() du texte :

| Fichier | Tour 6 | Tour 7 |
|---|---|---|
| `administration-de-l-editeur.md` | 39 913 | 39 895 |
| `commission-paiement-en-ligne.md` | 39 998 | 39 963 |
| `demandes-repetees.md` | 21 330 | 21 399 |
| `nouveau-piliqi.md` | 17 426 | 17 477 |
| `tables-de-la-base.md` | 39 526 | 39 917 |

## (a) Le test de concurrence (tables l. 147)

Le texte du défaut est appliqué mot pour mot :

> deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage

Quand la note et le remboursement soldent ensemble le reste, chacun passe, dans n'importe quel ordre. Le résultat ne dépend donc plus de l'ordre des transactions.

Deux autres endroits reprennent la formule nouvelle :
- la ligne « Concurrence » de `proposition.md` ;
- la partie « Tour 6 » de la raison de l'entrée, qui citait l'ancienne formule.

## (b) Une relecture avant « à traiter » (commission, « Arrondi et trop retenu »)

Le texte du défaut est appliqué mot pour mot :

> qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser

**Test.** Dans « Tests », « fait pendant une tentative à réponse perdue » devient « fait pendant une tentative à réponse perdue ou en erreur 500 ». La suite de ce test dit déjà « l'en-tête passé à « à traiter » seulement après la relecture, le `fr_` de PILIQI noté, puis le virement du seul reste noté ». C'est le test que demande le défaut.

**QW30-1.** Son option a disait « qu'une fois son résultat noté ou relu chez Stripe, de sorte que deux opérateurs ne notent jamais un virement pendant qu'un remboursement de PILIQI est peut-être passé ». C'est la règle que (b) remplace, et son « jamais » était faux. Elle dit maintenant :
- la relecture qui suit la tentative en cours, même quand celle-ci a reçu une erreur ;
- que le remboursement que Stripe crée après cette relecture relève de QW30-5.

La copie de QW30-1 dans `proposition.md` suit.

**Raison de la commission.** Sa partie « Tour 3 » disait la même chose. Elle dit maintenant la relecture.

## (c) Un remboursement de PILIQI qui dépasse le reste

### La question

QW30-5 s'ajoute à `questions-lot1.md` et à la partie « Les questions » de `proposition.md`. Elle demande ce que deviennent les centimes rendus deux fois. Quatre options :

- **a)** (recommandée) les laisser à la société ;
- **b)** les noter au-delà du trop retenu ;
- **c)** les reprendre ;
- **d)** ne plus faire de tentative après une erreur 500. C'est ce que conseille la documentation de Stripe avant une nouvelle clé. Cette option peut s'ajouter à une des trois autres.

L'en-tête de `questions-lot1.md` passe à cinq questions. Il dit que, de QW30-5, les propositions n'appliquent que la part sans argent.

« En attendant la réponse » dit aussi le cas d'une note partielle. Le remboursement qui dépasse le reste ne diminue pas ce reste, qui est encore à rendre, et la société peut le recevoir une fois de plus. Diminuer le reste ou bloquer le virement serait une règle d'argent : les règles n'en disent rien.

### La condition retenue

La condition est « un `fr_` de PILIQI qui dépasse le reste de son en-tête », et non « vu une fois le reste soldé ». La contrainte de « Tables du trop retenu » (« rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu ») refuse aussi deux autres cas :

- **Après une note partielle.** `administration-de-l-editeur.md` l. 91 permet une note partielle (« encore ouverte après une note refusée ou partielle »).
- **Sans aucun virement.** Une tentative reçoit une erreur 500, notée en échec. La relecture ne trouve rien, car Stripe n'a pas encore créé l'objet. La tentative suivante, sous une nouvelle clé, rend le reste. Stripe crée ensuite le premier remboursement, à la reprise de l'incident.

### La part sans argent

Ce remboursement n'est jamais noté et ne change aucune somme. Il entre une seule fois dans « À traiter », au lieu d'échouer à chaque passage. Ce que l'éditeur fait de ces centimes n'est écrit nulle part.

Elle s'écrit dans quatre fichiers :

- **Commission, « Arrondi et trop retenu ».** Après « la notification `application_fee.refunded` et le rapprochement de la nuit notent de même une seule fois chaque `fr_` de PILIQI » : « hors celui qui dépasse le reste de son en-tête : où qu'il se voie, il n'est jamais noté, ne change aucune somme et entre une seule fois dans la file « À traiter » (QW30-5) ». Le fichier en a la place, grâce aux listes raccourcies plus bas.
- **Admin l. 91.**
  - La liste de la file nomme « un remboursement de PILIQI qui dépasse le reste ».
  - L'entrée dit la même chose que celle d'un remboursement fait hors de PILIQI : « celle d'un remboursement fait hors de PILIQI, ou de PILIQI qui dépasse le reste, la société et la référence PILIQI du paiement de sa commission, la date et le montant du remboursement ».
  - La marque de la partie de la commission nomme aussi QW30-5. La table « Les marques » de `proposition.md` suit.
  - Rien d'autre ne change. L'entrée se ferme par « Marquer traitée », comme toute entrée autre que celle d'un trop retenu (l. 31 et l. 91). Elle ne montre aucun identifiant de Stripe : la règle « dans aucune autre » du `fee_` la couvre.
- **Tables l. 147.**
  - La fonction qui écrit une alerte de l'éditeur écrit celle de ce `fr_` une seule fois, sa référence étant ce `fr_`. L'unicité (nature, référence), fermées comprises, existe déjà.
  - Test séquentiel : le `fr_` d'une tentative en erreur 500, vu après le virement du reste ou après une tentative qui l'a soldé, par la notification puis par le rapprochement : jamais noté, une seule alerte, aucune somme changée.
  - Le tout est sous la marque « (alerte de la commission : décision de Claude, option recommandée) ».
- **`demandes-repetees.md` l. 31.** Elle disait que chaque remboursement de PILIQI « se note une seule fois ». Elle dit maintenant : « hors celui qui dépasse le reste de son en-tête, jamais noté ». Son renvoi nomme QW30-5.

### Les lignes qui seraient devenues fausses

- **Admin l. 46.** Elle dit « rien de l'activité d'une société ne se lit, hors… ». Elle énumérait les entrées de « À traiter » de la commission. Elle nomme maintenant « les entrées de « À traiter » de la commission », que l. 91 énumère et dont elle dit seule le texte. L'entrée nouvelle y entre sans que l'exception devienne fausse. La ligne raccourcit, ce qui paie l. 91.
- **Commission, « Tests » et « Écrans ».** Elles énuméraient les cinq entrées. Elles disent maintenant « entrées de la commission dans « À traiter » de l'éditeur ». L'écran nouveau et son geste en navigateur y entrent ainsi. Le fichier gagne environ 210 caractères.
- **Commission, « Rapprochement de chaque nuit ».** Elle disait « note les remboursements de PILIQI qu'elle ne connaît pas encore ». Elle dit maintenant « note ou traite, comme le dit « Arrondi et trop retenu », les remboursements de PILIQI qu'elle ne connaît pas encore et ceux faits hors de PILIQI ». « Arrondi et trop retenu » porte l'exception.
- **Ligne de fin de `nouveau-piliqi.md`.** Elle nomme l'écran nouveau : « d'un remboursement de PILIQI qui dépasse le reste ». Il attend son image (protocole n° 8).

### `proposition.md`

Ont changé :

- le paragraphe « Tour 7 de la relecture » ;
- les codes QW30-1 à QW30-5 ;
- « Les cinq questions ouvertes » ;
- le tableau des tailles ;
- les sections des six entrées : « Ce qui change », « Après », « Raison », « Question » ;
- la table des marques ;
- QW30-1, QW30-5 et sa ligne « est appliquée » ;
- l'entrée nouvelle sous « Écrans » ;
- la fonction de l'alerte sous « Tables et base » ;
- trois lignes de « Tests » (erreur 500, remboursement qui dépasse le reste, concurrence) et la ligne « Navigateur ».

## Hors du tour

- **La règle des tentatives après une erreur 500 ne change pas.** Dans « Tests », la règle « erreur 500 rejouée sous la même clé puis tentative de rang suivant » reste telle quelle. La documentation de Stripe conseille de ne pas employer une nouvelle clé avant d'avoir établi l'issue. La relecture de chaque commission avant une tentative en est la première étape, mais elle ne voit pas un objet que Stripe crée plus tard. Changer cette règle toucherait à ce qui se rend et quand : c'est l'option d de QW30-5, soumise à l'éditeur et non appliquée.
- **Le cas d'une tentative qui ne trouve plus rien à rendre n'est pas écrit.** Exemple : un `fr_` qui dépasse le reste a pris chez Stripe ce qui restait à rendre sur les commissions de la facture, alors qu'un reste demeure à l'en-tête. La tentative suivante rembourse alors au plus zéro. Elle suit le chemin déjà écrit : échec, puis « à traiter » au bout de trente jours. Ce cas relève de la même question d'argent, et aucune règle ne s'ajoute.
- **`emails-audit-fichiers.md` l. 49 a été examinée et ne change pas.** Le journal d'audit de la société y garde « chaque somme rendue, chez Stripe, par virement ou hors de PILIQI », c'est-à-dire les sommes notées sur l'en-tête. Le `fr_` qui dépasse le reste n'est jamais noté. Faut-il dire à la société qu'elle a reçu ces centimes deux fois ? Cela dépend de la réponse à QW30-5.
- **Aucune lecture nouvelle d'une société.** L'entrée nouvelle lit ce que lit déjà celle d'un remboursement fait hors de PILIQI : la société et la référence de la commission, trouvées par la fonction de « Naissance », ainsi que la date et le montant du remboursement. `isolation-et-lectures.md` l. 81 et « Lectures hors portée » de la commission renvoient déjà à « Administration de l'éditeur » pour le texte de chaque entrée.

## Contrôles

| Contrôle | Résultat |
|---|---|
| `python3 -I outils/controle.py proposition.json` | « AUCUNE ERREUR » |
| `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| Chaque « avant », « apres » et « raison » dans `proposition.md` | tous présents. Seuls les « apres » sur plusieurs lignes (CLAUDE.md l. 84 et 90, lignes du tableau) et les deux fichiers nouveaux se vérifient autrement, comme avant le tour |
| Chaque fragment « + « … » » de « Ce qui change » dans son « apres », et son contexte dans son « avant » | vrai pour les quatre sections numérotées changées |
| Anciennes formules dans `proposition.json`, `proposition.md` et `questions-lot1.md` | 0 de chacune : la paire du test de concurrence, « finie la tentative en cours : son résultat noté », « son résultat noté ou relu », « ne notent jamais un virement pendant », « note les remboursements de PILIQI qu'elle ne connaît pas encore, traite ceux » |
| Diff mot à mot de `proposition.json` contre la copie d'avant | seules les six entrées dites plus haut changent |

Scripts du tour : dossier `w30-t7/outils/` du bloc-notes de la session (à côté de `w30-t4/` et `w30-t5/`). On y trouve :
- `corriger_t7_json.py`, `corriger_t7_md.py` et `textes_t7.py` : la correction ;
- `tailles.py` : les tailles ;
- `diffmots_t7.py` : le diff mot à mot.
