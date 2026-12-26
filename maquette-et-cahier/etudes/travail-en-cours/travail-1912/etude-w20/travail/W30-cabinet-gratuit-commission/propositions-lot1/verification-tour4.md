# W30 · lot 1 · vérification indépendante du tour 4

Rôle : vérifier les cinq corrections du tour 4 et le refus d'une option, refaire les contrôles mécaniques par des scripts à moi, puis chercher les défauts nouveaux sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d, dont l'arbre est propre (`git status` vide avant et après) ;
- `proposition.json` (140 entrées), `proposition.md`, `questions-lot1.md` et `reponses-tour4.md` ;
- la copie `avant-correction-tour4/`, pour comparer ;
- `verification-tour3.md` ;
- `decision-editeur-23-12-gratuit-et-commission.md`, pour les mots de l'éditeur ;
- la documentation officielle de Stripe, page « The Application Fee object » (requête générique, sans nom du projet).

Les numéros de ligne cités sont ceux des fichiers **après** application des entrées.
- « Commission l. n » renvoie à `commission-paiement-en-ligne.md` : l. 21 « Naissance », l. 24 « Arrondi et trop retenu », l. 29 « Tables de la commission », l. 30 « Tables du trop retenu », l. 33 « Rapprochement de chaque nuit », l. 34 « Lectures hors portée », l. 37 « Tests ».
- « Admin » renvoie à `administration-de-l-editeur.md`, « tables » à `tables-de-la-base.md`.

**Verdict : aucun défaut bloquant.**
- Les défauts 1, 3, 4 et 5 sont corrigés. Il reste au défaut 1 une phrase que la correction n'a pas reprise (T4-1).
- Le défaut 2 est corrigé pour la vérification que demande l'entrée : l'éditeur sait maintenant si une commission est née. Le refus de l'autre option (montrer le `fee_`) n'est fondé qu'en partie (T4-2).
- Cinq défauts non bloquants restent (T4-1 à T4-5) :
  - T4-1 est un reste du défaut 1 ;
  - T4-2 et T4-3 viennent de la correction du défaut 2 ;
  - T4-4 touche l'entrée d'un écart, que le tour 4 a récrite sans trancher ce point ;
  - T4-5 touche la fermeture ajoutée par le tour 4.
- Aucun ne fait lire une autre société, ni ne contient d'erreur de droit, ni ne crée de double remboursement démontré. T4-5 est une condition d'écriture que la règle de la fonction ne dit pas, alors que les règles générales des fonctions l'imposent déjà. Les autres sont des phrases à mettre d'accord ou des lacunes de règle.
- Plan pour tenir dans les 69 caractères du fichier de la commission :
  - retirer de commission l. 34 « , jamais un identifiant de Stripe ». Cette ligne dit déjà que chaque entrée « ne dit que ce que dit « Administration de l'éditeur » ». Cela libère 33 caractères et lève le conflit avec T4-2, option (a) ;
  - écrire le correctif de T4-1 dans commission l. 30, en version courte ;
  - écrire l'ordre des verrous de T4-1, les exceptions de T4-2 et T4-4 et la condition de T4-5 dans admin l. 91 ou tables l. 147 ;
  - écrire l'index de T4-3 dans `vitesse-et-tables-de-totaux.md` l. 88.

**Marges pour toute correction** (len() du texte, sous 40 000) :

| Fichier | Taille | Marge |
|---|---|---|
| `commission-paiement-en-ligne.md` | 39 931 | 69 |
| `vitesse-et-tables-de-totaux.md` | 39 516 | 484 |
| `administration-de-l-editeur.md` | 39 154 | 846 |
| `tables-de-la-base.md` | 38 851 | 1 149 |

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t4/`. Chacun est écrit pour ce tour :
- `appliquer.py` applique les entrées à `git show HEAD:<fichier>` et écrit l'état final dans `final/`. Il fait de même pour la copie d'avant le tour 4, dans `avant/`. `full/` est l'arbre complet du commit (CLAUDE.md et `.claude`), avec `final/` par-dessus ;
- `comparer.py` compare les entrées d'avant et d'après le tour 4 ;
- `diffmots.py` compare mot à mot les lignes finales d'avant et d'après le tour 4 ;
- `balayer.py` contrôle :
  - le tableau des tailles ;
  - la présence de chaque « avant », « apres » et « raison » dans `proposition.md` ;
  - l'absence d'adresse e-mail et d'identifiant de modèle ;
  - les questions, les listes « QW30-n est appliquée » et les dates ;
- `marques.py` recompte les marques.

| Contrôle | Résultat |
|---|---|
| Clés de chaque entrée ; chaque « avant » égal, mot pour mot, à la ligne du dépôt à son numéro (137 entrées numérotées) | 0 écart |
| Doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; fichier nouveau qui existe déjà ou sans clé `paths` en tête ; « fin » dans `lois-a-relire.md` | 0 |
| Ligne vidée ou ligne vide remplie ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Saut de ligne dans un « apres » | 2, tous deux voulus : CLAUDE.md l. 84 et l. 90, qui ajoutent chacune une ligne du tableau (fichier de la commission et `lois-a-relire-suite.md`). Le script les signale ; ce ne sont pas des défauts. |
| Sortes d'entrées | 137 numérotées, 2 « nouveau », 1 « fin », sur 30 fichiers, comme le dit `proposition.md` |
| Entrées changées par le tour 4 | 6, aucune ajoutée ni retirée : admin l. 31, 46 et 91, tables l. 147, `isolation-et-lectures.md` l. 81 et le fichier nouveau de la commission (l. 24, 33 et 37). C'est ce que disent `reponses-tour4.md` et `proposition.md`. Chaque raison changée a son « Tour 4 : … ». |
| Taille finale, len() égal à `wc -m` sous `LC_ALL=C.UTF-8` | Les 30 fichiers sont sous 40 000. Les plus proches : commission 39 931, `lois-a-relire.md` 39 657, `vitesse-et-tables-de-totaux.md` 39 516, `cabinets.md` 39 452, admin 39 154. Le tableau des tailles de `proposition.md` est juste sur ses 30 lignes (entrées, avant, après). |
| Arbre final complet : formules que le tour 4 remplace (« se ferme d'elle-même » ou « fermée d'elle-même » pour une entrée, « vérifiez-le avant tout remboursement », « comme une somme retenue qui diffère », « disent l'entrée de « À traiter » ») | 0. Le seul « se ferme d'elle-même » restant est admin l. 51 (« une caisse vide se ferme d'elle-même »), déjà dans le dépôt et sans lien avec le lot. |
| Arbre final complet : « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 € | 0 |
| Chaque ligne d'« avant », d'« apres » et de « raison » dans `proposition.md` | 140/140 |
| Adresse e-mail ou identifiant de modèle (entrées, raisons, `proposition.md`, questions, réponses) | 0 |
| QW30-n cités dans un « apres » ou une raison, comparés à la liste `questions` de l'entrée | 0 écart |
| Listes « QW30-n est appliquée » | QW30-1 : 16, QW30-2 : 8, QW30-3 : 2, QW30-4 : 2, les mêmes entrées que le JSON |
| Questions | `questions-lot1.md` est identique à sa copie d'avant le tour 4. Chacune des quatre questions est recopiée telle quelle dans `proposition.md`, avec son « a) (recommandée) ». |
| Marques (recomptées) | 94 marques ajoutées ou changées : 58 parts « décision de l'éditeur », 83 parts « décision de Claude, option recommandée » et 12 parts « décision de Claude » seule. C'est le total et le détail de `proposition.md`, ligne par ligne, avec les 20 règles du fichier nouveau. Mon script a d'abord compté 95 : la 95e était une fausse alerte, la recherche de « décision de » trouvant aussi « décision des associés » dans `place-des-documents.md` l. 26. Une fois cette ligne écartée, on retrouve bien 94. |
| Dates dans les « apres » | Seules restent des dates de sources (CNIL, arrêté de 1983, ordonnance de 1945, numéros d'arrêts de la CJUE), déjà dans le dépôt ou citées comme sources. Aucune date de décision. |
| Codes de l'étude dans les règles finales | QW30-1 à QW30-4 et W30-1 à W30-8 seulement. Q24.5, Q25.7 et Q25.10 sont des codes du dépôt, déjà dans les « avant ». |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur) | « AUCUNE ERREUR » |
| `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| Partie « Écrans, tables et tests que ces règles demanderont » de `proposition.md` | Elle reprend le tour 4 : texte des entrées, commissions possibles, écart, « Marquer traitée » refusé sur le trop retenu, fonction de l'alerte qui ferme, tests des entrées |
| Rien d'écrit dans le dépôt | oui |

Trois contrôles de fond, demandés par les corrections :
- **Conservation des alertes fermées.** L'unicité (nature, référence) « fermées comprises » exige qu'une alerte fermée ne s'efface pas. Les alertes de l'éditeur ne sont dans aucun effacement de la liste fermée de `conservation-et-effacements.md`. Elles se gardent donc, et l'unicité tient.
- **« La liste ne vieillit pas ».** `integrations-et-paiement-en-ligne.md` l. 42 dit qu'une notification d'un compte « à reconnecter » ou « débranché » reçoit une réponse 2xx et ne se garde pas. Une commission de ce compte ne peut donc pas naître après la recherche tant que le compte reste hors de l'ensemble. L'argument de `reponses-tour4.md` tient.
- **Mention de l'écart.** La ligne de fin de `nouveau-piliqi.md` et commission l. 38 (« Écrans ») nomment l'écart.

## 2. Les cinq défauts du tour 4

| # | Ligne finale lue | Verdict |
|---|---|---|
| 1 · fin de l'entrée d'un trop retenu, reste à rendre | Admin l. 91 : « L'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu », note des deux opérateurs ou remboursement de PILIQI noté, par cette même fonction, et jamais autrement, « Marquer traitée » se refusant sur elle ». Tables l. 147 : « la même fonction fermant l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu » ». Admin l. 31 : « hors celle d'un trop retenu, qui se ferme avec le passage de son en-tête à « rendu » ». La note nomme cette écriture : commission l. 24 (« hors la fin de son entrée de « À traiter » ») et `isolation-et-lectures.md` l. 81 (« par la seule fonction qui écrit une alerte de l'éditeur, la fin de son entrée »). Tables l. 174 (« n'écrit que les tables que sa fiche nomme ») est donc satisfaite. L'entrée ne montre plus le reste (« jamais le reste à rendre, que seule lit la note… »), et admin l. 46 dit de même. Les quatre tests demandés sont écrits à la fin d'admin l. 91. | corrigé ; une phrase de commission l. 30 reste à accorder (T4-1) |
| 2 · paiement illisible | Admin l. 91 : « Commissions possibles de ce paiement, déjà nées chez PILIQI : », la référence et la société de chacune, trouvées par la fonction de « Naissance » (même compte, `fee_` nul, date à un jour près, toute somme retenue), puis « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. », ou « Aucune commission possible de ce paiement chez PILIQI. ». `isolation-et-lectures.md` l. 81 nomme cette lecture. Les tests sont écrits : une, plusieurs, aucune, `fee_` connu ou date trop loin jamais proposés, autre somme proposée. Le refus du texte « Aucune commission de ce compte ce jour-là » est fondé : la recherche écarte les commissions au `fee_` connu, et ce texte serait faux. L'éditeur peut maintenant savoir si une commission est née. | corrigé pour la vérification ; refus de l'option `fee_` fondé en partie (T4-2) ; lecture de tout l'historique d'un compte (T4-3) |
| 3 · `fr_` sur une commission que PILIQI n'a pas | Admin l. 91 : « Un remboursement fait hors de PILIQI d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui : l'entrée de son `fee_`, née une seule fois, vaut pour lui. ». Cette entrée existe toujours. Une commission que le rapprochement ne trouve pas est « Aucun passage » ou « paiement illisible » (commission l. 33). Si le rapprochement la voit pour la première fois par l'événement `application_fee.refunded`, elle suit le même chemin et son entrée naît alors. La notification ne fait rien de plus sans commission trouvée (`abonnements.md` l. 93). Le test est écrit. | corrigé |
| 4 · entrée d'un écart | Admin l. 46 nomme les entrées d'un trop retenu, d'un remboursement fait hors de PILIQI, d'une commission sans passage, d'un paiement illisible et d'un écart. Admin l. 91 : « celle d'un écart, la société et la référence PILIQI du paiement de sa commission, trouvée par la fonction de « Naissance », jamais par celle du compte connecté ». Commission l. 33 sépare l'écart (« avec la société et la référence de sa commission ») des cas qui passent par la fonction du compte connecté. `isolation-et-lectures.md` l. 81 dit de même. Le test est écrit. | corrigé ; la somme montrée reste ambiguë (T4-4) |
| 5 · codes cités | `proposition.md` dit : « QW30-1 à QW30-4 et W30-1 à W30-8 y apparaissent, comme renvois ». Mon recompte sur les « apres » donne : QW30-1 ×7, QW30-2 ×5, QW30-3 ×2, QW30-4 ×1, et chacun de W30-1 à W30-8. | corrigé |

## 3. Défauts nouveaux ou restants (tous non bloquants)

**T4-1 · Commission l. 30 dit encore que la note et le remboursement noté ne changent que leurs tables (reste du défaut 1).**
- La dernière phrase de commission l. 30 dit : « un remboursement noté change, dans la même transaction, l'en-tête, la commission et `commissions_mois`, verrouillés dans cet ordre ; un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête. ».
- Depuis le tour 4, un virement, une part rendue ou un remboursement noté qui fait passer l'en-tête à « rendu » ferme aussi, dans la même transaction, l'entrée de « À traiter » (admin l. 91, tables l. 147). Commission l. 24 et `isolation-et-lectures.md` l. 81 ont été accordées (« hors la fin de son entrée »), mais pas cette phrase-ci.
- La règle a deux lectures :
  - lue seule, elle interdit la fermeture que demande admin l. 91 ;
  - elle ne dit pas non plus où se place cette écriture dans l'ordre des verrous. Commission l. 29 veut que `commissions_mois` soit « verrouillée en dernier ». Une fermeture écrite après elle irait contre cette règle.
- Aucun interblocage n'est démontré : tout chemin vers cette alerte tient d'abord le verrou de l'en-tête, et « Marquer traitée » y est refusé. C'est une contradiction de texte.
- Correction :
  - commission l. 30 : « ne changent que l'en-tête, hors la fin de son entrée de « À traiter » à « rendu ». » (+56 caractères, 39 987 : il ne reste que 13 caractères de marge) ;
  - avec les 33 caractères libérés à commission l. 34 (T4-2), la marge devient 46. Si elle manque encore, écrire dans admin l. 91 que la fermeture est l'exception à cette phrase ;
  - préciser dans admin l. 91 que la fermeture se fait juste après l'en-tête, `commissions_mois` restant verrouillée en dernier.

**T4-2 · Paiement illisible ou sans passage : l'entrée ne donne aucun moyen de retrouver la commission chez Stripe (refus de l'option `fee_` fondé en partie).**
- La preuve de `reponses-tour4.md` répond à une seule question : la commission est-elle née chez PILIQI ? Montrer le `fee_` n'y répondrait pas, c'est exact.
- Le défaut T3-2 en posait une seconde : « l'éditeur ne peut ni retrouver le bon `fee_` chez Stripe, ni savoir si sa commission est née ». La correction règle la seconde moitié seulement.
- L'entrée invite à un remboursement : « Vérifiez-les … avant tout remboursement ». `reponses-tour4.md` (défaut 3) dit aussi que le `fr_` est « le geste de l'éditeur lui-même, fait devant cette entrée ».
- La suite qui échoue :
  1. un paiement est illisible, et la fonction du compte connecté rend « compte inconnu » (le cas courant pour un compte déconnecté) ;
  2. l'entrée dit « Aucune commission possible de ce paiement chez PILIQI. », avec la date et 0,24 € ;
  3. l'éditeur veut rendre cette commission, que PILIQI n'a jamais facturée ;
  4. son tableau de bord Stripe (admin l. 73) montre ce jour-là des dizaines de commissions de 0,24 €. Il n'y a ni `fee_`, ni compte connecté dans l'entrée, ni identifiant Stripe sur la fiche de la société (admin l. 46) pour le guider ;
  5. il ne peut pas désigner la bonne commission, ou il en rend une autre, sur un autre compte.
- Le même cas vaut pour « Aucun passage » avec « compte inconnu ».
- L'argument « ce serait le seul identifiant de Stripe montré dans une entrée » vise une règle de Claude (admin l. 91 et commission l. 34), pas une décision de l'éditeur. Le `fee_` est un objet du compte de plateforme de l'éditeur, que son tableau de bord montre déjà. Ce n'est pas une donnée de la société.
- Correction, au choix :
  - (a) l'entrée « Aucun passage » et celle d'un paiement illisible montrent aussi le `fee_`, seule exception à « jamais un identifiant de Stripe », écrite dans admin l. 91 (marge 846). Commission l. 34 dit « jamais un identifiant de Stripe » pour chaque entrée : il suffit d'y retirer « , jamais un identifiant de Stripe » (−33 caractères), puisqu'elle renvoie déjà à « Administration de l'éditeur » ;
  - (b) une règle dit qu'une telle commission ne se rend jamais à la main. Cette option touche à l'argent : elle se soumet à l'éditeur.
- Tests : l'entrée montre le `fee_` de son cas seulement, et jamais celui d'un autre cas.

**T4-3 · La recherche des commissions possibles lit tout l'historique du compte, et la fonction de « Naissance » ne la nomme pas dans sa propre règle.**
- Admin l. 91 fait chercher les commissions possibles « sur l'index (identifiant du compte connecté, `payment_intent`) : même compte connecté que la commission de Stripe, `fee_` nul, date à un jour près ». `reponses-tour4.md` le reconnaît : « Les entrées de l'index lues sont toutes celles de ce compte ». La date et le `fee_` ne sont pas dans cet index. Chaque recherche charge donc toutes les commissions du compte, jusqu'à dix ans de paiements, pour en garder quelques-unes.
- `vitesse-et-tables-de-totaux.md` l. 15 dit : « Aucune lecture ne charge toutes les lignes d'une table ni toute l'histoire d'une société : … une recherche, par un index ; un historique, pour la seule période demandée ». Ce point suit la ligne « aucun écran ne lit plus que ce qu'il montre », mais il dit « Aucune lecture » et ne fait pas d'exception pour une tâche de la nuit.
- Le cas est rare et se lit la nuit : le défaut est mineur. C'est d'ailleurs la vérification du tour 3 qui avait proposé cet index.
- Par ailleurs, commission l. 21 décrit la fonction de « Naissance » comme une recherche, par `fee_` ou par `payment_intent`, d'une seule commission. Commission l. 31 limite sa politique `FOR SELECT` « aux lignes que leur règle permet ». Cette troisième recherche, qui peut rendre plusieurs commissions de plusieurs sociétés, n'est écrite que dans admin l. 91 et `isolation-et-lectures.md` l. 81. Commission l. 33 y renvoie, ce qui suffit à la trouver, mais la règle de la fonction et celle de sa politique ne la nomment pas.
- Correction :
  - un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul, très petit puisque ces lignes sont rares, lu par la seule fonction de « Naissance » ;
  - admin l. 91 le nomme à la place de l'index (identifiant du compte connecté, `payment_intent`) ;
  - écrire l'index dans `vitesse-et-tables-de-totaux.md` l. 88, qui tient déjà les lectures de la commission (marge 484). L'écrire dans la fiche de la table (commission l. 29) coûterait environ 60 caractères, que le fichier de la commission n'a pas avec T4-1 ;
  - tests : la recherche lit l'index partiel, et une commission au `fee_` connu n'y est jamais.

**T4-4 · L'entrée d'un écart montre « la somme retenue » sans dire laquelle (admin l. 91).**
- Admin l. 91 dit : « celle d'un écart, la société et la référence PILIQI du paiement de sa commission, …, la date du paiement et la somme retenue ».
- L'écart naît justement quand la somme retenue de PILIQI et celle de Stripe diffèrent (commission l. 33). Une seule somme ne montre pas l'écart.
- L'onglet « Commissions » montre celle de PILIQI. Celle de Stripe ne se retrouve pas sans le `fee_`, que rien ne montre (T4-2).
- La suite qui échoue :
  1. PILIQI a 0,22 € et Stripe a retenu 0,24 € ;
  2. l'entrée dit « 0,22 € », ou « 0,24 € » selon le code ;
  3. l'éditeur ne peut ni voir l'écart, ni juger s'il est à rendre, avant de faire « Marquer traitée ».
- Le défaut était déjà là avant le tour 4 (« chacune avec la date du paiement et la somme retenue »). Le tour 4 a récrit cette proposition sans le trancher.
- Correction : admin l. 91, « la date du paiement et les sommes retenues par PILIQI et par Stripe » (+28 caractères). Ces deux sommes sont fixes, ce qui va avec « ce qui n'y change plus ». Test : l'entrée d'un écart montre les deux sommes.

**T4-5 · La fonction qui ferme l'entrée d'un trop retenu ne vérifie rien elle-même (tables l. 147 ; admin l. 91).**
- Admin l. 91 veut une fermeture « par cette même fonction, et jamais autrement ». Cette fonction écrit une table de l'éditeur, ouverte au seul contexte de son espace (tables l. 31), depuis le contexte d'une société.
- Tables l. 147 ne dit pas ce que la fonction contrôle avant de fermer. Seul le code qui l'appelle garantit le « jamais autrement ».
- La suite qui échoue :
  1. une écriture de la société A appelle la fonction avec l'uuid d'une alerte qui n'est pas celle de son en-tête « rendu ». Cela peut venir d'une erreur de code, ou de la note lancée depuis l'entrée de la société B, dont l'uuid vient du navigateur ;
  2. la fonction ferme cette alerte, alors que l'en-tête de B est encore « à traiter ».
- Ce qui se perd, c'est le rappel de l'éditeur, pas l'argent :
  - l'en-tête de B garde son reste, et la page « Abonnement » du propriétaire dit toujours la somme due (commission l. 24) ;
  - mais l'entrée ne revient jamais, car l'unicité (nature, référence) compte les alertes fermées.
- Les tests de admin l. 91 (« jamais sans lui ») ne vérifient que le chemin voulu.
- Tables l. 139 (« filtre elle-même ses lignes ») et l. 141 (politique « limitée aux lignes que sa règle permet ») imposent déjà ce filtre en général. Le manque est que tables l. 147 ne dit pas la condition de cette fermeture : c'est pourquoi le défaut est non bloquant. Le protocole de rigueur, point 2, va dans le même sens (« une action qui reçoit une fiche déjà chargée la relit avant toute écriture »).
- Correction, dans tables l. 147 (marge 1 149) :
  - la fonction ne ferme que l'alerte dont la référence est l'uuid d'un en-tête de la société du contexte ;
  - cet en-tête est lu dans la transaction, sous son verrou, à l'état « rendu » ;
  - sinon, elle refuse.
- Tests : fermeture refusée pour l'en-tête d'une autre société, et pour un en-tête qui n'est pas « rendu ».

## 4. Stripe, base et isolation

- **Objet `application_fee`**, relu dans la documentation officielle de Stripe, page « The Application Fee object ». Ses champs sont :
  - `id` ;
  - `account` (« ID of the Stripe account this fee was taken from ») ;
  - `amount` et `amount_refunded` ;
  - `application` et `balance_transaction` ;
  - `charge` (« ID of the charge that the application fee was taken from ») ;
  - `created` ;
  - `currency`, `fee_source`, `livemode`, `originating_transaction`, `refunded` et `refunds`.

  Il ne porte aucun `payment_intent`. On ne peut donc retrouver la commission que par le compte et la date, ou en lisant le paiement sur le compte connecté, ce qui est impossible ici. La recherche par compte, `fee_` nul et date est le bon moyen. La date à un jour près couvre un paiement fait vers minuit, au calendrier de Paris.
- **Isolation.**
  - La fonction de « Naissance » ne rend que des uuid, et chaque référence se lit dans le contexte de sa société.
  - L'éditeur lit déjà chaque commission de chaque société à l'onglet « Commissions » (décision de l'éditeur). Montrer dans une entrée les références de deux sociétés n'ouvre donc aucune lecture nouvelle.
  - Aucune lecture d'une autre société ne s'ouvre. Le seul point nouveau est une condition d'écriture non dite (T4-5).
- **Base.**
  - Les alertes fermées se gardent : l'unicité (nature, référence), fermées comprises, tient.
  - La contrainte de l'en-tête (« rendu » si et seulement si le reste est nul) garantit que la fermeture suit un vrai rendu.
  - La note préparée puis approuvée, quand le reste a changé entre-temps, est refusée par la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu ».
- **Droit.** Aucune correction du tour 4 ne touche à la TVA, aux mentions, à l'exigibilité ni aux sources citées.

## 5. Mots de l'éditeur

- **Commission.** « un paiement par lien Stripe, s'il en fait, porte la commission de 0,20 € HT, comme pour tout le monde ». Aucune correction du tour 4 ne touche au prix, à la retenue, au plafond, à la TVA ni au cabinet.
- **« tous ces comission doit etre afficher dans l'escpace editeur ».** L'onglet « Commissions » est inchangé. Les entrées de « À traiter » en disent seulement plus : les commissions possibles d'un paiement illisible, et la société et la référence d'un écart. T4-2 et T4-4 iraient dans le même sens : montrer à l'éditeur ce qu'il lui faut pour traiter chaque commission.
- **Dépôts et cabinet.** Ni « le comptable peut mettre toujours », ni « le client peux pas mettre trop de document si la limite atteint », ni « tout est gratuit sans limite » ne sont touchés : aucune entrée de `place-des-documents.md`, `cabinets.md` ou `abonnements*.md` n'a changé au tour 4.
- Aucune règle changée ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix que l'éditeur n'a pas donné.
