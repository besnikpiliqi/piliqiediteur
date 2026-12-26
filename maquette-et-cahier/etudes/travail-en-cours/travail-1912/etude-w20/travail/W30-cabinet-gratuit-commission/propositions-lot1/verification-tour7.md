# W30 · lot 1 · vérification indépendante du tour 7

Rôle : vérifier la correction du tour 7 (défaut T6-1 de `verification-tour6.md`, parties a, b et c), refaire les contrôles mécaniques par des scripts à moi, puis chercher les défauts nouveaux sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d (HEAD), arbre propre (`git status --short` vide avant et après) ;
- `proposition.json` (140 entrées), `proposition.md`, `questions-lot1.md`, `reponses-tour7.md` et la copie `avant-correction-tour7/` ;
- `verification-tour6.md` ;
- `decision-editeur-23-12-gratuit-et-commission.md` (texte de l'éditeur, puis les sections à partir de « Réponse de l'éditeur (23/12) : tout est gratuit pour le cabinet… ») ;
- dans l'arbre final : commission l. 24, 29, 30, 33, 34, 35, 37 et 38 ; admin l. 30, 31, 33, 46 et 91 ; tables l. 147 ; `demandes-repetees.md` l. 31 ; dernière ligne de `nouveau-piliqi.md` ; `isolation-et-lectures.md` l. 81 ; `abonnements.md` l. 85 ; `emails-audit-fichiers.md` l. 49 ;
- la documentation officielle de Stripe, page « Advanced error handling » (`docs.stripe.com/error-low-level`), ouverte et lue (adresse générique, sans nom du projet).

Les numéros de ligne sont ceux des fichiers **après** application des entrées. « Commission » renvoie à `commission-paiement-en-ligne.md`, « admin » à `administration-de-l-editeur.md`, « tables » à `tables-de-la-base.md`.

**Verdict : aucun défaut bloquant.**
- T6-1 est corrigé : (a) et (b) mot pour mot, (c) par une question d'argent nouvelle (QW30-5) et la seule part sans argent écrite en décision de Claude, option recommandée. Le refus de garder la ligne « en disant le cas inatteignable » est respecté.
- Trois défauts nouveaux, non bloquants (T7-1 à T7-3) :
  - T7-1 : la condition « qui dépasse le reste de son en-tête » ne dit pas « pas encore noté » ; lue à la lettre, elle ferait entrer dans « À traiter » chaque remboursement de PILIQI ordinaire déjà noté, revu ensuite par sa notification ou par une relecture ;
  - T7-2 : le test du `fr_` qui dépasse le reste ne couvre que le reste déjà soldé, jamais un reste qui demeure (note partielle), ni la limite d'un centime ;
  - T7-3 : QW30-5 ne cite pas le cas symétrique (le `fr_` noté entre le virement fait et l'approbation de sa note, la note alors refusée), et dit à tort que le cas « porte au plus sur le trop retenu d'une facture ».
- Aucun défaut ne fait lire une autre société ni ne contient d'erreur de droit. Aucune somme ne change au tour 7.

**Marges** (len() du texte, égal à `wc -m` sous `LC_ALL=C.UTF-8`, sous 40 000) :

| Fichier | Tour 6 | Tour 7 | Marge | Après les corrections proposées ici |
|---|---|---|---|---|
| `commission-paiement-en-ligne.md` | 39 998 | 39 963 | 37 | 39 981 (T7-1) |
| `tables-de-la-base.md` | 39 526 | 39 917 | 83 | 39 991 (T7-1 et T7-2) |
| `administration-de-l-editeur.md` | 39 913 | 39 895 | 105 | 39 989 (T7-1) |
| `vitesse-et-tables-de-totaux.md` | 39 817 | 39 817 | 183 | inchangé |
| `demandes-repetees.md` | 21 330 | 21 399 | — | 21 417 (T7-1) |
| `nouveau-piliqi.md` | 17 426 | 17 477 | — | inchangé |

Les tailles du tour 7 sont celles de `reponses-tour7.md` et du tableau de `proposition.md`.

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t7/`, tous écrits pour ce tour :
- `appliquer.py` applique les entrées à `git show HEAD:<fichier>`, vérifie chaque « avant » mot pour mot à son numéro et écrit l'état final dans `final/` (celui d'avant le tour 7 dans `avant/`) ; `full/` est l'arbre complet du commit (CLAUDE.md et `.claude`), avec `final/` par-dessus ;
- `comparer.py` compare les entrées avant et après le tour 7 (ajouts, retraits, ordre, champs changés) ;
- `diffmots.py` compare mot à mot les champs changés (« apres », « raison », « questions ») ;
- `balayer.py` contrôle les clés, les sortes, les doublons, les retraits et puces, les lignes vidées, la présence de chaque « avant », de chaque ligne de chaque « apres » et de chaque « raison » dans `proposition.md`, les adresses e-mail et identifiants de modèle, les QW30-n cités contre la liste `questions`, et les « Tour 7 » des raisons ;
- `cequichange.py` vérifie, pour les sections changées, que chaque fragment « + « … » » de « Ce qui change » est dans son « apres », que chaque « − « … » » et chaque contexte sont dans son « avant », et que « Après » et « Raison » de `proposition.md` sont égaux à la proposition ;
- `marques.py` compte les marques entrée par entrée, avant et après le tour 7.

| Contrôle | Résultat |
|---|---|
| Application des 140 entrées au commit 84734c3d, chaque « avant » égal mot pour mot à la ligne du dépôt | 0 erreur, pour l'état final comme pour la copie d'avant le tour 7 |
| Clés ; doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; « fin » dans `lois-a-relire.md` | 0 |
| Ligne vidée ou ligne vide remplie ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Nombre de lignes de chaque fichier existant | égal à celui du dépôt, plus ses lignes « fin » ; seul CLAUDE.md gagne 2 lignes, voulues (l. 84 et l. 90, lignes du tableau) |
| Sortes d'entrées | 137 numérotées, 2 « nouveau » (`paths` en tête), 1 « fin », sur 30 fichiers |
| Entrées changées par le tour 7 (`comparer.py`) | 6, aucune ajoutée ni retirée, ordre inchangé : admin l. 46 et l. 91, le fichier nouveau de la commission, `demandes-repetees.md` l. 31, la ligne de fin de `nouveau-piliqi.md`, tables l. 147, chacune dans « apres », « raison » et « questions » (QW30-5 ajoutée). `diff -rq avant final` ne montre que les cinq fichiers de ces entrées. |
| Mots changés (`diffmots.py`) | Exactement ce que dit `reponses-tour7.md` : admin l. 46, la liste des entrées remplacée par « de la commission » ; admin l. 91, « un remboursement de PILIQI qui dépasse le reste, », « QW30-5 » dans la marque, « ou de PILIQI qui dépasse le reste, » dans le texte de l'entrée ; commission l. 24, l'exception du `fr_` qui dépasse le reste et le texte (b) ; l. 33, « note ou traite, comme le dit « Arrondi et trop retenu », … » ; l. 37, « ou en erreur 500 » et la liste des entrées remplacée ; l. 38, la liste remplacée ; `demandes-repetees.md` l. 31, « hors celui qui dépasse le reste de son en-tête, jamais noté, » et « QW30-5 » ; `nouveau-piliqi.md`, « d'un remboursement de PILIQI qui dépasse le reste, » ; tables l. 147, le texte (a) et la règle du `fr_` qui dépasse le reste avec son test. Rien d'autre. |
| « Tour 7 » dans les raisons | présent dans les 6 raisons changées, à la fin, absent des 134 autres |
| Tailles finales | les 30 fichiers sous 40 000 ; plus grand : 39 963 ; le tableau de `proposition.md` est juste sur ses 30 lignes (entrées, avant, après) |
| Chaque « avant », chaque ligne de chaque « apres » et chaque « raison » dans `proposition.md` | 140/140, 0 absent |
| « Ce qui change » des 4 sections numérotées changées | 6 fragments, chacun dans son « apres » ; chaque contexte et chaque « − » dans son « avant » ; « Après » et « Raison » égaux à la proposition |
| QW30-n cités, comparés à la liste `questions` de chaque entrée | 0 écart ; QW30-5 dans les 6 entrées changées, et seulement elles |
| QW30-1 à QW30-5 de `questions-lot1.md` | chacune se retrouve mot pour mot dans `proposition.md` |
| Marques (`marques.py`) | aucune entrée dont le nombre de marques change ; chaque texte ajouté se range sous une marque déjà présente sur sa ligne |
| Anciennes formules, dans l'arbre final complet, `proposition.md` et `questions-lot1.md` | 0 : « ou une note et un remboursement de PILIQI noté, ferment », « finie la tentative en cours : son résultat noté », « son résultat noté ou relu », « ne notent jamais un virement pendant », « note les remboursements de PILIQI qu'elle ne connaît pas encore, traite ceux », « entrées du trop retenu, d'un remboursement fait hors de PILIQI, d'une commission », « entrées de « À traiter » d'un trop retenu » |
| « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 €, adresse e-mail, identifiant de modèle, dans les fichiers touchés | 0 (« neuf fonctions » ne paraît dans `proposition.md` que dans le « avant » de CLAUDE.md l. 84 et dans la phrase qui dit qu'il n'en reste rien) |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur) | « AUCUNE ERREUR » |
| `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| Rien d'écrit dans le dépôt | `git status --short` vide |

## 2. Le défaut T6-1

| Partie | Ligne finale lue | Verdict |
|---|---|---|
| (a) · test de concurrence (tables l. 147) | « deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage », mot pour mot. Quand la note et le `fr_` soldent ensemble le reste, chacun passe dans n'importe quel ordre et l'entrée se ferme une fois, par le second : l'issue ne dépend plus de l'ordre. Les deux chemins verrouillent d'abord l'en-tête (commission l. 30), donc pas d'interblocage. La ligne « Concurrence » de `proposition.md` suit, et la partie « Tour 6 » de la raison ne cite plus l'ancienne formule. | corrigé |
| (b) · relecture avant « à traiter » (commission l. 24) | « qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser », mot pour mot. La relecture lit les commissions sur le compte de la plateforme (`GET /v1/application_fees/{id}`), donc elle se fait aussi après la déconnexion du compte de la société. Le test de commission l. 37 dit maintenant « fait pendant une tentative à réponse perdue ou en erreur 500 : l'en-tête passé à « à traiter » seulement après la relecture, le `fr_` de PILIQI noté, puis le virement du seul reste noté ». Il couvre le déclencheur du `fr_` fait hors de PILIQI ; les deux autres déclencheurs (trente jours, déconnexion) passent par la même relecture, et la correction du tour 6 ne demandait qu'un test (« peut porter »). L'option a de QW30-1 dit la relecture et renvoie à QW30-5 le remboursement que Stripe crée après elle ; la partie « Tour 3 » de la raison de la commission suit. | corrigé |
| (c) · `fr_` de PILIQI vu une fois le reste soldé | Question d'argent soumise : QW30-5, quatre options (a recommandée : laisser les centimes à la société ; b : les noter au-delà ; c : les reprendre ; d : plus de tentative après une erreur 500, cumulable). Part sans argent écrite, sous des marques déjà présentes : commission l. 24 (« hors celui qui dépasse le reste de son en-tête : où qu'il se voie, il n'est jamais noté, ne change aucune somme et entre une seule fois dans la file « À traiter » (QW30-5) »), admin l. 91 (l'entrée, son texte, sa fin par « Marquer traitée »), tables l. 147 (l'alerte écrite une fois, sa référence étant ce `fr_`, et son test), `demandes-repetees.md` l. 31. La condition « qui dépasse le reste » est plus large que « vu une fois le reste soldé » : elle prend aussi la note partielle et la tentative suivante, et c'est juste, la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu » refusant ces cas de la même façon. Les lignes qui seraient devenues fausses (admin l. 46, commission « Rapprochement », « Tests », « Écrans », ligne de fin de `nouveau-piliqi.md`) suivent. | corrigé ; défauts nouveaux T7-1 à T7-3 |

La documentation de Stripe confirme la raison de la correction. La page « Advanced error handling » dit, mot pour mot :
- « Treat the outcome of a request that returns `500` as indeterminate: the operation might have produced side effects even though you received an error. Don't retry with a new idempotency key until you've resolved the original outcome. » ;
- « For API v1, Stripe caches `500` responses from `POST` requests that use an idempotency key. Retrying with the same key returns the cached response while Stripe retains it. » ;
- « During incident recovery, Stripe attempts to reconcile failed operations and send webhook events for any objects created during reconciliation. » ;
- « When creating a resource, include a local identifier in its metadata so you can match an object received through a webhook to your local records, including after reconciliation. » C'est ce que fait l'uuid de l'en-tête dans les métadonnées de chaque remboursement.

## 3. Défauts nouveaux (non bloquants)

### T7-1 · « Qui dépasse le reste » ne dit pas « pas encore noté »

*Les lignes.*
- Commission l. 24 : « la notification `application_fee.refunded` et le rapprochement de la nuit notent de même une seule fois chaque `fr_` de PILIQI, hors celui qui dépasse le reste de son en-tête : où qu'il se voie, il n'est jamais noté, ne change aucune somme et entre une seule fois dans la file « À traiter » (QW30-5) ».
- Tables l. 147 : « un `fr_` de PILIQI qui dépasse le reste de son en-tête, jamais noté, a son alerte ».
- `demandes-repetees.md` l. 31 : « se note une seule fois, unique par son identifiant, hors celui qui dépasse le reste de son en-tête, jamais noté ».
- Seul « Rapprochement de chaque nuit » (commission l. 33) est protégé : il ne traite que « les remboursements de PILIQI qu'elle ne connaît pas encore ».

*Le chemin.*
- Une tentative réussit. Son `fr_` est noté et solde le reste, qui tombe à 0.
- La notification `application_fee.refunded` de ce même `fr_` arrive ensuite, comme pour chaque remboursement. Son montant dépasse le reste, qui est 0.
- De même, la relecture qui précède chaque tentative (« où qu'il se voie ») relit tous les `fr_` de la commission. Un `fr_` déjà noté de 0,22 € dépasse un reste de 0,09 €.
- Lu à la lettre, chaque fin de trop retenu, et chaque tentative qui suit une réussite partielle, fait une entrée dans « À traiter ». C'est chaque mois, pour chaque société d'un département d'outre-mer qui encaisse en ligne. « Il n'est jamais noté » contredit alors un `fr_` déjà noté, sans dire lequel des deux l'emporte.
- Aucun test écrit ne l'attraperait. « Même `fr_` noté une seule fois par la tentative et par `application_fee.refunded` » (commission l. 37) passe aussi avec une entrée de trop.
- La lecture sensée (« déjà noté » d'abord, grâce à l'unicité (societe_id, `fr_`)) reste possible, et aucune somme ne change. C'est donc non bloquant.

*Correction.*
- Commission l. 24 : remplacer « hors celui qui dépasse le reste de son en-tête : où qu'il se voie » par « hors celui, pas encore noté, qui dépasse le reste de son en-tête : où qu'il se voie » (+18 ; le fichier passe à 39 981).
- Tables l. 147 : remplacer « un `fr_` de PILIQI qui dépasse le reste de son en-tête, jamais noté, a son alerte » par « un `fr_` de PILIQI pas encore noté qui dépasse le reste de son en-tête, jamais noté, a son alerte » (+16).
- `demandes-repetees.md` l. 31 : remplacer « hors celui qui dépasse le reste de son en-tête, jamais noté, » par « hors celui, pas encore noté, qui dépasse le reste de son en-tête, jamais noté, » (+18 ; 21 417).
- Test, dans admin l. 91 (marge 105) : remplacer « et « Marquer traitée » refusé sur elle ; » par « et « Marquer traitée » refusé sur elle ; un remboursement de PILIQI déjà noté, revu par la relecture ou la notification, sans entrée ; » (+94 ; le fichier passe à 39 989).
- Changer de même, dans `proposition.md`, les sections de ces quatre entrées et la ligne de test qui leur répond. Une phrase de la raison de chaque entrée suffit.

### T7-2 · Le test du `fr_` qui dépasse le reste ne couvre pas un reste qui demeure

- La règle vaut pour tout `fr_` « qui dépasse le reste de son en-tête ». `reponses-tour7.md` dit l'avoir choisie pour couvrir aussi le `fr_` vu après une note partielle.
- Le test de tables l. 147 ne vise qu'un reste déjà soldé : « vu après le virement du reste ou après une tentative qui l'a soldé ». Avec un reste à 0, tout `fr_` le dépasse : ce n'est pas un test de limite.
- Après une note partielle, le cas a des suites propres. Le `fr_` n'est pas noté, le reste ne baisse pas, l'en-tête reste « à traiter » et l'entrée du trop retenu reste ouverte à côté de l'entrée nouvelle. Le point 3 du protocole demande les limites de part et d'autre : un `fr_` égal au reste se note et ferme l'entrée (déjà testé, admin l. 91), un `fr_` d'un centime au-delà ne se note pas (non testé).
- *Correction.* Dans tables l. 147, remplacer « vu après le virement du reste ou après une tentative qui l'a soldé, » par « vu après le virement du reste, après une tentative qui l'a soldé ou, d'un centime au-delà du reste, après une note partielle, » (+58). Avec T7-1, le fichier passe à 39 991. La ligne de test correspondante de `proposition.md` suit.

### T7-3 · QW30-5 omet le cas symétrique et surestime sa borne

*(i) Le cas symétrique.*
- L'éditeur fait le virement hors de PILIQI, puis deux opérateurs le notent : l'un prépare, l'autre approuve dans les 24 heures, et l'action refait ses contrôles à l'approbation (commission l. 24, admin l. 33). Le virement existe donc avant sa note.
- Si le `fr_` que Stripe crée tard arrive dans cet intervalle, il ne dépasse pas le reste. Il se note, solde le reste, fait passer l'en-tête à « rendu » et ferme son entrée. La note du virement est ensuite refusée (« la note refusée sur un en-tête qui n'est pas « à traiter » », commission l. 37).
- La société a reçu le reste deux fois, comme dans QW30-5. Mais aucune entrée de « À traiter » ne naît, et le virement fait n'est noté nulle part dans PILIQI. Les opérateurs ne voient que le refus.
- QW30-5 ne cite pas ce cas parmi ses trois puces (virement noté, tentative suivante, note partielle). Pourtant, la réponse de l'éditeur doit le couvrir : avec l'option b, c'est la note du virement qui devrait passer au-delà du trop retenu.
- Le cas est aussi rare que celui de T6-1, et il existait avant le tour 7. Mais c'est la question nouvelle qui doit le porter.

*(ii) La borne.*
- « Le cas est rare (…) et porte au plus sur le trop retenu d'une facture » est faux dès que deux tentatives de suite reçoivent une erreur 500, chacune se retentant la nuit suivante sous une nouvelle clé (commission l. 37).
- Chaque tentative en erreur peut être créée tard par Stripe, chacune pour le reste de son moment. Exemple : 0,01 € de trop retenu sur une commission de 0,24 €, deux nuits d'erreur 500 puis une réussite : la société reçoit 0,03 € pour 0,01 €.
- La seule borne sûre est ce que Stripe peut encore rendre sur les commissions de la facture.

*Correction (questions seulement, aucune règle d'argent).* Dans `questions-lot1.md` et dans la copie de QW30-5 de `proposition.md` :
- après la puce « - ou il dépasse ce qui reste après une note partielle. », ajouter une phrase : « Il peut aussi arriver entre le virement fait et l'approbation de sa note : il se note alors et solde le reste, et la note du virement est refusée ; la société a reçu le reste deux fois, aucune entrée de « À traiter » ne naît, et le virement fait n'est noté nulle part. » ;
- dans l'option b, dire que la note du virement passerait elle aussi au-delà du trop retenu ;
- remplacer « et porte au plus sur le trop retenu d'une facture : 0,30 € pour 100 paiements à 8,5 %. » par « et porte, pour chaque tentative en erreur de serveur, au plus sur ce qui restait alors à rendre : 0,30 € pour 100 paiements à 8,5 %. ».

Aucune règle de `.claude/rules` ne change pour T7-3. Le refus montré aux opérateurs suit déjà la règle des erreurs métier (`ecrans.md`).

## 4. Points examinés sans défaut

- **Nouvelle clé après une erreur 500.** La page de Stripe dit : « Don't retry with a new idempotency key until you've resolved the original outcome. Retrieve the relevant object, inspect the request in the Dashboard, and use webhook events to reconcile what happened. » La règle « erreur 500 rejouée sous la même clé puis tentative de rang suivant » (commission l. 37) prend une nouvelle clé après une seule relecture.
  - L'auteur le dit dans « Hors du tour ».
  - Il le soumet comme option d de QW30-5, cumulable avec les trois autres.
  - Changer cette règle toucherait à ce qui se rend et quand : c'est une question d'argent, et la soumettre est le bon traitement.
- **Tentative en cours quand un `fr_` tardif se note.** Une tentative de rang k+1 est en cours quand le `fr_` tardif de la tentative k se note. Le `fr_` de k+1 peut alors dépasser le reste et n'est jamais noté, alors que commission l. 24 dit la tentative « en cours jusqu'à ce que son résultat soit noté ».
  - Le résultat de la tentative est noté (une alerte), même si son `fr_` ne l'est pas : le code doit effacer l'instant de la tentative en cours.
  - S'il ne l'efface pas, rien ne se bloque. Si un reste demeure, la reprise au bout d'une heure, après relecture, s'applique. À « rendu », aucune tentative ne repart, et la contrainte « à traiter » sans tentative en cours ne joue pas.
  - Observation seulement.
- **« Marquer traitée » pour l'entrée nouvelle.** Admin l. 31 permet à un seul opérateur de marquer traitée toute entrée de la commission « hors celle d'un trop retenu ». Admin l. 91 dit « chacune des autres se ferme par « Marquer traitée » ». L'entrée nouvelle est donc couverte. Elle ne montre aucun identifiant de Stripe : le test « le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart (…) et dans aucune autre » la couvre.
- **`4711` dans l'option a de QW30-5.** « Comptes de la société » (commission l. 35) dit que le trop retenu, une fois rendu, diminue `4711`. Un remboursement rendu deux fois diminue donc `4711` au-delà, et `4711` ne se solde plus d'autant. L'option a dit juste, dans le bon sens.
- **`emails-audit-fichiers.md` l. 49.** Elle garde au journal de la société « chaque somme rendue, chez Stripe, par virement ou hors de PILIQI », c'est-à-dire les mouvements notés. Le `fr_` qui dépasse le reste n'en est pas un. Dire à la société qu'elle l'a reçu dépend de la réponse à QW30-5 : la ligne peut attendre.
- **Base.**
  - L'alerte nouvelle s'écrit par la fonction qui écrit une alerte de l'éditeur, sur l'unicité (nature, référence) qui existe déjà, fermées comprises. Sa référence est le `fr_` : un même `fr_` ne peut pas être à la fois de PILIQI et hors de PILIQI, donc aucune collision avec l'entrée d'un remboursement fait hors de PILIQI.
  - L'ordre des verrous ne change pas : l'en-tête d'abord, puis la table des alertes, comme pour une note.
- **Isolation.**
  - L'entrée nouvelle lit ce que lit déjà celle d'un remboursement fait hors de PILIQI : la société et la référence de la commission, trouvées par la fonction de « Naissance », la date et le montant.
  - L'en-tête se trouve par la facture de la commission, dans le contexte de sa société, jamais par l'uuid des métadonnées seul (commission l. 24 : « un `fr_` qui ne porte pas l'uuid de l'en-tête de la facture de sa commission est fait hors de PILIQI »).
  - Admin l. 46 nomme maintenant « les entrées de « À traiter » de la commission », dont admin l. 91 dit seule le texte. L'exception ne s'élargit pas au-delà de ce que dit l. 91.
  - `isolation-et-lectures.md` l. 81 et « Lectures hors portée » (commission l. 34) renvoient à « Administration de l'éditeur » : rien à changer.
- **`proposition.md`.** Le paragraphe « Tour 7 de la relecture », les tailles, les marques, QW30-1, QW30-5, « Écrans », « Tables et base », les trois lignes de « Tests » et « Navigateur » disent ce que disent les entrées.

## 5. Les deux angles

**Mots de l'éditeur.** Le tour 7 ne touche à rien de ce que l'éditeur a décidé :
- ni à la commission de 0,20 € HT par paiement Stripe, pour tout le monde, cabinet compris, en plus des frais de Stripe ;
- ni à « toutes les commissions s'affichent dans l'espace de l'éditeur » : l'onglet « Commissions » ne change pas ;
- ni à « Paiement par lien » au forfait et à sa bulle ;
- ni à la gratuité du cabinet, à sa place, à ses dépôts chez le client ou à ceux de l'expert-comptable déclaré.

Aucun texte ajouté ne cite l'éditeur, ne date une décision, ne garde d'historique, n'invente un prix (« 0,30 € » et « 0,01 € » sont des exemples de calcul, dans la question seulement) ni ne crée une marque. La part d'argent de (c) est soumise, non tranchée.

**Droit, Stripe, base, isolation.**
- **Droit.** Aucune règle fiscale ne change au tour 7.
- **Stripe.** Les citations de `reponses-tour7.md` et de QW30-5 sont exactes (page relue). Les points de Stripe sont dans les parties 2 et 4.
- **Base et isolation.** Voir la partie 4.
