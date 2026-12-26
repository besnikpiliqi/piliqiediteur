# W30 · lot 1 bis · proposition de règles : la commission à 0,22 € TTC partout

## En bref

**Ce que l'éditeur a décidé.** La commission de PILIQI vaut 0,22 € TTC par paiement réussi par un lien, la même somme partout, cabinet compris. La TVA est comprise dans ces 0,22 €, et rien n'est jamais rendu. Le montant ne s'écrit qu'à un seul endroit, `commission-paiement-en-ligne.md`. Partout ailleurs, les règles disent seulement « sa commission (voir « Commission du paiement en ligne ») ».

**Ce que Claude en tire.** Stripe retient le prix tel quel. Chaque mois, la facture part de ce que Stripe a retenu, taux par taux :

- le HT est le plus haut dont la somme avec sa TVA calculée ne dépasse pas cette somme : le HT exact quand il existe ; sinon le centime de plus va à la TVA, toujours à la charge de l'éditeur, pris sur son HT ;
- la TVA est le reste ;
- le TTC est égal à la somme retenue, de sorte que la facture est déjà payée et qu'il n'y a rien à rendre.

Tout ce qui servait à rendre un trop retenu disparaît. Une commission que l'éditeur rembourse lui-même chez Stripe est notée une fois dans une table de la société, `remboursements_commissions`, puis donne un avoir de PILIQI, dont la TVA se tire du total remboursé sur la facture.

Les huit défauts relevés au premier tour de vérification sont corrigés ; la réponse à chacun, avec ses preuves, est dans `reponses-tour1.md`. Les huit défauts du second tour (`verification-tour2.md`) le sont aussi ; la réponse à chacun est dans `reponses-tour2.md`, avec une seule réserve de forme sur le défaut 7, expliquée là. Les six défauts du troisième tour (`verification-tour3.md`), tous non bloquants, sont traités ; la réponse à chacun est dans `reponses-tour3.md`. Le quatrième touche le texte du lot 2, que ce lot n'écrit pas : il est signalé plus bas (« Contrôles faits »). Les six défauts du quatrième tour (`verification-tour4.md`), dont un bloquant (D1), sont traités ; la réponse à chacun est dans `reponses-tour4.md`. D1 change le calcul : la règle écrit la manière qui met toujours le centime à la charge de l'éditeur, que la vérification appelle « option e » ; elle devient l'option a de QW30-6 bis, recommandée, et la TVA contenue arrondie au plus près devient l'option e, la recommandation de Claude étant toujours l'option a (`organisation-du-travail.md`). D3 (le « [prix] HT » du lot 2) et D6 (une règle d'avant ce lot) sont signalés, pas écrits.

**Les fichiers de la proposition.**

| Fichier | Contenu |
|---|---|
| `proposition.json` | 52 entrées, chacune remplaçant une ligne en place, sans ligne ajoutée ni enlevée |
| `sortie/` | les règles avec la proposition appliquée |
| `sortie-avec-lot2/` | les règles avec la proposition et celle du lot 2 appliquées |
| `calculs.txt` | les calculs, faits par `calculs.py` |
| `recherche-droit.md` | la recherche de droit, compléments « 0,22 € TTC partout », « Complément du tour 2 », « Complément du tour 3 » et « Complément du tour 4 » |
| `sources/` | les sources lues, dont le schematron Peppol de R120 (`sources/peppol/`) |
| `releve-lignes.md` et `releve-complement.tsv` | le relevé des lignes |
| `questions-lot1bis.md` | les deux questions qui restent |
| `questions-lot1-mises-a-jour.md` | le nouveau texte de QW30-1, QW30-3 et QW30-5 |
| `reponses-tour1.md` | la réponse à chaque défaut du premier tour de vérification |
| `avant-correction-tour1/` | la copie de chaque fichier avant ces corrections |
| `reponses-tour2.md` | la réponse à chaque défaut du second tour de vérification |
| `avant-correction-tour2/` | la copie de chaque fichier avant les corrections du second tour |
| `reponses-tour3.md` | la réponse à chaque défaut du troisième tour de vérification |
| `avant-correction-tour3/` | la copie de chaque fichier avant les corrections du troisième tour |
| `travail/tour3/` | les scripts et sorties du troisième tour (colonnes de l'annexe A pour BT-114, copie du lot 2 lue, applications sur des copies neuves, contrôle avec le lot 2) |
| `reponses-tour4.md` | la réponse à chaque défaut du quatrième tour de vérification |
| `avant-correction-tour4/` | la copie de chaque fichier avant les corrections du quatrième tour |
| `travail/tour4/` | les scripts et sorties du quatrième tour (changements du générateur, de `calculs.py` et des documents, exploration des options, copie du lot 2 bis lue, applications et contrôles sur des copies neuves, seul, avec le lot 2 et avec le lot 2 bis) |

## Le calcul, avec des chiffres

Le tableau donne, par territoire, le partage d'un mois de 100 paiements.

| Territoire | Taux | 100 paiements, 22,00 € retenus | Prix unitaire HT d'une ligne |
|---|---|---|---|
| Métropole, Corse | 20 % | 18,33 € HT + 3,67 € de TVA | 0,183333 € |
| Guadeloupe, Martinique, La Réunion | 8,5 % | 20,28 € HT + 1,72 € de TVA | 0,202765 € |
| Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon | sans TVA | 22,00 € | 0,220000 € |

- **Sans TVA, et à 20 % au prix public et au taux d'aujourd'hui.** La TVA du total tombe toujours juste : vérifié de 1 à 100 000 paiements. Une hausse du taux changerait cela : à 21 %, 18 % des totaux n'auraient aucun HT exact. Un forfait propre aussi : à 20 %, 0,15 € ou tout multiple impair de 0,03 € laisse sans HT exact chaque total d'un nombre impair de paiements.
- **8,5 %, avec un centime d'écart.** Pour 7,8 % des totaux, aucun HT ne tombe juste. Exemple : 9 paiements, 1,98 €.
  - La facture dit 1,82 € HT + 0,16 € de TVA.
  - Le calcul de la TVA sur le HT arrondi donnerait 0,15 €.
  - Le HT est le plus haut dont la somme avec sa TVA calculée ne dépasse pas 1,98 € (1,82 € + 0,15 € = 1,97 €), et la TVA le reste, 0,16 € : le centime de plus est à la charge de l'éditeur, pris sur son HT. La base d'un prix convenu TTC est ce prix diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30), qui ne fixe aucun sens d'arrondi, pas plus que le § 330 de BOI-TVA-DECLA-30-20-20-10 ; la TVA reste à moins d'un centime de 1,82 € × 8,5 % et, mentionnée, elle est due (CGI, art. 283, 3).
  - Au flux 2, la facture part dans le profil français étendu (EXTENDED-CTC-FR), où BR-CO-17 ne s'applique pas et où la TVA suit une tolérance d'un centime par ligne.
  - Au flux 1, les tables publiées se contredisent : le portail public peut refuser cet écart. C'est la question QW30-6 bis, dont la réponse dit aussi ce que fait PILIQI s'il le refuse.
  - Le centime est toujours à la charge de l'éditeur : 20 paiements, 4,40 €, font 4,05 € HT + 0,35 €, quand 4,05 € × 8,5 % = 0,34 €. C'est l'option a de QW30-6 bis, recommandée, que la vérification du tour 4 appelle « option e ». La TVA contenue arrondie au plus près (option e, écrite jusqu'au tour 3) ferait 4,06 € HT + 0,34 € et laisserait le centime dans le HT de l'éditeur dans 4 147 des 7 834 totaux sans HT exact à 8,5 % (de 1 à 100 000 paiements), contre la consigne du lot (« l'éditeur prenant toujours le centime à sa charge »). Les deux options font la même facture quand un HT exact existe et dans 3 687 des 7 834 autres totaux. Elles écrivent souvent un peu plus de TVA que n'en contient le prix (à 8,5 %, a dans 53 917 totaux, d'au plus 0,54 centime ; e dans 49 770, d'au plus 0,50 centime) : la déduction de cet écart par la société (CJCE, Genius Holding, C-342/87) se pose pour les deux et se vérifie avant le code (W30-3). Les options b et d s'ajoutent à a comme à e.
- **Les lignes, même à 20 %.** Le montant d'une ligne, tiré du HT par cumul, s'écarte de quantité × prix unitaire : 2 paiements à 20 % font 0,37 € HT, en lignes de 0,19 € et 0,18 €, toutes deux au prix de 0,183333 €. L'écart est prouvé sous 1 + (0,5 + t) ÷ (1 + t) centime, moins de 1,6 centime à tout taux sous 25 % (2 sur un avoir) ; au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 %. Arrondir chaque ligne seule ne marche pas (100 × 0,18 € = 18,00 € pour 18,33 € de HT). La règle R120 de Peppol, que l'annexe A de XP Z12-012 cite dans sa seule colonne CIUS, l'admet avec 0,02 € de tolérance ; aucun schematron FNFE ne la contrôle ; le motif de refus CALCUL_ERR vise « les lignes ». Ce qu'acceptent le portail public, SUPER PDP et la plateforme de réception de la société s'établit avant le code (W30-3). Si l'écart est refusé, l'option d de QW30-6 bis, vérifiée par le calcul, donne à chaque ligne son montant pour prix unitaire.
- **Les avoirs.** Leur TVA, tirée du cumul, rend exactement la facture, mais environ un avoir d'une commission sur trois à 20 % s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), dans la tolérance du profil telle que la contrôle le schematron de la FNFE (HT × taux arrondi au centime). Selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, un avoir d'une ligne né d'un remboursement partiel peut s'écarter d'un peu plus d'un centime de son HT × taux (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais ; aucun à 20 %). Des avoirs stricts un à un rendraient 0,08 € de TVA pour 0,07 € facturés. Le même contrôle d'avant le code les couvre (W30-3). Si un avoir est refusé, l'option d de QW30-7 bis le dit : lignes au prix unitaire égal à leur montant, et un avoir dont la TVA serait refusée n'est pas émis et suit l'option c.
- **Les comptes de la société tombent juste au centime.** Le HT va en `627`, la TVA en `44566`, et leur total est la somme retenue, qui solde `4711`.

## Ce qui change, fichier par fichier

### `commission-paiement-en-ligne.md` (15 lignes)

Le fichier passe de 39 981 à 39 923 caractères et garde ses 38 lignes. Il reste sous 40 000, de peu : le prochain lot qui l'allonge le partage en deux.

**Le prix et sa retenue**

- **l. 21, Naissance.** Le passage ne garde plus de prix HT ni de taux, seulement le prix TTC, qui est la somme retenue.
- **l. 22, Montant et retenue.** C'est le seul endroit où s'écrit « 0,22 € TTC », la même somme dans tous les territoires, avec le forfait propre, lui aussi TTC, 0 € compris. Plus d'arrondi au centime supérieur. Les passages n'expirent qu'à un nouveau prix, et un passage payé avant son expiration se facture sur sa somme retenue. Un nouveau taux ne change rien. Les marques QW30-1 et QW30-3 s'enlèvent.

**La facture du mois**

- **l. 23, Facture du mois.** Le TTC de chaque taux est ce que Stripe a retenu sur ses lignes. La remise d'une hausse du taux disparaît.
- **l. 24.** L'ancienne ligne « Arrondi et trop retenu » devient « HT et TVA tirés de la retenue ». Elle porte :
  - le calcul (tour 4, défaut 1) : HT = le plus haut B tel que B + arrondi(B × taux) ne dépasse pas la somme retenue, TVA = la somme moins B, le centime toujours à la charge de l'éditeur, pris sur son HT (1,98 € = 1,82 € + 0,16 € ; 4,40 € = 4,05 € + 0,35 €, et non 4,06 € + 0,34 €), appuyé sur BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC) ; le § 330 n'y est plus cité ;
  - la TVA due une fois mentionnée (CGI, art. 283, 3) ;
  - au prix public d'aujourd'hui, aucun total sans HT exact à 20 % ; un forfait propre ou un nouveau taux peut en faire naître à 20 % ;
  - la forme des lignes : quantité 1, prix unitaire HT à six décimales, montants par différence de cumuls, le montant d'une ligne pouvant s'écarter d'au plus 1,6 centime de quantité × prix unitaire (renvoi à W30-3) ;
  - le profil EXTENDED-CTC-FR et le cadre S2 « déjà payée » ;
  - la note « prix convenu TTC » ;
  - au flux 2, BR-CO-17 sans objet dans ce profil (XP Z12-012, annexe A) et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ;
  - le refus du montant de l'arrondi, que le cadre S2 exclut (BR-FR-CO-09 de XP Z12-012, annexe A ; XP Z12-014, cas n° 2) ;
  - ce qui reste à établir avant le code : ce qu'acceptent le portail public au flux 1, SUPER PDP et la plateforme de réception de la société, pour l'écart de la TVA d'un total sans HT exact et celui d'une ligne, et que SUPER PDP émette ce profil (les tables contradictoires du flux 1, citées exactement, sont dans W30-3) ;
  - le repli si l'un d'eux refuse un écart : la réponse de l'éditeur à QW30-6 bis, jamais un remboursement ni un montant de l'arrondi, le code attendant cette réponse.
  - Pour tenir sous 40 000 caractères, la ligne perd le § 330, le détail des tables du flux 1 (gardé dans W30-3), la phrase sur la hausse ou la baisse légale du taux (dite à la l. 22) et un second rappel du montant payé égal au TTC.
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
  - La TVA et les lignes de l'avoir se contrôlent avant le code (renvoi de quelques mots à W30-3).
  - Le montant de l'avoir vient de la ligne de chaque `fr_`, lu chez Stripe. L'avoir se choisit parmi les lignes sans avoir dont les commissions sont sur une même facture, jamais parmi les entrées de « À traiter » ; chaque ligne ne reçoit son avoir qu'une fois.
  - « Marquer traitée » ferme l'entrée sans faire ni empêcher l'avoir : une entrée close dont le `fr_` n'a pas d'avoir peut encore en donner un ; une entrée ouverte dont le `fr_` en a un n'en donne pas d'autre.
  - Le remboursement d'une commission que le rapprochement ne trouve pas n'a ni ligne ni avoir : l'entrée de son `fee_` vaut pour lui.
  - L'avoir verrouille d'abord la facture qu'il cite, puis ses lignes, de sorte que deux avoirs de la même facture se suivent.
  - Stripe rend chaque commission à part. Un avoir porte donc un ou plusieurs remboursements d'une même facture, et chaque remboursement ne figure que sur un seul avoir.
  - Sa TVA se tire du total remboursé sur la facture, par le calcul de la facture (l. 24 ; tour 4). Une facture remboursée en entier rend ainsi exactement son HT et sa TVA (100 commissions à 20 % : 3,67 € de TVA, et non 100 × 0,04 € = 4,00 €).
- **l. 31, 32 et 33.** Il y a trois tables au lieu de quatre : `commissions_paiement_en_ligne`, `commissions_mois` et `remboursements_commissions`, toutes avec leur sécurité au niveau des lignes, la lecture, l'ajout et la mise à jour, jamais la suppression, et le contrôle de `app:verifier-isolation`. Les colonnes de l'éditeur perdent le « prix HT » et la « somme rendue ». Le rapprochement suit le nouveau titre.

**Les tâches, les comptes, les tests et les écrans**

- **l. 34, Tâches.** Plus d'expiration à un nouveau taux. Le remboursement d'un trop retenu laisse la place à l'avoir d'une commission remboursée, qui ne lit que les lignes sans avoir de la société, sur leur index partiel.
- **l. 35, Comptes de la société.** Le HT et la TVA font ensemble la somme retenue. Une commission remboursée revient en `4711` jusqu'à son avoir (et `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et 40 le disent aussi, ci-dessous).
- **l. 37, Tests.** Les tests du trop retenu s'enlèvent. S'ajoutent ceux du calcul : totaux avec et sans HT exact, forfait propre de test de 0,15 € à 20 % (multiple impair de 0,03 €) avec un nombre impair de paiements, deux taux, lignes sans TVA, six décimales, profil et cadre. S'ajoutent aussi ceux du remboursement fait hors de PILIQI : sa ligne écrite une fois, ses contraintes et déclencheurs (même `fr_`, total au-delà de la somme retenue, avoir écrit deux fois, changement ou suppression), l'avoir avant et après « Marquer traitée », le remboursement d'une commission introuvable, l'isolation et `app:verifier-isolation` sur les trois tables, deux avoirs de la même facture en même temps, et ses avoirs tirés du cumul. S'ajoutent au second tour : chaque ligne à au plus 1,6 centime de quantité × prix unitaire (1,5 avant le tour 4), celle d'un avoir à au plus 2 centimes, et la TVA de chaque avoir à un centime au plus par ligne de son HT × taux arrondi au centime (tour 4, défaut 5). S'ajoute au tour 4 le total de 4,40 € à 8,5 % : 4,05 € HT + 0,35 €, le centime à la charge de l'éditeur. Aucun prix public n'y est écrit.
- **l. 38, Écrans.** S'ajoute le PDF de l'avoir. Disparaissent la phrase du trop retenu et la note du virement.

### `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et 40 (second tour)

- **l. 37, Paiement en ligne.** Une commission que l'éditeur rembourse revient dans un versement de Stripe et attend son avoir de PILIQI en `4711`, motif « Commission de PILIQI remboursée, avoir attendu », que solde cet avoir.
- **l. 40, Compte d'attente.** La ligne ne laissait entrer en `4711`, hors « Mettre en attente », que les parts qui attendent leur facture et en sortent par son paiement : un code qui la suivrait refuserait l'écriture de `commission-paiement-en-ligne.md` l. 35. La commission remboursée y entre à l'affectation du versement, avec son motif, et en sort par son avoir ; la clôture reste refusée tant que `4711` n'est pas soldé, « parts qui attendent leur facture ou leur avoir comprises ». Avec l'option a de QW30-7 bis, la clôture de la société attend donc l'avoir des deux opérateurs ; avec l'option c, qui tient la comptabilité classerait la somme à la main (dit dans QW30-7 bis).
- Le fichier passe de 24 995 à 25 359 caractères et garde ses 61 lignes.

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
  - le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30, qui ne fixe aucun sens d'arrondi, pas plus que le § 330 de BOI-TVA-DECLA-30-20-20-10), le HT le plus haut dont la somme avec sa TVA arrondie ne dépasse pas la somme retenue, la TVA égale au reste, le centime à la charge de l'éditeur, et la TVA mentionnée due (CGI, art. 283, 3) ; la lecture du § 330 par Claude s'enlève au tour 4 ;
  - la déduction par la société de la TVA écrite au-dessus de celle que contient le prix, pour les deux options de QW30-6 bis (CJCE, 13 décembre 1989, Genius Holding, C-342/87 ; CJCE, 5 mars 2009, Wetherspoon, C-302/07, méthodes d'arrondi laissées aux États membres), ajoutée au tour 4 ;
  - BR-CO-10 et les lignes par cumul ; au flux 2, BR-CO-17 sans objet dans le profil EXTENDED-CTC-FR, que toute plateforme agréée doit savoir traiter (XP Z12-014), et la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9) ;
  - BR-O-11 ;
  - BR-FR-CO-09 de XP Z12-012, annexe A, et XP Z12-014, cas n° 2, qui excluent le montant de l'arrondi (BT-114, que la colonne CIUS de l'annexe A dit non appliqué en France, nommé au tour 3) ; BR-CO-16, que les annexes ne cochent pas pour ce profil mais que son schematron FNFE garde, bloquante, et que le calcul tient (BT-115 = BT-112 − BT-113 = 0) ;
  - l'avoir d'une commission remboursée, réduction de prix qui réduit la base (CIBS, art. L. 213-70, lu dans le glossaire BOI-ANNX-000514 ; directive 2006/112/CE, art. 90), la TVA mentionnée restant due jusqu'à l'avoir (directive, art. 203), nommés au tour 3 ;
  - la vérification, avant le code, de ce qu'acceptent le portail public au flux 1 (ses tables se contredisant, références exactes), SUPER PDP et la plateforme de réception de la société, SUPER PDP ou une autre après une déconnexion (rejet 213), et le refus de l'acheteur (statut 210, motif CALCUL_ERR ; PU_ERR ne servant qu'à un litige ou à une approbation partielle), pour trois écarts : la TVA d'un total sans HT exact, le montant d'une ligne face à quantité × prix unitaire (R120, citée par l'annexe A dans sa seule colonne CIUS, bloquante chez Peppol avec 0,02 € de tolérance, au plus 1,6 centime sur une facture et 2 sur un avoir) et la TVA d'un avoir tirée du cumul, à tout taux, avec, ajouté au tour 4, l'avoir d'une ligne né d'un remboursement partiel qui s'écarte d'un peu plus d'un centime de son HT × taux sans arrondi (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais), toujours dans la forme arrondie du schematron FNFE ;
  - en cas de refus, la facture suit la réponse à QW30-6 bis, l'avoir celle à QW30-7 bis.
- **W30-5.** L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue, et la commission remboursée, son attente en `4711`, qui retient la clôture, et son avoir.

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
  - le calcul, le centime à la charge de l'éditeur, la forme des lignes, le profil et le cadre ;
  - un nouveau taux, sans rien rendre ni réclamer ;
  - les textes de l'annonce et des conditions générales ;
  - à `abonnements-formules.md` l. 53, l'exception de la commission TTC à « tous les prix s'affichent hors taxes » ; la commission TTC elle-même reste une décision de l'éditeur ;
  - `remboursements_commissions`, l'avoir rangé dans `factures_editeur`, l'avoir et les tests.
- **QW30-1, QW30-3 et QW30-5** disparaissent des règles.
- **QW30-6 bis** (le centime qui ne tombe pas juste, et son sens : option a, le centime toujours à la charge de l'éditeur, ou option e, la TVA que contient la somme, arrondie au plus près ; lettres échangées au tour 4) et **QW30-7 bis** (l'avoir d'une commission remboursée à la main) sont posées. Leur option a est appliquée en attendant.

## Contrôles faits

**Le contrôle du lot 1** (`propositions-lot1/outils/controle.py`, laissé tel quel) donne 41 erreurs (21 « questions doit être une liste de QW30-n » et 20 « cité, sans sa question dans questions-lot1.md » ; sortie dans `travail/tour2/controle-lot1-original.txt`). Toutes viennent de ses deux contrôles propres au lot 1 :

- les numéros « bis », qu'il refuse (« questions doit être une liste de QW30-n ») ;
- les questions qu'il ne cherche que dans `questions-lot1.md`.

Aucun autre contrôle n'échoue : « avant » mot pour mot, puce gardée, une seule ligne, pas de date ni de code d'étude, pas de citation de l'éditeur, taille.

**Sa copie adaptée** (`outils/controle.py`) donne « AUCUNE ERREUR ». Elle se distingue de l'original de quatre façons :

- elle lit `questions-lot1bis.md` et `questions-lot1.md` ;
- elle admet « bis » ;
- elle cherche en plus les restes de l'ancienne commission : « 0,20 € HT » hors les factures en plus, « 0,24 € », « 0,22 € » hors du fichier de la commission, « trop retenu », « somme rendue », « prix HT », anciens titres, QW30-1, QW30-3 et QW30-5 ;
- elle vérifie que chaque fichier garde son nombre de lignes.

Sur les règles d'avant la proposition, elle trouve 94 restes. Elle n'en trouve aucun après. Relancée au tour 3 sur la proposition refaite (`outils/fabriquer_proposition.py`, seule l'entrée de `lois-a-relire-suite.md` l. 18 change) : « AUCUNE ERREUR ». Relancée au tour 4 sur la proposition refaite (entrées de `commission-paiement-en-ligne.md` l. 24, 30 et 37 et de `lois-a-relire-suite.md` l. 18 changées) : « AUCUNE ERREUR » (`travail/tour4/controle-seul.txt`) ; avec le lot 2 (`travail/tour4/controle-avec-lot2.txt`) et avec le lot 2 bis (`travail/tour4/controle-avec-lot2bis.txt`), 54 messages chacun, aucun sur une entrée du lot 1 bis. Lancée sur les deux propositions ensemble (`travail/tour3/controle-avec-lot2.txt`), elle donne 54 messages, tous sur des entrées ou des lignes du lot 2, aucun sur une ligne du lot 1 bis : la forme de ses numéros de questions et son propre fichier de questions, les lignes du tableau que le lot 2 ajoute à `CLAUDE.md`, et des « part rendue » d'acomptes du cabinet, faux amis de « somme rendue ».

**Application** (`outils/appliquer.py`, qui n'efface rien) :

- 52 entrées, 17 fichiers touchés, chacun avec le même nombre de lignes, chacun sous 40 000 caractères (`LC_ALL=C.UTF-8 wc -m`) ; les plus grands des fichiers touchés : `commission-paiement-en-ligne.md` 39 923 (39 727 avant le tour 4), `tables-de-la-base.md` 38 816, `administration-de-l-editeur.md` 38 790, `integrations-et-paiement-en-ligne.md` 38 764, `abonnements.md` 38 383 ;
- appliquée avec le lot 2 (`sortie-avec-lot2/`, refaite au tour 3 avec sa proposition du moment, datée du 24/12 à 14 h 06 UTC et copiée dans `travail/tour3/proposition-lot2-1412.json` : 141 entrées sur 38 fichiers, dont 89 du lot 2), aucune ligne commune aux deux lots et tous les fichiers sous 40 000 (les plus grands : `cabinets.md`, 39 989, et `vitesse-et-tables-de-totaux.md`, 39 907, que le lot 1 bis ne touche pas) ; `sortie/` et `sortie-avec-lot2/` sont identiques à des applications faites sur des copies neuves (`travail/tour3/sortie/`, `travail/tour3/sortie-avec-lot2/`) ; tailles de chaque fichier, avant et après : fin de `releve-lignes.md`. Au tour 4, `sortie/` et `sortie-avec-lot2/` sont refaites par-dessus (seuls les fichiers copiés s'y réécrivent) et identiques aux applications faites sur des copies neuves (`travail/tour4/sortie-seul/`, `travail/tour4/sortie-avec-lot2/`) ; la proposition s'applique aussi avec celle du lot 2 bis, datée du 24/12 à 14 h 46 UTC et copiée dans `travail/tour4/proposition-lot2bis-1446.json` (89 entrées sur 31 fichiers ; 141 entrées sur 38 fichiers en tout ; `travail/tour4/sortie-avec-lot2bis/`), sans ligne commune, tous les fichiers sous 40 000 (les plus grands : `cabinets.md` 39 989, `commission-paiement-en-ligne.md` 39 923, `vitesse-et-tables-de-totaux.md` 39 907).
- **à corriger dans le lot 2, avant son commit** (défaut 4 du tour 3 ; le lot 1 bis n'écrit pas dans son dossier) : son fichier nouveau `cabinets-suite.md`, ligne 31, texte de la page de l'invitation d'un cabinet, dit « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne ». Une fois les deux lots appliqués, ce « HT » contredit la commission, une somme TTC que chaque texte dit TTC (`commission-paiement-en-ligne.md` l. 28, décision de l'éditeur). Ce premier « [prix] HT » devient « [prix] TTC » ; le « [prix] HT par mois » de « Votre comptable », prix d'une fonction, reste HT. C'est la seule entrée du lot 2 qui dit la commission en HT (recherche dans ses 89 entrées). Défaut D3 du tour 4 : la proposition du lot 2 bis (`../propositions-lot2bis/proposition.json`, 89 entrées) porte la même phrase dans `cabinets-suite.md`, à corriger de même avant la fusion.
- **à traiter dans un lot suivant** (défaut D6 du tour 4, règle d'avant ce lot) : ce que fait l'éditeur d'une entrée « Aucun passage » dont la société est connue (`administration-de-l-editeur.md` l. 91, `commission-paiement-en-ligne.md` l. 33). La question à poser à l'éditeur est prête dans `reponses-tour4.md`.

**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». Le quatrième tour fait de l'option a (le centime toujours à la charge de l'éditeur) la manière des points 1 à 13, échange les lettres a et e dans les textes (les noms des fonctions gardent les anciennes, comme le dit l'en-tête) et ajoute le point 15 : la TVA écrite face à la TVA contenue pour les deux options (déduction), la tolérance BR-FREXT-S-09 sous la forme non arrondie du texte de l'annexe A, pour les factures (au plus 0,710 centime, toujours tenue) et pour les avoirs (d'une ligne nés d'un `fr_` partiel : 136 sur 243 645 à 8,5 %, 922 sur 244 250 à 21 %, aucun à 20 %, jusqu'à 1,065 et 1,160 centime ; jamais hors de la forme arrondie), avec leurs plus petits exemples. Ses nombres changent là où la facture et les avoirs suivent l'option a : borne des lignes 1 + (0,5 + t) ÷ (1 + t) centime au lieu de 1,5 ; BR-CO-17 strict au plus 0,585 centime à 8,5 % au lieu de 0,540 ; 300 000 mois à deux prix, 1,2661 centime au lieu de 1,2810 ; avoirs d'une commission qui s'écartent de BR-CO-17 strict à 8,5 %, 27,6 % au lieu de 27,7 %. Lettres d'avant le tour 4 dans ce qui suit. Le troisième tour y ajoute, à la fin, avec ses propres graines de hasard (la sortie d'avant reste identique, octet pour octet) : le sens du centime de l'option a (au-dessous de « HT × taux arrondi » dans 829 totaux sur 1 567 sans HT exact de 1 à 20 000 paiements, 4 147 sur 7 834 de 1 à 100 000, à 8,5 % avec 0,22 €) ; l'option e, vérifiée de 1 à 100 000 paiements pour quatre prix et cinq taux (somme égale à la retenue, jamais négative, TVA un centime au-dessus du calcul sur le HT et égale à celle de la piste du montant de l'arrondi, tolérance tenue, au plus 0,54 centime au-dessus de la TVA contenue à 8,5 %), ses lignes (borne 1 + (0,5 + t) ÷ (1 + t) centime, sous 1,6 centime aux taux français) et ses avoirs tirés du cumul (569 693 avoirs, factures rendues exactement). Le second tour y ajoute : l'écart d'une ligne à quantité × prix unitaire, sa borne prouvée (1,5 centime ; 2 sur un avoir) et ses essais (un prix, deux prix en blocs, 300 000 mois à deux prix mêlés, 1 077 757 avoirs de plusieurs lignes) ; l'option d (prix unitaire égal au montant de la ligne) ; les avoirs tirés du cumul face à BR-CO-17 strict ; la tolérance BR-FREXT-S-09 contrôlée telle que l'écrit le schematron de la FNFE. Le premier tour y avait ajouté l'écart de la TVA à « HT arrondi × taux », toujours sous un centime (TVA contenue dans le prix TTC), la piste du montant de l'arrondi écartée par BR-FR-CO-09 et le cas n° 2, et les prix de 0,01 € à 0,60 € dont un total n'a ni HT exact ni partage, à 20 %, 8,5 %, 21 %, 9 % et 10 %, avec la période qui rend ce calcul valable pour tout nombre de paiements.
