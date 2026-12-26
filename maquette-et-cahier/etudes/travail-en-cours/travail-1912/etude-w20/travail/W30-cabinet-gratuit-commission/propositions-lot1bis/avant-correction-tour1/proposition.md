# W30 · lot 1 bis · proposition de règles : la commission à 0,22 € TTC partout

## En bref

**Ce que l'éditeur a décidé.** La commission de PILIQI vaut 0,22 € TTC par paiement réussi par un lien, la même somme partout, cabinet compris. La TVA est comprise dans ces 0,22 €, et rien n'est jamais rendu. Le montant ne s'écrit qu'à un seul endroit, `commission-paiement-en-ligne.md`. Partout ailleurs, les règles disent seulement « sa commission (voir « Commission du paiement en ligne ») ».

**Ce que Claude en tire.** Stripe retient le prix tel quel. Chaque mois, la facture part de ce que Stripe a retenu, taux par taux :

- la TVA est celle que contient cette somme ;
- le HT est la somme moins cette TVA ;
- le TTC est égal à la somme retenue, de sorte que la facture est déjà payée et qu'il n'y a rien à rendre.

Tout ce qui servait à rendre un trop retenu disparaît. Une commission que l'éditeur rembourse lui-même chez Stripe donne un avoir de PILIQI, dont la TVA se tire du total remboursé sur la facture.

**Les fichiers de la proposition.**

| Fichier | Contenu |
|---|---|
| `proposition.json` | 49 entrées, chacune remplaçant une ligne en place, sans ligne ajoutée ni enlevée |
| `sortie/` | les règles avec la proposition appliquée |
| `calculs.txt` | les calculs, faits par `calculs.py` |
| `recherche-droit.md` | la recherche de droit, section « Complément : 0,22 € TTC partout » |
| `releve-lignes.md` et `releve-complement.tsv` | le relevé des lignes |
| `questions-lot1bis.md` | les deux questions qui restent |
| `questions-lot1-mises-a-jour.md` | le nouveau texte de QW30-1, QW30-3 et QW30-5 |

## Le calcul, avec des chiffres

Le tableau donne, par territoire, le partage d'un mois de 100 paiements.

| Territoire | Taux | 100 paiements, 22,00 € retenus | Prix unitaire HT d'une ligne |
|---|---|---|---|
| Métropole, Corse | 20 % | 18,33 € HT + 3,67 € de TVA | 0,183333 € |
| Guadeloupe, Martinique, La Réunion | 8,5 % | 20,28 € HT + 1,72 € de TVA | 0,202765 € |
| Guyane, Mayotte | sans TVA | 22,00 € | 0,220000 € |

- **20 % et sans TVA.** Le HT tombe toujours juste : vérifié de 1 à 100 000 paiements.
- **8,5 %, avec un centime d'écart.** Pour 7,8 % des totaux, aucun HT ne tombe juste. Exemple : 9 paiements, 1,98 €.
  - La facture dit 1,82 € HT + 0,16 € de TVA.
  - Le calcul de la TVA sur le HT donnerait 0,15 €.
  - Le profil français étendu de la facture électronique (EXTENDED-CTC-FR) admet cet écart d'un centime. C'est la question QW30-6 bis.
- **Les comptes de la société tombent juste au centime.** Le HT va en `627`, la TVA en `44566`, et leur total est la somme retenue, qui solde `4711`.

## Ce qui change, fichier par fichier

### `commission-paiement-en-ligne.md` (15 lignes)

Le fichier passe de 39 981 à 35 663 caractères et garde ses 38 lignes.

**Le prix et sa retenue**

- **l. 21, Naissance.** Le passage ne garde plus de prix HT ni de taux, seulement le prix TTC, qui est la somme retenue.
- **l. 22, Montant et retenue.** C'est le seul endroit où s'écrit « 0,22 € TTC », la même somme dans tous les territoires, avec le forfait propre, lui aussi TTC, 0 € compris. Plus d'arrondi au centime supérieur. Les passages n'expirent qu'à un nouveau prix, et un passage payé avant son expiration se facture sur sa somme retenue. Un nouveau taux ne change rien. Les marques QW30-1 et QW30-3 s'enlèvent.

**La facture du mois**

- **l. 23, Facture du mois.** Le TTC de chaque taux est ce que Stripe a retenu sur ses lignes. La remise d'une hausse du taux disparaît.
- **l. 24.** L'ancienne ligne « Arrondi et trop retenu » devient « HT et TVA tirés de la retenue ». Elle porte :
  - le calcul ;
  - la forme des lignes : quantité 1, prix unitaire HT à six décimales, montants par différence de cumuls ;
  - le profil EXTENDED-CTC-FR et le cadre S2 « déjà payée » ;
  - la note « prix convenu TTC » ;
  - le refus du montant de l'arrondi ;
  - ce qui reste à vérifier pour le flux 1 et pour SUPER PDP.
- **l. 25, TVA et territoire.** Le montant « Encaissée » de chaque jour est ce que Stripe a retenu ce jour-là. Les lignes sans TVA sont en catégorie O.

**L'annonce**

- **l. 28, Annonce.** Chaque texte dit « [prix] TTC » : la bulle, partout, la case de la connexion et la page « Paiement en ligne », qui dit « sans TVA » dans les territoires qui n'en ont pas. Le texte à 0 € reste.

**Les tables**

- **l. 29, Tables.** S'enlèvent le prix HT, la somme rendue, les états « rendue » et la cible des mouvements. `commissions_mois` perd son total HT et sa somme rendue.
- **l. 30.** L'ancienne ligne « Tables du trop retenu » devient « Remboursement fait hors de PILIQI ». PILIQI ne rembourse jamais. Un remboursement que l'éditeur fait à la main entre une fois dans « À traiter », puis donne un avoir de PILIQI fait par deux opérateurs, déjà remboursé, sans crédit (QW30-7 bis).
  - Stripe rend chaque commission à part. Un avoir porte donc un ou plusieurs remboursements d'une même facture, et chaque remboursement ne figure que sur un seul avoir.
  - Sa TVA se tire du total remboursé sur la facture. Une facture remboursée en entier rend ainsi exactement son HT et sa TVA (100 commissions à 20 % : 3,67 € de TVA, et non 100 × 0,04 € = 4,00 €).
- **l. 31, 32 et 33.** Il y a deux tables au lieu de quatre. Les colonnes de l'éditeur perdent le « prix HT » et la « somme rendue ». Le rapprochement suit le nouveau titre.

**Les tâches, les comptes, les tests et les écrans**

- **l. 34, Tâches.** Plus d'expiration à un nouveau taux. Le remboursement d'un trop retenu laisse la place à l'avoir d'une commission remboursée.
- **l. 35, Comptes de la société.** Le HT et la TVA font ensemble la somme retenue. Une commission remboursée revient en `4711` jusqu'à son avoir.
- **l. 37, Tests.** Les tests du trop retenu s'enlèvent. S'ajoutent ceux du calcul : totaux avec et sans HT exact, forfait propre impair à 20 %, deux taux, lignes sans TVA, six décimales, profil et cadre. S'ajoutent aussi ceux du remboursement fait hors de PILIQI et de ses avoirs, tirés du cumul. Aucun prix public n'y est écrit.
- **l. 38, Écrans.** S'ajoute le PDF de l'avoir. Disparaissent la phrase du trop retenu et la note du virement.

### Le montant ôté des autres fichiers (décision de l'éditeur)

- **`abonnements-formules.md` l. 20, `activites-et-limites.md` l. 42 et `paiements-et-avoirs.md` l. 38.** « 0,20 € HT » s'efface. Il reste « sa commission (voir « Commission du paiement en ligne ») », avec « TVA comprise » dans `paiements-et-avoirs.md`.
- **Les factures en plus, « 0,20 € HT chacune »** (`abonnements-formules.md` l. 33), sont un autre prix, qui ne change pas.

### Le prix devient TTC

- **`abonnements-formules.md` l. 53, conditions générales.** La commission se dit TTC, la même dans tous les territoires. « Tous les prix s'affichent hors taxes » prend l'exception de la commission.
- **`abonnements-formules.md` l. 55, `abonnements.md` l. 24 et `administration-de-l-editeur.md` l. 32.** Le prix de la commission, dans `tarifs_abonnement` ou dans un forfait propre, est TTC.
- **`integrations-et-paiement-en-ligne.md` l. 24 et 39.** La case de la connexion dit le prix TTC, le même pour chaque établissement. Le passage fige ce prix, et un nouveau taux ne fait plus expirer de passage.

### Plus de trop retenu ni de remboursement par PILIQI

- **`abonnements.md` l. 85, `administration-de-l-editeur.md` l. 30 et 31.**
  - La note du virement d'un trop retenu disparaît des gestes à deux.
  - L'avoir de PILIQI, déjà fait par deux opérateurs, couvre l'avoir d'une commission remboursée.
  - Toute entrée de la commission se ferme par « Marquer traitée ».
- **`abonnements.md` l. 50.** L'avoir d'une commission remboursée chez Stripe est déjà remboursé : il ne laisse ni crédit ni reste.
- **`administration-de-l-editeur.md` l. 46 et 91.**
  - Les colonnes de l'éditeur perdent « prix HT » et « somme rendue ».
  - Les alertes et les entrées du trop retenu s'enlèvent : échec de trente jours, compte déconnecté, remboursement qui dépasse le reste.
  - Restent le remboursement fait hors de PILIQI, l'écart, la commission sans passage et le paiement illisible.
- **`administration-de-l-editeur.md` l. 73.** La seconde clé de Stripe perd l'écriture des remboursements de commissions. Le remboursement à la main se fait depuis le tableau de bord de la plateforme.
- **`conservation-et-effacements.md` l. 48.** Les tables du trop retenu ne sont plus à conserver.
- **`demandes-repetees.md` l. 31.** Les tentatives, les clés d'idempotence et les métadonnées s'enlèvent. Restent une seule entrée par remboursement, et un seul avoir où il figure.
- **`emails-audit-fichiers.md` l. 49.** Le journal de la société note la facture des commissions et l'avoir d'une commission remboursée.
- **`integrations-et-paiement-en-ligne.md` l. 20, 21, 48 et 64.**
  - Un versement peut porter une commission remboursée par l'éditeur, plus jamais un trop retenu rendu.
  - La clause du contrat ne parle plus de rembourser.
  - `4711` reçoit la commission remboursée jusqu'à son avoir.
  - Plus de tentative de remboursement.
- **`isolation-et-lectures.md` l. 79 et 81.**
  - La tâche du mois ne rend plus rien.
  - Les colonnes de l'éditeur sont les mêmes que dans la commission.
  - La note du virement disparaît.
  - Le renvoi suit le nouveau titre.
- **`tables-de-la-base.md` l. 147 et 226.**
  - L'alerte d'un trop retenu et sa fermeture liée s'enlèvent.
  - Les deux tables du trop retenu disparaissent.
  - Le prix de la commission est TTC.
- **`nouveau-piliqi.md` l. 31 et 42.**
  - Le lot L83 code la facture tirée de la retenue et l'avoir d'une commission remboursée, et non plus le remboursement du trop retenu.
  - La liste des écrans attendus suit.

### Lois à relire

**`lois-a-relire-suite.md` l. 16, 18 et 20.** Les entrées W30-1, W30-3 et W30-5 changent en place, sans ligne en fin de fichier.

- **W30-1.** Le remboursement par l'API, ses métadonnées et l'idempotence s'enlèvent. S'ajoute le remboursement à la main depuis le tableau de bord.
- **W30-3** reçoit les textes du calcul :
  - le prix convenu TTC ;
  - BR-CO-10, BR-CO-17 et la tolérance du profil EXTENDED-CTC-FR ;
  - BR-O-11 ;
  - BR-FR-CO-09 et BR-CO-16 ;
  - XP Z12-014, cas n° 2 ;
  - la vérification du flux 1 et de SUPER PDP avant le code.
- **W30-5.** L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue, et l'avoir d'une commission remboursée.

### CLAUDE.md et feuille de route : changées par nécessité absolue

- **`CLAUDE.md` l. 85.** La ligne du sommaire disait « 0,20 € HT par paiement réussi » et « trop retenu à rendre ».
  - Le premier est un prix que l'éditeur a remplacé, et un montant qui ne doit plus s'écrire hors de `commission-paiement-en-ligne.md`. Le second est une règle qui n'existe plus.
  - La nouvelle ligne dit ce que tranche le fichier, sans montant : la somme TTC par paiement, la même partout, le HT et la TVA tirés d'elle, la facture déjà payée, rien à rendre.
- **`.claude/feuille-de-route.md` l. 27.** L'étape 12 nommait « le remboursement de son trop retenu » parmi le travail à coder. Il est remplacé par « sa facture du mois, tirée de ce que Stripe retient ».

## Les marques

- **« décision de l'éditeur »** couvre ce que l'éditeur a décidé : 0,22 € TTC partout, TVA comprise, rien à rendre, montant écrit dans un seul fichier. Elle couvre aussi ce qu'il avait déjà décidé : une ligne par paiement, le forfait propre, la commission gardée sur un paiement remboursé ou contesté.
- **« décision de Claude, option recommandée »** couvre ce que Claude en tire :
  - le forfait propre dit TTC et le prix figé au passage ;
  - le TTC de la facture égal à ce que Stripe a retenu ;
  - le calcul, la forme des lignes, le profil et le cadre ;
  - un nouveau taux, sans rien rendre ni réclamer ;
  - les textes de l'annonce et des conditions générales ;
  - l'avoir et les tests.
- **QW30-1, QW30-3 et QW30-5** disparaissent des règles.
- **QW30-6 bis** (le centime qui ne tombe pas juste) et **QW30-7 bis** (l'avoir d'une commission remboursée à la main) sont posées. Leur option a est appliquée en attendant.

## Contrôles faits

**Le contrôle du lot 1** (`propositions-lot1/outils/controle.py`, laissé tel quel) donne 26 erreurs. Toutes viennent de ses deux contrôles propres au lot 1 :

- les numéros « bis », qu'il refuse (« questions doit être une liste de QW30-n ») ;
- les questions qu'il ne cherche que dans `questions-lot1.md`.

Aucun autre contrôle n'échoue : « avant » mot pour mot, puce gardée, une seule ligne, pas de date ni de code d'étude, pas de citation de l'éditeur, taille.

**Sa copie adaptée** (`outils/controle.py`) donne « AUCUNE ERREUR ». Elle se distingue de l'original de quatre façons :

- elle lit `questions-lot1bis.md` et `questions-lot1.md` ;
- elle admet « bis » ;
- elle cherche en plus les restes de l'ancienne commission : « 0,20 € HT » hors les factures en plus, « 0,24 € », « 0,22 € » hors du fichier de la commission, « trop retenu », « somme rendue », « prix HT », anciens titres, QW30-1, QW30-3 et QW30-5 ;
- elle vérifie que chaque fichier garde son nombre de lignes.

Sur les règles d'avant la proposition, elle trouve 94 restes. Elle n'en trouve aucun après.

**Application** (`outils/appliquer.py`, qui n'efface rien) :

- 16 fichiers touchés, chacun avec le même nombre de lignes, chacun sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`) ;
- appliquée avec le lot 2 (`sortie-avec-lot2/`), aucune ligne commune aux deux lots et tous les fichiers sous 40 000.
