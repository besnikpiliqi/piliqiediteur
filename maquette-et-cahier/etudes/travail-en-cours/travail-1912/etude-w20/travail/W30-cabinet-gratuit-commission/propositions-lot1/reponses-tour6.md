# Réponses au tour 6 de la relecture du lot 1

Les cinq défauts (T5-1 à T5-5) sont fondés : aucun n'est jugé faux. Chacun est corrigé dans `proposition.json` et `proposition.md`. `questions-lot1.md` ne change pas : aucune question ne s'ajoute.

Pour T5-1, l'option (a) est appliquée : montrer le `fee_` dans l'entrée d'un écart. Elle ne change aucune règle d'argent. L'option (b), dire pourquoi l'éditeur n'aurait jamais à retrouver chez Stripe la commission d'un écart, toucherait à ce que l'éditeur fait d'un écart : elle n'est pas prise.

Les fichiers d'avant la correction sont dans `avant-correction-tour6/` : `proposition.json`, `proposition.md`, `questions-lot1.md` et `reponses-tour5.md`, que T5-5 corrige aussi.

## Ce qui change

Aucune entrée ne s'ajoute, et les nombres restent les mêmes : 140 entrées, dont 137 lignes remplacées, 1 ligne de fin et 2 fichiers nouveaux. Quatre entrées changent :

- `administration-de-l-editeur.md` l. 91 (T5-1) ;
- `tables-de-la-base.md` l. 147 (T5-2 et T5-3) ;
- `commission-paiement-en-ligne.md`, à la règle « Tables de la commission » (l. 29) (T5-4) ;
- `vitesse-et-tables-de-totaux.md` l. 88, dont seule la raison change (T5-5).

Chaque raison changée finit par « Tour 6 : … ».

Aucune marque ne s'ajoute ni ne change. Chaque texte ajouté se range sous la marque déjà présente sur sa ligne :

- admin l. 91 : sous ses deux marques ;
- tables l. 147 : avant « (voir « Administration de l'éditeur »… ) (alerte de la commission : décision de Claude, option recommandée) », donc sous cette marque, et hors de la partie « ce qu'une société lit… » ;
- commission l. 29 : sous « (décision de Claude, option recommandée) ».

Tailles après le tour 6, len() du texte :

| Fichier | Tour 5 | Tour 6 |
|---|---|---|
| `administration-de-l-editeur.md` | 39 849 | 39 913 |
| `commission-paiement-en-ligne.md` | 39 954 | 39 998 |
| `tables-de-la-base.md` | 39 154 | 39 526 |
| `vitesse-et-tables-de-totaux.md` | 39 817 | 39 817 |

## T5-1 : le `fee_` de l'entrée d'un écart (admin l. 91)

Quatre endroits changent :

- La règle générale : « jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage, d'un paiement illisible et d'un écart ».
- L'entrée d'un écart : « …jamais par celle du compte connecté, le `fee_` de sa commission, la date du paiement et les sommes retenues par PILIQI et par Stripe ». « Le `fee_` de sa commission » plutôt que « son `fee_` » : « son » aurait pu se lire comme le `fee_` de l'écart. Le coût est de 16 caractères de plus que le texte du défaut.
- La référence de l'alerte : « jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart ». Sans ce changement, la ligne se serait contredite, car la référence de l'alerte d'un écart est déjà ce `fee_`.
- Le test : « le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart, chacune le sien, et dans aucune autre ». « Dans aucune autre » ne vise plus que les entrées d'un trop retenu et d'un remboursement fait hors de PILIQI.

**Ce `fee_` est toujours connu.** Le rapprochement complète `ch_` et `fee_` avant de comparer les sommes (commission l. 33). Un déclencheur ne laisse le `fee_` s'écrire qu'une seule fois (commission l. 29). L'entrée garde donc la règle « ce qui n'y change plus ».

**Aucune lecture nouvelle.** Le `fee_` est un objet du compte de la plateforme et la référence de l'alerte, dans une table de l'éditeur. Admin l. 46, `isolation-et-lectures.md` l. 81 et commission l. 32 ne changent pas : leur « jamais un identifiant de Stripe » ne vise que l'onglet « Commissions ».

**Hors du tour.** Ce que l'éditeur fait d'un écart (vérifier, rendre ou non) reste non écrit, seul « Marquer traitée » l'étant. C'est un point d'argent. Aucune règle et aucune question QW30 ne s'ajoutent.

## T5-2 : la fermeture ne se demande que pour un en-tête qui a son entrée (tables l. 147)

Le texte du défaut est ajouté, juste après les deux refus testés :

> ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé

Le code sait si l'en-tête a son entrée : son uuid y est écrit, non nul (commission l. 30, « Tables du trop retenu »). Seule la fermeture est visée, car la même fonction crée l'entrée d'un en-tête qui n'en a pas encore.

Admin l. 91 ne change pas : « L'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu »… » ne vaut que pour un en-tête qui a son entrée.

## T5-3 : le test de concurrence de l'ordre des verrous (tables l. 147)

Le texte du défaut est ajouté, à la suite du précédent et toujours avant le renvoi et la marque :

> ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, ou une note et un remboursement de PILIQI noté, ferment son entrée une seule fois, sans interblocage, la note qui dépasse le reste refusée

Commission l. 37 n'a pas la place de ce texte. Ce fichier fait 39 998 caractères après T5-4.

## T5-4 : l'index partiel nommé par la fiche (commission l. 29)

Le texte du défaut est appliqué. L'autre choix, laisser la ligne telle quelle, n'est pas pris, car tables l. 99 veut ces index « nommés par la fiche ».

> (identifiant du compte connecté, payment_intent) et, partiel, (identifiant du compte connecté, `fee_`), ces deux derniers et celui de « Vitesse et tables de totaux » lus par la seule fonction de « Naissance »

Le fichier passe à 39 998 caractères, sous les 40 000. Il ne reste que deux caractères de marge : une prochaine correction de ce fichier devra en retirer autant qu'elle en ajoute, ou partager le fichier.

**Ce que disait `reponses-tour5.md`.** Il affirmait que la fonction de « Naissance » renvoyait déjà à l'index par commission l. 21. C'était inexact : ce renvoi à « Vitesse et tables de totaux » porte sur « sans aucun appel à Stripe », non sur la fonction ni sur ses index. Le paragraphe « Pourquoi l'index n'est pas dans la fiche de la commission (l. 29) » de `reponses-tour5.md` est donc remplacé par ce tour. Il n'est pas réécrit, puisque ce fichier dit ce qu'a fait le tour 5.

## T5-5 : pourquoi l'index partiel est petit (raison de vitesse l. 88)

La règle est juste et ne change pas. La raison change :

- Avant : « petit puisque le `fee_` s'écrit à la notification de Stripe ou, au plus tard, au rapprochement de la nuit ».
- Après : « petit puisque seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement ».

La commission d'un paiement illisible ne reçoit jamais son `fee_`, car « rien ne naît ni ne se complète » (commission l. 21 et l. 33). Elle reste dans l'index, et c'est justement elle que la recherche doit trouver.

`reponses-tour5.md` (défaut 3) est corrigé de même, sur cette seule phrase : « L'index est petit : seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement. »

## `proposition.md`

Les parties mises à jour :

- les sections des quatre entrées : « Ce qui change », « Après » et « Raison » ; seule la « Raison » change pour vitesse l. 88 ;
- le paragraphe « Tour 6 de la relecture », ajouté après celui du tour 5 ;
- le tableau des tailles (trois lignes) ;
- dans « Écrans, tables et tests que ces règles demanderont » :
  - l'écart dans « À traiter », avec le `fee_` de sa commission ;
  - la fonction qui écrit une alerte de l'éditeur : la fermeture ne se demande que pour un en-tête qui a son entrée ;
  - la table des alertes : l'écart ajouté à l'exception ;
  - les tests des entrées : trois `fee_`, chacun le sien, et l'en-tête sans entrée passé à « rendu » sans refus ;
  - le test de l'écart ;
  - la concurrence : deux notes du même en-tête, ou une note et un remboursement de PILIQI noté.

## Contrôles relancés

| Contrôle | Résultat |
|---|---|
| `outils/controle.py proposition.json` | AUCUNE ERREUR |
| `outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) |
| Application des 140 entrées au commit 84734c3d | 0 erreur ; plus grand fichier : 39 998 caractères |
| Entrées changées par rapport à `avant-correction-tour6/` | 4 ; vitesse l. 88 dans sa seule raison |
| Chaque « avant », « apres » et « raison » dans `proposition.md` | oui, aucune absence |
| Tableau des tailles de `proposition.md` | 0 écart |
| Formules remplacées absentes des règles et de `proposition.md` | oui : le `fee_` des seules entrées « d'une commission sans passage et d'un paiement illisible », « ces deux derniers lus par la seule fonction », « au plus tard, au rapprochement de la nuit » |

Rien n'est écrit dans le dépôt : `git status` est vide.

## Mots de l'éditeur

Aucune correction du tour 6 ne touche :

- au prix ;
- à la retenue ;
- à ce qui se rend ou non ;
- au cabinet ;
- aux dépôts.

Aucune règle ajoutée ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix.
