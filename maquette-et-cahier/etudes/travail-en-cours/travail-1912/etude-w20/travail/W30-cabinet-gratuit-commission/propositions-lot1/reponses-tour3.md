# Réponses au tour 3 de la relecture du lot 1

Les neuf défauts sont fondés : aucun n'est jugé faux. Chacun est corrigé dans `proposition.json`, `proposition.md` et, pour le défaut 3, dans `questions-lot1.md`. Les fichiers d'avant la correction sont dans `avant-correction-tour3/`. `outils/controle.py` répond « AUCUNE ERREUR » (140 entrées).

Chaque fichier de règles reste sous 40 000 caractères. Après le tour 3 :

- `commission-paiement-en-ligne.md` : 39 890 ;
- `integrations-et-paiement-en-ligne.md` : 38 875 ;
- `tables-de-la-base.md` : 38 739 ;
- `administration-de-l-editeur.md` : 36 771.

Pour garder le fichier de la commission sous la limite, ce que dit chaque entrée de « À traiter » de la commission, son unicité et sa fin vont dans `administration-de-l-editeur.md` l. 91. Cette ligne garde déjà la file « À traiter ». Le fichier de la commission y renvoie (l. 24, l. 34).

## Défaut 1 : la date de création de la ligne du compte

La condition « la ligne de ce compte est née avant le paiement » tombe dans la suite B, A, B. La société B connecte un compte, le débranche, la société A le connecte, reçoit le paiement et le débranche, puis B reconnecte le compte sur sa ligne. La ligne de B est née avant le paiement : la commission de A serait alors donnée à B.

Correction : la fonction du compte connecté ne rend la société que si le compte n'est pas « à confirmer » et que **sa dernière confirmation précède le paiement**. Seule une reconnexion confirmée renouvelle cette confirmation, et la date de création de la ligne ne compte jamais. La confirmation est déjà gardée avec son instant (`integrations-et-paiement-en-ligne.md` l. 25-26), et une reconnexion repasse par « à confirmer » puis par sa confirmation.

Dans la suite B, A, B, la reconnexion de B se confirme après le paiement de A : la fonction répond « compte inconnu ». Une reconnexion abandonnée rend l'état d'avant sans toucher à l'instant de la confirmation.

Une société qui reconnecte son propre compte après le paiement reçoit aussi « compte inconnu ». Ce cas est sûr : l'entrée ne nomme personne à tort, et l'éditeur la traite par le paiement que l'entrée désigne.

Les endroits corrigés :

- `commission-paiement-en-ligne.md` l. 33 et l. 37, avec le test de la suite B, A, B et du compte « à confirmer » ;
- `isolation-et-lectures.md` l. 81 ;
- la raison de l'entrée de la commission ;
- les parties « Tables et base » et « Tests » de `proposition.md`.

## Défaut 2 : le paiement illisible

L'entrée dit son cas. Il y en a deux :

- « Aucun passage » ;
- « Paiement illisible, compte déconnecté : une commission de ce paiement peut déjà être née et facturée ; vérifiez-le avant tout remboursement. »

Le texte exact est dans `administration-de-l-editeur.md` l. 91. La règle du rapprochement le nomme (`commission-paiement-en-ligne.md` l. 33), et le test de chaque texte est dans l. 37.

Les autres endroits qui nomment le cas du paiement illisible :

- `administration-de-l-editeur.md` l. 46 ;
- `isolation-et-lectures.md` l. 81 ;
- la ligne des écrans en attente de `nouveau-piliqi.md` ;
- la règle « Écrans » de la commission.

## Défaut 3 : un `fr_` fait hors de PILIQI pendant une tentative

J'ai retenu la première voie : l'en-tête ne passe à « à traiter » qu'une fois finie la tentative en cours. La tentative est finie quand son résultat est noté ou, au bout d'une heure, quand une relecture est faite. Cette relecture note chaque `fr_` de PILIQI sans rien rembourser.

La règle vaut pour les trois chemins vers « à traiter » :

- un `fr_` fait hors de PILIQI ;
- trente jours d'échec ;
- la déconnexion du compte.

Elle est écrite dans `commission-paiement-en-ligne.md` l. 24. Une contrainte de l'en-tête la garde en base : « à traiter » seulement avec son entrée et sans tentative en cours (l. 30). La note des deux opérateurs ne vise qu'un en-tête « à traiter » : elle ne peut donc jamais se poser pendant une tentative.

La relecture se fait sur le compte de la plateforme (l. 24), car un remboursement de commission est une opération de la plateforme.

Les tests ajoutés (l. 37) :

- le `fr_` fait pendant une tentative à réponse perdue ;
- la note refusée sur un en-tête qui n'est pas « à traiter » ;
- la contrainte « à traiter » avec une tentative en cours.

La question QW30-1 (option a) le dit aussi, dans `questions-lot1.md` et sa copie de `proposition.md`.

## Défaut 4 : la fin des entrées et la place de la référence

La fin de chaque entrée :

- l'entrée d'un trop retenu se ferme d'elle-même quand son en-tête est « rendu » ;
- chacune des autres se ferme par « Marquer traitée » et reste ouverte sans ce geste.

« Marquer traitée » se fait par un seul opérateur, sous son jeton, et s'inscrit au journal de l'éditeur. C'est une **entrée nouvelle** : `administration-de-l-editeur.md` l. 31, ligne des gestes faits par un seul opérateur, remplacée sur place.

La place de la référence : la nature et la référence de l'entrée sont gardées dans deux colonnes de la table des alertes de l'éditeur, jamais montrées. La référence est l'uuid de l'en-tête du trop retenu, un `fr_` ou un `fee_`. Ces deux colonnes sont uniques ensemble sur toutes les lignes, fermées comprises : un cas revu une autre nuit ne fait jamais une seconde entrée (`administration-de-l-editeur.md` l. 91). Quand le cas existe déjà, la fonction qui écrit une alerte de l'éditeur rend l'uuid de l'alerte qui existe. C'est une **entrée nouvelle** : `tables-de-la-base.md` l. 147, remplacée sur place.

Les tests ajoutés (`commission-paiement-en-ligne.md` l. 37) :

- l'entrée close par « Marquer traitée » ;
- l'entrée restée ouverte sans ce geste ;
- l'entrée d'un trop retenu fermée d'elle-même ;
- l'entrée qui ne revient pas après « Marquer traitée » ;
- la seconde entrée de même nature et de même référence refusée ;
- deux « Marquer traitée » de la même entrée, en concurrence ;
- les gestes en navigateur.

## Défaut 5 : `demandes-repetees.md` l. 31

La ligne dit : « un remboursement fait hors de PILIQI ne se notant jamais comme un remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` ». Le point 3 de « Le sens du lot » de `proposition.md` prend le même qualificatif.

## Défaut 6 : `integrations-et-paiement-en-ligne.md` l. 64

La ligne dit : « chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture ». La même relecture de chaque commission est écrite dans `commission-paiement-en-ligne.md` l. 24 et `demandes-repetees.md` l. 31.

## Défaut 7 : `place-des-documents.md` l. 14 et l. 26

La l. 14 dit : « jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte ». La l. 26 ajoute le test : la pièce jointe du cabinet dans un échange « Paie » (un bulletin) n'est jamais comptée chez le client et compte dans la place du cabinet. La partie « Tests » de `proposition.md` le reprend.

## Défaut 8 : le rapprochement ne voit que les `fr_` des commissions qu'il lit

Le défaut est fondé. Le rapprochement lit les commissions par date de création, avec une marge. Un remboursement fait hors de PILIQI sur une commission plus ancienne lui échappe donc si sa notification se perd.

Plutôt que d'accepter ce cas ou de relire toutes les commissions, le rapprochement lit aussi les **événements `application_fee.refunded` du compte de la plateforme** créés depuis son dernier passage, avec la même marge. Il voit ainsi le remboursement quelle que soit la date de la commission.

La documentation officielle de Stripe (référence de l'API, « List all events », `GET /v1/events`) dit : « List events, going back up to 30 days. » Elle dit aussi : « The list includes only events for the account that makes the request. A platform's list doesn't include events from its connected accounts. » La liste se filtre par `type` ou `types`, par `created` et par page.

Les événements `application_fee.*` sont ceux du compte de la plateforme : c'est ce compte qui les lit. Le rapprochement passe chaque nuit et avant chaque facture du mois, donc la limite de trente jours suffit. Elle est écrite dans la règle (« gardés trente jours par Stripe ») et dans l'entrée W30-1 de `lois-a-relire-suite.md`, à relire au lot qui le code.

Deux points n'appellent aucun changement :

- La clé restreinte a déjà les événements en lecture (`administration-de-l-editeur.md` l. 73).
- Une commission ancienne qu'un événement ramène se cherche d'abord par son `fee_` déjà gardé, comme le fait la notification (« Naissance », l. 21). Son paiement n'est lu qu'à défaut. Une commission déjà née et complète, sur un compte déconnecté depuis, ne fait donc jamais une fausse entrée « Paiement illisible ». Son `fr_` fait hors de PILIQI est traité comme le dit « Arrondi et trop retenu ».

Les endroits corrigés :

- `commission-paiement-en-ligne.md` l. 33, l. 34 et l. 37 (test d'un `fr_` vu par son événement, notification perdue, sur une commission plus ancienne que la marge) ;
- `integrations-et-paiement-en-ligne.md` l. 64 ;
- `lois-a-relire-suite.md` W30-1 ;
- les parties « Tables et base » et « Tests » de `proposition.md`.

## Défaut 9 : les comptes de la proposition

- `integrations-et-paiement-en-ligne.md` l. 39 nomme QW30-1 et QW30-3 dans sa liste `questions`. La liste « QW30-3 est appliquée » de `proposition.md` compte donc deux entrées : le fichier de la commission et `integrations-et-paiement-en-ligne.md` l. 39.
- La ligne « `place-des-documents.md` : 26 » sort du tableau des marques : elle ne portait aucune marque.
- Le total n'est pas 92 mais **94**. Il était de 93. La ligne retirée donne 92, et le tour 3 ajoute deux marques, qui entrent au tableau :
  - « (décision de Claude, option recommandée) » à la fin de `administration-de-l-editeur.md` l. 91 ;
  - « (alerte de la commission : décision de Claude, option recommandée) » dans `tables-de-la-base.md` l. 147.
- La ligne nouvelle `administration-de-l-editeur.md` l. 31 garde sa marque d'avant, sans la changer.
- Les parts recomptées sur le tableau : 58 « décision de l'éditeur », 83 « décision de Claude, option recommandée » et 12 « décision de Claude » seule.
- La proposition compte **140 entrées sur 30 fichiers**, dont 137 lignes remplacées sur place.

## Vérification

- `python3 -I outils/controle.py proposition.json` répond : « AUCUNE ERREUR ».
- Chaque question QW30-n citée dans l'après ou la raison d'une entrée est dans sa liste `questions`.
- Chaque ligne d'avant, d'après et de raison de `proposition.json` se retrouve dans `proposition.md`, et la copie des questions y est celle de `questions-lot1.md`.
