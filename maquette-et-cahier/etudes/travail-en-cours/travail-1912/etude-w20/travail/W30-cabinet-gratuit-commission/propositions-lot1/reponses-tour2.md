# W30 · lot 1 · réponses au tour 2 de la relecture

Les neuf défauts du tour 2 sont traités ; aucun n'est jugé faux. La copie d'avant est dans `avant-correction-tour2/` (`proposition.json`, `proposition.md`, `questions-lot1.md`). Après correction : 138 entrées (une de plus : `place-des-documents.md` l. 17), et `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR ». Le plan et sa couverture ne changent pas : `outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ». `proposition.md` suit le fichier exact : chaque « avant », « après » et « raison » de `proposition.json` s'y lit mot pour mot, la copie des questions égale `questions-lot1.md`, et les tailles, les marques et les listes « QW30-n est appliquée » sont recomptées.

Les numéros de ligne de `commission-paiement-en-ligne.md` sont ceux du fichier nouveau (l. 21 « Naissance » à l. 38 « Écrans »).

## Défaut 1 · Virement noté et vérification de la nuit (commission l. 24, 29, 30)

**Choix : le virement n'écrit plus `commissions_mois`.** Cette table ne compte, pour le rendu, que ce qui touche ses commissions : les remboursements de PILIQI notés chez Stripe. Un virement, ou une part rendue hors de PILIQI, ne vise aucune commission. L'écrire dans `commissions_mois` aurait obligé la vérification de la nuit à relire les mouvements du trop retenu par mois de facture, une seconde source pour une même colonne.

- l. 29 : la colonne devient « somme rendue chez Stripe » ; la table est « tenue dans la transaction de chaque commission et de chaque remboursement de PILIQI noté, jamais par un virement ni par une part rendue hors de PILIQI », et « recomptée chaque nuit contre les seules commissions de son mois ».
- l. 30 : « rendu par virement » devient « rendu par l'éditeur (virement ou part rendue hors de PILIQI, notés par deux opérateurs) » ; « un remboursement noté change […] l'en-tête, la commission et `commissions_mois` […] ; un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête ».
- l. 24 : la note de l'éditeur « n'écrit que `trop_retenus_commissions` et `trop_retenus_mouvements`, jamais une commission ni `commissions_mois` ».
- Même correction dans `isolation-et-lectures.md` l. 81 (« n'écrit que ses tables du trop retenu, jamais `commissions_mois` ») et dans « Tables et base » de `proposition.md`.
- Test (l. 37) : « virement noté par deux opérateurs […], puis vérification de la nuit sans écart de `commissions_mois` ».

## Défaut 2 · Remise d'une hausse du taux comparée taux par taux (commission l. 22, 23, 24 ; QW30-3)

**Choix : la comparaison se fait taux par taux.** Chaque taux se compare à ce que Stripe a retenu sur ses seules lignes ; le trop retenu d'un taux ne couvre jamais le manque d'un autre.

- l. 23 : la remise ramène « le TTC de ce taux à ce total retenu ou en dessous » ; « le TTC d'aucun taux ne dépasse ce que Stripe a retenu sur ses lignes ».
- l. 22 : la remise porte « sur ce seul taux ».
- l. 24 : « le trop retenu de la facture est la somme, taux par taux, de ce que Stripe a retenu sur les lignes de ce taux moins le TTC de ce taux, jamais négative ».
- Le test à deux taux (l. 37), calculé à la main, prend 100 paiements à 8,5 % retenus 0,22 € (22,00 € retenus, 21,70 € facturés, 0,30 € de trop) et 100 paiements à 21 % retenus 0,24 € (24,00 € retenus, 24,20 € facturés).
  - Taux par taux : remise de 0,17 € HT sur le taux de 21 %, base 19,83 €, TVA 4,16 €, TTC 23,99 €, et 0,30 + 0,01 = 0,31 € rendus.
  - Comparer toute la facture ne donnerait aucune remise et 0,10 € rendus.
- QW30-3 : l'option a dit la comparaison taux par taux, avec cet exemple ; une option d) décrit la compensation entre taux et ce qu'elle cache.

## Défaut 3 · Entrée de « À traiter » d'une commission sans passage (commission l. 31, 33, 34, 37)

- l. 33 : la référence est inconnue quand aucun passage ne se trouve, ou quand le paiement ou sa session ne se lit plus sur le compte connecté (compte déconnecté). Rien ne naît ni ne se complète. Le cas entre une seule fois dans « À traiter » : l'entrée est unique par son `fee_`, qu'elle garde sans le montrer.
- Cette entrée dit la date du paiement, la somme retenue et la société (uuid, SIREN). La société lui est rendue par une fonction nommée, « la seule fonction de la base `SECURITY DEFINER` du compte connecté ». Cette fonction cherche sur l'unicité de l'identifiant d'un compte encore connecté de `comptes_paiement_en_ligne` et ne rend que l'uuid de sa société, à une condition : la ligne de ce compte est née avant le paiement (son `created_at`). Sinon l'entrée dit « compte inconnu ».
- La condition sur le `created_at` vient d'un cas précis : un compte déconnecté d'une société puis connecté à une autre ne doit jamais nommer la seconde pour un paiement de la première. `tables-de-la-base.md` l. 78 donne déjà à chaque table un `created_at` en UTC, `NOT NULL`. Aucune colonne ne s'ajoute donc, et `vitesse-et-tables-de-totaux.md` (39 516 caractères) n'est pas touché.
- l. 31 et l. 34 nomment la fonction. `isolation-et-lectures.md` l. 81 l'ajoute aux lectures hors portée. l. 34 dit que l'entrée ne montre jamais un identifiant de Stripe.
- Tests (l. 37) :
  - une entrée unique, même lue deux nuits de suite ;
  - la société quand la ligne de son compte est née avant le paiement ;
  - « compte inconnu » pour un compte inconnu ou connecté depuis à une autre société ;
  - un paiement illisible d'un compte déconnecté, qui entre dans « À traiter » sans rien créer ni compléter ;
  - la fonction et sa politique.

## Défaut 4 · Pas de « prochain essai » de la notification (commission l. 21)

**Choix : seul le rapprochement de la nuit reprend le paiement.** Une notification `application_fee.*` reçoit toujours sa réponse 2xx, et Stripe ne renvoie pas une notification qui l'a reçue : un « prochain essai » n'arrive donc jamais. Une notification qui ne trouve pas sa commission, ou ne peut plus lire le paiement :

- reçoit sa réponse 2xx (l. 21 le dit désormais), ne crée rien et n'a jamais de nouvel essai ;
- ne se garde dans le journal d'aucune société ;
- ne fait qu'une ligne aux journaux du système.

Le rapprochement de la nuit relit chaque commission de Stripe créée depuis son dernier passage, avec une marge. Il complète la commission née depuis, ou la fait naître sur son passage, ou envoie le cas dans « À traiter ». Seul le rapprochement dit une référence inconnue (défaut 3).

Même correction dans :

- `abonnements.md` l. 93 : « sans commission trouvée, elle ne fait rien de plus, sans nouvel essai, et le rapprochement de la nuit reprend ce paiement » ;
- `emails-audit-fichiers.md` l. 46 : elle ne se garde pas dans le journal d'une société ;
- le test (l. 37) : `application_fee.created` avant la session ;
- `proposition.md`.

## Défaut 5 · Remboursement fait hors de PILIQI (commission l. 24, 30, 33, 37, 38)

**Choix : chaque remboursement de PILIQI porte une marque, et un remboursement sans elle ne se note jamais.**

- **La marque.** Chaque remboursement de PILIQI porte, dans ses métadonnées chez Stripe (`metadata`), l'uuid de l'en-tête du trop retenu et le rang de sa tentative. Ce paramètre existe sur la création d'un remboursement de commission, comme le dit la documentation officielle de Stripe (« Create an application fee refund » : `amount`, au plus ce qui reste à rembourser, et `metadata`).
- **Le `fr_` de PILIQI.** Il porte cet uuid et se note une seule fois. C'est le cas d'une réponse perdue, vue à la relecture, par `application_fee.refunded` ou au rapprochement.
- **Le `fr_` fait hors de PILIQI.** Il ne porte pas cet uuid. Où qu'il se voie :
  - il ne change ni la commission, ni `commissions_mois`, ni les sommes de l'en-tête ;
  - il entre une seule fois dans « À traiter » : l'entrée est unique par son `fr_`, qu'elle garde sans le montrer.
- **L'arrêt des tentatives.** Quand la commission est sur une facture dont un reste est dû, l'en-tête passe à « à traiter » dès que ce `fr_` est vu. Son reste entre dans la file, et aucune tentative ne repart.
  - Un `fr_` fait avant l'émission se voit au plus tard à la relecture qui précède la première tentative, car elle lit chaque commission de la facture. Aucune donnée de plus n'est donc gardée pour la tâche de l'émission.
  - Un `fr_` déjà mis dans « À traiter » avant l'émission n'est jamais noté par cette relecture : il ne porte pas l'uuid de l'en-tête, et son entrée existe déjà.
- **La clôture par deux opérateurs.** Ils soldent l'en-tête en notant un virement, ou la part que ce remboursement a déjà rendue. Cette part est une nouvelle sorte de mouvement, sans commission ni `fr_`.
- **Chaque tentative** rembourse au plus le plus petit de deux montants : le reste de l'en-tête, et ce que Stripe peut encore rendre sur les commissions de la facture.

Le même texte va dans :

- `abonnements.md` l. 85 ;
- `administration-de-l-editeur.md` l. 30, 46 et 91 ;
- `isolation-et-lectures.md` l. 81 ;
- `demandes-repetees.md` l. 31 (« chaque remboursement que PILIQI a fait chez Stripe, reconnu à l'uuid de l'en-tête du trop retenu dans ses métadonnées, se note une seule fois […], un remboursement fait hors de PILIQI ne se notant jamais ») ;
- `emails-audit-fichiers.md` l. 49 ;
- la ligne de fin de `nouveau-piliqi.md` ;
- W30-1 de `lois-a-relire-suite.md` (« remboursement d'une commission et ses métadonnées ») ;
- QW30-1.

Tests (l. 37) :

- un `fr_` fait hors de PILIQI avant la facture, après elle et sur une commission sans trop retenu, vu par la relecture, par la notification et par le rapprochement ;
- l'en-tête passé à « à traiter », puis la part notée par deux opérateurs ;
- la limite de chaque tentative ;
- un virement ou une part rendue hors de PILIQI qui portent un `fr_`, refusés.

## Défaut 6 · Ligne d'envoi gardée dix ans (conservation l. 41 ; place l. 13, 17, 26 ; isolation-cabinets l. 58)

**Conservation l. 41.** L'exception passe en fin de phrase, après « avec le fichier accepté qui n'a rejoint aucune pièce […], sa place rendue ». Elle ne vise que la pièce jointe acceptée qu'un compte de la société a mise dans un échange du dossier de son cabinet : un envoi abandonné part toujours au bout de 30 jours. La ligne gardée :

- seule compte la pièce jointe dans la place de la société ;
- s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société ;
- rend sa place en s'effaçant, sans rien lire chez le cabinet.

**Place l. 17 : entrée nouvelle.** La liste fermée des baisses de la place nomme cet effacement. La marque de la ligne reste. La part nouvelle porte la sienne : « ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée, QW30-2 ».

**« autant que » remplacé par « dix ans après son écriture ».** Le changement porte sur `place-des-documents.md` l. 13 et `isolation-cabinets.md` l. 58, et sur les raisons de `conservation-et-effacements.md` l. 41 et `isolation-cabinets.md` l. 58. `vitesse-et-tables-de-totaux.md` l. 97 ne disait pas « autant » ; sa somme de la nuit reste juste, et il n'est pas touché.

**Place l. 26 : tests.** Deux s'ajoutent :

- la ligne gardée : au-delà des 30 jours, puis effacée dix ans après son écriture, place rendue, rien lu chez le cabinet ;
- les limites de chaque envoi, pour le comptable comme pour la société, place libre ou pleine : un fichier de 10 Mo accepté et un d'un octet de plus refusé, dix fichiers acceptés et onze refusés.

L'entrée vise maintenant QW30-2 et QW30-4.

## Défaut 7 · Pièce jointe d'un échange « Paie » (place l. 13, 14, 26 ; isolation-cabinets l. 58)

**Choix : elle compte.** Ce qui compte se fixe à la réception, d'après le geste (`place-des-documents.md` l. 15), jamais d'après une marque « Paie » posée ensuite. Un échange peut passer en « Paie » après l'envoi. Une exception ferait de « Concerne la paie » un moyen de déposer sans limite, place pleine : c'est ce que QW30-2, option a, veut éviter.

- l. 13 et `isolation-cabinets.md` l. 58 : « « Paie » compris ».
- l. 14 : « paie » devient « pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe d'un échange « Paie », qui compte ».
- Tests (l. 26) :
  - la pièce jointe du propriétaire dans un échange « Paie », comptée et refusée place pleine ;
  - un échange passé en « Paie » après l'envoi, sa place inchangée.
- QW30-2, option a, le dit.

## Défaut 8 · Conséquence à la fin du lien (QW30-2)

L'avantage « rien ne change à la fin du lien » est retiré de l'option a. À sa place, la conséquence : les pièces jointes de la société restent chez le cabinet, et la copie de la fin du lien (`echanges-cabinet-client.md` l. 29) ne prend que celles du cabinet. La société paie donc, jusqu'à dix ans après chaque envoi, la place de fichiers qu'elle ne lit plus.

Cette copie se tranche au lot 2. Le point s'ajoute à « Ce qui attend le lot 2 » de `proposition.md`. Il est retiré de même de la raison de `isolation-cabinets.md` l. 58.

## Défaut 9 · Marques partagées (abonnements l. 82 ; place l. 21)

- `abonnements.md` l. 82 : « (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ».
- `place-des-documents.md` l. 21 : « (dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ». L'expert-comptable déclaré et les textes des alertes restent des décisions de Claude.
- Les deux raisons le disent. Celle de `abonnements.md` l. 82 ne dit plus « Marque existante gardée ».
- Le tableau des marques de `proposition.md` gagne ces deux lignes et celle de la l. 17 :
  - 93 marques ;
  - 58 parts « décision de l'éditeur » ;
  - 81 parts « décision de Claude, option recommandée » ;
  - 12 parts « décision de Claude » seule.

## Tailles après correction

Tous les fichiers restent sous 40 000 caractères :

| Fichier | Caractères |
|---|---|
| `commission-paiement-en-ligne.md` | 38 796 |
| `abonnements.md` | 38 202 |
| `administration-de-l-editeur.md` | 35 082 |
| `place-des-documents.md` | 25 370 |
| `isolation-et-lectures.md` | 29 347 |
| `isolation-cabinets.md` | 30 488 |
| `vitesse-et-tables-de-totaux.md` | 39 516, inchangé |
