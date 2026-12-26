# Réponses au tour 5 de la relecture du lot 1

Les cinq défauts sont fondés : aucun n'est jugé faux. Chacun est corrigé dans `proposition.json` et `proposition.md`. `questions-lot1.md` ne change pas : aucune question ne s'ajoute.

Pour le défaut 2, l'option (a) est appliquée : montrer le `fee_` dans l'entrée. Elle ne change aucune règle d'argent. L'option (b), selon laquelle une telle commission ne se rendrait jamais à la main, toucherait à l'argent : elle n'est pas prise.

Le refus du tour 4 est donc levé. Il était juste sur un point : le `fee_` ne dit pas si une commission est née chez PILIQI. Mais il oubliait l'autre besoin, retrouver chez Stripe la commission à vérifier ou à rendre.

Les fichiers d'avant la correction sont dans `avant-correction-tour5/`.

## Ce qui change

Aucune entrée ne s'ajoute, et les nombres restent les mêmes : 140 entrées, dont 137 lignes remplacées, 1 ligne de fin et 2 fichiers nouveaux. Quatre entrées changent :

- `administration-de-l-editeur.md` l. 91 ;
- `tables-de-la-base.md` l. 147 ;
- `vitesse-et-tables-de-totaux.md` l. 88 ;
- `commission-paiement-en-ligne.md`, aux règles « Tables du trop retenu » (l. 30) et « Lectures hors portée » (l. 34).

Chaque raison changée finit par « Tour 5 : … ».

Aucune marque ne s'ajoute ni ne change. Chaque texte ajouté se range sous la marque déjà présente sur sa ligne. On compte toujours 94 marques, avec 58 parts « décision de l'éditeur », 83 parts « décision de Claude, option recommandée » et 12 parts « décision de Claude » seule.

`administration-de-l-editeur.md` l. 46 et `isolation-et-lectures.md` l. 81 ne changent pas. Leur « jamais un identifiant de Stripe » ne vise que l'onglet « Commissions », dont la règle reste la même (commission l. 32).

Tailles après le tour 5, len() du texte :

| Fichier | Tour 4 | Tour 5 |
|---|---|---|
| `commission-paiement-en-ligne.md` | 39 931 | 39 954 |
| `administration-de-l-editeur.md` | 39 154 | 39 849 |
| `tables-de-la-base.md` | 38 851 | 39 154 |
| `vitesse-et-tables-de-totaux.md` | 39 516 | 39 817 |

## Défaut 1 : la fin de l'entrée d'un trop retenu, dans la commission l. 30 et dans l'ordre des verrous

**Commission l. 30.** La dernière phrase prend le texte du défaut :

> un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête, hors la fin de son entrée de « À traiter » à « rendu ».

Une formule plus large, du genre « tout passage à « rendu » ferme son entrée », n'est pas retenue, pour deux raisons :

- elle serait fausse pour la plupart des en-têtes, qui passent de « à rendre » à « rendu » sans avoir jamais eu d'entrée ;
- le fichier n'en a pas la place.

Le cas du remboursement noté et l'ordre des verrous vont dans `administration-de-l-editeur.md` l. 91. La première moitié de la phrase dit ce qu'un remboursement noté change, sans dire « ne change que ». Elle ne contredit donc pas la fermeture.

**Admin l. 91.** L'entrée se ferme par la fonction de l'alerte de l'éditeur. La règle dit maintenant à quel moment :

- juste après l'en-tête ;
- avant la commission et `commissions_mois` d'un remboursement noté ;
- `commissions_mois` restant verrouillée en dernier, comme le veut la commission l. 29.

L'ordre d'un remboursement noté est donc : en-tête, entrée, commission, `commissions_mois`. L'ordre « l'en-tête, la commission et `commissions_mois` » de la l. 30 reste vrai.

**Place.** Pour que le fichier de la commission reste sous 40 000 caractères, la l. 34 perd « , jamais un identifiant de Stripe » (défaut 2). Le fichier fait alors 39 954 caractères.

## Défaut 2 : le `fee_` des entrées « Aucun passage » et « Paiement illisible »

**Admin l. 91.** Quatre endroits changent :

- La règle générale dit : « jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage et d'un paiement illisible ».
- Ces deux entrées disent maintenant : « chacune avec le `fee_` de la commission de Stripe, la date du paiement, la somme retenue et la société… ».
- Pour ces deux entrées, la référence gardée dans la table des alertes est ce `fee_`. La phrase sur la nature et la référence dit donc : « jamais montrées, hors le `fee_` d'une commission sans passage ou d'un paiement illisible ». Sans ce changement, la ligne se serait contredite.
- Les tests ajoutent : « le `fee_` montré dans celles d'une commission sans passage et d'un paiement illisible, chacune le sien, et dans aucune autre ».

**Commission l. 34.** « , jamais un identifiant de Stripe » est retiré. La ligne renvoie déjà à « Administration de l'éditeur », qui seule dit le texte de chaque entrée. Rien d'autre ne change dans le fichier de la commission. L'onglet « Commissions » ne montre toujours aucun identifiant de Stripe (commission l. 32).

**Pourquoi ce n'est pas une lecture nouvelle.** Le `fee_` est un objet du compte de plateforme de l'éditeur. Le rapprochement le lit déjà chez Stripe (commission l. 33), et le tableau de bord de ce compte le montre déjà (admin l. 73). Ce n'est pas une donnée d'une société, et `isolation-et-lectures.md` ne change pas.

**Le cas du défaut.** Prenons un paiement illisible, avec « compte inconnu » et « Aucune commission possible de ce paiement chez PILIQI. ». L'éditeur cherche maintenant le `fee_` de l'entrée sur le compte de sa plateforme. Il ne rend jamais une autre commission par erreur.

## Défaut 3 : l'index des commissions possibles

**Vitesse l. 88.** Ajout, avant la marque de la ligne :

> les commissions possibles d'un paiement illisible sur un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul de `commissions_paiement_en_ligne`, lu par la seule fonction de « Naissance » (voir « Administration de l'éditeur », « Lectures permises hors portée »)

L'index est petit : seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement.

La recherche lit ainsi un jour, à un jour près, d'un seul compte. Elle ne lit plus toutes les commissions du compte. C'est ce que demande vitesse l. 15.

**Admin l. 91.**

- La recherche se fait « sur l'index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul (voir « Vitesse et tables de totaux ») », et non plus sur l'index (identifiant du compte connecté, `payment_intent`).
- Le critère « `fee_` nul » quitte la liste des conditions, puisque l'index le porte déjà.
- Tests : « la recherche lue sur l'index partiel, où une commission au `fee_` connu n'est jamais ». Le test qui dit qu'une commission au `fee_` connu n'est jamais proposée reste.

**Pourquoi l'index n'est pas dans la fiche de la commission (l. 29).** Le défaut le place dans vitesse l. 88, et c'est fait ainsi. Dans la commission l. 29, il coûterait environ 60 caractères, et le fichier n'a plus que 45 caractères de marge.

La fonction de « Naissance » renvoie déjà à « Vitesse et tables de totaux », « Paiement en ligne » (commission l. 21), là où vit vitesse l. 88. Sa politique est limitée « aux lignes que leur règle permet » (commission l. 31). Cette règle comprend la recherche, écrite dans admin l. 91 et vitesse l. 88, vers lesquelles mène la commission l. 33.

## Défaut 4 : les deux sommes de l'entrée d'un écart

**Admin l. 91.** L'entrée d'un écart dit maintenant « la date du paiement et les sommes retenues par PILIQI et par Stripe ». Les deux sommes sont fixes :

- celle de PILIQI ne change jamais, un déclencheur l'en empêche (commission l. 29) ;
- celle de Stripe est le montant de sa commission.

L'entrée garde donc la règle « ce qui n'y change plus ».

Test : « montre les sommes retenues par PILIQI et par Stripe », ajouté au test de l'entrée d'un écart.

## Défaut 5 : ce que vérifie la fonction qui ferme l'entrée d'un trop retenu

**Tables l. 147.** La fonction ferme l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu ». Elle ne ferme que l'alerte de cette nature dont la référence est l'uuid d'un en-tête de la société du contexte. Elle lit cet en-tête elle-même, dans la transaction, sous son verrou, à l'état « rendu », et refuse toute autre fermeture.

Les tests sont écrits sur la même ligne, et repris dans la liste des tests de `proposition.md` : la fermeture est refusée pour l'en-tête d'une autre société, et pour un en-tête qui n'est pas « rendu ». Ils ne vont pas dans admin l. 91, pour lui garder sa marge.

Le verrou de l'en-tête qu'elle prend est celui que la transaction tient déjà : il ne fait rien attendre, et l'ordre reste en-tête, puis entrée, comme le dit admin l. 91. La politique `FOR SELECT` et `FOR UPDATE` du rôle des migrations sur `trop_retenus_commissions`, limitée à la société du contexte, suit déjà tables l. 141.

## `proposition.md`

Les parties mises à jour :

- les sections des quatre entrées : « Ce qui change », « Après » et « Raison » ;
- le paragraphe « Tour 4 de la relecture », qui renvoie au tour 5 pour le `fee_` ;
- le paragraphe « Tour 5 de la relecture », ajouté ;
- le tableau des tailles ;
- dans « Écrans, tables et tests que ces règles demanderont » :
  - « Ce que voit l'éditeur » : le `fee_`, les deux sommes de l'écart et l'index partiel ;
  - les index de `commissions_paiement_en_ligne` ;
  - les mouvements du trop retenu ;
  - la fonction de « Naissance » ;
  - celle de l'alerte de l'éditeur ;
  - la table des alertes ;
  - les tests des entrées, du paiement illisible et de l'écart.

## Contrôles relancés

| Contrôle | Résultat |
|---|---|
| `outils/controle.py proposition.json` | AUCUNE ERREUR |
| `outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) |
| Application des 140 entrées au commit 84734c3d | 0 erreur |
| Tableau des tailles de `proposition.md` | 0 écart |
| Marques et listes « QW30-n est appliquée » | inchangées et justes |
| Chaque « avant », « apres » et « raison » dans `proposition.md` | oui |
| Formules remplacées absentes de l'arbre final | oui : « jamais montrées, uniques », « sur le même index », l'index (identifiant du compte connecté, `payment_intent`) dans admin l. 91, l'écart à une seule « somme retenue », « jamais un identifiant de Stripe » dans la commission l. 34 |

Rien n'est écrit dans le dépôt : `git status` est vide.

## Mots de l'éditeur

Aucune correction du tour 5 ne touche :

- au prix ;
- à la retenue ;
- à ce qui se rend ou non ;
- au cabinet ;
- aux dépôts.

Aucune règle ajoutée ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix.
