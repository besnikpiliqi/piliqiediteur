# W30 · lot 1 bis · proposition de règles : la commission à 0,22 € TTC partout

## En bref

**Ce que l'éditeur a décidé.** La commission de PILIQI vaut 0,22 € TTC par paiement réussi par un lien, la même somme partout, cabinet compris. La TVA est comprise dans ces 0,22 €, et rien n'est jamais rendu. Le montant ne s'écrit qu'à un seul endroit, `commission-paiement-en-ligne.md`. Partout ailleurs, les règles disent seulement « sa commission (voir « Commission du paiement en ligne ») ».

**Ce que Claude en tire.** Stripe retient le prix tel quel. Chaque mois, la facture part de ce que Stripe a retenu, taux par taux :

- la TVA est celle que contient cette somme ;
- le HT est la somme moins cette TVA ;
- le TTC est égal à la somme retenue, de sorte que la facture est déjà payée et qu'il n'y a rien à rendre.

Tout ce qui servait à rendre un trop retenu disparaît. Une commission que l'éditeur rembourse lui-même chez Stripe est notée une fois dans une table de la société, `remboursements_commissions`, puis donne un avoir de PILIQI, dont la TVA se tire du total remboursé sur la facture.

Les huit défauts relevés au premier tour de vérification sont corrigés ; la réponse à chacun, avec ses preuves, est dans `reponses-tour1.md`.

**Les fichiers de la proposition.**

| Fichier | Contenu |
|---|---|
| `proposition.json` | 50 entrées, chacune remplaçant une ligne en place, sans ligne ajoutée ni enlevée |
| `sortie/` | les règles avec la proposition appliquée |
| `calculs.txt` | les calculs, faits par `calculs.py` |
| `recherche-droit.md` | la recherche de droit, section « Complément : 0,22 € TTC partout » |
| `releve-lignes.md` et `releve-complement.tsv` | le relevé des lignes |
| `questions-lot1bis.md` | les deux questions qui restent |
| `questions-lot1-mises-a-jour.md` | le nouveau texte de QW30-1, QW30-3 et QW30-5 |
| `reponses-tour1.md` | la réponse à chaque défaut du premier tour de vérification |
| `avant-correction-tour1/` | la copie de chaque fichier avant ces corrections |

## Le calcul, avec des chiffres

Le tableau donne, par territoire, le partage d'un mois de 100 paiements.

| Territoire | Taux | 100 paiements, 22,00 € retenus | Prix unitaire HT d'une ligne |
|---|---|---|---|
| Métropole, Corse | 20 % | 18,33 € HT + 3,67 € de TVA | 0,183333 € |
| Guadeloupe, Martinique, La Réunion | 8,5 % | 20,28 € HT + 1,72 € de TVA | 0,202765 € |
| Guyane, Mayotte | sans TVA | 22,00 € | 0,220000 € |

- **Sans TVA, et à 20 % au taux d'aujourd'hui.** Le HT tombe toujours juste : vérifié de 1 à 100 000 paiements. Une hausse du taux changerait cela : à 21 %, 18 % des totaux n'auraient aucun HT exact.
- **8,5 %, avec un centime d'écart.** Pour 7,8 % des totaux, aucun HT ne tombe juste. Exemple : 9 paiements, 1,98 €.
  - La facture dit 1,82 € HT + 0,16 € de TVA.
  - Le calcul de la TVA sur le HT arrondi donnerait 0,15 €.
  - 0,16 € est le taux légal appliqué au prix hors taxe avant son arrondi (BOI-TVA-DECLA-30-20-20-10, § 330), à moins d'un centime de 1,82 € × 8,5 % ; mentionnée, cette TVA est due (CGI, art. 283, 3).
  - Au flux 2, la facture part dans le profil français étendu (EXTENDED-CTC-FR), où BR-CO-17 ne s'applique pas et où la TVA suit une tolérance d'un centime par ligne.
  - Au flux 1, les tables publiées se contredisent : le portail public peut refuser cet écart. C'est la question QW30-6 bis, dont la réponse dit aussi ce que fait PILIQI s'il le refuse.
- **Les comptes de la société tombent juste au centime.** Le HT va en `627`, la TVA en `44566`, et leur total est la somme retenue, qui solde `4711`.

## Ce qui change, fichier par fichier

### `commission-paiement-en-ligne.md` (15 lignes)

Le fichier passe de 39 981 à 39 793 caractères et garde ses 38 lignes. Il reste sous 40 000, de peu : le prochain lot qui l'allonge le partage en deux.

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
  - la TVA, taux légal appliqué au prix hors taxe avant son arrondi (§ 330), due une fois mentionnée (CGI, art. 283, 3) ;
  - au taux d'aujourd'hui, aucun total sans HT exact à 20 % ; un nouveau taux peut en faire naître ;
  - au flux 2, BR-CO-17 sans objet dans ce profil (XP Z12-012, annexe A) et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ;
  - le refus du montant de l'arrondi, que le cadre S2 exclut (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2) ;
  - au flux 1, les tables publiées qui se contredisent, citées exactement, et ce qui reste à vérifier pour le portail public et pour SUPER PDP ;
  - le repli si le portail public ou SUPER PDP refuse l'écart : la réponse de l'éditeur à QW30-6 bis, jamais un remboursement ni un montant de l'arrondi, le code de ces mois-là attendant cette réponse.
- **l. 25, TVA et territoire.** Le montant « Encaissée » de chaque jour est ce que Stripe a retenu ce jour-là. Les lignes sans TVA sont en catégorie O.

**L'annonce**

- **l. 28, Annonce.** Chaque texte dit « [prix] TTC » : la bulle, partout, la case de la connexion et la page « Paiement en ligne », qui dit « sans TVA » dans les territoires qui n'en ont pas. Le texte à 0 € reste.

**Les tables**

- **l. 29, Tables.** S'enlèvent le prix HT, la somme rendue et les états « rendue ». `commissions_mois` perd son total HT et sa somme rendue. L'unicité (societe_id, id) de `commissions_paiement_en_ligne` reste, cible de la nouvelle table.
  - S'ajoute `remboursements_commissions`, table de la société (`BelongsToSociete`) : une ligne par remboursement d'une commission que l'éditeur a fait à la main chez Stripe, écrite une seule fois par l'action de la notification ou du rapprochement, jamais par un formulaire.
  - Colonnes : uuid ; clé composée (societe_id, commission_id) vers (societe_id, id) de `commissions_paiement_en_ligne` ; `fr_` ; montant en centimes et instant, lus chez Stripe ; clé composée (societe_id, avoir_id), nulle jusqu'à l'avoir, vers (societe_id, id) de `factures_editeur`, où l'avoir de PILIQI se range.
  - Unicités (societe_id, id), (societe_id, uuid), (societe_id, `fr_`) ; montant plus grand que zéro ; index (societe_id, commission_id), (societe_id, avoir_id) et, partiel, (societe_id, instant) des lignes sans avoir.
  - Déclencheurs : rien ne change que `avoir_id`, une seule fois, de nul à une valeur ; une ligne qui porterait le total remboursé d'une commission au-delà de sa somme retenue se refuse, la commission verrouillée d'abord. Aucune suppression.
- **l. 30.** L'ancienne ligne « Tables du trop retenu » devient « Remboursement fait hors de PILIQI ». PILIQI ne rembourse jamais. Un remboursement que l'éditeur fait à la main s'écrit une fois dans `remboursements_commissions` et entre une fois dans « À traiter », puis donne un avoir de PILIQI fait par deux opérateurs, déjà remboursé, sans crédit (QW30-7 bis).
  - Le montant de l'avoir vient de la ligne de chaque `fr_`, lu chez Stripe. L'avoir se choisit parmi les lignes sans avoir dont les commissions sont sur une même facture, jamais parmi les entrées de « À traiter » ; chaque ligne ne reçoit son avoir qu'une fois.
  - « Marquer traitée » ferme l'entrée sans faire ni empêcher l'avoir : une entrée close dont le `fr_` n'a pas d'avoir peut encore en donner un ; une entrée ouverte dont le `fr_` en a un n'en donne pas d'autre.
  - Le remboursement d'une commission que le rapprochement ne trouve pas n'a ni ligne ni avoir : l'entrée de son `fee_` vaut pour lui.
  - L'avoir verrouille d'abord la facture qu'il cite, puis ses lignes, de sorte que deux avoirs de la même facture se suivent.
  - Stripe rend chaque commission à part. Un avoir porte donc un ou plusieurs remboursements d'une même facture, et chaque remboursement ne figure que sur un seul avoir.
  - Sa TVA se tire du total remboursé sur la facture. Une facture remboursée en entier rend ainsi exactement son HT et sa TVA (100 commissions à 20 % : 3,67 € de TVA, et non 100 × 0,04 € = 4,00 €).
- **l. 31, 32 et 33.** Il y a trois tables au lieu de quatre : `commissions_paiement_en_ligne`, `commissions_mois` et `remboursements_commissions`, toutes avec leur sécurité au niveau des lignes, la lecture, l'ajout et la mise à jour, jamais la suppression, et le contrôle de `app:verifier-isolation`. Les colonnes de l'éditeur perdent le « prix HT » et la « somme rendue ». Le rapprochement suit le nouveau titre.

**Les tâches, les comptes, les tests et les écrans**

- **l. 34, Tâches.** Plus d'expiration à un nouveau taux. Le remboursement d'un trop retenu laisse la place à l'avoir d'une commission remboursée, qui ne lit que les lignes sans avoir de la société, sur leur index partiel.
- **l. 35, Comptes de la société.** Le HT et la TVA font ensemble la somme retenue. Une commission remboursée revient en `4711` jusqu'à son avoir.
- **l. 37, Tests.** Les tests du trop retenu s'enlèvent. S'ajoutent ceux du calcul : totaux avec et sans HT exact, forfait propre de test de 0,15 € à 20 % (multiple impair de 0,03 €) avec un nombre impair de paiements, deux taux, lignes sans TVA, six décimales, profil et cadre. S'ajoutent aussi ceux du remboursement fait hors de PILIQI : sa ligne écrite une fois, ses contraintes et déclencheurs (même `fr_`, total au-delà de la somme retenue, avoir écrit deux fois, changement ou suppression), l'avoir avant et après « Marquer traitée », le remboursement d'une commission introuvable, l'isolation et `app:verifier-isolation` sur les trois tables, deux avoirs de la même facture en même temps, et ses avoirs tirés du cumul. Aucun prix public n'y est écrit.
- **l. 38, Écrans.** S'ajoute le PDF de l'avoir. Disparaissent la phrase du trop retenu et la note du virement.

### Le montant ôté des autres fichiers (décision de l'éditeur)

- **`abonnements-formules.md` l. 20, `activites-et-limites.md` l. 42 et `paiements-et-avoirs.md` l. 38.** « 0,20 € HT » s'efface. Il reste « sa commission (voir « Commission du paiement en ligne ») », avec « TVA comprise » dans `paiements-et-avoirs.md`.
- **Les factures en plus, « 0,20 € HT chacune »** (`abonnements-formules.md` l. 33), sont un autre prix, qui ne change pas.

### Le prix devient TTC

- **`abonnements-formules.md` l. 53, conditions générales.** La commission se dit TTC, la même dans tous les territoires. « Tous les prix s'affichent hors taxes » prend l'exception de la commission. Marques : « commission TTC : décision de l'éditeur ; son exception à « tous les prix s'affichent hors taxes » : décision de Claude, option recommandée ».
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
  - L'entrée d'un remboursement fait hors de PILIQI se ferme par « Marquer traitée » sans faire ni empêcher son avoir, avec son test (QW30-7 bis).
- **`administration-de-l-editeur.md` l. 73.** La seconde clé de Stripe perd l'écriture des remboursements de commissions. Le remboursement à la main se fait depuis le tableau de bord de la plateforme.
- **`conservation-et-effacements.md` l. 48.** Les tables du trop retenu ne sont plus à conserver ; `remboursements_commissions` se garde dix ans, comme les commissions.
- **`demandes-repetees.md` l. 31.** Les tentatives, les clés d'idempotence et les métadonnées s'enlèvent. Restent une seule ligne de `remboursements_commissions` et une seule entrée par remboursement, et un seul avoir où il figure.
- **`emails-audit-fichiers.md` l. 49.** Le journal de la société note la facture des commissions et l'avoir d'une commission remboursée.
- **`integrations-et-paiement-en-ligne.md` l. 20, 21, 48 et 64.**
  - Un versement peut porter une commission remboursée par l'éditeur, plus jamais un trop retenu rendu.
  - La clause du contrat ne parle plus de rembourser.
  - `4711` reçoit la commission remboursée jusqu'à son avoir.
  - Plus de tentative de remboursement.
- **`isolation-et-lectures.md` l. 42, 79 et 81.**
  - `remboursements_commissions` s'ajoute aux données propres à la société, à côté de `commissions_mois` (l. 42).
  - La tâche du mois ne rend plus rien.
  - Les colonnes de l'éditeur sont les mêmes que dans la commission.
  - La note du virement disparaît.
  - S'ajoute la lecture de l'avoir : deux opérateurs, dans le contexte de la seule société visée, ne lisent que ses lignes sans avoir de `remboursements_commissions`, par la référence PILIQI du paiement, le numéro de la facture, la date et le montant, jamais le `fr_`, chaque lecture au journal de l'éditeur.
  - Le renvoi suit le nouveau titre.
- **`tables-de-la-base.md` l. 147 et 226.**
  - L'alerte d'un trop retenu et sa fermeture liée s'enlèvent.
  - Les deux tables du trop retenu disparaissent ; `remboursements_commissions` (table de la société) a sa fiche dans « Tables de la commission ».
  - Le prix de la commission est TTC.
- **`nouveau-piliqi.md` l. 31 et 42.**
  - Le lot L83 code la facture tirée de la retenue et l'avoir d'une commission remboursée, et non plus le remboursement du trop retenu.
  - La liste des écrans attendus suit.

### Lois à relire

**`lois-a-relire-suite.md` l. 16, 18 et 20.** Les entrées W30-1, W30-3 et W30-5 changent en place, sans ligne en fin de fichier.

- **W30-1.** Le remboursement par l'API, ses métadonnées et l'idempotence s'enlèvent. S'ajoute le remboursement à la main depuis le tableau de bord.
- **W30-3** reçoit les textes du calcul :
  - le prix convenu TTC, le § 330 et la TVA mentionnée due (CGI, art. 283, 3) ;
  - BR-CO-10 ; au flux 2, BR-CO-17 sans objet dans le profil EXTENDED-CTC-FR et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9) ;
  - BR-O-11 ;
  - BR-FR-CO-09 de XP Z12-012, annexe A, et XP Z12-014, cas n° 2, qui excluent le montant de l'arrondi ; BR-CO-16 n'est citée que comme règle du profil EN 16931 ;
  - la vérification, avant le code, de ce que le portail public contrôle au flux 1, ses tables se contredisant (références exactes), et de SUPER PDP ; en cas de refus, la réponse à QW30-6 bis.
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
  - à `abonnements-formules.md` l. 53, l'exception de la commission TTC à « tous les prix s'affichent hors taxes » ; la commission TTC elle-même reste une décision de l'éditeur ;
  - `remboursements_commissions`, l'avoir rangé dans `factures_editeur`, l'avoir et les tests.
- **QW30-1, QW30-3 et QW30-5** disparaissent des règles.
- **QW30-6 bis** (le centime qui ne tombe pas juste) et **QW30-7 bis** (l'avoir d'une commission remboursée à la main) sont posées. Leur option a est appliquée en attendant.

## Contrôles faits

**Le contrôle du lot 1** (`propositions-lot1/outils/controle.py`, laissé tel quel) donne 36 erreurs (19 « questions doit être une liste de QW30-n » et 17 « cité, sans sa question dans questions-lot1.md »). Toutes viennent de ses deux contrôles propres au lot 1 :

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

- 16 fichiers touchés, chacun avec le même nombre de lignes, chacun sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`) ; les plus grands : `commission-paiement-en-ligne.md` 39 793, `tables-de-la-base.md` 38 816, `administration-de-l-editeur.md` 38 790, `integrations-et-paiement-en-ligne.md` 38 764, `abonnements.md` 38 383 ;
- appliquée avec le lot 2 (`sortie-avec-lot2/`, refaite avec sa proposition du moment), aucune ligne commune aux deux lots et tous les fichiers sous 40 000 (le plus grand : `cabinets.md`, 39 989, que le lot 1 bis ne touche pas).

**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». S'y ajoutent, pour ce tour, l'écart de la TVA à « HT arrondi × taux », toujours sous un centime (§ 330), la piste du montant de l'arrondi écartée par BR-FR-CO-09 et le cas n° 2, et les prix de 0,01 € à 0,60 € dont un total n'a ni HT exact ni partage, à 20 %, 8,5 %, 21 %, 9 % et 10 %, avec la période qui rend ce calcul valable pour tout nombre de paiements.
