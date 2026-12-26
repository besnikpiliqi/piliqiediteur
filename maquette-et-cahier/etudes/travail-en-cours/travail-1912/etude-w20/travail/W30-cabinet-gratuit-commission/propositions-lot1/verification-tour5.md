# W30 · lot 1 · vérification indépendante du tour 5

Rôle : vérifier les cinq corrections du tour 5, refaire les contrôles mécaniques par des scripts à moi, puis chercher les défauts nouveaux sous deux angles : les mots de l'éditeur, puis le droit, Stripe, la base et l'isolation. Rien n'est corrigé ici.

Ce qui a été lu :
- le dépôt au commit 84734c3d, dont l'arbre est propre (`git status` vide avant et après) ;
- `proposition.json` (140 entrées), `proposition.md`, `questions-lot1.md` et `reponses-tour5.md` ;
- la copie `avant-correction-tour5/`, pour comparer ;
- `verification-tour4.md` ;
- `decision-editeur-23-12-gratuit-et-commission.md` (début, puis toutes les sections à partir de « Réponse de l'éditeur (23/12) : tout est gratuit pour le cabinet… ») et `decisions-de-claude.md` (Q2 à Q5) ;
- la documentation officielle de Stripe : la page « The Application Fee object », ouverte et lue (requête générique, sans nom du projet). Une recherche limitée à docs.stripe.com et support.stripe.com a aussi rendu un résumé des pages de Connect sur les paiements directs, pages que je n'ai pas ouvertes. Ce qui en vient est signalé comme tel.

Les numéros de ligne cités sont ceux des fichiers **après** application des entrées.
- « Commission l. n » renvoie à `commission-paiement-en-ligne.md` : l. 21 « Naissance », l. 24 « Arrondi et trop retenu », l. 29 « Tables de la commission », l. 30 « Tables du trop retenu », l. 31 « Base des tables », l. 33 « Rapprochement de chaque nuit », l. 34 « Lectures hors portée », l. 37 « Tests ».
- « Admin » renvoie à `administration-de-l-editeur.md`, « tables » à `tables-de-la-base.md`, « vitesse » à `vitesse-et-tables-de-totaux.md`.

**Verdict : aucun défaut bloquant.**
- Les cinq défauts du tour 5 sont corrigés, chacun comme le demandait sa correction. Le refus du tour 4 sur le `fee_` est levé par l'option (a), qui ne touche à aucune règle d'argent.
- Cinq points non bloquants restent (T5-1 à T5-5). Aucun ne fait lire une autre société, ne contient d'erreur de droit ni ne crée de double remboursement :
  - T5-1 : le principe du tour 5 (montrer le `fee_` pour retrouver la commission chez Stripe) n'est pas étendu à l'entrée d'un écart ;
  - T5-2 : la fonction qui ferme l'entrée « refuse toute autre fermeture », mais aucune règle ne dit que la fermeture ne se demande que pour un en-tête qui a une entrée ;
  - T5-3 : l'ordre des verrous écrit au tour 5 n'a pas de test du groupe `concurrence` ;
  - T5-4 : commission l. 29 liste les index lus par la fonction de « Naissance » sans le troisième ;
  - T5-5 : la raison de vitesse l. 88 justifie la petite taille de l'index par une phrase fausse pour le cas visé. La règle elle-même est juste.

**Marges restantes** (len() du texte, sous 40 000) :

| Fichier | Taille | Marge |
|---|---|---|
| `commission-paiement-en-ligne.md` | 39 954 | 46 |
| `administration-de-l-editeur.md` | 39 849 | 151 |
| `vitesse-et-tables-de-totaux.md` | 39 817 | 183 |
| `tables-de-la-base.md` | 39 154 | 846 |

## 1. Contrôles mécaniques (scripts à moi)

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t5/`. Chacun est écrit pour ce tour, sauf `marques_t4.py`, copie du compteur de ma vérification du tour 4 :
- `appliquer.py` applique les entrées à `git show HEAD:<fichier>`. Il écrit l'état final dans `final/`, et celui d'avant le tour 5 dans `avant/`. `full/` est l'arbre complet du commit (CLAUDE.md et `.claude`), avec `final/` par-dessus ;
- `comparer.py` compare les entrées d'avant et d'après le tour 5 ;
- `diffmots.py` compare mot à mot les lignes finales d'avant et d'après le tour 5 ;
- `balayer.py` contrôle :
  - les clés, les sortes, les doublons, les retraits et puces ;
  - les tailles et le tableau des tailles ;
  - la présence de chaque « avant », « apres » et « raison » dans `proposition.md` ;
  - l'absence d'adresse e-mail et d'identifiant de modèle ;
  - les questions citées et les « Tour 5 » des raisons ;
- `formules.py` cherche, dans l'arbre final complet, les formules que le tour 5 remplace ;
- `marques.py` compare les marques entrée par entrée, et `marques_t4.py` refait le total.

| Contrôle | Résultat |
|---|---|
| Application des 140 entrées au commit 84734c3d ; chaque « avant » égal, mot pour mot, à la ligne du dépôt à son numéro | 0 erreur, pour l'état final comme pour la copie d'avant le tour 5 |
| Clés de chaque entrée ; doublon (fichier, ligne) ; « fin » ou « nouveau » avec un « avant » non vide ; fichier nouveau qui existe déjà ou sans `paths` en tête ; « fin » dans `lois-a-relire.md` | 0 |
| Ligne vidée ou ligne vide remplie ; retrait ou puce changés ; « apres » égal à « avant » ; raison vide | 0 |
| Saut de ligne dans un « apres » | 2, tous deux voulus : CLAUDE.md l. 84 et l. 90, qui ajoutent chacune une ligne du tableau |
| Sortes d'entrées | 137 numérotées, 2 « nouveau », 1 « fin », sur 30 fichiers |
| Entrées changées par le tour 5 | 4, aucune ajoutée ni retirée : admin l. 91, le fichier nouveau de la commission (l. 30 et 34), tables l. 147 et vitesse l. 88. `diff -rq` des deux arbres ne montre que ces quatre fichiers. C'est ce que disent `reponses-tour5.md` et `proposition.md`. |
| « Tour 5 » dans les raisons | présent dans chacune des 4 raisons changées, absent des 136 autres |
| Mots changés (`diffmots.py`) | Commission l. 30 : « l'en-tête. » devient « l'en-tête, hors la fin de son entrée de « À traiter » à « rendu ». ». Commission l. 34 : « , jamais un identifiant de Stripe » retiré. Admin l. 91 : les 13 changements que décrit `reponses-tour5.md`. Tables l. 147 : la condition et ses tests ajoutés. Vitesse l. 88 : l'index partiel ajouté avant la marque. Rien d'autre. |
| Taille finale, len() égal à `wc -m` sous `LC_ALL=C.UTF-8` | Les 30 fichiers sont sous 40 000. Le tableau des tailles de `proposition.md` est juste sur ses 30 lignes. Les tailles de `reponses-tour5.md` sont justes. |
| Arbre final complet : formules que le tour 5 remplace | 0. Ni « jamais montrées, uniques », ni « sur le même index », ni l'index (identifiant du compte connecté, `payment_intent`) dans admin l. 91, ni l'écart à une seule « somme retenue », ni « identifiant de Stripe » dans commission l. 34, ni « ne changent que l'en-tête. ». Le seul « se ferme d'elle-même » reste admin l. 51 (une caisse vide), déjà dans le dépôt. |
| Arbre final complet : « neuf fonctions », « trois mois offerts », « Paiement par lien » à 20 € | 0. Le seul « Paiement par lien … 20 € » trouvé est « 0,20 € » (abonnements-formules l. 20). |
| Chaque ligne d'« avant », d'« apres » et de « raison » dans `proposition.md` | 140/140, 0 manquante |
| Restes du tour 4 dans `proposition.md` et `questions-lot1.md` | La partie « Écrans, tables et tests » est à jour : `fee_` des deux entrées, deux sommes de l'écart, trois index, ordre de la fermeture, condition de la fonction. La raison d'admin l. 91 garde la phrase du tour 4 (« sans index nouveau », « ni un `fee_` montré ne permettraient »), mais sa partie « Tour 5 » la remplace en le disant. C'est la forme cumulée des raisons, pas un défaut. `questions-lot1.md` n'en parle pas. |
| Adresse e-mail ou identifiant de modèle (entrées, raisons, `proposition.md`, questions, réponses) | 0 |
| QW30-n cités dans un « apres » ou une raison, comparés à la liste `questions` de l'entrée | 0 écart |
| Codes de l'étude dans les règles finales | QW30-1 à QW30-4 et W30-1 à W30-8 seulement. Q24 et Q25 sont des codes du dépôt. Les « relecture » des règles sont la relecture chez Stripe, pas un renvoi à l'étude. |
| Questions | `questions-lot1.md` est identique à sa copie d'avant le tour 5 |
| Marques | Inchangées entrée par entrée depuis le tour 4 (`marques.py` : aucune entrée dont le compte change). `marques_t4.py` redonne 95, dont la même fausse alerte qu'au tour 4 (« décision des associés », `place-des-documents.md` l. 26), soit 94 marques, avec 58 parts « décision de l'éditeur », 83 « décision de Claude, option recommandée » et 12 « décision de Claude » seule. |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur) | « AUCUNE ERREUR » |
| `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` | « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) » |
| Rien d'écrit dans le dépôt | `git status --short` vide à la fin |

## 2. Les cinq défauts du tour 5

| # | Ligne finale lue | Verdict |
|---|---|---|
| 1 · fin de l'entrée d'un trop retenu dans commission l. 30 et dans l'ordre des verrous | Commission l. 30 finit par : « un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête, hors la fin de son entrée de « À traiter » à « rendu ». ». C'est le texte de la correction. Admin l. 91 place la fermeture « juste après l'en-tête et avant la commission et `commissions_mois` d'un remboursement noté, `commissions_mois` restant verrouillée en dernier ». L'ordre d'un remboursement noté est donc : en-tête, entrée, commission, `commissions_mois`. Il garde l'ordre relatif de commission l. 30 et le « verrouillée en dernier » de commission l. 29. Commission l. 24, `isolation-et-lectures.md` l. 81 et admin l. 31 restaient déjà d'accord. La première moitié de commission l. 30 (« un remboursement noté change… ») ne dit pas « ne change que » : elle ne contredit pas la fermeture. Commission l. 34 perd « , jamais un identifiant de Stripe ». | corrigé |
| 2 · `fee_` des entrées « Aucun passage » et « Paiement illisible » | Admin l. 91 : « jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage et d'un paiement illisible » ; ces deux entrées montrent « chacune avec le `fee_` de la commission de Stripe » ; la référence des alertes est « jamais montrées, hors le `fee_` d'une commission sans passage ou d'un paiement illisible » ; le test « le `fee_` montré dans celles d'une commission sans passage et d'un paiement illisible, chacune le sien, et dans aucune autre » est écrit. Commission l. 34 renvoie à « Administration de l'éditeur » pour le texte de chaque entrée, et ne le contredit plus. Le « jamais un identifiant de Stripe » d'admin l. 46, de commission l. 32, de `isolation-et-lectures.md` l. 81 et de Q4 (`decisions-de-claude.md`) ne vise que l'onglet « Commissions », qui ne change pas. Le `fee_` est un objet du compte de la plateforme, gardé comme référence de l'alerte dans une table de l'éditeur : aucune lecture nouvelle d'une société. | corrigé ; principe non étendu à l'écart (T5-1) |
| 3 · index des commissions possibles | Vitesse l. 88 : « les commissions possibles d'un paiement illisible sur un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul de `commissions_paiement_en_ligne`, lu par la seule fonction de « Naissance » ». Admin l. 91 le nomme, et la condition « `fee_` nul » quitte la liste, l'index la portant. Les tests « la recherche lue sur l'index partiel, où une commission au `fee_` connu n'est jamais » sont écrits. La recherche lit un compte et trois jours : vitesse l. 15 est respectée. Cet index ne commence ni par l'établissement ni par la société. Il entre dans l'exception de tables l. 99 (« l'index d'une tâche qui parcourt toutes les sociétés … (`vitesse-et-tables-de-totaux.md`), lus par leurs seules fonctions »), comme les deux autres index de la fonction de « Naissance ». | corrigé ; commission l. 29 ne le nomme pas (T5-4) ; raison inexacte (T5-5) |
| 4 · deux sommes de l'écart | Admin l. 91 : « la date du paiement et les sommes retenues par PILIQI et par Stripe », avec le test. Les deux sommes sont fixes. Celle de PILIQI l'est par le déclencheur de commission l. 29. Celle de Stripe est le champ `amount` de l'objet `application_fee` (« Amount earned »), que ses remboursements ne changent pas, puisqu'ils vont dans `amount_refunded`. L'entrée garde donc « ce qui n'y change plus ». | corrigé |
| 5 · ce que vérifie la fonction qui ferme | Tables l. 147 : « et seulement l'alerte de cette nature dont la référence est l'uuid d'un en-tête de la société du contexte, lu par elle dans la transaction, sous son verrou, à l'état « rendu », et refusant toute autre fermeture, refus testé pour l'en-tête d'une autre société et pour un en-tête qui n'est pas « rendu » ». Le cas du défaut ne passe plus. L'uuid d'une alerte de B, venu du navigateur dans le contexte de A, désigne un en-tête que la politique de A ne laisse pas lire, et la fonction refuse. La politique `FOR SELECT` et `FOR UPDATE` (`WITH CHECK (false)`) du rôle des migrations sur `trop_retenus_commissions` suit tables l. 141, et la fiche la nommera (tables l. 123). | corrigé ; cas de l'en-tête sans entrée non dit (T5-2) |

## 3. Défauts nouveaux ou restants (tous non bloquants)

**T5-1 · L'entrée d'un écart ne montre pas le `fee_`, alors que le tour 5 le montre pour retrouver la commission chez Stripe (admin l. 91).**
- La raison du tour 5 (admin l. 91) montre le `fee_` « pour que l'éditeur retrouve sur le compte de sa plateforme la commission qu'il vérifie ou rend ». `proposition.md` en fait le « seul identifiant de Stripe d'une entrée ».
- L'auteur a fait exactement ce que demandait ma vérification du tour 4, qui voulait le `fee_` dans ces deux entrées et « jamais celui d'un autre cas ». T5-1 va plus loin que cette correction : s'il est retenu, il remplace ce test pour l'écart.
- L'écart est justement le cas à vérifier chez Stripe : la somme de PILIQI et celle de Stripe diffèrent (commission l. 33). Son `fee_` est connu, car le rapprochement complète `ch_` et `fee_` avant de comparer, et c'est déjà la référence de son alerte (« `fr_` ou `fee_` »).
- La suite qui échoue :
  1. PILIQI a 0,22 €, Stripe a retenu 0,24 € ;
  2. la facture du mois compare chaque taux à « ce que Stripe a retenu sur ses lignes », lu sur la somme fixe de PILIQI ;
  3. l'éditeur veut voir cette commission chez Stripe : ses remboursements, ou la rendre en partie. L'entrée lui donne la société, la référence PILIQI, la date et les deux sommes. L'onglet « Commissions » ne montre aucun identifiant de Stripe ;
  4. le tableau de bord du compte de la plateforme montre ce jour-là des dizaines de commissions de 0,24 €. D'après le résumé de recherche (page non ouverte), elles se voient dans sa section « Collected fees ». Un remboursement par l'API se désigne par l'identifiant de la commission (`/v1/application_fees/{id}/refunds`, commission l. 24). L'éditeur ne peut pas la désigner.
- Rien de ce que l'éditeur fait d'un écart n'est écrit : seul « Marquer traitée » l'est. C'est un point d'argent hors du tour 5. S'il fallait une règle, elle se soumettrait à l'éditeur.
- Correction, au choix :
  - (a) dans admin l. 91, ajouter l'écart aux deux exceptions : « hors le `fee_` des entrées d'une commission sans passage, d'un paiement illisible et d'un écart » et « jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart ». Écrire aussi « celle d'un écart, … son `fee_`, la date du paiement et les sommes… », et étendre le test « chacune le sien ». Coût : environ +48 caractères (marge 151). Aucune lecture nouvelle, puisque la référence de l'alerte est déjà ce `fee_` ;
  - (b) dire dans la raison pourquoi l'éditeur n'a jamais à retrouver chez Stripe la commission d'un écart.

**T5-2 · La fonction qui ferme l'entrée « refuse toute autre fermeture », sans qu'une règle dise que la fermeture ne se demande que pour un en-tête qui a une entrée (tables l. 147).**
- `reponses-tour5.md` le dit : la plupart des en-têtes passent de « à rendre » à « rendu » sans avoir jamais eu d'entrée. Commission l. 30 laisse l'uuid de l'entrée nul sans elle.
- Tables l. 147 dit que la fonction ferme l'alerte « dans la transaction qui fait passer son en-tête à « rendu » » et « refus[e] toute autre fermeture ». Admin l. 91 ne parle que de « l'entrée d'un trop retenu », sans dire de ne pas appeler la fonction quand il n'y en a pas.
- La suite qui échoue, si le code appelle la fonction à chaque passage à « rendu » :
  1. elle ne trouve aucune alerte de cette référence et refuse, par une exception ;
  2. la transaction qui note un remboursement de PILIQI s'annule ;
  3. la relecture suivante note ce `fr_` de nouveau, et échoue de même ;
  4. l'en-tête reste « à rendre » alors que Stripe a tout rendu, et la page « Abonnement » dit toujours « [x] € … vous seront rendus » ;
  5. il n'y a pas de double remboursement, puisque la relecture échoue avant la tentative.
- Les tests ordinaires du trop retenu (commission l. 37) feraient échouer la CI : c'est une précision, pas un défaut bloquant.
- Correction, dans tables l. 147 (marge 846). Elle vise la seule fermeture, car c'est la même fonction qui crée l'entrée, pour un en-tête qui n'en a pas encore : « ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé » (+139 caractères, `tables-de-la-base.md` passe à 39 293).

**T5-3 · L'ordre des verrous de la fermeture, écrit au tour 5, n'a pas de test du groupe `concurrence`.**
- CLAUDE.md (protocole, point 3) demande des tests de concurrence (groupe `concurrence`) pour chaque cas du lot.
- Commission l. 37 teste deux tentatives du même trop retenu, `application_fee.refunded` pendant une tentative, et deux « Marquer traitée » de la même entrée. Elle ne teste ni deux notes du même en-tête approuvées en même temps (virement et part rendue hors de PILIQI, chacune par deux opérateurs), ni une note et un remboursement de PILIQI noté ensemble. C'est pourtant ce que règle l'ordre « en-tête, entrée, commission, `commissions_mois` ».
- J'ai relu en entier admin l. 33 (gestes à deux personnes), commission l. 37 et `demandes-repetees.md` l. 31. Aucune règle n'interdit deux procédures en cours sur le même en-tête : admin l. 33 dit seulement que l'action « relit tout et refait chacun de ses contrôles à l'approbation ». Aucun test équivalent n'existe. Les tests « sommes rendues au-delà du trop retenu refusées » et « la note refusée sur un en-tête qui n'est pas « à traiter » » ne sont pas en concurrence.
- La suite qui échoue :
  1. un en-tête a un reste de 0,31 €. Deux paires d'opérateurs approuvent à la même seconde une note de virement de 0,31 € et une note de part rendue de 0,31 € ;
  2. un code qui lit le reste avant de verrouiller l'en-tête, ou qui ferme l'alerte avant lui, passe la CI ;
  3. seule la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu » arrête la seconde note, et rien ne prouve que l'entrée se ferme une seule fois, sans interblocage.
- Correction, dans tables l. 147 (marge 846 ; commission l. 37 n'a pas la place) : « ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, ou une note et un remboursement de PILIQI noté, ferment son entrée une seule fois, sans interblocage, la note qui dépasse le reste refusée » (+233 caractères). Avec T5-2, le fichier `tables-de-la-base.md` passe à 39 526.

**T5-4 · Commission l. 29 liste les index lus par la fonction de « Naissance » sans le troisième.**
- Commission l. 29 dit : « (identifiant du compte connecté, payment_intent) et, partiel, (identifiant du compte connecté, `fee_`), ces deux derniers lus par la seule fonction de « Naissance » ». L'index partiel (compte connecté, date) n'est écrit que dans vitesse l. 88 et admin l. 91.
- `reponses-tour5.md` dit que commission l. 21 « renvoie déjà à « Vitesse et tables de totaux » ». Or ce renvoi porte sur « sans aucun appel à Stripe », pas sur la fonction ni sur ses index.
- Tables l. 99 veut que chaque index de cette sorte soit « nommé par la fiche », et commission l. 29 est ce dont la fiche partira.
- Le risque est faible :
  - CLAUDE.md range les index de chaque module dans `vitesse-et-tables-de-totaux.md` ;
  - le test « la recherche lue sur l'index partiel » ferait échouer la CI d'une fiche qui l'oublierait.
- Correction : dans commission l. 29, « ces deux derniers et celui de « Vitesse et tables de totaux » lus par la seule fonction de « Naissance » » (+44 caractères, le fichier passe à 39 998, il reste 2 caractères de marge). Ou bien laisser la ligne telle quelle, la raison disant que l'index vit dans `vitesse-et-tables-de-totaux.md`.

**T5-5 · La raison de vitesse l. 88 et `reponses-tour5.md` justifient la taille de l'index par une phrase fausse pour le cas visé.**
- La raison dit l'index « petit puisque le `fee_` s'écrit à la notification de Stripe ou, au plus tard, au rapprochement de la nuit ». `reponses-tour5.md` (défaut 3) dit de même.
- Or la commission de PILIQI d'un paiement illisible ne reçoit jamais son `fee_`. La notification ne lit plus le paiement d'un compte déconnecté (commission l. 21), et le rapprochement non plus : « rien ne naît ni ne se complète » (commission l. 33). Ces commissions restent dans l'index pour toujours, et ce sont justement celles que la recherche doit trouver.
- La règle reste juste. Ces lignes sont rares : seules celles dont le compte s'est déconnecté entre la session et la notification. De plus, la recherche est bornée par compte et par date.
- Correction, dans la raison seule (elle ne va pas dans le dépôt) : « petit puisque seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement ».

## 4. Stripe, base et isolation

- **Stripe.** Seule la page « The Application Fee object » a été ouverte et lue :
  - l'objet `application_fee` a un identifiant `fee_…`, et ses remboursements (`refunds`) des identifiants `fr_…` ;
  - `amount` est la somme gagnée (« Amount earned »). Les remboursements vont dans `amount_refunded`, et `amount` ne change pas : la « somme retenue par Stripe » de l'entrée d'un écart est donc fixe (défaut 4).

  Ce qui suit vient du résumé d'une recherche limitée à docs.stripe.com et support.stripe.com, pages non ouvertes :
  - pour un paiement direct, les commissions se voient dans la section « Collected fees » du tableau de bord ;
  - l'API Application Fees les liste, les lit et les rembourse, sur leur identifiant.

  Je n'affirme rien sur un remboursement depuis le tableau de bord, que ces sources n'établissent pas.
- **Base.**
  - La fonction de l'alerte lit et verrouille maintenant `trop_retenus_commissions`. Elle doit avoir ses politiques `FOR SELECT` et `FOR UPDATE` (`WITH CHECK (false)`) du rôle des migrations, limitées à la société du contexte (tables l. 141), et la fiche les nommera (tables l. 123).
  - Le verrou de l'en-tête est déjà tenu par la transaction : il ne fait rien attendre.
  - Aucun interblocage n'apparaît. Tout chemin vers l'alerte tient d'abord l'en-tête, « Marquer traitée » ne verrouille que l'alerte et s'y refuse, et une alerte d'écart ou de remboursement fait hors de PILIQI est une autre ligne. Le test manque (T5-3).
- **Isolation.**
  - Aucune lecture nouvelle d'une société. Le `fee_` montré est la référence de l'alerte, dans une table de l'éditeur, et un objet du compte de sa plateforme.
  - La fonction qui ferme ne lit qu'un en-tête de la société du contexte.
  - L'index partiel est lu par la seule fonction de « Naissance », qui ne rend que des uuid.
- **Droit.** Aucune correction du tour 5 ne touche à la TVA, aux mentions, à l'exigibilité ni aux sources citées.

## 5. Mots de l'éditeur

- **« tous ces comission doit etre afficher dans l'escpace editeur ».** L'onglet « Commissions » ne change pas. Les entrées de « À traiter » montrent maintenant le `fee_` des deux cas sans commission de PILIQI, et les deux sommes de l'écart. Cela va dans le sens de l'éditeur, comme irait T5-1.
- **« c 'est 0.20€ht pour tout le monde ».** Le sens retenu dans le fichier de décision est qu'un paiement par lien Stripe du cabinet porte aussi la commission. Aucune correction du tour 5 ne touche au prix, à la retenue, au plafond, à la TVA, à ce qui se rend ni au cabinet.
- **Cabinet et dépôts.** Ni « pour le comptable tout est gratuit », ni « tout est gratuit sans limite », ni « le comptable peut mettre toujours », ni « le client peux pas mettre trop de document si la limite atteint » ne sont touchés. Aucune entrée de `place-des-documents.md`, `cabinets.md` ou `abonnements*.md` n'a changé au tour 5.
- **Forme.** Aucune règle changée ne cite l'éditeur, ne date une décision, ne garde d'historique ni n'écrit un prix que l'éditeur n'a pas donné. Aucune marque ne change, et les textes ajoutés se rangent sous la marque déjà présente sur leur ligne.
