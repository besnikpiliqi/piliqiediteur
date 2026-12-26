# Réponses au tour 4 de la relecture du lot 1

Les cinq défauts sont fondés : aucun n'est jugé faux. Chacun est corrigé dans `proposition.json` et `proposition.md`. `questions-lot1.md` ne change pas : aucune question ne s'ajoute.

Un seul point de la relecture n'est pas suivi : l'« autre option, à soumettre » du défaut 2 (montrer le `fee_`). Elle ne permet pas la vérification que le défaut demande. La preuve est au défaut 2.

Les fichiers d'avant la correction sont dans `avant-correction-tour4/`. `outils/controle.py` répond « AUCUNE ERREUR » (140 entrées).

## Ce qui change

Aucune entrée ne s'ajoute, et les nombres restent les mêmes : 140 entrées, dont 137 lignes remplacées, 1 ligne de fin et 2 fichiers nouveaux. Six entrées changent :

- `administration-de-l-editeur.md` l. 31, 46 et 91 ;
- `tables-de-la-base.md` l. 147 ;
- `isolation-et-lectures.md` l. 81 ;
- `commission-paiement-en-ligne.md`, aux règles « Arrondi et trop retenu », « Rapprochement de chaque nuit » et « Tests ».

Chaque raison changée finit par « Tour 4 : … ». Les marques ne changent pas : il y en a toujours 94, avec 58 parts « décision de l'éditeur », 83 parts « décision de Claude, option recommandée » et 12 parts « décision de Claude » seule.

Tailles après le tour 4, len() du texte :

| Fichier | Taille |
|---|---|
| `commission-paiement-en-ligne.md` | 39 931 |
| `administration-de-l-editeur.md` | 39 154 |
| `tables-de-la-base.md` | 38 851 |
| `isolation-et-lectures.md` | 30 006 |

Le fichier de la commission ne prend que 41 caractères de plus. Le texte de la fin de chaque entrée et ses tests sortent de sa règle « Tests » (l. 37), qui renvoie à `administration-de-l-editeur.md`. Cela laisse la place aux trois phrases qu'il fallait y corriger (l. 24 et l. 33).

## Règle commune aux défauts 1, 2 et 4

Une entrée de la commission ne garde que ce qui ne change plus : son cas, la société, la référence PILIQI, la date, la somme retenue et le numéro de la facture. Elle ne garde jamais un montant qui change. La file ne lit que des alertes (admin l. 91) : un montant copié dans une alerte deviendrait faux, et le relire chez la société demanderait une lecture de plus.

## Défaut 1 : la fin de l'entrée d'un trop retenu et son reste à rendre

**Fin de l'entrée.** L'entrée se ferme dans la transaction qui fait passer son en-tête à « rendu ». Elle ne se ferme jamais autrement (admin l. 91). Deux écritures font passer l'en-tête à « rendu » :

- la note des deux opérateurs ;
- un remboursement de PILIQI noté.

La fermeture est rattachée au passage à « rendu », pas à la seule note. La contrainte de l'en-tête dit « rendu » si et seulement si le reste est nul (commission l. 30), et la notification ou le rapprochement peuvent aussi noter un `fr_` de PILIQI.

L'entrée se ferme par la fonction de la base qui écrit une alerte de l'éditeur, la seule qui écrive la table des alertes hors de l'espace de l'éditeur. Cette table n'est ouverte qu'au contexte de cet espace (tables l. 31). Tables l. 147 dit maintenant que cette fonction ferme l'alerte d'un trop retenu dans cette transaction.

« Marquer traitée » se refuse sur l'entrée d'un trop retenu (admin l. 31 et 91). Admin l. 31 ne dit plus qu'elle « se ferme d'elle-même », mais qu'elle se ferme avec le passage de son en-tête à « rendu ».

**Contradictions levées.** La note « n'écrit que » les deux tables du trop retenu. Deux lignes nomment maintenant la fin de son entrée :

- commission l. 24 : « n'écrit que `trop_retenus_commissions` et `trop_retenus_mouvements`, hors la fin de son entrée de « À traiter », jamais une commission ni `commissions_mois` » ;
- `isolation-et-lectures.md` l. 81 : « n'écrit que ses tables du trop retenu et, par la seule fonction qui écrit une alerte de l'éditeur, la fin de son entrée de « À traiter », jamais `commissions_mois` ».

La fiche de la note nomme ainsi cette écriture, ce qui suffit pour tables l. 174 (« n'écrit que les tables que sa fiche nomme ») : cette ligne ne change pas.

**Reste à rendre.** J'ai pris la voie « ne le montre plus ». L'entrée d'un trop retenu dit la société de son en-tête et le numéro de la facture, jamais le reste à rendre. Seule la note de son virement ou de sa part rendue hors de PILIQI le lit, dans le contexte de la société. Aucune fonction ni aucune politique ne s'ajoute, et rien ne devient faux après une note partielle.

Admin l. 46 ne dit plus que l'entrée « dit » le reste. Elle dit maintenant : « que dit la seule note de son virement ou de sa part rendue hors de PILIQI ».

**Tests** (fin d'admin l. 91) :

- l'entrée fermée dans la même transaction que le passage de son en-tête à « rendu », par une note puis par un remboursement de PILIQI noté ;
- l'entrée jamais fermée sans ce passage ;
- l'entrée encore ouverte après une note refusée ou partielle, la note suivante montrant le reste juste ;
- « Marquer traitée » refusé sur elle.

## Défaut 2 : le paiement illisible

**Correction suivie.** L'entrée d'un paiement illisible nomme les commissions possibles de ce paiement :

1. Le rapprochement les cherche par la fonction de « Naissance », sur l'index existant (identifiant du compte connecté, `payment_intent`), lu par son début. Aucun index ne s'ajoute.
2. Une commission possible remplit trois conditions : même compte connecté que la commission de Stripe, `fee_` nul, et date à un jour près de celle où Stripe a créé sa commission, au calendrier de Paris. Sa somme retenue n'entre pas dans la recherche.
3. La fonction ne rend que l'uuid de la société et celui de chaque commission, comme pour sa règle de « Naissance » (commission l. 21). La référence PILIQI se lit ensuite dans le contexte de chaque société, comme le permet « Lectures hors portée » (commission l. 34).
4. L'entrée dit alors :
   - « Commissions possibles de ce paiement, déjà nées chez PILIQI : » ;
   - la référence PILIQI et la société de chacune ;
   - « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. »
5. Si le rapprochement n'en trouve aucune, l'entrée dit « Aucune commission possible de ce paiement chez PILIQI. ». Le texte que proposait la relecture, « Aucune commission de ce compte ce jour-là », serait faux dès que ce compte a, ce jour-là, des commissions au `fee_` déjà connu, que la recherche écarte.

**Fonction employée.** C'est celle de « Naissance », pas celle du rapprochement. L'index (identifiant du compte connecté, `payment_intent`) est lu « par la seule fonction de « Naissance » » (commission l. 29). La fonction du rapprochement est limitée à `paiements_en_ligne` (commission l. 33).

**Filtres.** Le `fee_` nul écarte les commissions déjà reliées à leur commission de Stripe. La date s'accepte à un jour près parce que la date d'une commission est celle du paiement, au calendrier de Paris, et que Stripe crée sa commission au même moment : un paiement fait vers minuit peut tomber de l'autre côté du jour. La somme retenue ne filtre pas : quand la somme gardée par PILIQI diffère de celle de Stripe (le cas d'un écart), ce filtre écarterait la bonne commission et l'entrée dirait « aucune », ce qui pousserait l'éditeur à rembourser une commission due. Une commission en trop dans la liste est sans danger, car l'entrée ne fait que la proposer à la vérification, et l'éditeur compare les sommes, que l'entrée et l'onglet « Commissions » montrent toutes deux. Une commission qui manque, elle, ne le serait pas.

**La liste ne vieillit pas.** Le cas n'existe que pour un compte déconnecté. Or une notification d'un compte « à reconnecter » ou « débranché » se reçoit en 2xx et ne se garde pas (`integrations-et-paiement-en-ligne.md` l. 42). Une commission de ce compte ne peut donc pas naître après la recherche tant que le compte reste déconnecté.

**Vitesse.** Les entrées de l'index lues sont toutes celles de ce compte. C'est un cas rare (compte déconnecté avant que son `fee_` ne soit relié), lu par la tâche de la nuit, jamais par un écran.

**Autre endroit.** `isolation-et-lectures.md` l. 81 nomme cette lecture.

**L'autre option n'est pas soumise : la preuve.**

- Dans ce cas, la commission de PILIQI, si elle est née, a un `fee_` nul.
- Le `fee_` ne s'écrit que par la notification `application_fee.created` ou par le rapprochement (commission l. 21). Tous deux ont besoin de lire le paiement sur le compte connecté, et ce paiement est illisible.
- Aucune ligne de PILIQI ne porte donc le `fee_` que l'entrée montrerait. L'onglet « Commissions » ne montre de toute façon aucun identifiant de Stripe (commission l. 32).
- Montrer le `fee_` ne dirait donc jamais si une commission est née ou facturée. Ce serait aussi le seul identifiant de Stripe montré dans une entrée, qui n'en montre jamais (admin l. 91).
- La recherche dans la base répond à la question, sans rien que l'éditeur ait à trancher. C'est une décision de Claude, sous la marque existante d'admin l. 91, et non une question.

**Tests** (fin d'admin l. 91) :

- une commission possible ;
- plusieurs, dont deux de sociétés différentes ;
- aucune ;
- une commission au `fee_` connu, ou datée à plus d'un jour d'écart, jamais proposée ;
- une commission d'une autre somme retenue, proposée quand même.

## Défaut 3 : un `fr_` fait hors de PILIQI sur une commission que le rapprochement ne trouve pas

J'ai retenu la première option. Un remboursement fait hors de PILIQI d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui : l'entrée de son `fee_`, « Aucun passage » ou paiement illisible, née une seule fois, vaut pour lui (admin l. 91).

Trois raisons :

1. **Le `fr_` vient de l'éditeur.** Dans le cas que décrit le défaut, ce `fr_` est le geste de l'éditeur lui-même, fait devant cette entrée. L'entrée lui a déjà dit tout ce que PILIQI sait de ce paiement.
2. **L'entrée existe toujours.** Si le rapprochement voit la commission pour la première fois par l'événement `application_fee.refunded`, l'entrée de son `fee_` naît à ce moment. Son unicité (nature, référence) empêche tout doublon. Il n'y a jamais d'entrée sans référence ni de texte vide.
3. **Commission l. 24 reste vraie sans changer.** Elle définit le `fr_` hors de PILIQI par l'en-tête de la facture de sa commission. Elle vise donc une commission que PILIQI a.

Le cas d'un paiement illisible dont la commission a un `fee_` resté nul suit la même règle. L'entrée de ce paiement a déjà nommé les commissions possibles et demandé de les vérifier avant tout remboursement.

**Test** (fin d'admin l. 91) : un remboursement fait hors de PILIQI d'une commission sans passage, puis d'un paiement illisible, vu par le rapprochement à travers l'événement, sans seconde entrée ni texte vide.

## Défaut 4 : l'entrée d'un écart

- **Admin l. 46.** La liste fermée nomme les entrées d'un trop retenu, d'un remboursement fait hors de PILIQI, d'une commission sans passage, d'un paiement illisible et d'un écart.
- **Admin l. 91.** L'entrée d'un écart dit la société et la référence PILIQI du paiement de sa commission, trouvée par la fonction de « Naissance », jamais par celle du compte connecté. Elle dit aussi la date du paiement et la somme retenue. « Compte inconnu » ne vaut plus que pour une commission sans passage et un paiement illisible, dont la société vient de la fonction du compte connecté.
- **Commission l. 33.** « comme une somme retenue qui diffère » quitte la phrase qui nomme la fonction du compte connecté. L'écart entre dans la file juste après « compare la somme retenue », « avec la société et la référence de sa commission ». La phrase des cas sans passage et illisible dit « cette file ».
- **`isolation-et-lectures.md` l. 81.** L'entrée d'un écart prend la société et la référence de sa commission.
- **Test** (fin d'admin l. 91) : une entrée d'écart qui nomme sa société et sa référence, même pour un compte connecté depuis à une autre société.

## Défaut 5 : codes cités dans les règles

« Codes cités dans les raisons » dit maintenant : « QW30-1 à QW30-4 et W30-1 à W30-8 y apparaissent, comme renvois ».

Le recompte sur l'arbre final le confirme :

- QW30-1 : `abonnements.md`, `administration-de-l-editeur.md`, `commission-paiement-en-ligne.md` et `demandes-repetees.md` ;
- QW30-2 : `place-des-documents.md` (3 fois), `conservation-et-effacements.md` et `isolation-cabinets.md` ;
- QW30-3 : 2 fois dans `commission-paiement-en-ligne.md` ;
- QW30-4 : `place-des-documents.md`.

## Où vont les tests

Les tests de la file « À traiter » de la commission vont à la fin d'admin l. 91, sous sa marque. Une règle et ses tests sur la même ligne ont déjà un précédent : `integrations-et-paiement-en-ligne.md` l. 31.

La règle « Tests » de la commission (l. 37) garde les tests du rapprochement : rien de créé, unicité sur deux nuits, société par la dernière confirmation, suite B, A, B. Pour le texte et la fin de chaque entrée, elle renvoie à admin l. 91 (« chaque entrée, son texte et sa fin testés comme le dit « Administration de l'éditeur » »).

Les tests de concurrence et de navigateur des entrées restent dans la l. 37.

## `proposition.md`

Les parties mises à jour :

- les sections des six entrées : « Ce qui change », « Après » et « Raison » ;
- le paragraphe « Tour 4 de la relecture » et la ligne des codes ;
- le tableau des tailles ;
- dans « Écrans, tables et tests que ces règles demanderont » :
  - « Ce que voit l'éditeur » ;
  - les fonctions de « Naissance » et de l'alerte de l'éditeur ;
  - la note du virement ;
  - les tests des entrées.

## Contrôles relancés

| Contrôle | Résultat |
|---|---|
| `outils/controle.py` | AUCUNE ERREUR (140 entrées) |
| `outils/controle_plan.py` | AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) |
| Application des entrées au commit 84734c3d | 0 erreur |
| Tableau des tailles | 0 écart |
| Marques et listes « QW30-n est appliquée » | inchangées et justes |
| Chaque « avant », « apres » et « raison » présents dans `proposition.md` | oui |
| Formules remplacées absentes de l'arbre final | oui : « se ferme d'elle-même », « vérifiez-le avant tout remboursement », « comme une somme retenue qui diffère », « que disent l'entrée » |

Les deux premiers contrôles sont les outils de l'étude. Les quatre derniers sont des copies des scripts de la vérification du tour 3.

Rien n'est écrit dans le dépôt : `git status` est vide.

## Mots de l'éditeur

Aucune correction du tour 4 ne touche :

- au prix ;
- à la retenue ;
- au cabinet ;
- aux dépôts.

L'onglet « Commissions » reste tel quel. Les entrées de « À traiter » en disent seulement plus : les commissions possibles d'un paiement illisible, et la société et la référence d'un écart.

Aucune règle ajoutée ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix.
