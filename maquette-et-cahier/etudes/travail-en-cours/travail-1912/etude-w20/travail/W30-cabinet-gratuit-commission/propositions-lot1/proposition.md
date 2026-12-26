# W30 · lot 1 · proposition de règles : commission du paiement en ligne, paiement par lien au forfait, cabinet gratuit, place des dépôts du cabinet

## Le sens du lot

1. Chaque paiement réussi par un lien Stripe donne à PILIQI une commission de 0,20 € HT, pour toute société, cabinet d'expertise comptable compris, en plus des frais de Stripe ; Stripe la retient sur le paiement et la verse au compte de l'éditeur.
2. La somme retenue est ce prix plus la TVA du territoire de l'établissement du paiement, arrondie au centime supérieur : 0,24 € en métropole et en Corse, 0,22 € en Guadeloupe, en Martinique et à La Réunion, 0,20 € là où il n'y a pas de TVA. Le prix HT et le taux se figent quand la page de paiement s'ouvre ; la commission naît de la notification du paiement, une par passage, retrouvée ensuite par son `payment_intent`, jamais créée deux fois.
3. Chaque mois, au calendrier de Paris, la société reçoit à part une facture des commissions, déjà payée ; la TVA s'y calcule par taux ; ce que l'arrondi a retenu en trop s'y dit « à rendre », puis se rend chez Stripe, chaque tentative relisant ce qui est déjà rendu, un remboursement fait hors de PILIQI ne se notant jamais comme un remboursement de PILIQI, ou, à défaut, par un virement de l'éditeur noté par deux opérateurs ; une hausse légale du taux ne se réclame jamais : une remise garde le TTC de chaque taux au plus ce que Stripe a retenu sur ses lignes.
4. La commission reste due sur un paiement remboursé ou contesté ; elle n'a ni la remise de l'année ni de place dans le plafond de 79 € ; son prix se garde et se change comme tout prix de PILIQI.
5. Chaque commission se lit dans l'espace de l'éditeur, à l'onglet « Commissions » de « Factures de PILIQI », sans client, sans identifiant de Stripe, sans montant du paiement.
6. « Paiement par lien » quitte la carte et entre dans le forfait ; sa bulle « i » annonce la commission ; la carte compte désormais huit fonctions.
7. Le propriétaire accepte la commission avant de connecter son compte Stripe, et la page « Paiement en ligne » de l'établissement la rappelle ; ni la page du lien, ni sa fenêtre, ni ses e-mails ne la montrent au client.
8. Le cabinet d'expertise comptable a PILIQI gratuit, sans condition, sans limite de membres ni de place ; il ne paie que la commission de ses propres paiements en ligne, sur une ligne d'abonnement sans prix ni moyen de paiement.
9. Ce que le cabinet lié ou l'expert-comptable déclaré dépose chez un client compte dans la place de ce client et ne se refuse jamais, même au-delà de 100 % ; place pleine, seuls les dépôts de la société elle-même se refusent, pièces jointes de ses échanges avec son cabinet comprises, « Paie » compris, et ce qui ne compte jamais ne compte pas non plus déposé par le cabinet.
10. Deux fichiers naissent, `commission-paiement-en-ligne.md` et `lois-a-relire-suite.md` ; la commission se code avec la facturation de PILIQI (étape 12, lot L83) ; la fin du dossier non lié, les honoraires aux seuls clients liés et la fin du lien attendent le lot 2.

## Comment lire ce document

- **140 entrées sur 30 fichiers.**
  - 137 lignes remplacées sur place.
  - 1 ligne ajoutée à la fin d'un fichier (`nouveau-piliqi.md`).
  - 2 fichiers nouveaux.
  - Aucune ligne n'est retirée. Aucune ligne n'est ajoutée au milieu d'un fichier, hors les deux lignes du tableau de CLAUDE.md (celles des deux fichiers nouveaux), qui s'ajoutent dans le tableau, chacune avec la ligne qu'elle suit (entrées CLAUDE.md l. 84 et 90).
- **Source.** Le fichier exact est `proposition.json`, dans le même dossier. Chaque « avant » y est la ligne du dépôt au commit `84734c3d`, mot pour mot. Rien n'est encore écrit dans le dépôt.
- **Contrôle.** `python3 -I outils/controle.py proposition.json` répond : « AUCUNE ERREUR ». Ce contrôle vérifie notamment :
  - chaque « avant » ;
  - les tailles, toutes sous 40 000 caractères ;
  - qu'il ne reste rien de « Paiement par lien » comme fonction, de « neuf fonctions » ni de l'abonnement à part du cabinet ;
  - les marques, les dates, les codes de l'étude et les citations de l'éditeur ;
  - la ligne du tableau de CLAUDE.md et la phrase « au début de chaque lot ».
- **Fusion des deux groupes.**
  - Le groupe G1 (commission, forfait, abonnements, espace de l'éditeur, isolation, tables, vitesse) et le groupe G2 (cabinet, place des documents, charges, feuille de route, écrans) ne touchent aucun fichier commun. Il n'y avait donc aucune ligne en double.
  - Un conflit de sens a été réglé à la fusion : `facture-electronique.md`, lignes 45 et 50, proposaient « Abonnements et logiciels » pour toute facture de PILIQI, alors que la facture des commissions reçoit « Frais bancaires ». Chaque ligne garde désormais les deux besoins.
  - Deux entrées ont été ajoutées pour cela : `facture-electronique.md`, lignes 45 et 50.
  - Trois entrées ont été complétées à la fusion. Chaque raison le dit (« À la fusion : … ») :
    - `commission-paiement-en-ligne.md` : « Tests » et « Écrans » nomment l'entrée du trop retenu dans « À traiter » de l'éditeur et la note de son virement par deux opérateurs, que d'autres règles créent ; « Tests » ajoute le paiement du plus petit montant que Stripe accepte ; la marque de « Facture du mois » range « une ligne par paiement » dans la part de l'éditeur ;
    - `lois-a-relire-suite.md` : W30-1 nomme aussi le montant minimal d'un paiement chez Stripe ;
    - la ligne de fin de `nouveau-piliqi.md` : la liste des écrans en attente d'image nomme les deux mêmes écrans de l'éditeur.
- **Couverture.** `couverture-lot1.tsv` a 52 lignes de plus. Deux viennent de la fusion : `facture-electronique.md` l. 45 et les compléments de la fusion. Les cinquante autres donnent sa ligne à chaque point des § 2.2 à 2.9 de la critique du relevé, que la couverture ne comptait pas encore. La ligne de `facture-electronique.md` l. 50 (relevé C24) passe au lot 1.
  - Chaque point du plan du lot 1 (133) a son entrée.
  - Chaque entrée de `releve-regles.md` (150) et de `releve-regles-cabinet.md` (161) a sa ligne. Chaque point de la critique du cabinet, de la critique du plan et de la critique du relevé (B1 à B6, § 2.1 à 2.9) en a une aussi.
  - `outils/controle_plan.py` répond « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Écarts au plan.** Ceux qui sont voulus sont dits dans la raison de chaque entrée. Ils sont aussi listés dans `notes-G1.md` (19 écarts) et `notes-G2.md` (25 écarts).
- **Tour 1 de la relecture.** Les 28 défauts de la relecture sont traités. La copie d'avant est dans `avant-correction-tour1/`, et `reponses-tour1.md` dit, défaut par défaut, ce qui a changé et où, avec les précisions et les écarts de forme, et leur preuve. Deux entrées s'ajoutent, hors du plan du lot 1, pour les pièces jointes de la société dans les échanges de son cabinet : `isolation-cabinets.md` l. 58 (leur taille comptée chez la société) et `conservation-et-effacements.md` l. 41 (leur ligne d'envoi gardée autant qu'elles). Trois questions s'ajoutent : QW30-2 à QW30-4. Chaque raison changée finit par « Tour 1 : … ».
- **Tour 2 de la relecture.** Les neuf défauts du tour 2 sont traités. La copie d'avant est dans `avant-correction-tour2/`, et `reponses-tour2.md` dit, défaut par défaut, ce qui a changé et où, avec les choix faits. Une entrée s'ajoute : `place-des-documents.md` l. 17 (effacement, dix ans après son écriture, de la ligne d'envoi gardée d'une pièce jointe de la société dans un échange de son cabinet). Cette ligne d'envoi, « gardée autant qu'elles » au tour 1, se garde désormais dix ans après son écriture. Le plan et sa couverture ne changent pas : `outils/controle_plan.py` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Tour 3 de la relecture.** Les neuf défauts du tour 3 sont traités ; aucun n'est jugé faux. La copie d'avant est dans `avant-correction-tour3/`, et `reponses-tour3.md` dit, défaut par défaut, ce qui a changé et où, avec les choix faits. Deux entrées s'ajoutent : `administration-de-l-editeur.md` l. 31 (« Marquer traitée », par un seul opérateur, clôt une entrée de « À traiter » de la commission) et `tables-de-la-base.md` l. 147 (la fonction qui écrit une alerte de l'éditeur rend, pour une alerte de la commission, celle de même nature et de même référence qui existe déjà). Ce que dit chaque entrée de « À traiter » de la commission, son unicité et sa fin se réunissent dans `administration-de-l-editeur.md` l. 91, ce qui garde `commission-paiement-en-ligne.md` sous 40 000 caractères. Le plan et sa couverture ne changent pas : `outils/controle_plan.py` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Tour 4 de la relecture.** Les cinq défauts du tour 4 sont traités ; aucun n'est jugé faux. L'autre option du défaut 2 (montrer le `fee_` dans l'entrée d'un paiement illisible) n'est pas soumise à l'éditeur : elle ne permet pas la vérification demandée, preuve dans `reponses-tour4.md` ; le tour 5 la retient pourtant, pour une autre raison : retrouver chez Stripe la commission à vérifier ou à rendre. La copie d'avant est dans `avant-correction-tour4/`, et `reponses-tour4.md` dit, défaut par défaut, ce qui a changé et où, avec les choix faits. Aucune entrée ne s'ajoute ; six entrées changent : `administration-de-l-editeur.md` l. 31, 46 et 91, `tables-de-la-base.md` l. 147, `isolation-et-lectures.md` l. 81 et `commission-paiement-en-ligne.md`. Les tests de la file « À traiter » de la commission s'écrivent à la fin de `administration-de-l-editeur.md` l. 91 ; `commission-paiement-en-ligne.md` y renvoie et reste sous 40 000 caractères. Le plan et sa couverture ne changent pas : `outils/controle_plan.py` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Tour 5 de la relecture.** Les cinq défauts du tour 5 sont traités ; aucun n'est jugé faux. Pour le défaut 2, l'option a (montrer le `fee_` dans les entrées « Aucun passage » et « Paiement illisible ») est appliquée : elle ne change aucune règle d'argent ; l'option b (une telle commission ne se rend jamais à la main) toucherait à l'argent et n'est pas prise. La copie d'avant est dans `avant-correction-tour5/`, et `reponses-tour5.md` dit, défaut par défaut, ce qui a changé et où. Aucune entrée ne s'ajoute et aucune marque ne change ; quatre entrées changent : `administration-de-l-editeur.md` l. 91, `tables-de-la-base.md` l. 147, `vitesse-et-tables-de-totaux.md` l. 88 et `commission-paiement-en-ligne.md` (« Tables du trop retenu » et « Lectures hors portée »). Chaque raison changée finit par « Tour 5 : … ». Le plan et sa couverture ne changent pas : `outils/controle_plan.py` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Tour 6 de la relecture.** Les cinq défauts du tour 6 sont traités ; aucun n'est jugé faux. Pour le défaut 1, l'option a (montrer le `fee_` dans l'entrée d'un écart) est appliquée : elle ne change aucune règle d'argent ; l'option b (dire pourquoi l'éditeur n'aurait jamais à retrouver chez Stripe la commission d'un écart) n'est pas prise. La copie d'avant est dans `avant-correction-tour6/`, et `reponses-tour6.md` dit, défaut par défaut, ce qui a changé et où. Aucune entrée ne s'ajoute et aucune marque ne change ; quatre entrées changent : `administration-de-l-editeur.md` l. 91 (le `fee_` de l'entrée d'un écart), `tables-de-la-base.md` l. 147 (fermeture demandée pour le seul en-tête qui a son entrée, et test de concurrence de l'ordre des verrous), `commission-paiement-en-ligne.md` (« Tables de la commission » nomme l'index partiel (identifiant du compte connecté, date) parmi ceux de la fonction de « Naissance » ; le fichier fait 39 998 caractères) et `vitesse-et-tables-de-totaux.md` l. 88, dont la raison seule change. Chaque raison changée finit par « Tour 6 : … ». Le plan et sa couverture ne changent pas : `outils/controle_plan.py` répond toujours « AUCUNE ERREUR (134 entrées, 6 points de droit, 656 lignes de couverture) ».
- **Tour 7 de la relecture.** Le défaut du tour 7 (T6-1) est traité ; il n'est pas jugé faux. Ses parties (a) et (b) sont appliquées mot pour mot : le test de concurrence de `tables-de-la-base.md` l. 147 ne vise plus, pour une note et un remboursement de PILIQI noté, que le cas où ils soldent ensemble le reste, dont l'issue ne dépend pas de l'ordre des transactions ; dans `commission-paiement-en-ligne.md` (« Arrondi et trop retenu »), le reste n'entre dans « À traiter » qu'après une relecture chez Stripe, même quand le résultat de la tentative est noté, et « Tests » le vérifie après une erreur 500. Sa partie (c) touche à l'argent : une question s'ajoute, QW30-5 (ce que deviennent les centimes rendus deux fois quand Stripe crée un remboursement de PILIQI après que le reste est rendu), et les règles n'en écrivent que la part sans argent : ce remboursement n'est jamais noté, ne change aucune somme et entre une seule fois dans « À traiter » (`commission-paiement-en-ligne.md`, « Arrondi et trop retenu » ; `administration-de-l-editeur.md` l. 91 ; `demandes-repetees.md` l. 31 ; `tables-de-la-base.md` l. 147, avec son test). Pour que cette entrée nouvelle ne rende aucune autre ligne fausse, `administration-de-l-editeur.md` l. 46 et les règles « Tests » et « Écrans » de la commission nomment « les entrées de « À traiter » de la commission » au lieu d'en refaire la liste, « Rapprochement de chaque nuit » renvoie à « Arrondi et trop retenu » pour noter un remboursement de PILIQI, `demandes-repetees.md` l. 31 dit que ce remboursement ne se note pas, et la ligne de fin de `nouveau-piliqi.md` nomme l'écran nouveau. L'option a de QW30-1 dit aussi la relecture. La copie d'avant est dans `avant-correction-tour7/`, et `reponses-tour7.md` dit ce qui a changé et où. Aucune entrée ne s'ajoute ; six entrées changent : `administration-de-l-editeur.md` l. 46 et l. 91, `commission-paiement-en-ligne.md` (« Arrondi et trop retenu », « Rapprochement de chaque nuit », « Tests », « Écrans »), `demandes-repetees.md` l. 31, la ligne de fin de `nouveau-piliqi.md` et `tables-de-la-base.md` l. 147. Aucune marque ne change, hors QW30-5 nommée dans la marque de la commission de `administration-de-l-editeur.md` l. 91. Chaque raison changée finit par « Tour 7 : … ». Le plan et sa couverture ne changent pas.
- **Codes cités dans les raisons.** Les codes P, Q, K, C, PO, N, B et DROIT n'apparaissent jamais dans les règles ; QW30-1 à QW30-5 et W30-1 à W30-8 y apparaissent, comme renvois.
  - P1 à P8 : questions d'argent, acceptées par l'éditeur, donc écrites comme ses décisions.
  - Q1 à Q7, Q12 et Q13 : options de Claude, appliquées par ce lot ; Q8 à Q11 (naissance du dossier, fin du lien, foyer fiscal, « déjà sur PILIQI ») relèvent du lot 2.
  - K1 à K8 et C1 à C23 : points de la critique du cabinet ; PO1 à PO15 et N1 à N10 : points du relevé du cabinet.
  - B1 à B7 et N1 à N19 : défauts de la critique du plan.
  - DROIT-a à DROIT-f : points de droit du plan.
  - QW30-1 à QW30-5 : les questions encore ouvertes, chacune avec son option a, appliquée en attendant la réponse, pour QW30-5 dans sa seule part sans argent (`questions-lot1.md`).
  - W30-1 à W30-8 : lois à relire, dans `lois-a-relire-suite.md`.
  - Abréviations des points du plan : ab = `abonnements.md`, af = `abonnements-formules.md`, in = `integrations-et-paiement-en-ligne.md`, pd = `place-des-documents.md`, etc.

## À signaler à l'éditeur

Les cinq questions ouvertes sont plus bas (« Les questions »). Ces points-ci se lisent avec les règles proposées.

- **Plafond de 79 € HT.** « Paiement par lien » étant au forfait, le forfait et les huit fonctions coûtent 82 € HT par mois si « Stockage » garde son prix proposé de 5 €. Le plafond ne joue donc plus que pour une société qui prend les huit fonctions, et pour 3 € au plus ; sans une seule d'entre elles, le total est d'au plus 77 €. Les règles n'écrivent jamais « 82 € » : l'exemple du plafond (abonnements-formules.md, l. 54) dit qu'il compte « Stockage » à son prix proposé de 5 €. Le plafond de 79 € et les 805,80 € de l'année restent tels que l'éditeur les a décidés.
- **Prix de « Stockage ».** 5 € HT par mois reste une proposition de Claude, à confirmer par l'éditeur (abonnements-formules.md, l. 19, inchangée sur ce point).
- **Comptes de la commission chez la société.** Le type proposé à l'import de la facture des commissions est « Frais bancaires », dont la liste de PILIQI donne le compte `627`. L'option de Claude (Q6) disait `6278` : les règles gardent le type « Frais bancaires » de la liste en vigueur (`627`) et laissent le choix entre `627`, `6278` et `6511` à l'expert-comptable, avec le passage par `4711` et le rattachement du dernier mois d'un exercice (`lois-a-relire-suite.md`, W30-5).
- **Passage payé après un changement de prix ou de taux.** À la date d'effet d'un nouveau prix ou d'un nouveau taux, les passages ouverts expirent. Un passage payé juste avant son expiration se facture au prix HT figé à son passage et au taux du jour du paiement : un taux plus bas laisse un trop retenu, rendu ; un taux plus haut donne une remise qui garde le TTC de ce taux au plus ce que Stripe a retenu sur ses lignes, taux par taux, sans compensation entre taux (QW30-3). Ce cas est très rare.
- **Calendrier de la facture du mois.** La date et le mois d'une commission suivent l'heure de Paris, celle de l'éditeur : un paiement fait outre-mer, le soir du dernier jour d'un mois, va sur la facture du mois suivant. W30-2 et W30-4 font relire ce point au lot.
- **Lignes sans TVA.** Pour un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, la ligne relève-t-elle de la facture électronique ou de l'e-reporting ? W30-4 le fait relire au lot.
- **Ordre des experts-comptables.** Conseil de Claude (Q12), qui n'est pas une règle : poser par écrit à l'Ordre la question de la gratuité sans condition offerte aux cabinets. Aucune règle ne dit que l'Ordre l'a validée (abonnements-formules.md, l. 53). L'élément W30-8 de `lois-a-relire-suite.md` cite l'ordonnance n° 45-2138 (art. 22 et 24) et le décret n° 2012-432 (art. 145, 146 et 155 à 157), relus dans la base LEGI de la DILA ; le risque principal est l'art. 24 (rémunération indirecte d'un tiers).
- **Montant minimal d'un paiement chez Stripe.** Les règles du lien de paiement ne disent pas encore ce que fait un restant dû inférieur au plus petit paiement que Stripe accepte ; c'est un point du lien lui-même, hors de la commission. La commission reste toujours plus petite que ce minimum à son prix actuel, mais un forfait propre pourrait la fixer plus haut. W30-1 demande de relire ce minimum sur la documentation de Stripe au lot du code, et « Tests » couvre le plus petit paiement accepté.
- **Facture électronique, lignes 45 et 50.** Elles proposaient « Abonnements et logiciels » pour toute facture de PILIQI, ce qui contredisait le type « Frais bancaires » de la facture des commissions. La fusion les corrige (deux entrées ajoutées, ci-dessous).

## Tailles des fichiers touchés

| Fichier | Entrées | Avant (caractères) | Après (caractères) |
|---|---|---|---|
| `CLAUDE.md` | 9 | 22 430 | 23 362 |
| `.claude/feuille-de-route.md` | 2 | 23 438 | 23 949 |
| `.claude/rules/abonnements-formules.md` | 15 | 34 475 | 37 173 |
| `.claude/rules/abonnements.md` | 32 | 33 176 | 38 202 |
| `.claude/rules/activites-et-limites.md` | 1 | 12 088 | 12 201 |
| `.claude/rules/administration-de-l-editeur.md` | 8 | 32 214 | 39 895 |
| `.claude/rules/cabinets.md` | 6 | 39 463 | 39 452 |
| `.claude/rules/charges-et-tva.md` | 3 | 27 360 | 27 794 |
| `.claude/rules/commission-paiement-en-ligne.md` | 1 | nouveau | 39 963 |
| `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md` | 2 | 24 172 | 24 995 |
| `.claude/rules/conservation-et-effacements.md` | 2 | 13 181 | 13 849 |
| `.claude/rules/demandes-repetees.md` | 1 | 20 627 | 21 399 |
| `.claude/rules/demonstration.md` | 1 | 5 698 | 5 861 |
| `.claude/rules/donnees-personnelles.md` | 1 | 18 678 | 18 952 |
| `.claude/rules/ecrans.md` | 1 | 35 427 | 35 636 |
| `.claude/rules/emails-audit-fichiers.md` | 2 | 33 506 | 34 115 |
| `.claude/rules/facture-electronique.md` | 2 | 35 759 | 36 126 |
| `.claude/rules/integrations-et-paiement-en-ligne.md` | 16 | 34 765 | 38 875 |
| `.claude/rules/isolation-cabinets.md` | 2 | 28 977 | 30 488 |
| `.claude/rules/isolation-et-lectures.md` | 4 | 27 514 | 30 006 |
| `.claude/rules/lois-a-relire-suite.md` | 1 | nouveau | 5 559 |
| `.claude/rules/lois-a-relire.md` | 1 | 39 611 | 39 657 |
| `.claude/rules/nouveau-piliqi.md` | 3 | 15 848 | 17 477 |
| `.claude/rules/outillage.md` | 1 | 18 689 | 18 851 |
| `.claude/rules/paiements-et-avoirs.md` | 3 | 23 198 | 23 639 |
| `.claude/rules/place-des-documents.md` | 9 | 19 471 | 25 537 |
| `.claude/rules/societe-et-etablissements.md` | 2 | 34 217 | 34 440 |
| `.claude/rules/tableau-de-bord.md` | 1 | 26 665 | 27 073 |
| `.claude/rules/tables-de-la-base.md` | 3 | 37 448 | 39 917 |
| `.claude/rules/vitesse-et-tables-de-totaux.md` | 5 | 37 810 | 39 817 |

## Les changements, fichier par fichier

Pour chaque ligne, dans l'ordre :

1. **Ce qui change** : chaque passage retiré (−) et ajouté (+), avec les mots qui le précèdent.
2. **Avant** et **Après** : les deux lignes entières.
3. **Raison** : pourquoi la ligne change.

Pour un fichier nouveau, son contenu entier est donné.

### `CLAUDE.md`

#### Ligne 22

**Ce qui change**

- après « …de chaque lot, aussi `.claude/feuille-de-route.md`, » : − « `.claude/rules/nouveau-piliqi.md` et `.claude/rules/lois-a-relire.md`. » ; + « `.claude/rules/nouveau-piliqi.md`, `.claude/rules/lois-a-relire.md` et `.claude/rules/lois-a-relire-suite.md`. »

**Avant**

> Au début de chaque session, lire la note de reprise (`git show origin/claude/pilotage-reprise:notes/REPRISE-2026-11-23.md`), puis `.claude/rules/organisation-du-travail.md` en entier ; au début de chaque lot, aussi `.claude/feuille-de-route.md`, `.claude/rules/nouveau-piliqi.md` et `.claude/rules/lois-a-relire.md`.

**Après**

> Au début de chaque session, lire la note de reprise (`git show origin/claude/pilotage-reprise:notes/REPRISE-2026-11-23.md`), puis `.claude/rules/organisation-du-travail.md` en entier ; au début de chaque lot, aussi `.claude/feuille-de-route.md`, `.claude/rules/nouveau-piliqi.md`, `.claude/rules/lois-a-relire.md` et `.claude/rules/lois-a-relire-suite.md`.

**Raison** : Point CL22. Le nouveau fichier `lois-a-relire-suite.md` se lit au début de chaque lot, comme `lois-a-relire.md` (option a de Claude : entrées nouvelles dans un second fichier).

#### Ligne 37

**Ce qui change**

- après « …cabinet, stock, comptabilité, paiement en » : − « ligne, » ; + « ligne et sa commission, »

**Avant**

> | Vitesse et tables de totaux, suite de « Développement » : lectures de chaque écran, tables de totaux et leur contrôle de chaque nuit, index et lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne, abonnements, graphiques, espace de l'éditeur) | `vitesse-et-tables-de-totaux.md` |

**Après**

> | Vitesse et tables de totaux, suite de « Développement » : lectures de chaque écran, tables de totaux et leur contrôle de chaque nuit, index et lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne et sa commission, abonnements, graphiques, espace de l'éditeur) | `vitesse-et-tables-de-totaux.md` |

**Raison** : Point CL37. vitesse-et-tables-de-totaux.md tient désormais les lectures et index de la commission (`commissions_mois`, `commissions_paiement_en_ligne`). Ligne du tableau : sans marque.

#### Ligne 48

**Ce qui change**

- après « …d'expertise comptable et expert-comptable déclaré, » : + « PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, »

**Avant**

> | Cabinets d'expertise comptable et expert-comptable déclaré, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |

**Après**

> | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |

**Raison** : Point CL48. Décision de l'éditeur : le cabinet a PILIQI gratuit, sans condition ni limite ; la commission se dit au même endroit que « gratuit » (option a de Claude sur « gratuit »). Ligne du tableau : sans marque.

#### Ligne 67

**Ce qui change**

- après « …prix, lectures permises hors portée » : + « ; la commission de chaque paiement en ligne : `commission-paiement-en-ligne.md` »

**Avant**

> | Abonnements : forfait et fonctions de la société, jours et établissements comptés, factures de PILIQI et leur TVA, paiement de l'abonnement, impayé et suspension (dont la suspension par l'éditeur), résiliation, réactivation, changement de prix, lectures permises hors portée | `abonnements.md` |

**Après**

> | Abonnements : forfait et fonctions de la société, jours et établissements comptés, factures de PILIQI et leur TVA, paiement de l'abonnement, impayé et suspension (dont la suspension par l'éditeur), résiliation, réactivation, changement de prix, lectures permises hors portée ; la commission de chaque paiement en ligne : `commission-paiement-en-ligne.md` | `abonnements.md` |

**Raison** : Point CL67. Renvoi seul vers le nouveau fichier de la commission (décision de l'éditeur sur la commission ; fichier à part : option a de Claude).

#### Ligne 68

**Ce qui change**

- après « …Abonnements, suite : le forfait » : − « et les neuf » ; + « (paiement par lien compris) et les huit »
- après « …liens et leur plafond, cabinet » : − « à part, » ; + « gratuit hors la commission de chaque paiement en ligne, »

**Avant**

> | Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, « Stockage » (la place des documents déposés : `place-des-documents.md`), ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |

**Après**

> | Abonnements, suite : le forfait (paiement par lien compris) et les huit fonctions, leurs liens et leur plafond, cabinet gratuit hors la commission de chaque paiement en ligne, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, « Stockage » (la place des documents déposés : `place-des-documents.md`), ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |

**Raison** : Point CL68. Décisions de l'éditeur : « Paiement par lien » entre dans le forfait (huit fonctions) ; cabinet gratuit, la commission dite au même endroit. Ligne du tableau : sans marque.

#### Ligne 84

**Ce qui change**

- après « …signalés, versements | `integrations-et-paiement-en-ligne.md` | » : + « | Commission du paiement en ligne : 0,20 € HT par paiement réussi par un lien, sauf forfait propre, retenue par Stripe, montant et TVA selon le territoire de l'établissement, facture du mois déjà payée, trop retenu à rendre, remboursement et contestation, annonce, tables, rapprochement de chaque nuit, lecture de l'éditeur, comptes de la société, cabinet, tests | `commission-paiement-en-ligne.md` | »

**Avant**

> | Paiement d'une facture par un lien Stripe : compte Stripe de la société connecté par Stripe Connect, compte de plateforme de l'éditeur, lien, passage, notifications, contestations, remboursements signalés, versements | `integrations-et-paiement-en-ligne.md` |

**Après**

> | Paiement d'une facture par un lien Stripe : compte Stripe de la société connecté par Stripe Connect, compte de plateforme de l'éditeur, lien, passage, notifications, contestations, remboursements signalés, versements | `integrations-et-paiement-en-ligne.md` |
> | Commission du paiement en ligne : 0,20 € HT par paiement réussi par un lien, sauf forfait propre, retenue par Stripe, montant et TVA selon le territoire de l'établissement, facture du mois déjà payée, trop retenu à rendre, remboursement et contestation, annonce, tables, rapprochement de chaque nuit, lecture de l'éditeur, comptes de la société, cabinet, tests | `commission-paiement-en-ligne.md` |

**Raison** : Point CL84. La ligne actuelle reste telle quelle ; la ligne du nouveau fichier s'ajoute dans le tableau, juste après celle du paiement par un lien (entrée de deux lignes du tableau, seule forme permise par l'outil). Sans marque, comme toute ligne du tableau. Tour 1 : « sauf forfait propre », le prix de 0,20 € HT ne valant pas pour une société qui a son forfait propre, 0 € compris ; « trop retenu à rendre », la facture ne disant jamais rendu ce qui ne l'est pas encore ; le rapprochement de chaque nuit, règle du fichier, est nommé.

#### Ligne 86

**Ce qui change**

- après « …la cession et au départ, » : − « cabinet, » ; + « dépôts du cabinet chez son client, cabinet sans limite, »

**Avant**

> | Place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », place à la fermeture, à la cession et au départ, cabinet, tests | `place-des-documents.md` |

**Après**

> | Place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », place à la fermeture, à la cession et au départ, dépôts du cabinet chez son client, cabinet sans limite, tests | `place-des-documents.md` |

**Raison** : Point CL86. Décision de l'éditeur : ce que le cabinet dépose chez un client compte dans la place de ce client, jamais refusé ; le cabinet n'a pas de limite de place. Ligne du tableau : sans marque.

#### Ligne 88

**Ce qui change**

- après « …transfert forcé, suspension par l'éditeur, » : + « commissions de chaque société, »

**Avant**

> | Administration de l'éditeur : opérateurs, journal de l'éditeur, accès aux données d'une société, récupération et transfert forcé, suspension par l'éditeur, procédures à l'écran, statistiques, journaux du système, sécurité de son espace, maintenances | `administration-de-l-editeur.md` |

**Après**

> | Administration de l'éditeur : opérateurs, journal de l'éditeur, accès aux données d'une société, récupération et transfert forcé, suspension par l'éditeur, commissions de chaque société, procédures à l'écran, statistiques, journaux du système, sécurité de son espace, maintenances | `administration-de-l-editeur.md` |

**Raison** : Point CL88. Décision de l'éditeur : chaque commission s'affiche dans l'espace de l'éditeur (onglet « Commissions » de « Factures de PILIQI »). Ligne du tableau : sans marque.

#### Ligne 90

**Ce qui change**

- après « …les code | `lois-a-relire.md` | » : + « | Lois à relire, suite : commission du paiement en ligne, cabinet gratuit hors cette commission, et les lots qui suivent | `lois-a-relire-suite.md` | »

**Avant**

> | Lois à relire sur leur source officielle avant le lot qui les code | `lois-a-relire.md` |

**Après**

> | Lois à relire sur leur source officielle avant le lot qui les code | `lois-a-relire.md` |
> | Lois à relire, suite : commission du paiement en ligne, cabinet gratuit hors cette commission, et les lots qui suivent | `lois-a-relire-suite.md` |

**Raison** : Point CL90. La ligne actuelle reste ; la ligne du second fichier des lois s'ajoute dans le tableau, juste après (entrée de deux lignes du tableau). Option a de Claude : lois-a-relire.md ne se partage pas en déplaçant des lignes. Tour 1 : le sommaire qui dit le cabinet gratuit dit la commission au même endroit (règle « Annonce » du nouveau fichier).

### `.claude/feuille-de-route.md`

#### Ligne 26

**Ce qui change**

- après « …PILIQI ne touchant jamais l'argent » : − « (`integrations-et-paiement-en-ligne.md`), avec la fonction « Paiement par lien » (`abonnements-formules.md`). » ; + « du paiement (`integrations-et-paiement-en-ligne.md`), au forfait (`abonnements-formules.md`), ses sessions de paiement se créant ici sans commission : la commission de PILIQI sur chaque paiement (`commission-paiement-en-ligne.md`) se code à l'étape 12, avec la facturation de PILIQI (décision de Claude). »

**Avant**

> 11. [ ] Paiement d'une facture émise par un lien Stripe, sur le compte Stripe de la société, PILIQI ne touchant jamais l'argent (`integrations-et-paiement-en-ligne.md`), avec la fonction « Paiement par lien » (`abonnements-formules.md`). Les connecteurs d'outils comptables ne se font pas ; les autres services extérieurs restent hors de PILIQI tant que l'éditeur ne les a pas acceptés (`outillage.md`) (décision de Claude, option recommandée).

**Après**

> 11. [ ] Paiement d'une facture émise par un lien Stripe, sur le compte Stripe de la société, PILIQI ne touchant jamais l'argent du paiement (`integrations-et-paiement-en-ligne.md`), au forfait (`abonnements-formules.md`), ses sessions de paiement se créant ici sans commission : la commission de PILIQI sur chaque paiement (`commission-paiement-en-ligne.md`) se code à l'étape 12, avec la facturation de PILIQI (décision de Claude). Les connecteurs d'outils comptables ne se font pas ; les autres services extérieurs restent hors de PILIQI tant que l'éditeur ne les a pas acceptés (`outillage.md`) (décision de Claude, option recommandée).

**Raison** : Point fr26. « Paiement par lien » entre dans le forfait (décision de l'éditeur) : la « fonction » disparaît de l'étape 11. La commission (décision de l'éditeur) dépend de la facture du mois et de la facturation de PILIQI de l'étape 12, qui attend Q24.5 : les sessions de l'étape 11 se créent sans commission et la commission se code à l'étape 12 (ordre des étapes : décision de Claude, critique du plan N1, marquée « (décision de Claude) » sur cette seule phrase, aucune question n'ayant été posée à l'éditeur). « l'argent du paiement » : PILIQI reçoit sa commission, jamais l'argent du payeur. La marque de fin, sur les connecteurs, reste telle quelle.

#### Ligne 27

**Ce qui change**

- après « …abonnement, un cabinet d'expertise comptable » : − « selon sa page dédiée » ; + « ayant PILIQI gratuit, hors la commission de ses paiements en ligne ; la commission de chaque paiement en ligne, sa retenue par Stripe, sa facture du mois, le remboursement de son trop retenu, son rapprochement de chaque nuit et l'onglet « Commissions » de l'éditeur (`commission-paiement-en-ligne.md`) »
- après « …acceptée par l'éditeur. Règles : » : − « `abonnements.md` et `abonnements-formules.md`. » ; + « `abonnements.md`, `abonnements-formules.md` et `commission-paiement-en-ligne.md`. »

**Avant**

> 12. [ ] Abonnements SaaS souscrits par chaque société pour ses établissements : forfait, fonctions et leur plafond, options (établissements, comptes, factures en plus), facturation des sociétés par l'éditeur, chaque société payant son propre abonnement, un cabinet d'expertise comptable selon sa page dédiée ; ce qui se facture, d'après les périodes d'activité des établissements tenues depuis l'étape 1, suit `abonnements.md`, « Étape 12 de la feuille de route » ; suspension, résiliation et réactivation au niveau de la société ; page publique des abonnements rédigée depuis `cahier/9-site-public/pages-de-presentation.md`, ses idées acceptées une à une et son image acceptée par l'éditeur. Règles : `abonnements.md` et `abonnements-formules.md`. Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe. Attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (`abonnements.md`) : ses écrans se dessinent dans la maquette, son code ne s'écrit qu'après l'accord (décision de Claude, option recommandée), hors les fonctions de la société et leur garde, qui se codent dès le début du code.

**Après**

> 12. [ ] Abonnements SaaS souscrits par chaque société pour ses établissements : forfait, fonctions et leur plafond, options (établissements, comptes, factures en plus), facturation des sociétés par l'éditeur, chaque société payant son propre abonnement, un cabinet d'expertise comptable ayant PILIQI gratuit, hors la commission de ses paiements en ligne ; la commission de chaque paiement en ligne, sa retenue par Stripe, sa facture du mois, le remboursement de son trop retenu, son rapprochement de chaque nuit et l'onglet « Commissions » de l'éditeur (`commission-paiement-en-ligne.md`) ; ce qui se facture, d'après les périodes d'activité des établissements tenues depuis l'étape 1, suit `abonnements.md`, « Étape 12 de la feuille de route » ; suspension, résiliation et réactivation au niveau de la société ; page publique des abonnements rédigée depuis `cahier/9-site-public/pages-de-presentation.md`, ses idées acceptées une à une et son image acceptée par l'éditeur. Règles : `abonnements.md`, `abonnements-formules.md` et `commission-paiement-en-ligne.md`. Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe. Attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (`abonnements.md`) : ses écrans se dessinent dans la maquette, son code ne s'écrit qu'après l'accord (décision de Claude, option recommandée), hors les fonctions de la société et leur garde, qui se codent dès le début du code.

**Raison** : Point fr27. Le cabinet a PILIQI gratuit, sans condition ni limite (décision de l'éditeur) : « selon sa page dédiée » tombe ; « gratuit » s'écrit avec la commission au même endroit (C12). La commission, sa facture du mois et l'onglet de l'éditeur entrent dans l'étape 12 (critique du plan N1, comme fr26), et le nouveau fichier rejoint les règles de l'étape. Le trop retenu suit l'option a de QW30-1. Gratuité du cabinet : décision de l'éditeur, sans marque ; la marque existante de la ligne (attente de Q24.5) reste.

**Question** : QW30-1

### `.claude/rules/abonnements-formules.md`

#### Ligne 15

**Ce qui change**

- après « …de prix et les lectures » : − « permises » ; + « permises, et avec « Commission du paiement en ligne » (commission-paiement-en-ligne.md), qui garde la commission de chaque paiement en ligne »
- après « …se lit dans un seul » : − « des deux » ; + « de ces »

**Avant**

> Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, « Stockage » (la place des documents déposés : « Place des documents déposés », place-des-documents.md), l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).

**Après**

> Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, « Stockage » (la place des documents déposés : « Place des documents déposés », place-des-documents.md), l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises, et avec « Commission du paiement en ligne » (commission-paiement-en-ligne.md), qui garde la commission de chaque paiement en ligne ; chaque règle des abonnements se lit dans un seul de ces fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).

**Raison** : Point af15. En-tête : renvoi au nouveau fichier de la commission (fichier à part : option a de Claude) ; « des deux fichiers » devient « de ces fichiers ». Marque existante gardée.

#### Ligne 19

**Ce qui change**

- après « …comptable », 15 € ; » : − « « Paiement par lien », 20 € ; »

**Avant**

> - Le forfait et les fonctions (décision de l'éditeur) : chaque société « Entreprise » a le forfait, 13 € HT par mois, avec 1 établissement, 1 compte en plus de celui du propriétaire et 20 factures par mois compris, et tout ce qui est « dans votre forfait », devis compris ; elle y ajoute, une à une, les fonctions qu'il lui faut, chacune à son prix HT par mois : « TVA en temps réel », 8 € ; « Charges », 8 € ; « Chiffres clés », 5 € ; « Trésorerie », 5 € ; « Stockage », 5 € ; « Devis en ligne », 8 € ; « Comptabilité », 15 € ; « Votre comptable », 15 € ; « Paiement par lien », 20 € ; aucune n'est mise en avant ; le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois (ci-dessous, « Plafond ») (prix de « Stockage » : proposé par Claude, à confirmer par l'éditeur).

**Après**

> - Le forfait et les fonctions (décision de l'éditeur) : chaque société « Entreprise » a le forfait, 13 € HT par mois, avec 1 établissement, 1 compte en plus de celui du propriétaire et 20 factures par mois compris, et tout ce qui est « dans votre forfait », devis compris ; elle y ajoute, une à une, les fonctions qu'il lui faut, chacune à son prix HT par mois : « TVA en temps réel », 8 € ; « Charges », 8 € ; « Chiffres clés », 5 € ; « Trésorerie », 5 € ; « Stockage », 5 € ; « Devis en ligne », 8 € ; « Comptabilité », 15 € ; « Votre comptable », 15 € ; aucune n'est mise en avant ; le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois (ci-dessous, « Plafond ») (prix de « Stockage » : proposé par Claude, à confirmer par l'éditeur).

**Raison** : Point af19. Décision de l'éditeur : « Paiement par lien » sort de la carte et entre dans le forfait ; il reste huit fonctions ; le plafond de 79 € est gardé (décision de l'éditeur). Ligne marquée « (décision de l'éditeur) » : rien à ajouter.

#### Ligne 20

**Ce qui change**

- après « …ticket Z, clôtures et attestation) » : + « ; le paiement d'une facture par un lien avec Stripe (« Paiement par lien »), avec sa commission (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne »), en plus des frais de Stripe »
- après « …le forfait : décision de » : + « l'éditeur ; paiement par lien au forfait et sa commission : décision de »

**Avant**

> - Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement, la caisse personnelle de chaque vendeur et la caisse sécurisée (registre, ticket Z, clôtures et attestation) ; l'e-reporting, par journée, à la date de chaque vente ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les documents déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).

**Après**

> - Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement, la caisse personnelle de chaque vendeur et la caisse sécurisée (registre, ticket Z, clôtures et attestation) ; le paiement d'une facture par un lien avec Stripe (« Paiement par lien »), avec sa commission (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne »), en plus des frais de Stripe ; l'e-reporting, par journée, à la date de chaque vente ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les documents déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur ; paiement par lien au forfait et sa commission : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).

**Raison** : Point af20. Décisions de l'éditeur : « Paiement par lien » entre dans le forfait ; commission de 0,20 € HT par paiement, en plus des frais de Stripe (P1 à P8 acceptés). Sa marque s'ajoute à la liste de marques de la ligne, séparée de celles de Claude. Tour 1 : « sauf forfait propre », un forfait propre pouvant fixer une autre commission, 0 € compris ; le prix renvoie à « Commission du paiement en ligne ».

#### Ligne 26

**Ce qui change**

- après « …ne la retenant pas ; » : − « « Paiement par lien » ajoute »
- après « …le compte Stripe de la » : − « société » ; + « société, est dans le forfait, sous le nom « Paiement par lien », sans case à cocher ; sa bulle « i » dit la commission de PILIQI sur chaque paiement en ligne, au prix lu au moment de l'affichage »
- après « …Intégrations et paiement en ligne » : + « » ; texte de la bulle : « Commission du paiement en ligne », « Annonce »
- après « …l'éditeur, précisée par Claude, option » : + « recommandée ; texte de la bulle : décision de Claude, option »

**Avant**

> - L'API n'est ni dans le forfait ni dans une fonction, l'éditeur ne la retenant pas ; « Paiement par lien » ajoute le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société (voir « Intégrations et paiement en ligne ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

> - L'API n'est ni dans le forfait ni dans une fonction, l'éditeur ne la retenant pas ; le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société, est dans le forfait, sous le nom « Paiement par lien », sans case à cocher ; sa bulle « i » dit la commission de PILIQI sur chaque paiement en ligne, au prix lu au moment de l'affichage (voir « Intégrations et paiement en ligne » ; texte de la bulle : « Commission du paiement en ligne », « Annonce ») (décision de l'éditeur, précisée par Claude, option recommandée ; texte de la bulle : décision de Claude, option recommandée).

**Raison** : Point af26. Décisions de l'éditeur : « Paiement par lien » entre au forfait, sa bulle « i » annonce la commission. Texte de la bulle : option a de Claude (Q13), marqué à part ; la marque existante (API, carte, Apple Pay et Google Pay) est gardée.

#### Ligne 27

**Ce qui change**

- après « …Un cabinet d'expertise comptable a » : − « son abonnement à part, qui suit sa page dédiée : » ; + « PILIQI gratuit, sans condition ni limite de membres ni de place : il a tout ce qui lui sert, sans forfait, fonction, plafond ni option, et ne paie que la commission de ses propres paiements en ligne (voir « Commission du paiement en ligne ») ; »
- après « …« Votre comptable » ; » : − « ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur (décision de l'éditeur). » ; + « son abonnement est une ligne sans prix ni moyen de paiement, qui porte ses factures des commissions ; ce qu'il dépose chez un client compte dans la place de ce client, hors ce qui ne compte jamais, sans jamais s'y refuser (voir « Place des documents déposés ») (décision de l'éditeur ; ligne sans prix : décision de Claude, option recommandée). »

**Avant**

> - Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur (décision de l'éditeur).

**Après**

> - Un cabinet d'expertise comptable a PILIQI gratuit, sans condition ni limite de membres ni de place : il a tout ce qui lui sert, sans forfait, fonction, plafond ni option, et ne paie que la commission de ses propres paiements en ligne (voir « Commission du paiement en ligne ») ; le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; son abonnement est une ligne sans prix ni moyen de paiement, qui porte ses factures des commissions ; ce qu'il dépose chez un client compte dans la place de ce client, hors ce qui ne compte jamais, sans jamais s'y refuser (voir « Place des documents déposés ») (décision de l'éditeur ; ligne sans prix : décision de Claude, option recommandée).

**Raison** : Point af27. Décision de l'éditeur : le cabinet a PILIQI gratuit, sans condition, sans limite de membres ni de place ; il paie la commission de ses paiements en ligne (dite au même endroit que « gratuit ») ; ses dépôts chez un client comptent chez ce client, jamais refusés. Ligne sans prix ni moyen de paiement : option a de Claude, marquée à part. La règle commence toujours par « Un cabinet d'expertise comptable » (renvois de G2). Tour 1 : « hors ce qui ne compte jamais » : les natures qui ne comptent jamais ne comptent pas non plus déposées par le cabinet (place-des-documents.md, « Ne comptent jamais »), pour que la phrase ne se lise pas plus large que cette règle.

#### Ligne 30

**Ce qui change**

- après « …Liens entre les fonctions ») » : + « ; le forfait y nomme « Paiement par lien » avec sa bulle « i », qui dit la commission au prix lu au moment de l'affichage (voir « Commission du paiement en ligne », « Annonce ») »

**Avant**

> - Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions prises ce jour-là, comme ils ne montrent que les activités cochées et les autorisations du compte (voir « Écrans ») ; l'entrée « Cabinet comptable » ne se montre qu'avec « Votre comptable » ; une fonction retirée garde son entrée, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres, puis le total, plafond compris, chaque fonction disant ce qu'elle coûte de plus ce jour-là, « 0 € de plus » quand le plafond est atteint, et ne coche ni ne propose rien d'office, hors « Charges » (ci-dessous, « Liens entre les fonctions ») (décision de Claude, option recommandée).

**Après**

> - Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que les entrées des fonctions prises ce jour-là, comme ils ne montrent que les activités cochées et les autorisations du compte (voir « Écrans ») ; l'entrée « Cabinet comptable » ne se montre qu'avec « Votre comptable » ; une fonction retirée garde son entrée, en lecture seule, tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges) ; « Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres, puis le total, plafond compris, chaque fonction disant ce qu'elle coûte de plus ce jour-là, « 0 € de plus » quand le plafond est atteint, et ne coche ni ne propose rien d'office, hors « Charges » (ci-dessous, « Liens entre les fonctions ») ; le forfait y nomme « Paiement par lien » avec sa bulle « i », qui dit la commission au prix lu au moment de l'affichage (voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée).

**Raison** : Point af30. Renvoi : « Changer vos fonctions et vos options » montre « Paiement par lien » dans le forfait, avec sa bulle (décision de l'éditeur). Ajouté en fin de phrase, sous la marque existante, comme le veut le plan (renvoi seul).

#### Ligne 31

**Ce qui change**

- après « …chaque fonction naît gardée ; » : − « tant que la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend, » ; + « un cabinet d'expertise comptable ayant gratuitement tout ce qui lui sert, hors la commission de ses paiements en ligne, »
- après « …sans » une fonction ne » : − « refusent ni ne cachent à un cabinet » ; + « lui refusent ni ne lui cachent rien de »
- après « …que voit un cabinet ») » : − « (décision » ; + « (cabinet qui a gratuitement tout ce qui lui sert : décision de l'éditeur ; le reste : décision »

**Avant**

> - Chaque route, chaque action et chaque tâche d'une fonction lit les fonctions de la société prises ce jour-là, dans la transaction de son écriture : sans la fonction, une page rend « [Fonction] n'est pas dans votre abonnement. », [Fonction] étant son nom entre guillemets, le propriétaire y voyant aussi, dans l'espace de la société, « Ajouter cette fonction », qui ouvre « Changer vos fonctions et vos options » sur elle, et, dans le panneau d'un établissement, sans bouton ni montant, « Ajoutez-la dans l'espace de la société, page « Abonnement ». » ; un geste sans la fonction est refusé avec le même message, sans rien écrire ; dans l'espace du cabinet comme pour l'expert-comptable déclaré, une page ou un geste d'une fonction que le client n'a pas prise rend « [Fonction] n'est pas dans l'abonnement de ce client. », sans bouton ni montant (décision de Claude, option recommandée) ; une tâche en file s'arrête sans rien envoyer ; ce qu'un retrait laisse lisible reste ouvert en lecture ; les autorisations d'une fonction qui n'est pas prise restent enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre abonnement », et elles reprennent effet à l'ajout de la fonction (décision de Claude, option recommandée) ; les fonctions de la société et cette garde se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) : chaque fonction naît gardée ; tant que la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne refusent ni ne cachent à un cabinet ce qui lui sert, ce qu'un cabinet n'a jamais lui restant refusé (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).

**Après**

> - Chaque route, chaque action et chaque tâche d'une fonction lit les fonctions de la société prises ce jour-là, dans la transaction de son écriture : sans la fonction, une page rend « [Fonction] n'est pas dans votre abonnement. », [Fonction] étant son nom entre guillemets, le propriétaire y voyant aussi, dans l'espace de la société, « Ajouter cette fonction », qui ouvre « Changer vos fonctions et vos options » sur elle, et, dans le panneau d'un établissement, sans bouton ni montant, « Ajoutez-la dans l'espace de la société, page « Abonnement ». » ; un geste sans la fonction est refusé avec le même message, sans rien écrire ; dans l'espace du cabinet comme pour l'expert-comptable déclaré, une page ou un geste d'une fonction que le client n'a pas prise rend « [Fonction] n'est pas dans l'abonnement de ce client. », sans bouton ni montant (décision de Claude, option recommandée) ; une tâche en file s'arrête sans rien envoyer ; ce qu'un retrait laisse lisible reste ouvert en lecture ; les autorisations d'une fonction qui n'est pas prise restent enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre abonnement », et elles reprennent effet à l'ajout de la fonction (décision de Claude, option recommandée) ; les fonctions de la société et cette garde se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) : chaque fonction naît gardée ; un cabinet d'expertise comptable ayant gratuitement tout ce qui lui sert, hors la commission de ses paiements en ligne, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne lui refusent ni ne lui cachent rien de ce qui lui sert, ce qu'un cabinet n'a jamais lui restant refusé (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (cabinet qui a gratuitement tout ce qui lui sert : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point af31. Décision de l'éditeur : le cabinet a gratuitement tout ce qui lui sert ; la « page dédiée » n'existe plus. « Gratuitement » dit la commission au même endroit. La dernière marque de la ligne se sépare : partie de l'éditeur, puis le reste de Claude.

#### Ligne 35

**Ce qui change**

- après « …une vente à la caisse » : + « ; la commission de chaque paiement en ligne n'en fait pas partie : elle a sa facture du mois, sans remise (voir « Commission du paiement en ligne ») »

**Avant**

> - L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; rien ne s'arrête au-delà du nombre de factures du mois ou de l'année, ni une facture, ni sa réception, ni une vente à la caisse (décision de l'éditeur).

**Après**

> - L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; rien ne s'arrête au-delà du nombre de factures du mois ou de l'année, ni une facture, ni sa réception, ni une vente à la caisse ; la commission de chaque paiement en ligne n'en fait pas partie : elle a sa facture du mois, sans remise (voir « Commission du paiement en ligne ») (décision de l'éditeur).

**Raison** : Point af35. Décision de l'éditeur (P1 à P8 acceptés) : la commission a sa propre facture du mois, sans remise de 15 %. Ligne marquée « (décision de l'éditeur) » : rien à séparer.

#### Ligne 44

**Ce qui change**

- après « …société ») ; sans « » : − « Paiement par lien », un lien de paiement déjà envoyé reste payable ; sans « »

**Avant**

> - Retirer une fonction n'efface rien : ce qu'elle a fait se lit, se télécharge et s'exporte, sans geste nouveau ; sans « Devis en ligne », un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu'à sa date ; sans « Charges », les charges, notes de frais et indemnités déjà faites restent lisibles ; sans « TVA en temps réel », les CA3 notées restent lisibles et la TVA du mois se cache ; sans « Chiffres clés » ou « Trésorerie », leurs pages se cachent ; sans « Comptabilité », la comptabilité générale passe en lecture seule : les écritures générées depuis les documents continuent et s'exportent au format du FEC, double authentification redemandée ; sont refusés l'écriture saisie, le lettrage, le rapprochement, les immobilisations, la clôture, les comptes annuels, la liasse et le FEC conforme ; les exercices et les mois tenus avant le retrait se lisent et se téléchargent ; l'exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où le retrait prend effet ; sans « Votre comptable », le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; sans « Paiement par lien », un lien de paiement déjà envoyé reste payable ; sans « Stockage », aucun fichier ne s'efface (ci-dessous, « Stockage ») (décision de Claude, option recommandée).

**Après**

> - Retirer une fonction n'efface rien : ce qu'elle a fait se lit, se télécharge et s'exporte, sans geste nouveau ; sans « Devis en ligne », un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu'à sa date ; sans « Charges », les charges, notes de frais et indemnités déjà faites restent lisibles ; sans « TVA en temps réel », les CA3 notées restent lisibles et la TVA du mois se cache ; sans « Chiffres clés » ou « Trésorerie », leurs pages se cachent ; sans « Comptabilité », la comptabilité générale passe en lecture seule : les écritures générées depuis les documents continuent et s'exportent au format du FEC, double authentification redemandée ; sont refusés l'écriture saisie, le lettrage, le rapprochement, les immobilisations, la clôture, les comptes annuels, la liasse et le FEC conforme ; les exercices et les mois tenus avant le retrait se lisent et se téléchargent ; l'exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où le retrait prend effet ; sans « Votre comptable », le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; sans « Stockage », aucun fichier ne s'efface (ci-dessous, « Stockage ») (décision de Claude, option recommandée).

**Raison** : Point af44. Décision de l'éditeur : « Paiement par lien » est au forfait, ce n'est plus une fonction qui se retire ; la phrase sur son retrait n'a plus d'objet. Le reste de la ligne est inchangé.

#### Ligne 47

**Ce qui change**

- après « …le forfait, chaque fonction, le » : − « plafond et chaque option, » ; + « plafond, chaque option et la commission de chaque paiement en ligne, »
- après « …qui commence après sa date » : − « (décision » ; + « (commission comprise : décision de l'éditeur ; le reste : décision »

**Avant**

> - Pendant les douze mois qui suivent sa validation, la société garde, pour le forfait, chaque fonction, le plafond et chaque option, les prix en vigueur à sa validation, même pour une fonction ou une option qu'elle prend ensuite ; une année payée garde ses prix jusqu'à sa fin, un nouveau prix s'appliquant à la première année qui commence après sa date (décision de Claude, option recommandée).

**Après**

> - Pendant les douze mois qui suivent sa validation, la société garde, pour le forfait, chaque fonction, le plafond, chaque option et la commission de chaque paiement en ligne, les prix en vigueur à sa validation, même pour une fonction ou une option qu'elle prend ensuite ; une année payée garde ses prix jusqu'à sa fin, un nouveau prix s'appliquant à la première année qui commence après sa date (commission comprise : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point af47. Décision de l'éditeur (P1 à P8 acceptés) : le prix de la commission se garde aussi douze mois après la validation. La marque se sépare : partie de l'éditeur, puis le reste de Claude.

#### Ligne 48

**Ce qui change**

- après « …% de moins sur tout, » : + « hors la commission de chaque paiement en ligne, facturée chaque mois (voir « Commission du paiement en ligne »), »

**Avant**

> - Paiement chaque mois ou à l'année : à l'année, 15 % de moins sur tout, pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option, 12 mois payés d'avance et jamais remboursés ; retirer une fonction ou des factures en plus, ou résilier, prend effet à la fin de l'année payée, tout restant ouvert jusque-là, la résiliation pouvant prendre effet plus tôt, au jour que choisit le propriétaire, sans remboursement (voir « Abonnements », « La société résilie à tout moment ») ; ajouter prend effet le jour même et se paie pour les jours qui restent de l'année, avec ses 15 % de moins ; à l'année, les factures se comptent sur l'année payée : le nombre de l'année est douze fois le nombre de factures du mois (240 sans l'option), chaque facture comptée s'en déduit quel que soit son mois, et chaque facture au-delà du nombre de l'année coûte 0,30 € HT, sans remise, comptée à la fin de son mois et facturée le 1er du mois suivant ; un nombre monté en cours d'année ajoute au nombre de l'année (nouveau nombre du mois − ancien) × 12 × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi à la facture du dessus ; les alertes lisent le nombre de l'année et ce qui en reste (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

> - Paiement chaque mois ou à l'année : à l'année, 15 % de moins sur tout, hors la commission de chaque paiement en ligne, facturée chaque mois (voir « Commission du paiement en ligne »), pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option, 12 mois payés d'avance et jamais remboursés ; retirer une fonction ou des factures en plus, ou résilier, prend effet à la fin de l'année payée, tout restant ouvert jusque-là, la résiliation pouvant prendre effet plus tôt, au jour que choisit le propriétaire, sans remboursement (voir « Abonnements », « La société résilie à tout moment ») ; ajouter prend effet le jour même et se paie pour les jours qui restent de l'année, avec ses 15 % de moins ; à l'année, les factures se comptent sur l'année payée : le nombre de l'année est douze fois le nombre de factures du mois (240 sans l'option), chaque facture comptée s'en déduit quel que soit son mois, et chaque facture au-delà du nombre de l'année coûte 0,30 € HT, sans remise, comptée à la fin de son mois et facturée le 1er du mois suivant ; un nombre monté en cours d'année ajoute au nombre de l'année (nouveau nombre du mois − ancien) × 12 × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi à la facture du dessus ; les alertes lisent le nombre de l'année et ce qui en reste (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point af48. Décision de l'éditeur (P1 à P8 acceptés) : jamais de remise de 15 % sur la commission, facturée chaque mois même à l'année. Marque existante gardée.

#### Ligne 53

**Ce qui change**

- après « …déposés, le refus d'un dépôt » : − « qui la dépasserait » ; + « de la société qui la dépasserait, jamais d'un dépôt de son cabinet lié ou de son expert-comptable déclaré, »
- après « …de chaque ajout, retrait et » : − « résiliation » ; + « résiliation, la commission de chaque paiement en ligne, son prix HT, sa retenue par Stripe sur le paiement, en plus des frais de Stripe, sa facture du mois, déjà payée, et qu'elle reste due sur un paiement remboursé ou contesté, et, pour un cabinet d'expertise comptable, PILIQI gratuit, sans condition ni limite de membres ni de place, hors cette commission, ce qu'il dépose chez un client comptant dans la place de ce client, hors ce qui ne compte jamais, sans jamais s'y refuser, sans jamais écrire que l'Ordre a validé cette gratuité »

**Avant**

> - Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque ajout, retrait et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

> - Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place comprise des documents déposés, le refus d'un dépôt de la société qui la dépasserait, jamais d'un dépôt de son cabinet lié ou de son expert-comptable déclaré, et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque ajout, retrait et résiliation, la commission de chaque paiement en ligne, son prix HT, sa retenue par Stripe sur le paiement, en plus des frais de Stripe, sa facture du mois, déjà payée, et qu'elle reste due sur un paiement remboursé ou contesté, et, pour un cabinet d'expertise comptable, PILIQI gratuit, sans condition ni limite de membres ni de place, hors cette commission, ce qu'il dépose chez un client comptant dans la place de ce client, hors ce qui ne compte jamais, sans jamais s'y refuser, sans jamais écrire que l'Ordre a validé cette gratuité ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point af53. Décisions de l'éditeur : commission (P1 à P8 acceptés) et cabinet gratuit, sans condition ni limite, dans les conditions générales ; dépôts du cabinet jamais refusés. Leur rédaction et l'expert-comptable déclaré : marque existante « (décision de l'éditeur, précisée par Claude, option recommandée) », gardée. Tour 1 : « hors ce qui ne compte jamais », comme la règle « Un cabinet d'expertise comptable ».

#### Ligne 54

**Ce qui change**

- après « …; exemple, mois de 30 » : − « jours : le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 » ; + « jours, « Stockage » à son prix proposé de 5 € : le forfait et toutes les fonctions sauf « Trésorerie » (77 »
- après « …tout le mois, puis « » : − « TVA en temps réel » et « Trésorerie » ajoutées » ; + « Trésorerie » ajoutée »
- après « …ajoutées le 16 : lignes » : − « 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 » ; + « 77,00 + 2,50 = 79,50 €, plafond − 1,50 €, total 78,00 »

**Avant**

> - Plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque jour compté, le forfait et les fonctions prises ce jour-là se comptent au plus 79 € HT par mois ; les établissements, les comptes et les factures ne comptent jamais dans le plafond ; le mois, le montant plafonné est la somme, sur ses jours comptés, du plus petit de (forfait + fonctions du jour) et de 79 €, divisée par les jours du mois et arrondie une fois au centime ; le forfait et chaque fonction se facturent sur leur ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; une ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour dépassent 79 € : elle ramène alors la somme de ces lignes au montant plafonné, en négatif, quand cette somme le dépasse ; sinon, le total est la somme des lignes arrondies, sans ligne du plafond ; à l'année, le forfait et les fonctions coûtent au plus 79 € × 12, moins 15 %, soit 805,80 € HT, et un ajout en cours d'année se paie (prix ramené au plafond après l'ajout − prix ramené au plafond avant) × 12, moins 15 %, × jours qui restent, le jour de l'ajout compris, ÷ jours de l'année payée, arrondi une fois ; exemple, mois de 30 jours : le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) tout le mois, puis « TVA en temps réel » et « Trésorerie » ajoutées le 16 : lignes 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT.

**Après**

> - Plafond (décision de l'éditeur, précisée par Claude, option recommandée) : chaque jour compté, le forfait et les fonctions prises ce jour-là se comptent au plus 79 € HT par mois ; les établissements, les comptes et les factures ne comptent jamais dans le plafond ; le mois, le montant plafonné est la somme, sur ses jours comptés, du plus petit de (forfait + fonctions du jour) et de 79 €, divisée par les jours du mois et arrondie une fois au centime ; le forfait et chaque fonction se facturent sur leur ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; une ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour dépassent 79 € : elle ramène alors la somme de ces lignes au montant plafonné, en négatif, quand cette somme le dépasse ; sinon, le total est la somme des lignes arrondies, sans ligne du plafond ; à l'année, le forfait et les fonctions coûtent au plus 79 € × 12, moins 15 %, soit 805,80 € HT, et un ajout en cours d'année se paie (prix ramené au plafond après l'ajout − prix ramené au plafond avant) × 12, moins 15 %, × jours qui restent, le jour de l'ajout compris, ÷ jours de l'année payée, arrondi une fois ; exemple, mois de 30 jours, « Stockage » à son prix proposé de 5 € : le forfait et toutes les fonctions sauf « Trésorerie » (77 €) tout le mois, puis « Trésorerie » ajoutée le 16 : lignes 77,00 + 2,50 = 79,50 €, plafond − 1,50 €, total 78,00 € HT.

**Raison** : Point af54. Décision de l'éditeur : « Paiement par lien » n'est plus une fonction à 20 € ; l'exemple qui la comptait est remplacé. Calcul : jours 1 à 15 à 77 €, jours 16 à 30 à 79 € (82 € plafonnés), (15 × 77 + 15 × 79) ÷ 30 = 78,00 € ; lignes 77,00 + 5 × 15 ÷ 30 = 79,50 €. Le plafond de 79 € n'est plus atteint qu'avec les huit fonctions (82 €), « Stockage » compris à son prix proposé par Claude, à confirmer par l'éditeur : l'exemple le dit. À signaler à l'éditeur (notes-G1.md).

#### Ligne 55

**Ce qui change**

- après « …dans une table de la » : − « base et garde commune » ; + « base, garde commune, prix de la commission et cabinet sans prix »
- après « …et d'une facture en plus, » : − « et »
- après « …et celui d'une facture au-delà » : + « et le prix HT de la commission de chaque paiement en ligne »
- après « …; le forfait propre d'une » : − « société » ; + « société, qui peut aussi changer pour elle le prix de la commission, 0 € compris, »
- après « …`reglages_abonnement`, tables de la société » : − « (`BelongsToSociete`) » ; + « (`BelongsToSociete`), le paiement par lien, au forfait, n'ayant jamais de période dans `fonctions_societe` »
- après « …; un cabinet d'expertise comptable » : − « suit sa page dédiée. » ; + « n'a ni prix ni fonction comptée, hors sa commission (voir « Commission du paiement en ligne »). »

**Avant**

> - Fonctions prises et garde commune (chaque case dans une table de la base et garde commune : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : `tarifs_abonnement`, table du site écrite par l'éditeur, tient, datés, le prix du forfait et ce qu'il comprend (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, la place comprise), le plafond de 79 €, la remise de 15 % à l'année, le prix d'un établissement, d'un compte et d'une facture en plus, et celui d'une facture au-delà ; `tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ; le forfait propre d'une société vit dans `tarifs_propres`, table de la société (`BelongsToSociete`) avec sa sécurité au niveau des lignes, écrite par le seul geste à deux de l'éditeur et lue par un filtre explicite et testé sur sa société (voir « Administration de l'éditeur », « Un forfait propre à une société ») ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`) ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Place des documents déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable suit sa page dédiée.

**Après**

> - Fonctions prises et garde commune (chaque case dans une table de la base, garde commune, prix de la commission et cabinet sans prix : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : `tarifs_abonnement`, table du site écrite par l'éditeur, tient, datés, le prix du forfait et ce qu'il comprend (1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, la place comprise), le plafond de 79 €, la remise de 15 % à l'année, le prix d'un établissement, d'un compte et d'une facture en plus, celui d'une facture au-delà et le prix HT de la commission de chaque paiement en ligne ; `tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ; le forfait propre d'une société, qui peut aussi changer pour elle le prix de la commission, 0 € compris, vit dans `tarifs_propres`, table de la société (`BelongsToSociete`) avec sa sécurité au niveau des lignes, écrite par le seul geste à deux de l'éditeur et lue par un filtre explicite et testé sur sa société (voir « Administration de l'éditeur », « Un forfait propre à une société ») ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`), le paiement par lien, au forfait, n'ayant jamais de période dans `fonctions_societe` ; la place utilisée est une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Place des documents déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable n'a ni prix ni fonction comptée, hors sa commission (voir « Commission du paiement en ligne »).

**Raison** : Point af55. Décisions de l'éditeur (P1 à P8 acceptés) : prix daté de la commission, forfait propre qui peut la changer (0 € compris), paiement par lien au forfait, cabinet sans prix hors sa commission ; « page dédiée » retirée. Ces parties s'ajoutent à la partie de l'éditeur de la marque de tête ; le reste reste à Claude.

#### Ligne 56

**Ce qui change**

- après « …une seule pour toute la » : − « société » ; + « société, dépôts du cabinet lié jamais refusés »
- après « …place comprise les dépôts suivants » : − « se refusent » ; + « de la société se refusent, jamais ceux de son cabinet lié ou de son expert-comptable déclaré »

**Avant**

> - Stockage (place sans limite, une seule pour toute la société : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : la fonction qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, à son prix lu dans `tarifs_fonctions`, jamais écrit dans le code (5 € HT par mois, prix proposé par Claude, à confirmer par l'éditeur) ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les dates d'effet, les gardes, la ligne de facture, la TVA et le plafond de toute fonction (ci-dessus, « Le propriétaire choisit aux premières étapes », « Changer les fonctions, les options » et « Plafond ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants se refusent (voir « Place des documents déposés », « Place au-delà de la place comprise »).

**Après**

> - Stockage (place sans limite, une seule pour toute la société, dépôts du cabinet lié jamais refusés : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : la fonction qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, à son prix lu dans `tarifs_fonctions`, jamais écrit dans le code (5 € HT par mois, prix proposé par Claude, à confirmer par l'éditeur) ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les dates d'effet, les gardes, la ligne de facture, la TVA et le plafond de toute fonction (ci-dessus, « Le propriétaire choisit aux premières étapes », « Changer les fonctions, les options » et « Plafond ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants de la société se refusent, jamais ceux de son cabinet lié ou de son expert-comptable déclaré (voir « Place des documents déposés », « Place au-delà de la place comprise »).

**Raison** : Point af56. Décision de l'éditeur : ce que le cabinet lié dépose chez un client n'est jamais refusé, même place atteinte ; l'expert-comptable déclaré suit la même règle, précision de la décision de l'éditeur écrite « décision de Claude, option recommandée », couverte par « le reste » de la marque.

### `.claude/rules/abonnements.md`

#### Ligne 15

**Ce qui change**

- après « …ailleurs, un cabinet d'expertise comptable » : − « suivant sa page dédiée » ; + « ayant PILIQI gratuit, hors la commission de ses paiements en ligne »
- après « …« Un cabinet d'expertise comptable » : − « a son abonnement à part »
- après « …Stripe de la plateforme »). » : + « La commission de chaque paiement en ligne : voir « Commission du paiement en ligne » (commission-paiement-en-ligne.md). »

**Avant**

> Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée. Le forfait, les fonctions, leurs prix, le plafond et les options sont décidés par l'éditeur et ne valent que pour une société « Entreprise », dans ce fichier comme ailleurs, un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part », abonnements-formules.md). Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe, celui de la plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme »). Le code de l'abonnement attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, et les décisions de Claude de ce fichier ne valent qu'avec cet accord (décision de l'éditeur, précisée par Claude, option recommandée) ; les fonctions de la société et leur garde n'en font pas partie et se codent dès le début du code (voir « Abonnements · forfait et fonctions »). Ce que d'autres thèmes tiennent ne se répète pas ici : lecture seule d'une société suspendue, résiliée ou révoquée (« Société et établissements »), départ et liste fermée des effacements (« Données personnelles », « Conservation et effacements »), « À attribuer » et import en charge (« Facture électronique (SUPER PDP) »), charges de « Toute la société » (« Charges et TVA »), jetons des demandes répétées (« Paiements et avoirs, demandes répétées »), double authentification et alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), « À faire » (« Vendeurs et tableau de bord »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, fichiers reçus »), vitesse (`vitesse-et-tables-de-totaux.md`).

**Après**

> Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée. Le forfait, les fonctions, leurs prix, le plafond et les options sont décidés par l'éditeur et ne valent que pour une société « Entreprise », dans ce fichier comme ailleurs, un cabinet d'expertise comptable ayant PILIQI gratuit, hors la commission de ses paiements en ligne (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable », abonnements-formules.md). Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe, celui de la plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme »). La commission de chaque paiement en ligne : voir « Commission du paiement en ligne » (commission-paiement-en-ligne.md). Le code de l'abonnement attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, et les décisions de Claude de ce fichier ne valent qu'avec cet accord (décision de l'éditeur, précisée par Claude, option recommandée) ; les fonctions de la société et leur garde n'en font pas partie et se codent dès le début du code (voir « Abonnements · forfait et fonctions »). Ce que d'autres thèmes tiennent ne se répète pas ici : lecture seule d'une société suspendue, résiliée ou révoquée (« Société et établissements »), départ et liste fermée des effacements (« Données personnelles », « Conservation et effacements »), « À attribuer » et import en charge (« Facture électronique (SUPER PDP) »), charges de « Toute la société » (« Charges et TVA »), jetons des demandes répétées (« Paiements et avoirs, demandes répétées »), double authentification et alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), « À faire » (« Vendeurs et tableau de bord »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, fichiers reçus »), vitesse (`vitesse-et-tables-de-totaux.md`).

**Raison** : Point ab15. Décision de l'éditeur : cabinet gratuit (la commission dite au même endroit), « page dédiée » et « abonnement à part » retirés ; renvoi à la règle du cabinet, qui commence par « Un cabinet d'expertise comptable ». Renvoi au fichier de la commission (fichier à part : option a de Claude). Aucune marque ajoutée : ces phrases de l'en-tête disent des décisions de l'éditeur.

#### Ligne 20

**Ce qui change**

- après « …ouvert, un cabinet d'expertise comptable » : − « suivant sa page dédiée » ; + « ne payant que la commission de ses paiements en ligne »
- après « …« Un cabinet d'expertise comptable » : − « a son abonnement à part »
- après « …de la société (à l'année » : + « et cabinet qui ne paie que sa commission »
- après « …: décision de l'éditeur ; » : + « le reste : »

**Avant**

> - Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société ne paie rien un jour où aucun de ses établissements n'est ouvert, un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur ; décision de Claude, option recommandée).

**Après**

> - Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société ne paie rien un jour où aucun de ses établissements n'est ouvert, un cabinet d'expertise comptable ne payant que la commission de ses paiements en ligne (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; suspension, résiliation et réactivation se font au niveau de la société (à l'année et cabinet qui ne paie que sa commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab20. Décision de l'éditeur : le cabinet ne paie que la commission de ses paiements en ligne ; « page dédiée » retirée. Sa part s'ajoute à la partie de l'éditeur de la marque.

#### Ligne 23

**Ce qui change**

- après « …a pas de période d'essai » : + « ; un cabinet d'expertise comptable a aussi cette ligne, sans prix ni moyen de paiement, qui porte ses factures des commissions »

**Avant**

>   - Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliation ou à sa révocation ; rien n'est facturé avant la validation, et il n'y a pas de période d'essai (décision de Claude, option recommandée).

**Après**

>   - Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliation ou à sa révocation ; rien n'est facturé avant la validation, et il n'y a pas de période d'essai ; un cabinet d'expertise comptable a aussi cette ligne, sans prix ni moyen de paiement, qui porte ses factures des commissions (décision de Claude, option recommandée).

**Raison** : Point ab23. Ligne d'abonnement du cabinet sans prix ni moyen de paiement : option a de Claude retenue sur C13 (aucun moyen de paiement pour un cabinet, la commission étant retenue par Stripe) et sur la gratuité du cabinet (décision de l'éditeur) ; la part de K5 sur le départ du cabinet reste au lot 2, sous la marque existante.

#### Ligne 24

**Ce qui change**

- après « …datés, leur prix mensuel HT, » : + « et la commission de chaque paiement en ligne son prix HT par paiement, »

**Avant**

>   - Prix (les prix et ce que comprend le forfait : décision de l'éditeur ; leurs lignes datées : décision de Claude, option recommandée) : le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT, et le forfait son établissement, son compte, ses factures et sa place compris, parmi ce que l'éditeur a accepté (voir « Abonnements · forfait et fonctions ») ; un nouveau prix, une nouvelle option, une nouvelle fonction, moins de comptes ou de factures compris, ou un changement de ce que contient le forfait ou une fonction, font une nouvelle ligne de prix datée, jamais un prix modifié ; l'abonnement suit chaque jour les fonctions prises et les prix en vigueur (options : décision de l'éditeur ; décision de Claude, option recommandée).

**Après**

>   - Prix (les prix et ce que comprend le forfait : décision de l'éditeur ; leurs lignes datées : décision de Claude, option recommandée) : le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT, et la commission de chaque paiement en ligne son prix HT par paiement, et le forfait son établissement, son compte, ses factures et sa place compris, parmi ce que l'éditeur a accepté (voir « Abonnements · forfait et fonctions ») ; un nouveau prix, une nouvelle option, une nouvelle fonction, moins de comptes ou de factures compris, ou un changement de ce que contient le forfait ou une fonction, font une nouvelle ligne de prix datée, jamais un prix modifié ; l'abonnement suit chaque jour les fonctions prises et les prix en vigueur (options : décision de l'éditeur ; décision de Claude, option recommandée).

**Raison** : Point ab24. Décision de l'éditeur : la commission a un prix HT, daté comme les autres prix ; couverte par la partie de l'éditeur de la marque de tête (« les prix … : décision de l'éditeur »).

#### Ligne 25

**Ce qui change**

- après « …du forfait, d'une fonction, du » : − « plafond ou d'une option, » ; + « plafond, d'une option ou de la commission de chaque paiement en ligne, »
- après « …de prix ») ; un » : − « prix » ; + « prix, une commission »
- après « …d'une fonction, est une hausse » : − « (décision » ; + « (commission annoncée de même : décision de l'éditeur ; le reste : décision »

**Avant**

>     - Un nouveau prix du forfait, d'une fonction, du plafond ou d'une option, ou moins de comptes, de factures ou de place compris, est une nouvelle ligne de prix datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix ou un plafond plus haut, moins de comptes, de factures ou de place compris, ou une chose retirée du forfait ou d'une fonction, est une hausse (décision de Claude, option recommandée).

**Après**

>     - Un nouveau prix du forfait, d'une fonction, du plafond, d'une option ou de la commission de chaque paiement en ligne, ou moins de comptes, de factures ou de place compris, est une nouvelle ligne de prix datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix, une commission ou un plafond plus haut, moins de comptes, de factures ou de place compris, ou une chose retirée du forfait ou d'une fonction, est une hausse (commission annoncée de même : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab25. Décision de l'éditeur : un nouveau prix de la commission s'annonce trois mois avant, comme tout changement de prix ; une commission plus haute est une hausse. La marque se sépare.

#### Ligne 28

**Ce qui change**

- après « …; un cabinet d'expertise comptable » : − « suit sa page dédiée » ; + « n'a aucun jour compté »
- après « …Claude, option recommandée ; suspension » : + « et cabinet sans jour compté »

**Avant**

>     - pour le forfait, les fonctions, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, et qu'au moins un de ses établissements, non suspendu par l'éditeur, a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ; un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement, hors un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute, dont la part du forfait et des fonctions se rembourse (ci-dessous, « les jours entiers payés et non servis ») ; un cabinet d'expertise comptable suit sa page dédiée (décision de Claude, option recommandée ; suspension : décision de l'éditeur) ;

**Après**

>     - pour le forfait, les fonctions, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, et qu'au moins un de ses établissements, non suspendu par l'éditeur, a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ; un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement, hors un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute, dont la part du forfait et des fonctions se rembourse (ci-dessous, « les jours entiers payés et non servis ») ; un cabinet d'expertise comptable n'a aucun jour compté (décision de Claude, option recommandée ; suspension et cabinet sans jour compté : décision de l'éditeur) ;

**Raison** : Point ab28. Décision de l'éditeur : le cabinet est gratuit, aucun jour ne lui est compté ; « page dédiée » retirée ; sa part s'ajoute à la partie de l'éditeur de la marque. Le « ; » final est gardé.

#### Ligne 32

**Ce qui change**

- après « …propre abonnement : un cabinet » : − « le sien, selon sa page dédiée » ; + « ne paie rien, hors la commission de ses paiements en ligne (voir « Commission du paiement en ligne ») »
- après « …ne parle d'une autre société » : − « (décision » ; + « (cabinet qui ne paie que sa commission : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien, comme toute société ; aucune facture ne parle d'une autre société (décision de Claude, option recommandée).

**Après**

>   - Chaque société paie son propre abonnement : un cabinet ne paie rien, hors la commission de ses paiements en ligne (voir « Commission du paiement en ligne ») ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien, comme toute société ; aucune facture ne parle d'une autre société (cabinet qui ne paie que sa commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab32. Décision de l'éditeur : le cabinet ne paie rien hors sa commission ; « page dédiée » retirée. La marque se sépare.

#### Ligne 33

**Ce qui change**

- après « …« Votre abonnement commence » » : − « (celui d'un cabinet d'expertise comptable suivant sa page dédiée), » ; + « (un cabinet d'expertise comptable n'a pas cet écran : sa ligne d'abonnement naît à sa validation, sans prix), »

**Avant**

>   - L'abonnement commence à la validation, après l'écran « Votre abonnement commence » (celui d'un cabinet d'expertise comptable suivant sa page dédiée), qui en montre le forfait, les fonctions, la ligne du plafond s'il s'applique, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude, option recommandée).

**Après**

>   - L'abonnement commence à la validation, après l'écran « Votre abonnement commence » (un cabinet d'expertise comptable n'a pas cet écran : sa ligne d'abonnement naît à sa validation, sans prix), qui en montre le forfait, les fonctions, la ligne du plafond s'il s'applique, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude, option recommandée).

**Raison** : Point ab33. Le cabinet gratuit n'a pas l'écran « Votre abonnement commence » ; sa ligne naît sans prix : option a de Claude retenue sur C13 (aucun moyen de paiement pour un cabinet, la commission étant retenue par Stripe) et sur la gratuité du cabinet (décision de l'éditeur) ; la part de K5 sur le départ du cabinet reste au lot 2, sous la marque existante.

#### Ligne 34

**Ce qui change**

- après « …ce qu'il coûtera dès son » : − « ouverture, celle » ; + « ouverture (celle »
- après « …cabinet d'expertise comptable ne montrant » : − « que ce que dit sa page dédiée » ; + « aucun prix) »
- après « …À l'année, l'abonnement paie ») » : − « (décision » ; + « (cabinet sans prix : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la création d'un établissement d'une société « Entreprise » dit ce qu'il coûtera dès son ouverture, celle d'un établissement d'un cabinet d'expertise comptable ne montrant que ce que dit sa page dédiée : « Compris dans votre forfait » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus en vigueur (« 20 € HT par mois » : décision de l'éditeur), ou, à l'année, le prix des jours qui restent, moins 15 %, ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année (voir « Abonnements · forfait et fonctions », « À l'année, l'abonnement paie ») (décision de Claude, option recommandée).

**Après**

>   - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la création d'un établissement d'une société « Entreprise » dit ce qu'il coûtera dès son ouverture (celle d'un établissement d'un cabinet d'expertise comptable ne montrant aucun prix) : « Compris dans votre forfait » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus en vigueur (« 20 € HT par mois » : décision de l'éditeur), ou, à l'année, le prix des jours qui restent, moins 15 %, ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année (voir « Abonnements · forfait et fonctions », « À l'année, l'abonnement paie ») (cabinet sans prix : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab34. Décision de l'éditeur : un cabinet est gratuit, la création de son établissement ne montre aucun prix ; « page dédiée » retirée. La marque se sépare.

#### Ligne 37

**Ce qui change**

- après « …et chaque tâche d'une fonction » : − « ») » ; + « »), et, au propriétaire et au responsable de l'établissement, sur sa page « Paiement en ligne », la commission de PILIQI, sans autre prix (voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée) »

**Avant**

>     - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place »), et, à tous, le refus d'une fonction qui n'est pas prise, sans bouton ni montant (voir « Abonnements · forfait et fonctions », « Chaque route, chaque action et chaque tâche d'une fonction ») ;

**Après**

>     - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place »), et, à tous, le refus d'une fonction qui n'est pas prise, sans bouton ni montant (voir « Abonnements · forfait et fonctions », « Chaque route, chaque action et chaque tâche d'une fonction »), et, au propriétaire et au responsable de l'établissement, sur sa page « Paiement en ligne », la commission de PILIQI, sans autre prix (voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée) ;

**Raison** : Point ab37. Exception à « aucun écran d'un établissement ne montre l'abonnement » : la page « Paiement en ligne » dit la commission (option a de Claude, Q1, point de droit DROIT-d) ; aucune autre page d'un établissement. Le « ; » final est gardé.

#### Ligne 38

**Ce qui change**

- après « …établissements ; le cabinet a » : − « son propre abonnement, dans son espace, selon sa page dédiée. » ; + « sa ligne d'abonnement gratuite, hors la commission de ses paiements en ligne, sa page « Abonnement » ne montrant que ses factures des commissions et sa place utilisée, sans limite (gratuité : décision de l'éditeur ; sa page : décision de Claude, option recommandée). »

**Avant**

>     - le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur client, hors le seul fait qu'il a pris « Comptabilité », « Charges » ou « TVA en temps réel », qui règle ce qu'ils voient et font (voir « Cabinets d'expertise comptable ») : ils lisent une facture de PILIQI importée en charge comme toute charge (voir « Charges et TVA »), mais sa pièce et ses lignes, qui nomment chaque établissement compté, seulement quand le client leur ouvre tous ses établissements ; sinon la charge montre son fournisseur, sa date et ses montants par taux, sans la pièce et sans message qui en dise la raison ; il en va de même pour tout compte qui ne voit pas tous les établissements ; le cabinet a son propre abonnement, dans son espace, selon sa page dédiée.

**Après**

>     - le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur client, hors le seul fait qu'il a pris « Comptabilité », « Charges » ou « TVA en temps réel », qui règle ce qu'ils voient et font (voir « Cabinets d'expertise comptable ») : ils lisent une facture de PILIQI importée en charge comme toute charge (voir « Charges et TVA »), mais sa pièce et ses lignes, qui nomment chaque établissement compté, seulement quand le client leur ouvre tous ses établissements ; sinon la charge montre son fournisseur, sa date et ses montants par taux, sans la pièce et sans message qui en dise la raison ; il en va de même pour tout compte qui ne voit pas tous les établissements ; le cabinet a sa ligne d'abonnement gratuite, hors la commission de ses paiements en ligne, sa page « Abonnement » ne montrant que ses factures des commissions et sa place utilisée, sans limite (gratuité : décision de l'éditeur ; sa page : décision de Claude, option recommandée).

**Raison** : Point ab38. Décision de l'éditeur : cabinet gratuit, sans limite de place, la commission dite au même endroit ; « page dédiée » retirée. Ce que montre sa page « Abonnement » : option a de Claude, marquée à part.

#### Ligne 43

**Ce qui change**

- après « …; aucune facture sans jour » : − « compté » ; + « compté, hors la facture des commissions du mois, à part (voir « Commission du paiement en ligne ») »
- après « …(décision de Claude ; forfait » : + « et facture des commissions à part »

**Avant**

>     - payée chaque mois, une société reçoit une facture par mois civil, le 1er du mois suivant à 7 h, heure de Paris, quand le mois est fini dans chaque territoire, pour son abonnement du mois et ses factures au-delà ; aucune facture sans jour compté ; cette prestation à décomptes successifs est réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique (CGI, art. 289, I, 1, a et 3, et 269, 1, a bis ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude ; forfait : décision de l'éditeur) ;

**Après**

>     - payée chaque mois, une société reçoit une facture par mois civil, le 1er du mois suivant à 7 h, heure de Paris, quand le mois est fini dans chaque territoire, pour son abonnement du mois et ses factures au-delà ; aucune facture sans jour compté, hors la facture des commissions du mois, à part (voir « Commission du paiement en ligne ») ; cette prestation à décomptes successifs est réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique (CGI, art. 289, I, 1, a et 3, et 269, 1, a bis ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude ; forfait et facture des commissions à part : décision de l'éditeur) ;

**Raison** : Point ab43. Décision de l'éditeur (P1 à P8 acceptés) : la commission a sa facture du mois, à part, même sans jour compté. Sa part s'ajoute à la partie de l'éditeur de la marque ; le « ; » final est gardé.

#### Ligne 44

**Ce qui change**

- après « …mois ou à l'année ») » : + « ; la facture des commissions part aussi chaque mois, à part (voir « Commission du paiement en ligne ») »

**Avant**

>     - payée à l'année, la facture de l'année part le premier jour de l'année payée, à 7 h, heure de Paris, ou, pour une année qui commence à la validation, le jour de la validation, après l'écran « Votre abonnement commence », pour ses 12 mois (du … au …) ; payée d'avance, elle est la facture d'un acompte et porte déjà toutes ses mentions, sans autre facture à la fin de l'année (CGI, art. 289, I, 1, c ; BOI-TVA-DECLA-30-20-10-10, § 120) ; une hausse en cours d'année a sa facture le jour même ; le 1er du mois, une facture part pour les factures au-delà du nombre de l'année comptées le mois écoulé, seulement s'il y en a (voir « Abonnements · forfait et fonctions », « Paiement chaque mois ou à l'année ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>     - payée à l'année, la facture de l'année part le premier jour de l'année payée, à 7 h, heure de Paris, ou, pour une année qui commence à la validation, le jour de la validation, après l'écran « Votre abonnement commence », pour ses 12 mois (du … au …) ; payée d'avance, elle est la facture d'un acompte et porte déjà toutes ses mentions, sans autre facture à la fin de l'année (CGI, art. 289, I, 1, c ; BOI-TVA-DECLA-30-20-10-10, § 120) ; une hausse en cours d'année a sa facture le jour même ; le 1er du mois, une facture part pour les factures au-delà du nombre de l'année comptées le mois écoulé, seulement s'il y en a (voir « Abonnements · forfait et fonctions », « Paiement chaque mois ou à l'année ») ; la facture des commissions part aussi chaque mois, à part (voir « Commission du paiement en ligne ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point ab44. Décision de l'éditeur (P1 à P8 acceptés) : même payée à l'année, une société reçoit chaque mois la facture des commissions. Marque existante gardée.

#### Ligne 45

**Ce qui change**

- après « …C. com., L. 441-9, I) » : − « (plafond de 79 € et » ; + « ; la commission des paiements en ligne n'y est jamais, ayant sa facture du mois (voir « Commission du paiement en ligne ») (plafond de 79 €, »
- après « …et remise de 15 % » : + « et commission à part »

**Avant**

>   - Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique (voir « Abonnements · forfait et fonctions », « Plafond ») ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, la ligne du plafond ramenant le forfait et les fonctions à 79 € × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (plafond de 79 € et remise de 15 % : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Après**

>   - Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique (voir « Abonnements · forfait et fonctions », « Plafond ») ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, la ligne du plafond ramenant le forfait et les fonctions à 79 € × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) ; la commission des paiements en ligne n'y est jamais, ayant sa facture du mois (voir « Commission du paiement en ligne ») (plafond de 79 €, remise de 15 % et commission à part : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab45. Décision de l'éditeur (P1 à P8 acceptés) : la commission n'est jamais une ligne de la facture d'abonnement. Sa part s'ajoute à la partie de l'éditeur de la marque.

#### Ligne 49

**Ce qui change**

- après « …Échéance de toute facture de » : − « PILIQI » ; + « PILIQI, hors la facture des commissions, déjà payée par la retenue de Stripe »
- après « …(C. com., L. 441-10, I) » : − « (décision » ; + « (facture des commissions : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Échéance de toute facture de PILIQI : le 15 du mois de son émission, ou le quatorzième jour après son envoi s'il tombe plus tard ; jamais plus de soixante jours après l'émission ; le prélèvement ne part jamais moins de quatorze jours calendaires après l'envoi de la facture, qui le notifie (C. com., L. 441-10, I) (décision de Claude, option recommandée).

**Après**

>   - Échéance de toute facture de PILIQI, hors la facture des commissions, déjà payée par la retenue de Stripe : le 15 du mois de son émission, ou le quatorzième jour après son envoi s'il tombe plus tard ; jamais plus de soixante jours après l'émission ; le prélèvement ne part jamais moins de quatorze jours calendaires après l'envoi de la facture, qui le notifie (C. com., L. 441-10, I) (facture des commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab49. Décision de l'éditeur (P1 à P8 acceptés) : Stripe retient la commission, la facture du mois part déjà payée, sans échéance. La marque se sépare.

#### Ligne 50

**Ce qui change**

- après « …de la société (décision de » : − « Claude). » ; + « Claude) ; une commission gardée sur un paiement remboursé ou contesté n'a jamais d'avoir (voir « Commission du paiement en ligne ») (décision de l'éditeur). »

**Avant**

>   - Une facture émise ne change jamais ; une erreur se corrige par un avoir de PILIQI, émis par l'éditeur, qui cite la facture, porte ses lignes négatives aux mêmes taux et diminue le reste dû ; sur une facture payée, il laisse un crédit imputé sur la facture suivante, ou remboursé par l'éditeur à la demande de la société (décision de Claude).

**Après**

>   - Une facture émise ne change jamais ; une erreur se corrige par un avoir de PILIQI, émis par l'éditeur, qui cite la facture, porte ses lignes négatives aux mêmes taux et diminue le reste dû ; sur une facture payée, il laisse un crédit imputé sur la facture suivante, ou remboursé par l'éditeur à la demande de la société (décision de Claude) ; une commission gardée sur un paiement remboursé ou contesté n'a jamais d'avoir (voir « Commission du paiement en ligne ») (décision de l'éditeur).

**Raison** : Point ab50. Décision de l'éditeur (P1 à P8 acceptés) : la commission reste due sur un paiement remboursé ou contesté, sans avoir. La marque « (décision de Claude) » de la ligne est gardée ; la partie ajoutée porte sa propre marque.

#### Ligne 51

**Ce qui change**

- après « …1, et 296, 1°, b) » : − « (décision » ; + « ; la commission prend le territoire de l'établissement du paiement, à sa date (voir « Commission du paiement en ligne ») (commission : décision de l'éditeur ; le reste : décision »

**Avant**

>   - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude, option recommandée).

**Après**

>   - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) ; la commission prend le territoire de l'établissement du paiement, à sa date (voir « Commission du paiement en ligne ») (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab51. Décision de l'éditeur (P1 à P8 acceptés) : la TVA de la commission suit le territoire de l'établissement du paiement (point de droit DROIT-b). La marque se sépare.

#### Ligne 52

**Ce qui change**

- après « …(CGI, art. 269, 2, c) » : + « ; une commission s'encaisse le jour où Stripe la retient, sa facture du mois transmettant à son émission un statut « Encaissée » par jour de retenue, avec ce jour et le montant encaissé par taux (voir « Commission du paiement en ligne ») »

**Avant**

>   - Exigibilité : l'éditeur ne prend pas l'option pour les débits ; sa TVA est exigible à l'encaissement, et chaque paiement fait transmettre, par sa plateforme, le statut « Encaissée » de la facture, à sa date (CGI, art. 269, 2, c) (décision de Claude, option recommandée).

**Après**

>   - Exigibilité : l'éditeur ne prend pas l'option pour les débits ; sa TVA est exigible à l'encaissement, et chaque paiement fait transmettre, par sa plateforme, le statut « Encaissée » de la facture, à sa date (CGI, art. 269, 2, c) ; une commission s'encaisse le jour où Stripe la retient, sa facture du mois transmettant à son émission un statut « Encaissée » par jour de retenue, avec ce jour et le montant encaissé par taux (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée).

**Raison** : Point ab52. Exigibilité de la TVA de la commission le jour de la retenue (point de droit DROIT-f) : option a de Claude, sous la marque existante. Tour 1 : le statut « Encaissée » porte chaque jour de retenue et son montant par taux, comme facture-electronique.md l. 54, jamais la date de l'émission.

#### Ligne 54

**Ce qui change**

- après « …les ait importés ou non » : + « ; la facture des commissions arrive de même, le type « Frais bancaires » proposé à son import, à la place de « Abonnements et logiciels » (voir « Commission du paiement en ligne », « Comptes de la société ») »

**Avant**

>   - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le propriétaire et l'administrateur qui a accès à tous les établissements la voient ; avec « Charges », ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électronique (SUPER PDP) ») ; sans « Charges », elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans « Charges » dans votre abonnement », sans bouton d'import ; la société lit aussi chaque facture et chaque avoir dans « Factures de PILIQI », qu'elle les ait importés ou non (décision de Claude, option recommandée).

**Après**

>   - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le propriétaire et l'administrateur qui a accès à tous les établissements la voient ; avec « Charges », ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électronique (SUPER PDP) ») ; sans « Charges », elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de PILIQI · sans « Charges » dans votre abonnement », sans bouton d'import ; la société lit aussi chaque facture et chaque avoir dans « Factures de PILIQI », qu'elle les ait importés ou non ; la facture des commissions arrive de même, le type « Frais bancaires » proposé à son import, à la place de « Abonnements et logiciels » (voir « Commission du paiement en ligne », « Comptes de la société ») (décision de Claude, option recommandée).

**Raison** : Point ab54. Réception de la facture des commissions comme toute facture de PILIQI, type « Frais bancaires » (`627`) proposé : option a de Claude (Q6, à vérifier par un expert-comptable, W30-5). Écart au plan, voulu : sans « Charges », aucune écriture ne se génère d'elle-même (le compte d'attente et les écritures ne viennent qu'avec « Comptabilité », qui ajoute « Charges ») ; la facture se lit dans les factures reçues, comme le dit déjà la ligne. « À la place de « Abonnements et logiciels » » fait de cette facture l'exception à facture-electronique.md l. 45 (voir notes-G1.md).

#### Ligne 58

**Ce qui change**

- après « …d'une société pour un tiers » : − « (décision » ; + « ; la commission de chaque paiement en ligne, Stripe la retient pour lui sur le paiement, sans qu'il en touche l'argent (voir « Commission du paiement en ligne ») (commission retenue par Stripe : décision de l'éditeur ; le reste : décision »

**Avant**

>   - L'éditeur encaisse ses propres factures, comme créancier, chez Stripe, son prestataire d'encaissement, sur son propre compte Stripe, prestataire de services de paiement agréé, dont le statut se relit sur stripe.com au lot qui code l'encaissement : prélèvement SEPA de base sur un mandat que la société signe sur la page de Stripe, ou carte qu'elle y enregistre ; un virement règle une facture due. Recevoir ce qui lui est dû n'est pas un service de paiement ; il ne touche jamais l'argent d'une société pour un tiers (décision de Claude).

**Après**

>   - L'éditeur encaisse ses propres factures, comme créancier, chez Stripe, son prestataire d'encaissement, sur son propre compte Stripe, prestataire de services de paiement agréé, dont le statut se relit sur stripe.com au lot qui code l'encaissement : prélèvement SEPA de base sur un mandat que la société signe sur la page de Stripe, ou carte qu'elle y enregistre ; un virement règle une facture due. Recevoir ce qui lui est dû n'est pas un service de paiement ; il ne touche jamais l'argent d'une société pour un tiers ; la commission de chaque paiement en ligne, Stripe la retient pour lui sur le paiement, sans qu'il en touche l'argent (voir « Commission du paiement en ligne ») (commission retenue par Stripe : décision de l'éditeur ; le reste : décision de Claude).

**Raison** : Point ab58. Décision de l'éditeur (P1 à P8 acceptés) : Stripe retient la commission sur le paiement. La marque « (décision de Claude) » se sépare, sans « option recommandée », comme elle l'était.

#### Ligne 63

**Ce qui change**

- après « …et un e-mail (décision de » : − « Claude). » ; + « Claude) ; un cabinet d'expertise comptable n'a jamais de moyen de paiement (décision de Claude, option recommandée). »

**Avant**

>   - Un mandat révoqué ou caduc, une carte expirée laissent la société sans moyen de paiement, ce que disent le bandeau, l'« À faire » et un e-mail (décision de Claude).

**Après**

>   - Un mandat révoqué ou caduc, une carte expirée laissent la société sans moyen de paiement, ce que disent le bandeau, l'« À faire » et un e-mail (décision de Claude) ; un cabinet d'expertise comptable n'a jamais de moyen de paiement (décision de Claude, option recommandée).

**Raison** : Point ab63. Un cabinet n'a jamais de moyen de paiement : option a de Claude retenue sur C13 (aucun moyen de paiement pour un cabinet, la commission étant retenue par Stripe) et sur la gratuité du cabinet (décision de l'éditeur) ; la part de K5 sur le départ du cabinet reste au lot 2. La marque « (décision de Claude) » de la ligne est gardée ; la partie ajoutée porte sa marque.

#### Ligne 68

**Ce qui change**

- après « …civ., art. 1219 et 1220) » : − « (décision » ; + « ; une facture des commissions, déjà payée, n'est jamais en retard (facture des commissions : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Une facture non payée à son échéance est en retard : relance le lendemain, puis sept jours après ; mise en demeure le quinzième jour, qui dit le montant, la date de la suspension et sa cause ; suspension pour impayé le trentième jour, jamais moins de huit jours après la mise en demeure, notifiée par e-mail (C. civ., art. 1219 et 1220) (décision de Claude, option recommandée).

**Après**

>   - Une facture non payée à son échéance est en retard : relance le lendemain, puis sept jours après ; mise en demeure le quinzième jour, qui dit le montant, la date de la suspension et sa cause ; suspension pour impayé le trentième jour, jamais moins de huit jours après la mise en demeure, notifiée par e-mail (C. civ., art. 1219 et 1220) ; une facture des commissions, déjà payée, n'est jamais en retard (facture des commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab68. Décision de l'éditeur (P1 à P8 acceptés) : la commission est retenue par Stripe, sa facture n'est jamais impayée. La marque se sépare.

#### Ligne 82

**Ce qui change**

- après « …de prix datée (forfait, fonction, » : − « plafond ou option), » ; + « plafond, option ou commission de chaque paiement en ligne), »
- après « …com., L. 442-1, I, 2°) » : − « (décision » ; + « (commission : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond ou option), annoncée au propriétaire par e-mail, par bandeau et dans l'« À faire » trois mois avant sa date ; jusque-là, la résiliation est sans frais ; aucune hausse dans les douze mois qui suivent la validation de la société (C. civ., art. 1165 et 1171 ; C. com., L. 442-1, I, 2°) (décision de Claude, option recommandée).

**Après**

>   - Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond, option ou commission de chaque paiement en ligne), annoncée au propriétaire par e-mail, par bandeau et dans l'« À faire » trois mois avant sa date ; jusque-là, la résiliation est sans frais ; aucune hausse dans les douze mois qui suivent la validation de la société (C. civ., art. 1165 et 1171 ; C. com., L. 442-1, I, 2°) (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab82. Décision de l'éditeur (P1 à P8 acceptés) : un nouveau prix de la commission, qui touche aussi le cabinet, s'annonce comme tout changement de prix. Aucune phrase sur un prix futur du cabinet, l'éditeur l'ayant voulu gratuit. Tour 2 : la commission suit le prix gardé douze mois et l'annonce trois mois avant par décision de l'éditeur (P1 à P8 acceptés) ; la marque se partage donc : « commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée », au lieu de la seule marque de Claude.

#### Ligne 85

**Ce qui change**

- après « …qui la précède et sa » : − « levée » ; + « levée, et la note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1), »
- après « …« Administration de l'éditeur ») » : − « (décision » ; + « (virement du trop retenu : décision de Claude, option recommandée ; le reste : décision »

**Avant**

> - Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, la suspension par l'éditeur, la mise en demeure qui la précède et sa levée se font dans son espace par deux opérateurs, la note d'un virement reçu par un seul ; la relance, la mise en demeure et la suspension pour impayé restent l'œuvre de la tâche des relances (voir « Administration de l'éditeur ») (décision de Claude).

**Après**

> - Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, la suspension par l'éditeur, la mise en demeure qui la précède et sa levée, et la note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1), se font dans son espace par deux opérateurs, la note d'un virement reçu par un seul ; la relance, la mise en demeure et la suspension pour impayé restent l'œuvre de la tâche des relances (voir « Administration de l'éditeur ») (virement du trop retenu : décision de Claude, option recommandée ; le reste : décision de Claude).

**Raison** : Point ab85. Virement du trop retenu noté par deux opérateurs : option a de QW30-1 (recommandée, appliquée en attendant la réponse). La marque « (décision de Claude) » se sépare de la partie ajoutée. Tour 2 : la même procédure à deux opérateurs note aussi la part qu'un remboursement fait hors de PILIQI a déjà rendue (commission, « Arrondi et trop retenu »).

**Question** : QW30-1

#### Ligne 91

**Ce qui change**

- après « …le contexte de cette société » : + « ; pour chaque facture des commissions, complémentaire comprise, elle lit aussi les sociétés du mois sur `commissions_mois`, même résiliées, puis, une société à la fois, la date, l'établissement, le territoire et les montants de ses commissions du mois, jamais un paiement, un client ni une facture de la société (voir « Commission du paiement en ligne ») »

**Avant**

> - La tâche de facturation du mois lit les abonnements en cours (société, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes de ses fonctions, ses réglages de l'abonnement (paiement, factures en plus) et son forfait propre s'il en a un, les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude, option recommandée).

**Après**

> - La tâche de facturation du mois lit les abonnements en cours (société, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes de ses fonctions, ses réglages de l'abonnement (paiement, factures en plus) et son forfait propre s'il en a un, les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société ; pour chaque facture des commissions, complémentaire comprise, elle lit aussi les sociétés du mois sur `commissions_mois`, même résiliées, puis, une société à la fois, la date, l'établissement, le territoire et les montants de ses commissions du mois, jamais un paiement, un client ni une facture de la société (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée).

**Raison** : Point ab91. Lectures de la tâche de facturation pour la commission : option a de Claude (Q3), sous la marque existante. Une société résiliée qui a une commission dans le mois la reçoit aussi (« Facture du mois »).

#### Ligne 92

**Ce qui change**

- après « …comptable, elle ne lit que » : − « ce que dira sa page dédiée, » ; + « ses commissions, »
- après « …lien ni rien d'un client » : − « (décision » ; + « (cabinet qui ne paie que ses commissions : décision de l'éditeur ; le reste : décision »

**Avant**

> - La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures de chacun de ses établissements et de la société, par jour, le nombre de ses comptes comptés par jour, les jours où la société ou chacun de ses établissements est suspendu par l'éditeur, avec le motif, jamais une facture ni un compte ; d'un cabinet d'expertise comptable, elle ne lit que ce que dira sa page dédiée, jamais une table d'un lien ni rien d'un client (décision de Claude, option recommandée).

**Après**

> - La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures de chacun de ses établissements et de la société, par jour, le nombre de ses comptes comptés par jour, les jours où la société ou chacun de ses établissements est suspendu par l'éditeur, avec le motif, jamais une facture ni un compte ; d'un cabinet d'expertise comptable, elle ne lit que ses commissions, jamais une table d'un lien ni rien d'un client (cabinet qui ne paie que ses commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab92. Décision de l'éditeur : le cabinet ne paie que ses commissions ; « page dédiée » retirée. La marque se sépare.

#### Ligne 93

**Ce qui change**

- après « …qui le dise (décision de » : − « Claude). » ; + « Claude) ; les notifications `application_fee.created` et `application_fee.refunded` du compte de la plateforme arrivent à cette même adresse, réservée aux événements du compte de la plateforme, abonnée sans les comptes connectés et vérifiée par son propre secret, jamais à celle des comptes connectés ; chacune trouve la société et la commission par la seule fonction de la base de « Commission du paiement en ligne », « Naissance », sur le compte connecté et l'identifiant de la commission ou du `payment_intent`, jamais par une recherche dans tout le logiciel ; sans commission trouvée, elle ne fait rien de plus, sans nouvel essai, et le rapprochement de la nuit reprend ce paiement (décision de Claude, option recommandée). »

**Avant**

> - La réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur, vérifie la signature avant toute autre lecture, puis lit la seule facture ou le seul moyen de paiement que nomme la notification, par son uuid, et travaille dans le contexte de sa société ; une référence inconnue est ignorée, sans réponse qui le dise (décision de Claude).

**Après**

> - La réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur, vérifie la signature avant toute autre lecture, puis lit la seule facture ou le seul moyen de paiement que nomme la notification, par son uuid, et travaille dans le contexte de sa société ; une référence inconnue est ignorée, sans réponse qui le dise (décision de Claude) ; les notifications `application_fee.created` et `application_fee.refunded` du compte de la plateforme arrivent à cette même adresse, réservée aux événements du compte de la plateforme, abonnée sans les comptes connectés et vérifiée par son propre secret, jamais à celle des comptes connectés ; chacune trouve la société et la commission par la seule fonction de la base de « Commission du paiement en ligne », « Naissance », sur le compte connecté et l'identifiant de la commission ou du `payment_intent`, jamais par une recherche dans tout le logiciel ; sans commission trouvée, elle ne fait rien de plus, sans nouvel essai, et le rapprochement de la nuit reprend ce paiement (décision de Claude, option recommandée).

**Raison** : Point ab93. Réception des notifications de commission du compte de la plateforme (option a de Claude, Q5) : lecture limitée au compte connecté nommé et à sa société, sur l'unicité voulue de l'identifiant d'un compte Stripe encore connecté (isolation-et-lectures.md). La marque « (décision de Claude) » de la ligne est gardée ; la partie ajoutée porte sa marque. Tour 1 : les événements `application_fee.*` sont ceux du compte de la plateforme, reçus à cette adresse à part, abonnée sans les comptes connectés, avec son propre secret ; la société se trouve par la commission (compte connecté et `payment_intent`), jamais par « la dernière connexion », qui donnerait la mauvaise société pour un compte reconnecté depuis à une autre. Tour 2 : une notification `application_fee.*` qui ne trouve pas sa commission n'a plus de nouvel essai ; seul le rapprochement de la nuit tranche (commission, « Naissance »).

#### Ligne 94

**Ce qui change**

- après « …(identifiant, société, échéance, reste dû), » : + « jamais une facture des commissions, déjà payée, »
- après « …chaque requête filtrée par elle » : − « (décision » ; + « (facture des commissions : décision de l'éditeur ; le reste : décision »

**Avant**

> - La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance (identifiant, société, échéance, reste dû), puis travaille une société à la fois, dans son contexte, chaque requête filtrée par elle (décision de Claude).

**Après**

> - La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance (identifiant, société, échéance, reste dû), jamais une facture des commissions, déjà payée, puis travaille une société à la fois, dans son contexte, chaque requête filtrée par elle (facture des commissions : décision de l'éditeur ; le reste : décision de Claude).

**Raison** : Point ab94. Décision de l'éditeur (P1 à P8 acceptés) : la facture des commissions est payée par la retenue, jamais relancée. La marque « (décision de Claude) » se sépare.

#### Ligne 95

**Ce qui change**

- après « …du forfait, des fonctions, du » : − « plafond et des options, » ; + « plafond, des options et de la commission de chaque paiement en ligne, »

**Avant**

> - La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond et des options, en vigueur et à venir, jamais un forfait propre à une société ni aucune donnée d'une société (décision de Claude, option recommandée).

**Après**

> - La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond, des options et de la commission de chaque paiement en ligne, en vigueur et à venir, jamais un forfait propre à une société ni aucune donnée d'une société (décision de Claude, option recommandée).

**Raison** : Point ab95. La page publique lit aussi le prix public de la commission, pour la bulle de « Paiement par lien » (option a de Claude, Q1), sous la marque existante.

#### Ligne 96

**Ce qui change**

- après « …société, et le PDF d'une » : − « facture » ; + « facture, facture des commissions et facture complémentaire comprises, »

**Avant**

> - La page « Abonnement » et « Factures de PILIQI » d'une société, et le PDF d'une facture ou d'un avoir, ne lisent que les lignes de cette société ; chaque facture, avoir ou moyen de paiement s'y désigne par son uuid, et une ligne d'une autre société rend « Page introuvable. » (décision de Claude).

**Après**

> - La page « Abonnement » et « Factures de PILIQI » d'une société, et le PDF d'une facture, facture des commissions et facture complémentaire comprises, ou d'un avoir, ne lisent que les lignes de cette société ; chaque facture, avoir ou moyen de paiement s'y désigne par son uuid, et une ligne d'une autre société rend « Page introuvable. » (décision de Claude).

**Raison** : Point ab96. Les factures des commissions se lisent et se désignent comme toute facture de PILIQI, par leur uuid. Marque existante « (décision de Claude) » gardée : rien de l'éditeur n'est ajouté.

#### Ligne 97

**Ce qui change**

- après « …Place des documents déposés » » : − « (place-des-documents.md). » ; + « (place-des-documents.md) ; la commission : voir « Commission du paiement en ligne » (commission-paiement-en-ligne.md). »

**Avant**

> - Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, « Stockage », les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`) ; la place des documents déposés : voir « Place des documents déposés » (place-des-documents.md).

**Après**

> - Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, « Stockage », les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`) ; la place des documents déposés : voir « Place des documents déposés » (place-des-documents.md) ; la commission : voir « Commission du paiement en ligne » (commission-paiement-en-ligne.md).

**Raison** : Point ab97. Renvoi seul vers le fichier de la commission (fichier à part : option a de Claude) ; la ligne n'a pas de marque et le renvoi n'en ajoute pas.

#### Ligne 98

**Ce qui change**

- après « …« Administration de l'éditeur ») » : − « (décision » ; + « ; un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société s'ajoute toujours, même au-delà de la place comprise (voir « Place des documents déposés ») (envoi du cabinet lié toujours ajouté : décision de l'éditeur ; le reste : décision »

**Avant**

> - La place des documents (voir « Place des documents déposés ») : dans le panneau d'un établissement, et pour tout compte qui ne voit pas tous les établissements, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés, montrée à partir de 10 sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).

**Après**

> - La place des documents (voir « Place des documents déposés ») : dans le panneau d'un établissement, et pour tout compte qui ne voit pas tous les établissements, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés, montrée à partir de 10 sociétés (voir « Administration de l'éditeur ») ; un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société s'ajoute toujours, même au-delà de la place comprise (voir « Place des documents déposés ») (envoi du cabinet lié toujours ajouté : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ab98. Décision de l'éditeur : ce que le cabinet lié dépose chez son client n'est jamais refusé, même au-delà de la place comprise ; l'expert-comptable déclaré suit la même règle, précision de la décision de l'éditeur écrite « décision de Claude, option recommandée ». La marque se sépare.

### `.claude/rules/activites-et-limites.md`

#### Ligne 42

**Ce qui change**

- après « …la fonction « Charges » » : + « (voir « Abonnements · forfait et fonctions ») »
- après « …facture par un lien avec » : − « Stripe avec la fonction « Paiement par lien » (voir « Abonnements · forfait et fonctions » ; + « Stripe, dans le forfait, avec la commission de PILIQI (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne »

**Avant**

>     - charges avec la fonction « Charges » ; paiement d'une facture par un lien avec Stripe avec la fonction « Paiement par lien » (voir « Abonnements · forfait et fonctions »).

**Après**

>     - charges avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; paiement d'une facture par un lien avec Stripe, dans le forfait, avec la commission de PILIQI (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne »).

**Raison** : Point al42. « Paiement par lien » sort de la carte et entre dans le forfait, avec la commission de 0,20 € HT par paiement Stripe (décision de l'éditeur, sans marque). Le renvoi à « Abonnements · forfait et fonctions » reste pour « Charges », qui est toujours une fonction ; le paiement par lien renvoie au nouveau fichier. Prix écrit : celui de l'éditeur. Tour 1 : « sauf forfait propre », un forfait propre pouvant fixer une autre commission, 0 € compris.

### `.claude/rules/administration-de-l-editeur.md`

#### Ligne 30

**Ce qui change**

- après « …pour impayé, remboursement d'un crédit, » : + « note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1), »

**Avant**

> - Gestes à deux personnes (décision de Claude) : révocation d'une société, correction d'un SIREN, libération d'un SIRET, annulation d'une cession si l'éditeur la garde (Q25.10, ouverte), retrait d'un ticket Z non signé, changement légal de fin d'exercice, mise en demeure, suspension et levée par l'éditeur, décision d'une récupération ou d'un transfert forcé, ouverture pour un incident ou une réquisition, avoir de PILIQI, liste d'adresses IP, invitation, changement de rôle et désactivation d'un opérateur, résolution du contrat pour impayé, remboursement d'un crédit, écriture, changement et retrait d'un forfait propre à une société (voir « Abonnements · forfait et fonctions »), correction du territoire d'un établissement, clôture d'une inscription pour refus ou pour un type d'activité choisi par erreur, refus d'une inscription après l'examen des pièces (décision de Claude, option recommandée).

**Après**

> - Gestes à deux personnes (décision de Claude) : révocation d'une société, correction d'un SIREN, libération d'un SIRET, annulation d'une cession si l'éditeur la garde (Q25.10, ouverte), retrait d'un ticket Z non signé, changement légal de fin d'exercice, mise en demeure, suspension et levée par l'éditeur, décision d'une récupération ou d'un transfert forcé, ouverture pour un incident ou une réquisition, avoir de PILIQI, liste d'adresses IP, invitation, changement de rôle et désactivation d'un opérateur, résolution du contrat pour impayé, remboursement d'un crédit, note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1), écriture, changement et retrait d'un forfait propre à une société (voir « Abonnements · forfait et fonctions »), correction du territoire d'un établissement, clôture d'une inscription pour refus ou pour un type d'activité choisi par erreur, refus d'une inscription après l'examen des pièces (décision de Claude, option recommandée).

**Raison** : Point ad30. Virement du trop retenu noté par deux opérateurs : option a de QW30-1 (recommandée, appliquée en attendant la réponse), sous la marque de fin « (décision de Claude, option recommandée) ». Tour 2 : le geste à deux note aussi la part qu'un remboursement fait hors de PILIQI a déjà rendue.

**Question** : QW30-1

#### Ligne 31

**Ce qui change**

- après « …suffit pour noter un virement » : − « reçu et » ; + « reçu, »
- après « …courrier après l'examen des pièces » : + « et pour « Marquer traitée » une entrée de « À traiter » de la commission d'un paiement en ligne, hors celle d'un trop retenu, qui se ferme avec le passage de son en-tête à « rendu », le geste portant son jeton et s'inscrivant au journal de l'éditeur (ci-dessous, « Lectures permises hors portée ») »

**Avant**

>   - Un seul opérateur suffit pour noter un virement reçu et pour faire partir un courrier après l'examen des pièces (décision de Claude, option recommandée).

**Après**

>   - Un seul opérateur suffit pour noter un virement reçu, pour faire partir un courrier après l'examen des pièces et pour « Marquer traitée » une entrée de « À traiter » de la commission d'un paiement en ligne, hors celle d'un trop retenu, qui se ferme avec le passage de son en-tête à « rendu », le geste portant son jeton et s'inscrivant au journal de l'éditeur (ci-dessous, « Lectures permises hors portée ») (décision de Claude, option recommandée).

**Raison** : Tour 3 (entrée ajoutée) : les entrées de « À traiter » nées de la commission (remboursement fait hors de PILIQI, commission sans passage, paiement illisible, écart) n'avaient aucun geste qui les clôt ; « Marquer traitée » les clôt, par un seul opérateur, car il ne fait que fermer une alerte, sans rien rendre ni écrire chez une société, sous son jeton (`demandes-repetees.md`, gestes de l'éditeur) et au journal de l'éditeur ; l'entrée d'un trop retenu se ferme d'elle-même quand son en-tête est « rendu ». Sous la marque existante de la ligne. Tour 4 : l'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu », par la fonction qui écrit une alerte de l'éditeur (ci-dessous, l. 91) ; « d'elle-même » ne disait ni qui la ferme ni quand.

#### Ligne 32

**Ce qui change**

- après « …le prix de la facture » : − « au-delà et ceux des options » ; + « au-delà, ceux des options et le prix HT de la commission de chaque paiement en ligne de cette société, 0 € compris »
- après « …au plus 480 en plus » : − « (décision » ; + « (commission dans le forfait propre : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Un forfait propre à une société (voir « Abonnements · forfait et fonctions ») porte l'identifiant de cette société ; la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé ; il ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Il part du forfait et des fonctions de la société, qu'il garde, et fixe, datés, son prix mensuel HT, son plafond, ses factures comprises par mois, sa place comprise des documents déposés, le prix de la facture au-delà et ceux des options ; une fonction s'y ajoute ou s'en retire à son prix public, sous le plafond du devis (proposé par Claude, à confirmer par l'éditeur) ; il prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retiré, la société garde ses fonctions, au forfait public et aux prix du jour, avec ses options et au plus 480 factures en plus ; la fiche de l'éditeur le montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI » ; la page « Abonnement » de sa société le montre avec ses prix, et « Changer vos fonctions et vos options » le montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; le quitter pour le forfait public, dans « Changer vos fonctions et vos options », est un retrait, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (décision de Claude, option recommandée).

**Après**

>   - Un forfait propre à une société (voir « Abonnements · forfait et fonctions ») porte l'identifiant de cette société ; la page publique, l'écran « Changer vos fonctions et vos options » d'une autre société et la facturation des autres sociétés ne le lisent jamais, par un filtre explicite et testé ; il ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Il part du forfait et des fonctions de la société, qu'il garde, et fixe, datés, son prix mensuel HT, son plafond, ses factures comprises par mois, sa place comprise des documents déposés, le prix de la facture au-delà, ceux des options et le prix HT de la commission de chaque paiement en ligne de cette société, 0 € compris ; une fonction s'y ajoute ou s'en retire à son prix public, sous le plafond du devis (proposé par Claude, à confirmer par l'éditeur) ; il prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retiré, la société garde ses fonctions, au forfait public et aux prix du jour, avec ses options et au plus 480 factures en plus ; la fiche de l'éditeur le montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI » ; la page « Abonnement » de sa société le montre avec ses prix, et « Changer vos fonctions et vos options » le montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; le quitter pour le forfait public, dans « Changer vos fonctions et vos options », est un retrait, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (commission dans le forfait propre : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ad32. Décision de l'éditeur (P1 à P8 acceptés) : un forfait propre peut fixer une autre commission pour une société, 0 € compris. La dernière marque se sépare.

#### Ligne 46

**Ce qui change**

- après « …De l'abonnement d'une société ») » : + « et ses commissions de chaque paiement en ligne, à l'onglet « Commissions » de « Factures de PILIQI », lues par la seule fonction de la base de « Commission du paiement en ligne », qui ne rend que leurs colonnes (date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture) et leurs totaux de chaque mois, jamais un client, un identifiant de Stripe ni le montant du paiement, chaque lecture au journal de l'éditeur, le reste à rendre d'un trop retenu de ses factures des commissions, que dit la seule note de son virement ou de sa part rendue hors de PILIQI, et ce que disent les entrées de « À traiter » de la commission (ci-dessous, « Lectures permises hors portée » ; voir « Commission du paiement en ligne ») (chaque commission montrée : décision de l'éditeur ; colonnes, fonction et trop retenu : décision de Claude, option recommandée) »

**Avant**

>   - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-dessous, « De l'abonnement d'une société ») : la fiche d'une société ne montre que son identité, ses établissements (nom, code, SIRET, territoire, activités, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérification, son abonnement, ses procédures et ses ouvertures, jamais un montant, un nombre de documents, un client ni un produit (décision de Claude, option recommandée) ; seules les statistiques comptent des documents, sans société (décision de Claude, option recommandée).

**Après**

>   - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-dessous, « De l'abonnement d'une société ») et ses commissions de chaque paiement en ligne, à l'onglet « Commissions » de « Factures de PILIQI », lues par la seule fonction de la base de « Commission du paiement en ligne », qui ne rend que leurs colonnes (date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture) et leurs totaux de chaque mois, jamais un client, un identifiant de Stripe ni le montant du paiement, chaque lecture au journal de l'éditeur, le reste à rendre d'un trop retenu de ses factures des commissions, que dit la seule note de son virement ou de sa part rendue hors de PILIQI, et ce que disent les entrées de « À traiter » de la commission (ci-dessous, « Lectures permises hors portée » ; voir « Commission du paiement en ligne ») (chaque commission montrée : décision de l'éditeur ; colonnes, fonction et trop retenu : décision de Claude, option recommandée) : la fiche d'une société ne montre que son identité, ses établissements (nom, code, SIRET, territoire, activités, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérification, son abonnement, ses procédures et ses ouvertures, jamais un montant, un nombre de documents, un client ni un produit (décision de Claude, option recommandée) ; seules les statistiques comptent des documents, sans société (décision de Claude, option recommandée).

**Raison** : Point ad46. Décision de l'éditeur : chaque commission s'affiche dans l'espace de l'éditeur ; exception à « rien de l'activité d'une société ne se lit » (point de droit DROIT-e). Colonnes et fonction : option a de Claude (Q3, Q4), mêmes colonnes que la règle « Lecture de l'éditeur » du nouveau fichier et qu'isolation-et-lectures.md. Écart au plan, voulu : l'onglet est dans « Factures de PILIQI », l'écran « Abonnements et factures » n'existant pas dans l'espace de l'éditeur. Tour 1 : le reste d'un trop retenu, lu par l'entrée de « À traiter » et par la procédure qui note son virement (option a de QW30-1). Tour 2 : les entrées de « À traiter » d'un remboursement fait hors de PILIQI et d'une commission sans passage (date, somme, société ou « compte inconnu ») sont des lectures de l'activité d'une société hors d'une ouverture : elles s'ajoutent à la liste fermée. Tour 3 : l'entrée d'un paiement illisible est nommée ; ce que dit chaque entrée se lit dans « Lectures permises hors portée », ci-dessous. Tour 4 : le reste à rendre d'un trop retenu ne se lit plus que dans la note de son virement ou de sa part rendue, faite dans le contexte de la société, l'entrée de « À traiter » ne gardant que ce qui ne change plus ; la liste fermée nomme aussi l'entrée d'un trop retenu et celle d'un écart, que décrit la l. 91. Tour 7 : la ligne nomme « les entrées de « À traiter » de la commission », que « Lectures permises hors portée » (l. 91) énumère et dont elle dit seule le texte, au lieu d'en refaire la liste : l'entrée nouvelle d'un remboursement de PILIQI qui dépasse le reste (QW30-5) y entre ainsi sans que l'exception « rien de l'activité d'une société ne se lit » devienne fausse, et le fichier garde sa place sous 40 000 caractères.

**Question** : QW30-1, QW30-5

#### Ligne 69

**Ce qui change**

- après « …lecture s'inscrit au journal de » : − « l'éditeur. » ; + « l'éditeur ; elle montre aussi le total des commissions de chaque mois, toutes les sociétés additionnées, lu dans `commissions_mois`, jamais par société, celles d'une société ne se lisant qu'à l'onglet « Commissions » de « Factures de PILIQI » (décision de Claude, option recommandée). »

**Avant**

>   - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.

**Après**

>   - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur ; elle montre aussi le total des commissions de chaque mois, toutes les sociétés additionnées, lu dans `commissions_mois`, jamais par société, celles d'une société ne se lisant qu'à l'onglet « Commissions » de « Factures de PILIQI » (décision de Claude, option recommandée).

**Raison** : Point ad69. Statistiques : le seul total des commissions du mois, sans société (option a de Claude, Q4), marqué sur la seule partie ajoutée.

#### Ligne 73

**Ce qui change**

- après « …les paiements des abonnements à » : − « PILIQI, » ; + « PILIQI et les commissions que Stripe retient pour PILIQI sur les paiements en ligne des sociétés (décision de l'éditeur ; voir « Commission du paiement en ligne »), »
- après « …connecté ni à lire ses » : − « paiements » ; + « paiements, hors les commissions de PILIQI (`application_fee`) et leurs remboursements »
- après « …connectés (sessions de paiement en » : + « écriture, leur expiration comprise ; remboursements des commissions de PILIQI en »
- après « …paiements, remboursements, contestations, soldes, versements, » : − « comptes et événements en lecture) » ; + « comptes, événements et commissions de PILIQI en lecture), droits relevés sur la documentation de Stripe au lot qui la code (`lois-a-relire-suite.md`, W30-1) (droits de la clé pour la commission : décision de Claude, option recommandée) »

**Avant**

>   - Sa politique de contenu est celle de « Écrans », sans aucune source de plus ; `'unsafe-eval'` n'y reste que tant que Livewire l'exige (décision de Claude). Compte Stripe de la plateforme : l'éditeur a un compte Stripe de plateforme, à son nom, qui sert à connecter les comptes Stripe des sociétés et à y agir pour elles, l'argent d'une vente allant toujours au compte de la société, jamais à celui de l'éditeur ; le même compte reçoit les paiements des abonnements à PILIQI, seul argent qui y entre, et sert à tout ce dont PILIQI a besoin pour lui-même (voir « Abonnements », prestataire d'encaissement de l'éditeur) ; seuls les administrateurs de l'éditeur y entrent, chacun avec son propre compte chez Stripe et sa double authentification par clé de sécurité, jamais un compte partagé, et chaque changement de ses réglages s'inscrit au journal de l'éditeur ; son tableau de bord ne sert qu'aux réglages de la plateforme (OAuth et adresse de retour, point d'arrivée des notifications, clés, profil de la plateforme) et à l'encaissement des abonnements de PILIQI, jamais à ouvrir un compte connecté ni à lire ses paiements : l'éditeur ne lit les données d'une société que par une ouverture, dans PILIQI ; une clé restreinte par usage, limitée aux adresses IP des serveurs de production, changée chaque année et à tout soupçon : la première pour l'échange des codes (« Connect OAuth » en écriture) et le débranchement, avec les droits que la documentation de Stripe exige pour lui, relevés au lot ; la seconde pour les paiements sur les comptes connectés (sessions de paiement en écriture ; paiements, remboursements, contestations, soldes, versements, comptes et événements en lecture) ; les clés de l'encaissement des abonnements, sur le compte de l'éditeur lui-même, restreintes de même, leurs droits relevés au lot qui code cet encaissement, et ses notifications reçues à une adresse à part, avec leur propre secret, jamais à celle des comptes connectés ; la clé secrète entière ne sert pas dans PILIQI ; le secret de signature des notifications se change chaque année et à tout soupçon, PILIQI acceptant l'ancien au plus vingt-quatre heures, délai réglé aussi chez Stripe ; une violation qui touche une de ces clés ou ce secret : l'éditeur les change aussitôt chez Stripe et dans la configuration, l'inscrit à son registre des violations et envoie l'avis à chaque société qui a un compte connecté, une société à la fois, la société n'ayant rien à changer (voir « Développement », « Violation de données »).

**Après**

>   - Sa politique de contenu est celle de « Écrans », sans aucune source de plus ; `'unsafe-eval'` n'y reste que tant que Livewire l'exige (décision de Claude). Compte Stripe de la plateforme : l'éditeur a un compte Stripe de plateforme, à son nom, qui sert à connecter les comptes Stripe des sociétés et à y agir pour elles, l'argent d'une vente allant toujours au compte de la société, jamais à celui de l'éditeur ; le même compte reçoit les paiements des abonnements à PILIQI et les commissions que Stripe retient pour PILIQI sur les paiements en ligne des sociétés (décision de l'éditeur ; voir « Commission du paiement en ligne »), seul argent qui y entre, et sert à tout ce dont PILIQI a besoin pour lui-même (voir « Abonnements », prestataire d'encaissement de l'éditeur) ; seuls les administrateurs de l'éditeur y entrent, chacun avec son propre compte chez Stripe et sa double authentification par clé de sécurité, jamais un compte partagé, et chaque changement de ses réglages s'inscrit au journal de l'éditeur ; son tableau de bord ne sert qu'aux réglages de la plateforme (OAuth et adresse de retour, point d'arrivée des notifications, clés, profil de la plateforme) et à l'encaissement des abonnements de PILIQI, jamais à ouvrir un compte connecté ni à lire ses paiements, hors les commissions de PILIQI (`application_fee`) et leurs remboursements : l'éditeur ne lit les données d'une société que par une ouverture, dans PILIQI ; une clé restreinte par usage, limitée aux adresses IP des serveurs de production, changée chaque année et à tout soupçon : la première pour l'échange des codes (« Connect OAuth » en écriture) et le débranchement, avec les droits que la documentation de Stripe exige pour lui, relevés au lot ; la seconde pour les paiements sur les comptes connectés (sessions de paiement en écriture, leur expiration comprise ; remboursements des commissions de PILIQI en écriture ; paiements, remboursements, contestations, soldes, versements, comptes, événements et commissions de PILIQI en lecture), droits relevés sur la documentation de Stripe au lot qui la code (`lois-a-relire-suite.md`, W30-1) (droits de la clé pour la commission : décision de Claude, option recommandée) ; les clés de l'encaissement des abonnements, sur le compte de l'éditeur lui-même, restreintes de même, leurs droits relevés au lot qui code cet encaissement, et ses notifications reçues à une adresse à part, avec leur propre secret, jamais à celle des comptes connectés ; la clé secrète entière ne sert pas dans PILIQI ; le secret de signature des notifications se change chaque année et à tout soupçon, PILIQI acceptant l'ancien au plus vingt-quatre heures, délai réglé aussi chez Stripe ; une violation qui touche une de ces clés ou ce secret : l'éditeur les change aussitôt chez Stripe et dans la configuration, l'inscrit à son registre des violations et envoie l'avis à chaque société qui a un compte connecté, une société à la fois, la société n'ayant rien à changer (voir « Développement », « Violation de données »).

**Raison** : Point ad73. Décision de l'éditeur (P1 à P8 acceptés) : le compte de la plateforme reçoit aussi les commissions retenues par Stripe ; la ligne qui disait « seul argent » les abonnements devient vraie. Sa part porte sa marque « (décision de l'éditeur ; voir … ) » à sa place. Droits de la seconde clé restreinte : option a de Claude, marquée sur sa seule partie, à relire sur la documentation de Stripe (W30-1).

#### Ligne 91

**Ce qui change**

- après « …les gestes et les alertes, » : + « dont le remboursement d'un trop retenu de commission en échec depuis trente jours, bloqué par un compte Stripe déconnecté ou arrêté par un remboursement fait hors de PILIQI, ce remboursement lui-même, un remboursement de PILIQI qui dépasse le reste, et l'écart du rapprochement des commissions, commission sans passage et paiement illisible compris (voir « Commission du paiement en ligne », QW30-1, QW30-5 ; décision de Claude, option recommandée), »
- après « …jamais par leur identifiant interne. » : + « Chaque entrée de la commission ne dit que son cas et ce qui n'y change plus, chaque société par uuid et SIREN, jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage, d'un paiement illisible et d'un écart : celle d'un trop retenu, la société de son en-tête et le numéro de la facture, jamais le reste à rendre, que seule lit la note de son virement ou de sa part rendue hors de PILIQI, dans le contexte de la société ; celle d'un remboursement fait hors de PILIQI, ou de PILIQI qui dépasse le reste, la société et la référence PILIQI du paiement de sa commission, la date et le montant du remboursement ; celle d'un écart, la société et la référence PILIQI du paiement de sa commission, trouvée par la fonction de « Naissance », jamais par celle du compte connecté, le `fee_` de sa commission, la date du paiement et les sommes retenues par PILIQI et par Stripe ; celle d'une commission sans passage, « Aucun passage », et celle d'un paiement illisible, « Paiement illisible, compte déconnecté », chacune avec le `fee_` de la commission de Stripe, la date du paiement, la somme retenue et la société que rend la fonction du compte connecté de « Commission du paiement en ligne », ou « compte inconnu ». L'entrée d'un paiement illisible dit aussi « Commissions possibles de ce paiement, déjà nées chez PILIQI : », puis la référence PILIQI et la société de chaque commission que le rapprochement trouve par la fonction de « Naissance », sur l'index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul (voir « Vitesse et tables de totaux ») : même compte connecté que la commission de Stripe, date à un jour près de celle où Stripe a créé sa commission, au calendrier de Paris, quelle que soit sa somme retenue, chaque référence lue dans le contexte de sa société, et « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. » ; elle dit « Aucune commission possible de ce paiement chez PILIQI. » quand le rapprochement n'en trouve aucune. Un remboursement fait hors de PILIQI d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui : l'entrée de son `fee_`, née une seule fois, vaut pour lui. Chaque entrée s'écrit par la fonction de la base qui écrit une alerte de l'éditeur, sa nature et sa référence (uuid de l'en-tête du trop retenu, `fr_` ou `fee_`) gardées dans deux colonnes de la table des alertes de l'éditeur, jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart, uniques ensemble sur toutes ses lignes, fermées comprises, de sorte qu'un cas revu une autre nuit ne fait jamais une seconde entrée. L'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu », note des deux opérateurs ou remboursement de PILIQI noté, par cette même fonction, juste après l'en-tête et avant la commission et `commissions_mois` d'un remboursement noté, `commissions_mois` restant verrouillée en dernier, et jamais autrement, « Marquer traitée » se refusant sur elle ; chacune des autres se ferme par « Marquer traitée » (ci-dessus, « Gestes à deux personnes ») et reste ouverte sans ce geste. Tests : le texte de chaque entrée, le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart, chacune le sien, et dans aucune autre ; l'entrée d'un trop retenu fermée dans la même transaction que le passage de son en-tête à « rendu », par une note et par un remboursement de PILIQI noté, jamais sans lui, encore ouverte après une note refusée ou partielle, la note suivante montrant le reste juste, et « Marquer traitée » refusé sur elle ; un remboursement de PILIQI déjà noté, revu par la relecture ou la notification, sans entrée ; chaque autre entrée close par « Marquer traitée » ou restée ouverte sans lui ; paiement illisible avec une commission possible, avec plusieurs, dont deux de sociétés différentes, et sans aucune, une commission au `fee_` connu ou datée à plus d'un jour d'écart jamais proposée, une commission d'une autre somme retenue proposée quand même, la recherche lue sur l'index partiel, où une commission au `fee_` connu n'est jamais ; remboursement fait hors de PILIQI d'une commission sans passage, puis d'un paiement illisible, vu par le rapprochement à travers l'événement, sans seconde entrée ni texte vide ; entrée d'un écart qui nomme la société et la référence de sa commission, même pour un compte connecté depuis à une autre société, et montre les sommes retenues par PILIQI et par Stripe (décision de Claude, option recommandée). »

**Avant**

> - La file « À traiter », le tableau de bord et les alertes de l'éditeur, comme ses e-mails, ne lisent que les codes saisis, les pièces, les procédures, les gestes et les alertes, chaque société et chaque établissement désignés par uuid et, pour l'éditeur, par SIREN, jamais par leur identifiant interne.

**Après**

> - La file « À traiter », le tableau de bord et les alertes de l'éditeur, comme ses e-mails, ne lisent que les codes saisis, les pièces, les procédures, les gestes et les alertes, dont le remboursement d'un trop retenu de commission en échec depuis trente jours, bloqué par un compte Stripe déconnecté ou arrêté par un remboursement fait hors de PILIQI, ce remboursement lui-même, un remboursement de PILIQI qui dépasse le reste, et l'écart du rapprochement des commissions, commission sans passage et paiement illisible compris (voir « Commission du paiement en ligne », QW30-1, QW30-5 ; décision de Claude, option recommandée), chaque société et chaque établissement désignés par uuid et, pour l'éditeur, par SIREN, jamais par leur identifiant interne. Chaque entrée de la commission ne dit que son cas et ce qui n'y change plus, chaque société par uuid et SIREN, jamais un identifiant de Stripe, hors le `fee_` des entrées d'une commission sans passage, d'un paiement illisible et d'un écart : celle d'un trop retenu, la société de son en-tête et le numéro de la facture, jamais le reste à rendre, que seule lit la note de son virement ou de sa part rendue hors de PILIQI, dans le contexte de la société ; celle d'un remboursement fait hors de PILIQI, ou de PILIQI qui dépasse le reste, la société et la référence PILIQI du paiement de sa commission, la date et le montant du remboursement ; celle d'un écart, la société et la référence PILIQI du paiement de sa commission, trouvée par la fonction de « Naissance », jamais par celle du compte connecté, le `fee_` de sa commission, la date du paiement et les sommes retenues par PILIQI et par Stripe ; celle d'une commission sans passage, « Aucun passage », et celle d'un paiement illisible, « Paiement illisible, compte déconnecté », chacune avec le `fee_` de la commission de Stripe, la date du paiement, la somme retenue et la société que rend la fonction du compte connecté de « Commission du paiement en ligne », ou « compte inconnu ». L'entrée d'un paiement illisible dit aussi « Commissions possibles de ce paiement, déjà nées chez PILIQI : », puis la référence PILIQI et la société de chaque commission que le rapprochement trouve par la fonction de « Naissance », sur l'index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul (voir « Vitesse et tables de totaux ») : même compte connecté que la commission de Stripe, date à un jour près de celle où Stripe a créé sa commission, au calendrier de Paris, quelle que soit sa somme retenue, chaque référence lue dans le contexte de sa société, et « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. » ; elle dit « Aucune commission possible de ce paiement chez PILIQI. » quand le rapprochement n'en trouve aucune. Un remboursement fait hors de PILIQI d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui : l'entrée de son `fee_`, née une seule fois, vaut pour lui. Chaque entrée s'écrit par la fonction de la base qui écrit une alerte de l'éditeur, sa nature et sa référence (uuid de l'en-tête du trop retenu, `fr_` ou `fee_`) gardées dans deux colonnes de la table des alertes de l'éditeur, jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart, uniques ensemble sur toutes ses lignes, fermées comprises, de sorte qu'un cas revu une autre nuit ne fait jamais une seconde entrée. L'entrée d'un trop retenu se ferme dans la transaction qui fait passer son en-tête à « rendu », note des deux opérateurs ou remboursement de PILIQI noté, par cette même fonction, juste après l'en-tête et avant la commission et `commissions_mois` d'un remboursement noté, `commissions_mois` restant verrouillée en dernier, et jamais autrement, « Marquer traitée » se refusant sur elle ; chacune des autres se ferme par « Marquer traitée » (ci-dessus, « Gestes à deux personnes ») et reste ouverte sans ce geste. Tests : le texte de chaque entrée, le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart, chacune le sien, et dans aucune autre ; l'entrée d'un trop retenu fermée dans la même transaction que le passage de son en-tête à « rendu », par une note et par un remboursement de PILIQI noté, jamais sans lui, encore ouverte après une note refusée ou partielle, la note suivante montrant le reste juste, et « Marquer traitée » refusé sur elle ; un remboursement de PILIQI déjà noté, revu par la relecture ou la notification, sans entrée ; chaque autre entrée close par « Marquer traitée » ou restée ouverte sans lui ; paiement illisible avec une commission possible, avec plusieurs, dont deux de sociétés différentes, et sans aucune, une commission au `fee_` connu ou datée à plus d'un jour d'écart jamais proposée, une commission d'une autre somme retenue proposée quand même, la recherche lue sur l'index partiel, où une commission au `fee_` connu n'est jamais ; remboursement fait hors de PILIQI d'une commission sans passage, puis d'un paiement illisible, vu par le rapprochement à travers l'événement, sans seconde entrée ni texte vide ; entrée d'un écart qui nomme la société et la référence de sa commission, même pour un compte connecté depuis à une autre société, et montre les sommes retenues par PILIQI et par Stripe (décision de Claude, option recommandée).

**Raison** : Point ad91. Alertes de la commission dans « À traiter » : option a de QW30-1 et de Claude (rapprochement), marquées sur leur seule partie ; chaque société désignée par uuid et SIREN, comme le dit la ligne. Tour 2 : la file nomme le remboursement fait hors de PILIQI et la commission sans passage (commission, « Arrondi et trop retenu », « Rapprochement de chaque nuit »). Tour 3 : ce que dit chaque entrée de la commission se réunit ici, avec la file qui la garde (texte venu de « Arrondi et trop retenu » et de « Rapprochement de chaque nuit », sans rien perdre) ; l'entrée d'une commission sans passage dit « Aucun passage », celle d'un paiement illisible l'avertissement qu'une commission de ce paiement peut déjà être née et facturée, pour qu'aucun remboursement ne se fasse à la main sur une commission due ; la référence qui rend l'entrée unique se garde dans la table des alertes de l'éditeur, jamais montrée, unique avec sa nature sur toutes ses lignes, fermées comprises, pour qu'un cas revu par la marge du rapprochement ne fasse pas une seconde entrée ; chaque entrée a sa fin : d'elle-même pour un trop retenu, sinon « Marquer traitée ». Tour 4 : une entrée ne garde que ce qui ne change plus : celle d'un trop retenu ne montre plus le reste à rendre, que lit la seule note de son virement, dans le contexte de la société, et se ferme dans la transaction qui fait passer son en-tête à « rendu » (note ou remboursement de PILIQI noté), par la fonction qui écrit une alerte de l'éditeur, « Marquer traitée » se refusant sur elle ; l'entrée d'un paiement illisible nomme les commissions possibles de ce paiement (même compte connecté, `fee_` nul, date à un jour près, quelle que soit la somme retenue, pour qu'un écart de somme n'en cache aucune), que le rapprochement trouve par la fonction de « Naissance » sur l'index (identifiant du compte connecté, `payment_intent`), sans index nouveau, la commission de PILIQI de ce paiement ayant un `fee_` nul que ni l'onglet « Commissions » ni un `fee_` montré ne permettraient de retrouver, ou dit « Aucune commission possible de ce paiement chez PILIQI. » ; un remboursement fait hors de PILIQI d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui, l'entrée de son `fee_` valant pour lui ; l'entrée d'un écart nomme la société et la référence de sa commission, jamais par la fonction du compte connecté ; les tests de ces entrées sont ici, le fichier de la commission y renvoyant. Sous les deux marques existantes de la ligne. Tour 5 : les entrées « Aucun passage » et « Paiement illisible » montrent le `fee_` de la commission de Stripe, seul identifiant de Stripe d'une entrée, pour que l'éditeur retrouve sur le compte de sa plateforme la commission qu'il vérifie ou rend (option a de la relecture, qui ne change aucune règle d'argent) ; la référence de ces deux entrées, qui est ce `fee_`, n'est donc plus « jamais montrée » ; la recherche des commissions possibles lit un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul, écrit dans « Vitesse et tables de totaux », au lieu de toutes les commissions du compte ; l'entrée d'un écart montre les deux sommes retenues, de PILIQI et de Stripe, toutes deux fixes ; la fin de l'entrée d'un trop retenu se place juste après l'en-tête, `commissions_mois` restant verrouillée en dernier ; tests de chacun. Sous les deux marques existantes de la ligne. Tour 6 : l'entrée d'un écart montre aussi le `fee_` de sa commission, déjà la référence de son alerte, connu dès que le rapprochement a complété la commission, avant de comparer les sommes, pour que l'éditeur retrouve sur le compte de sa plateforme la commission dont Stripe a retenu une autre somme (option a de la relecture, qui ne change aucune règle d'argent) ; ce `fee_` n'est donc plus « jamais montré » pour elle, et le test « chacune le sien » s'étend à l'écart, « dans aucune autre » ne visant plus que les entrées d'un trop retenu et d'un remboursement fait hors de PILIQI. Sous les deux marques existantes de la ligne. Tour 7 : la file nomme aussi le remboursement de PILIQI qui dépasse le reste de son en-tête, que Stripe a pu créer après la relecture (réponse 500 d'issue inconnue, objet créé à la reprise d'un incident) et qui se voit quand le reste est déjà rendu ou après une note partielle : jamais noté, il entre une seule fois dans « À traiter » (voir « Commission du paiement en ligne », « Arrondi et trop retenu »), son entrée disant la même chose que celle d'un remboursement fait hors de PILIQI ; elle se ferme par « Marquer traitée », comme toute entrée autre que celle d'un trop retenu, et sa référence est son `fr_`, jamais montré. C'est la part sans argent de QW30-5, sous la marque de la partie de la commission, qui nomme aussi QW30-5 ; ce que l'éditeur fait de ces centimes n'est pas écrit.

**Question** : QW30-1, QW30-5

#### Ligne 97

**Ce qui change**

- après « …nombre de factures au-delà qu'ils » : − « facturent ; c'est la seule donnée » ; + « facturent, factures des commissions et factures complémentaires comprises ; avec ses commissions, une à une et par mois, à l'onglet « Commissions » de « Factures de PILIQI » (voir « Commission du paiement en ligne », « Lecture de l'éditeur »), ce sont les seules données »
- après « …l'éditeur lit hors d'une ouverture » : − « (décision » ; + « (chaque commission montrée : décision de l'éditeur ; le reste : décision »

**Avant**

> - De l'abonnement d'une société, la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).

**Après**

> - De l'abonnement d'une société, la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent, factures des commissions et factures complémentaires comprises ; avec ses commissions, une à une et par mois, à l'onglet « Commissions » de « Factures de PILIQI » (voir « Commission du paiement en ligne », « Lecture de l'éditeur »), ce sont les seules données de l'activité d'une société que l'éditeur lit hors d'une ouverture (chaque commission montrée : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point ad97. Décision de l'éditeur : chaque commission s'affiche dans l'espace de l'éditeur, seule autre donnée de l'activité lue hors d'une ouverture. Les factures des commissions se lisent comme toute facture de PILIQI. La marque de fin se sépare.

### `.claude/rules/cabinets.md`

#### Ligne 35

**Ce qui change**

- après « …« Un cabinet d'expertise comptable » : − « a son abonnement à part »

**Avant**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») (décision de Claude, option recommandée).

**Après**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») (décision de Claude, option recommandée).

**Raison** : Point cb35 (critique du plan B6). Renvoi seul : la règle visée commence désormais par « Un cabinet d'expertise comptable a PILIQI gratuit » (abonnements-formules.md, réécrite par G1). Rien d'autre ne change : la fin du lien, le cabinet qui n'est plus actif et le départ du cabinet restent au lot 2 (K1 à K7). La ligne raccourcit de 24 caractères ; sa marque reste telle quelle.

#### Ligne 97

**Ce qui change**

- après « …- » : − « L'abonnement d'un cabinet suit sa page dédiée (voir » ; + « Un cabinet a PILIQI gratuit, sans condition ni limite, hors la commission de ses paiements en ligne (décision de l'éditeur ; voir »
- après « …« Un cabinet d'expertise comptable » : − « a son abonnement à part »
- après « …déclaration de son expert-comptable, paie » : − « le sien » ; + « son propre abonnement »

**Avant**

>   - L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien ; le lien et la déclaration ne valent qu'avec « Votre comptable » du client, et un client qui la retire voit le lien finir le jour où le retrait prend effet (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - Un cabinet a PILIQI gratuit, sans condition ni limite, hors la commission de ses paiements en ligne (décision de l'éditeur ; voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie son propre abonnement ; le lien et la déclaration ne valent qu'avec « Votre comptable » du client, et un client qui la retire voit le lien finir le jour où le retrait prend effet (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point cb97. Le cabinet a PILIQI gratuit, sans condition, sans limite de membres ni de place, et paie la commission de 0,20 € HT de ses propres paiements Stripe comme tout le monde (décision de l'éditeur) ; « gratuit » s'écrit avec la commission (C12). « paie le sien » perdait son antécédent : « paie son propre abonnement ». La marque « (décision de l'éditeur ; … » se pose sur la gratuité, pour que la marque de fin, « précisée par Claude, option recommandée », ne la couvre pas ; le reste (lien, déclaration, retrait de « Votre comptable ») est inchangé, la fin du lien restant au lot 2.

#### Ligne 99

**Ce qui change**

- après « …faire », aucune cloche, aucun » : − « réglage, » ; + « réglage et »
- après « …de la création d'un établissement » : − « et aucun choix de son abonnement »

**Avant**

> - Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage, aucune étape de l'inscription ou de la création d'un établissement et aucun choix de son abonnement ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.

**Après**

> - Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage et aucune étape de l'inscription ou de la création d'un établissement ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.

**Raison** : Point cb99. Un cabinet n'a plus rien à choisir dans son abonnement (gratuit, sans forfait, fonction ni option : décision de l'éditeur) : « aucun choix de son abonnement » tombe, et la liste se referme par « et ». Marque de la ligne inchangée.

#### Ligne 100

**Ce qui change**

- après « …(espèces, carte, chèque, virement, prélèvement » : − « et, selon son abonnement, paiement en ligne » ; + « et paiement en ligne, avec sa commission (voir « Commission du paiement en ligne ») »

**Avant**

>   - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et, selon son abonnement, paiement en ligne ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.

**Après**

>   - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et paiement en ligne, avec sa commission (voir « Commission du paiement en ligne ») ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.

**Raison** : Point cb100. Le cabinet a tout ce qui lui sert, paiement par lien compris, sans abonnement à choisir (décision de l'éditeur) ; ses paiements en ligne portent la commission de PILIQI comme ceux de toute société (décision de l'éditeur), d'où le renvoi. Ligne plus longue de 40 caractères, compensée dans le fichier par cb35, cb99, cb101 et cb102.

#### Ligne 101

**Ce qui change**

- après « …notes de frais et indemnités » : − « kilométriques selon son abonnement, » ; + « kilométriques, »
- après « …e-reporting, facture électronique, paiement en » : − « ligne selon son abonnement, » ; + « ligne, »

**Avant**

>   - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques selon son abonnement, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne selon son abonnement, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Après**

>   - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Raison** : Point cb101, part du lot 1 seulement. Tout ce qui sert au cabinet lui est gratuit (décision de l'éditeur) : « selon son abonnement » tombe aux deux endroits de la ligne, notes de frais et paiement en ligne (le plan ne nommait que le premier, mais le second contredirait cb100). Les factures d'honoraires aux seuls clients liés restent au lot 2. Marque de la ligne : aucune, inchangée.

#### Ligne 102

**Ce qui change**

- après « …Achats et dépenses » ; » : − « le choix de son abonnement » ; + « rien »

**Avant**

>   - L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Vendeurs et tableau de bord »).

**Après**

>   - L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; rien ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Vendeurs et tableau de bord »).

**Raison** : Point cb102. Le cabinet n'a plus d'abonnement à choisir (décision de l'éditeur) : l'interdit de montrer les devis, le stock et la fidélité vaut désormais pour tout écran.

### `.claude/rules/charges-et-tva.md`

#### Ligne 12

**Ce qui change**

- après « …»), un cabinet d'expertise comptable » : − « suivant sa page dédiée, » ; + « l'ayant d'office (décision de l'éditeur), »

**Avant**

> - Charges et TVA : dans toute société qui a la fonction « Charges » (voir « Abonnements · forfait et fonctions »), un cabinet d'expertise comptable suivant sa page dédiée, une page « Charges » dans l'espace de la société, que l'expert-comptable déclaré y ouvre aussi, la même pour chaque client lié dans le dossier de ce client, dans l'espace du cabinet, et « Charges de l'établissement » pour un responsable ; aucun compte d'un cabinet ni l'expert-comptable déclaré n'entre dans un établissement d'un client (décision de Claude, option recommandée). Dans l'espace de la société comme dans le dossier du cabinet, la page « Charges » est le même écran, celui de la maquette unique (tuiles, filtres, « Ce qui est déjà saisi », charges du mois), seuls ses gestes suivant les droits de chacun ; un clic sur une case de « Ce qui est déjà saisi » ouvre la fenêtre des charges de ce type et de ce mois.

**Après**

> - Charges et TVA : dans toute société qui a la fonction « Charges » (voir « Abonnements · forfait et fonctions »), un cabinet d'expertise comptable l'ayant d'office (décision de l'éditeur), une page « Charges » dans l'espace de la société, que l'expert-comptable déclaré y ouvre aussi, la même pour chaque client lié dans le dossier de ce client, dans l'espace du cabinet, et « Charges de l'établissement » pour un responsable ; aucun compte d'un cabinet ni l'expert-comptable déclaré n'entre dans un établissement d'un client (décision de Claude, option recommandée). Dans l'espace de la société comme dans le dossier du cabinet, la page « Charges » est le même écran, celui de la maquette unique (tuiles, filtres, « Ce qui est déjà saisi », charges du mois), seuls ses gestes suivant les droits de chacun ; un clic sur une case de « Ce qui est déjà saisi » ouvre la fenêtre des charges de ce type et de ce mois.

**Raison** : Point ch12. Le cabinet a tout ce qui lui sert, gratuitement (décision de l'éditeur), donc « Charges ». « l'ayant d'office » plutôt que « gratuitement » : partout où s'écrit « gratuit », la commission doit s'écrire au même endroit (C12), ce qui n'a pas d'objet dans une règle des charges. La marque « (décision de l'éditeur) » se pose sur ce seul membre, la marque de Claude de la phrase couvrant le reste.

#### Ligne 21

**Ce qui change**

- après « …PILIQI, qui nomme chaque établissement » : − « compté, » ; + « compté ou, pour la facture des commissions, l'établissement de chaque paiement en ligne, »

**Avant**

>       - La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté, ne se lit que par qui voit tous les établissements de la société, le cabinet lié et l'expert-comptable déclaré compris quand le client les leur ouvre tous ; les autres lisent la charge sans la pièce, sans message qui en dise la raison (voir « Abonnements ») (décision de Claude).

**Après**

>       - La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté ou, pour la facture des commissions, l'établissement de chaque paiement en ligne, ne se lit que par qui voit tous les établissements de la société, le cabinet lié et l'expert-comptable déclaré compris quand le client les leur ouvre tous ; les autres lisent la charge sans la pièce, sans message qui en dise la raison (voir « Abonnements ») (décision de Claude).

**Raison** : Point ch21. La facture du mois des commissions (décision de l'éditeur) nomme l'établissement de chaque paiement : importée en charge, sa pièce ne se lit, comme celle de toute facture de PILIQI, que par qui voit tous les établissements (isolation, protocole n° 2). Extension d'une règle de Claude : la marque « (décision de Claude) » de la ligne la couvre.

#### Ligne 32

**Ce qui change**

- après « …Abonnements et logiciels » `6511`. » : + « Importée en charge, la facture des commissions de PILIQI sur les paiements en ligne se voit proposer le type « Frais bancaires » (`627`), sa TVA n'allant en `44566` que si la société la déduit (voir « Commission du paiement en ligne », « Comptes de la société » ; à vérifier par un expert-comptable : `lois-a-relire-suite.md`, W30-5). »

**Avant**

>       - La liste de PILIQI compte « Matières premières et fournitures » (`601`) et « Autres approvisionnements » (`602`), pour les factures reçues de matières premières et d'approvisionnements, qui ne créent ni produit ni stock (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire ») (PCG, art. 1011-5 et 1221-60) (décision de Claude). La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur : « Matières premières et fournitures » `601`, « Autres approvisionnements » `602`, « Sous-traitance » `604`, « Fournitures » `606`, « Électricité », « Gaz », « Eau » et « Carburant » `6061`, « Loyer » `6132`, « Location de matériel » et « Location d'un véhicule de tourisme » `6135`, « Entretien et réparations » `615`, « Entretien d'un véhicule de tourisme » `6155`, « Assurances » `616`, « Formation » `6185`, « Honoraires » `6226`, « Publicité » `623`, « Cadeaux » `6234`, « Transport de marchandises » `624`, « Repas et réceptions » `625`, « Transport de personnes » et « Indemnités kilométriques » `6251`, « Hébergement » `6256`, « Téléphone et internet » `626`, « Frais bancaires » `627`, « Autres » `628`, « Impôts et taxes » `635` et « Abonnements et logiciels » `6511`. Le mois de TVA suit la règle des biens pour « Matières premières et fournitures », « Autres approvisionnements », « Fournitures », « Eau », « Carburant » et « Cadeaux », celle des services pour les autres ; portent la marque « achat » les types dont le compte commence par `601`, `602` ou `606`. Chaque type propose « toute autre nature », sauf « Carburant » (carburant, selon le véhicule et le carburant), les deux types du véhicule de tourisme (véhicule de tourisme ou mixte), « Hébergement » (logement), « Transport de personnes » (transport de personnes) et « Cadeaux » (cadeau) ; « Assurances », « Impôts et taxes » et « Indemnités kilométriques » proposent « sans TVA », ce dernier ne se choisissant qu'au dépôt d'un trajet, sans type de la société sous lui. L'achat d'un véhicule ou d'un logiciel utilisé au-delà de l'exercice n'est pas une charge : il se saisit sur une ligne cochée « Immobilisation » (PCG, art. 211-6, 611-2, 1121-1, 1221-60, 1221-61/62 et 1221-63) (décision de Claude, option recommandée).

**Après**

>       - La liste de PILIQI compte « Matières premières et fournitures » (`601`) et « Autres approvisionnements » (`602`), pour les factures reçues de matières premières et d'approvisionnements, qui ne créent ni produit ni stock (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire ») (PCG, art. 1011-5 et 1221-60) (décision de Claude). La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur : « Matières premières et fournitures » `601`, « Autres approvisionnements » `602`, « Sous-traitance » `604`, « Fournitures » `606`, « Électricité », « Gaz », « Eau » et « Carburant » `6061`, « Loyer » `6132`, « Location de matériel » et « Location d'un véhicule de tourisme » `6135`, « Entretien et réparations » `615`, « Entretien d'un véhicule de tourisme » `6155`, « Assurances » `616`, « Formation » `6185`, « Honoraires » `6226`, « Publicité » `623`, « Cadeaux » `6234`, « Transport de marchandises » `624`, « Repas et réceptions » `625`, « Transport de personnes » et « Indemnités kilométriques » `6251`, « Hébergement » `6256`, « Téléphone et internet » `626`, « Frais bancaires » `627`, « Autres » `628`, « Impôts et taxes » `635` et « Abonnements et logiciels » `6511`. Importée en charge, la facture des commissions de PILIQI sur les paiements en ligne se voit proposer le type « Frais bancaires » (`627`), sa TVA n'allant en `44566` que si la société la déduit (voir « Commission du paiement en ligne », « Comptes de la société » ; à vérifier par un expert-comptable : `lois-a-relire-suite.md`, W30-5). Le mois de TVA suit la règle des biens pour « Matières premières et fournitures », « Autres approvisionnements », « Fournitures », « Eau », « Carburant » et « Cadeaux », celle des services pour les autres ; portent la marque « achat » les types dont le compte commence par `601`, `602` ou `606`. Chaque type propose « toute autre nature », sauf « Carburant » (carburant, selon le véhicule et le carburant), les deux types du véhicule de tourisme (véhicule de tourisme ou mixte), « Hébergement » (logement), « Transport de personnes » (transport de personnes) et « Cadeaux » (cadeau) ; « Assurances », « Impôts et taxes » et « Indemnités kilométriques » proposent « sans TVA », ce dernier ne se choisissant qu'au dépôt d'un trajet, sans type de la société sous lui. L'achat d'un véhicule ou d'un logiciel utilisé au-delà de l'exercice n'est pas une charge : il se saisit sur une ligne cochée « Immobilisation » (PCG, art. 211-6, 611-2, 1121-1, 1221-60, 1221-61/62 et 1221-63) (décision de Claude, option recommandée).

**Raison** : Point ch32 (Q6, point de droit c, critique du plan N10). Type proposé pour la facture des commissions et TVA déduite seulement quand la société la déduit (ni franchise en base, ni société sans droit à déduction, ni territoire sans TVA). « à vérifier », pas « vérifié » : le choix entre `627`, `6278` et `6511` attend un expert-comptable (W30-5). Sous la marque de fin de la phrase, « (décision de Claude, option recommandée) », qui couvre ce choix de Claude.

### `.claude/rules/commission-paiement-en-ligne.md`

#### Fichier nouveau

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/Integrations/PaiementEnLigne/**"
  - "app/Domain/PaiementEnLigne/**"
  - "app/Http/Controllers/PaiementEnLigne/**"
  - "app/Domain/Abonnements/**"
  - "tests/Feature/PaiementEnLigne/**"
  - "tests/Browser/PaiementEnLigne/**"
  - "tests/Feature/Abonnements/**"
  - "**/*{PaiementEnLigne,LienDePaiement,PassageAuPrestataire,Prestataire,VersementPrestataire,RemboursementSignale,Integration}*"
  - "**/*{Commission,FraisDePlateforme}*"
  - "**/*{Commission,FraisDePlateforme}*/**"
---
```

Contenu :

> # Commission du paiement en ligne
>
> Décisions de l'éditeur sur la commission que PILIQI prend sur chaque paiement d'une facture par un lien Stripe : elles s'appliquent à tout le code et se lisent avec « Intégrations et paiement en ligne » (integrations-et-paiement-en-ligne.md), qui garde le compte Stripe, le lien, le passage, les notifications et les versements, avec « Abonnements » (abonnements.md), qui garde les factures de PILIQI, leur TVA et le changement de prix, et avec « Abonnements · forfait et fonctions » (abonnements-formules.md), qui garde le forfait, où le paiement par lien est compris ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change. La commission se code à l'étape 12 de la feuille de route (lot L83), avec les factures de PILIQI ; jusque-là, les sessions de paiement de l'étape 11 se créent sans commission (décision de Claude).
>
> ## Décisions de l'éditeur
>
> - Commission (paiement réussi, cabinet compris, frais de Stripe en plus, acompte et solde, plusieurs factures, litige gagné : décision de l'éditeur ; session payée, trop-perçu et passage en attente : décision de Claude, option recommandée) : PILIQI prend une commission sur chaque paiement réussi par un lien, c'est-à-dire chaque session de paiement Stripe payée sur le compte connecté de la société ou de l'établissement, facture d'acompte comprise, pour toute société, cabinet d'expertise comptable compris, en plus des frais de Stripe ; un acompte puis le solde en font deux ; un paiement au-delà du restant dû, ou qui solde plusieurs factures, en fait une ; aucune pour un passage refusé, abandonné, expiré ou en attente, ni pour un litige gagné.
> - Naissance (décision de Claude, option recommandée ; date et mois au calendrier de Paris : décision de Claude) : la commission naît dans la transaction qui traite la notification `checkout.session.completed` payée du compte connecté, sans aucun appel à Stripe (voir « Vitesse et tables de totaux », « Paiement en ligne »), même quand le paiement ne s'enregistre pas (établissement fermé, société après ses clôtures finales, société suspendue), Stripe la retenant quand même ; elle prend de la session et de son passage l'identifiant du compte connecté, le `payment_intent`, le passage, le prix HT figé au passage et la somme retenue, et prend le taux en vigueur le jour du paiement au territoire de l'établissement, celui de sa facture, le taux figé au passage ne servant qu'à la somme retenue ; une seule par passage, unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id) ; sa date est celle du paiement et son mois celui de cette date, au calendrier de Paris, celui de l'éditeur qui la facture (voir « Outillage »), quel que soit le territoire de l'établissement : un paiement fait à 22 h, heure de la Guadeloupe, le dernier jour d'un mois est du mois suivant ; l'identifiant chez Stripe du paiement (`ch_`) et celui de la commission (`fee_`), nuls à sa naissance, s'écrivent une seule fois, par la notification `application_fee.created` du compte de la plateforme ou par le rapprochement de chaque nuit ; cette notification cherche d'abord la commission par son `fee_` ; à défaut, elle lit, sur le compte connecté qu'elle nomme (en-tête `Stripe-Account`), le paiement (`charge`) de la commission et en prend le `payment_intent` ; elle trouve la société et la commission par la seule fonction de la base `SECURITY DEFINER` qui, sur l'index (identifiant du compte connecté, `fee_`) ou (identifiant du compte connecté, payment_intent) de `commissions_paiement_en_ligne`, ne rend que l'uuid de la société et celui de la commission, puis pose le contexte de cette société et complète la commission sur son unicité (societe_id, payment_intent) ; elle ne crée jamais de commission et n'a jamais de nouvel essai : quand elle ne trouve pas la commission, pas encore née ou de référence inconnue, ce que seul le rapprochement tranche, ou ne peut plus lire le paiement (compte déconnecté), elle reçoit une réponse 2xx, ne se garde dans le journal d'aucune société, ne fait qu'une ligne aux journaux du système et laisse ce paiement au rapprochement de la nuit (ci-dessous, « Rapprochement de chaque nuit »).
> - Montant et retenue (prix de 0,20 € HT, cabinet compris, somme retenue par territoire, forfait propre, 0 € compris, et retenue par Stripe : décision de l'éditeur ; prix et taux figés au passage, arrondi au centime supérieur et passages expirés : décision de Claude, option recommandée, QW30-1 ; hausse légale du taux : décision de Claude, option recommandée, QW30-3) : le prix HT de la commission, 0,20 € HT, est une ligne datée de `tarifs_abonnement`, ou du forfait propre de la société (`tarifs_propres`), 0 € compris, jamais écrit dans le code ; à la création de la session, PILIQI lit le prix HT et le taux de ce jour, les garde, figés, sur le passage, et fixe la somme retenue : ce prix HT plus la TVA du territoire de l'établissement du paiement, arrondie au centime supérieur : à 0,20 € HT, 0,24 € en métropole et en Corse, 0,22 € en Guadeloupe, en Martinique et à La Réunion, 0,20 € en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon ; PILIQI la donne à Stripe en centimes dans `payment_intent_data[application_fee_amount]`, paiement direct sur le compte de la société (en-tête `Stripe-Account`), sans `transfer_data` ni `on_behalf_of` ; à 0 €, la session n'a pas de commission et aucune ne naît ; Stripe la retient sur le paiement et la verse au compte de plateforme de l'éditeur : jamais un prélèvement, jamais un impayé ; à la date d'effet d'un nouveau prix ou d'un nouveau taux, la tâche fait expirer chez Stripe chaque passage encore ouvert (un passage dure une heure au plus : voir « Intégrations et paiement en ligne »), le client recommençant sur un nouveau passage ; un passage payé avant son expiration garde sa retenue, et sa ligne se facture au prix HT figé à son passage et au taux en vigueur le jour du paiement, que la loi impose : un taux plus bas laisse un trop retenu, rendu comme le dit « Arrondi et trop retenu » ; un taux plus haut ne se réclame jamais à la société, la facture portant, sur ce seul taux, la remise que dit « Facture du mois ».
> - Facture du mois (une facture par mois, à part de la facture d'abonnement, une ligne par paiement : décision de l'éditeur ; date, forme et facture complémentaire : décision de Claude, option recommandée ; remise d'une hausse légale du taux : décision de Claude, option recommandée, QW30-3) : chaque société qui a eu au moins une commission dans le mois, cabinet d'expertise comptable compris, payée chaque mois ou à l'année, même suspendue, résiliée ou sans jour compté, reçoit, à part de sa facture d'abonnement, une facture récapitulative de PILIQI, le 1er du mois suivant à 7 h, heure de Paris, après le rapprochement de la nuit (CGI, art. 289, I, 3, troisième alinéa, relu avec le CIBS au lot qui le code ; BOI-TVA-DECLA-30-20-10-40, § 80 à 110 : émise au plus tard à la fin du mois, son établissement matériel admis quelques jours après) ; elle réunit les commissions dont le mois, au calendrier de Paris (ci-dessus, « Naissance »), est le mois facturé ; une ligne par paiement (date, nom et code de l'établissement, figés, référence PILIQI du paiement, jamais une référence Stripe ni un client), quantité 1, prix unitaire HT figé au passage, taux du jour du paiement ; le récapitulatif par taux donne le total HT et la TVA de chaque taux ; chaque taux se compare à ce que Stripe a retenu sur ses seules lignes, jamais à toute la facture, le trop retenu d'un taux ne couvrant jamais le manque d'un autre : quand une hausse légale du taux porte le TTC d'un taux au-delà de ce que Stripe a retenu sur ses lignes, la facture porte, au niveau de la facture et sur ce taux, la plus petite remise HT en centimes qui ramène le TTC de ce taux à ce total retenu ou en dessous, la TVA de ce taux se calculant sur sa base remisée, et ce qui reste se rend comme tout trop retenu : le TTC d'aucun taux ne dépasse ce que Stripe a retenu sur ses lignes ; chaque commission vise la facture qui la porte ; une commission trouvée après l'émission de la facture de son mois (rapprochement, notification tardive) va sur une « Facture complémentaire des commissions de [mois] », émise dès la nuit qui la trouve, déjà payée, au même calcul, une facture récapitulative ne réunissant que des opérations dont la TVA est devenue exigible dans le même mois civil (BOI-TVA-DECLA-30-20-10-40, § 80).
> - Arrondi et trop retenu (décision de Claude, option recommandée, QW30-1) : la TVA de la facture se calcule une fois par taux, sur le total HT de ce taux, arrondie au centime (CGI, ann. II, art. 242 nonies A, I, 11°, relu avec le CIBS au lot qui le code : par taux, le total HT et la taxe ; BOI-TVA-DECLA-30-20-20-10, § 300 à 330 ; norme EN 16931, règle BR-CO-17, reprise par l'annexe 7 « Règles de gestion » des spécifications externes de la facturation électronique : TVA de chaque taux = base de ce taux × taux, arrondie à deux décimales) ; ce que Stripe a retenu peut alors dépasser le TTC de la facture (100 paiements à 8,5 % : 22,00 € retenus, 20,00 + 1,70 = 21,70 € facturés) ; le trop retenu de la facture est la somme, taux par taux, de ce que Stripe a retenu sur les lignes de ce taux moins le TTC de ce taux, jamais négative (ci-dessus, « Facture du mois ») ; la facture dit « Retenu par Stripe : [x] € », son TTC, « Trop retenu à rendre : [y] € » et qu'elle est payée, jamais que le trop retenu est rendu ; après l'émission, une tâche le rend par le remboursement partiel des commissions de la facture chez Stripe (`/v1/application_fees/{id}/refunds`), des plus récentes aux plus anciennes, chacune au plus ce que Stripe peut encore en rendre, chaque remboursement portant dans ses métadonnées chez Stripe (`metadata`) l'uuid de l'en-tête du trop retenu et le rang de sa tentative ; avant chaque tentative, elle relit chez Stripe, sur le compte de la plateforme, chaque commission de la facture (`GET /v1/application_fees/{id}` : `amount_refunded`, `refunds`) et note une seule fois chaque remboursement (`fr_`) qui porte l'uuid de cet en-tête, réponse perdue d'une tentative passée, puis rembourse au plus le plus petit de deux montants : le reste de l'en-tête et ce que Stripe peut encore rendre sur les commissions de la facture ; chaque tentative prend sa propre clé d'idempotence (facture, commission, rang de la tentative), jamais celle d'une tentative passée ; une seule tentative à la fois par facture : son rang se prend sous le verrou de l'en-tête du trop retenu, qui la dit en cours jusqu'à ce que son résultat soit noté, et une tentative en cours depuis plus d'une heure se reprend après une nouvelle relecture ; la notification `application_fee.refunded` et le rapprochement de la nuit notent de même une seule fois chaque `fr_` de PILIQI, hors celui, pas encore noté, qui dépasse le reste de son en-tête : où qu'il se voie, il n'est jamais noté, ne change aucune somme et entre une seule fois dans la file « À traiter » (QW30-5) ; un `fr_` qui ne porte pas l'uuid de l'en-tête de la facture de sa commission est fait hors de PILIQI : où qu'il se voie (relecture, notification, rapprochement), il n'est jamais noté comme un remboursement de PILIQI et ne change ni la commission, ni `commissions_mois`, ni les sommes de l'en-tête ; il entre une seule fois dans la file « À traiter » de l'éditeur (voir « Administration de l'éditeur »), et, quand sa commission est sur une facture dont un reste est dû, aucune nouvelle tentative ne part pour cet en-tête dès que ce `fr_` est vu, un `fr_` fait avant l'émission se voyant au plus tard à la relecture qui précède la première tentative, et son reste entre aussi dans la file ; un remboursement en échec ne retient pas la facture : il se retente chaque nuit tant que le compte reste connecté ; au bout de trente jours depuis le premier échec, ou dès que le compte est déconnecté, aucune nouvelle tentative ne part et le reste entre dans la file ; dans ces trois cas, le reste n'entre dans la file, et l'en-tête ne passe à « à traiter », qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite, qui note chaque `fr_` de PILIQI sans rien rembourser ; l'éditeur rend le reste d'un en-tête « à traiter » par un virement fait hors de PILIQI, sur les coordonnées que le propriétaire lui donne hors de PILIQI, que PILIQI ne garde jamais, et note ce virement (montant, date, référence), ou la part qu'un remboursement fait hors de PILIQI en a déjà rendue, par une procédure à deux opérateurs (voir « Administration de l'éditeur ») qui pose le contexte de la seule société visée (voir « Tables de la base », geste de l'éditeur sur une société) et n'écrit que `trop_retenus_commissions` et `trop_retenus_mouvements`, hors la fin de son entrée de « À traiter », jamais une commission ni `commissions_mois` ; tant qu'un reste est dû, la page « Abonnement » du propriétaire dit « [x] € de commissions retenues en trop vous seront rendus par l'éditeur. », [x] lu sur les en-têtes du trop retenu de la société.
> - TVA et territoire (territoire de l'établissement du paiement : décision de l'éditeur ; mention et exigibilité : décision de Claude, option recommandée) : le territoire est celui de l'établissement du paiement, lu à la date du paiement, cet établissement étant celui auquel le service est fourni (CGI, art. 259, 1°, relu avec le CIBS au lot qui le code) ; 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion (CGI, art. 294, 1, et 296, 1°, b, relus avec le CIBS au lot qui les code ; BOI-TVA-GEO-20-40) ; aucune TVA en Guyane et à Mayotte (BOI-TVA-GEO-20-40), ni à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon (BOI-TVA-CHAMP-20-10, remarque 3), la ligne portant la mention de la prestation à un professionnel établi dans un territoire tiers, « TVA non applicable, art. L. 211-92 du CIBS » (voir « Documents de vente », « Mentions de TVA ») ; la TVA de l'éditeur est exigible à l'encaissement, le jour où Stripe retient la commission (CGI, art. 269, 2, c, relu avec le CIBS au lot qui le code) ; à son émission, la facture transmet un statut « Encaissée » par jour de retenue, avec ce jour, au calendrier de Paris, et le montant encaissé par taux (voir « Facture électronique », statut « Encaissée ») : le TTC de chaque taux se répartit sur les jours de ses lignes, au prorata de leur montant HT, le dernier jour prenant les centimes qui restent, et ces montants font ensemble le TTC de la facture, jamais la somme retenue.
> - Remboursement et contestation (décision de l'éditeur) : la commission reste due quand la société rembourse son client ou perd une contestation, sans avoir de PILIQI ; un litige gagné n'en fait aucune.
> - Prix (décision de l'éditeur ; prix de 0 € qui prend fin : décision de Claude, option recommandée) : la commission n'a jamais la remise de 15 % du paiement à l'année et reste hors du plafond de 79 € ; son prix se garde douze mois après la validation de la société, et un nouveau prix s'annonce trois mois avant sa date, comme tout changement de prix (voir « Abonnements », « Changement de prix »), pour toute société, cabinet d'expertise comptable compris ; un prix de 0 € qui prend fin, à la fin ou au changement d'un forfait propre, est une hausse, annoncée de même trois mois avant : cette annonce tient lieu d'acceptation pour les comptes Stripe déjà connectés, et tout compte connecté ensuite passe par la case de « Annonce ».
> - Annonce (bulle de « Paiement par lien » qui dit la commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : chaque texte prend le prix HT, et la somme retenue, lus au moment de l'affichage, jamais écrits dans le code, et dit « paiement en ligne » ou « paiement réussi par un lien », jamais « transaction », pour ne pas confondre avec les factures en plus ; la bulle « i » de « Paiement par lien » dit « Chaque paiement réussi par un lien : [prix HT] HT pour PILIQI, en plus des frais de Stripe. », à 0 € « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. », sur la page publique des abonnements et à « Changer vos fonctions et vos options » ; les conditions générales disent la commission (voir « Abonnements · forfait et fonctions », « Les conditions générales ») ; à la connexion du compte Stripe, le propriétaire coche « J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix HT] HT, plus la TVA du territoire de chaque établissement, en plus de ses propres frais. » avant d'aller chez Stripe, sous un jeton unique, l'acceptation s'inscrivant au journal d'audit de la société, sans case à 0 € (ci-dessus, « Prix », pour un prix de 0 € qui prend fin) ; la page « Intégrations » dit la commission par le texte de la bulle ; la page « Paiement en ligne » de l'établissement, au propriétaire et au responsable, dit « Chaque paiement réussi : [somme retenue] retenus par Stripe pour PILIQI ([prix HT] HT et TVA), en plus des frais de Stripe. », sans TVA dans son territoire « Chaque paiement réussi : [prix HT] HT retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe. », à 0 € « Aucune commission pour PILIQI. » ; aucune autre page d'un établissement ne la montre, ni la page du lien, ni la fenêtre du lien, ni l'e-mail de la facture ou du lien ; partout où un texte montré à une société ou au public (conditions générales, page publique, page « Abonnement », page de l'invitation d'un cabinet) ou le sommaire CLAUDE.md dit que PILIQI est gratuit pour un cabinet, la commission se dit au même endroit (C. conso., L. 121-4, 19°, et L. 121-5).
> - Tables de la commission (décision de Claude, option recommandée) : `commissions_paiement_en_ligne`, table de l'établissement (`BelongsToEtablissement`, avec `societe_id`), une ligne par commission, écrite par la seule action de « Naissance » ou du rapprochement, jamais par un formulaire : uuid ; clé composée (etablissement_id, paiement_en_ligne_id) vers l'unicité (etablissement_id, id) de `paiements_en_ligne`, son passage, qui garde lui aussi, figés, son prix HT, son taux, sa session et l'identifiant du compte connecté, avec l'index (identifiant du compte connecté, session) que lit la seule fonction du rapprochement ; clé composée (societe_id, etablissement_id) vers l'établissement ; clé composée (societe_id, facture_editeur_id), nulle jusqu'à sa facture, vers l'unicité (societe_id, id) de `factures_editeur` ; identifiant du compte connecté et `payment_intent` ; identifiants chez Stripe du paiement (`ch_`) et de la commission (`fee_`), nuls tant qu'ils ne sont pas connus ; référence PILIQI du paiement ; nom et code de l'établissement, figés à sa naissance ; prix HT figé au passage, taux du jour du paiement, somme retenue et somme rendue en centimes ; territoire, date, mois ; état (« retenue », « facturée », « rendue en partie », « rendue ») ; contraintes de contrôle : aucun montant négatif, la somme rendue au plus la somme retenue, le mois celui de la date, et `facture_editeur_id` non nul dès l'état « facturée » ; unicités (etablissement_id, id), (etablissement_id, uuid), (societe_id, id), cible des mouvements du trop retenu, (societe_id, payment_intent), (etablissement_id, paiement_en_ligne_id), qui sert aussi d'index à sa clé, et, quand il est connu, (societe_id, `fee_`) ; index (societe_id, etablissement_id), (societe_id, facture_editeur_id), (societe_id, mois, date, id), (mois, date, id), (identifiant du compte connecté, payment_intent) et, partiel, (identifiant du compte connecté, `fee_`), ces deux derniers et celui de « Vitesse et tables de totaux » lus par la seule fonction de « Naissance » ; des déclencheurs refusent tout changement du prix HT, du taux, de la somme retenue, des références (compte connecté, `payment_intent`, référence PILIQI, nom et code de l'établissement), de la date, du mois, du territoire, de l'établissement, de la société et du passage, ne laissent `ch_`, `fee_` et `facture_editeur_id` passer qu'une seule fois de nul à une valeur, la somme rendue que croître et l'état qu'avancer ; `commissions_mois`, table de la société (`BelongsToSociete`), une ligne par société et par mois : nombre, total HT, somme retenue, somme rendue chez Stripe ; unicités (societe_id, id) et (societe_id, mois) ; index (mois, societe_id) ; tenue dans la transaction de chaque commission et de chaque remboursement de PILIQI noté, jamais par un virement ni par une part rendue hors de PILIQI, verrouillée en dernier, et recomptée chaque nuit contre les seules commissions de son mois, l'écart corrigé et écrit aux journaux du système ; aucune lecture d'un établissement ne lit `commissions_mois`.
> - Tables du trop retenu (décision de Claude, option recommandée, QW30-1) : `trop_retenus_commissions`, table de la société (`BelongsToSociete`), une ligne par facture des commissions qui a un trop retenu, écrite à son émission : uuid ; clé composée (societe_id, facture_editeur_id) vers l'unicité (societe_id, id) de `factures_editeur` ; trop retenu, rendu chez Stripe et rendu par l'éditeur (virement ou part rendue hors de PILIQI, notés par deux opérateurs), en centimes, et reste, colonne calculée ; date du premier échec ; rang de la dernière tentative et instant depuis lequel une tentative est en cours, nul sinon ; état (« à rendre », « en échec », « à traiter », « rendu ») ; uuid de son entrée de « À traiter », que la fonction de la base qui écrit une alerte de l'éditeur rend seul ; contraintes de contrôle : aucun montant négatif, rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu, état « rendu » si et seulement si le reste est nul, état « à traiter » seulement avec son entrée et sans tentative en cours ; unicités (societe_id, id), (societe_id, uuid) et (societe_id, facture_editeur_id), qui sert aussi d'index à sa clé ; index partiel (état, date du premier échec) des seules lignes dont le reste n'est pas nul, lu par la fonction qui liste les sociétés qu'une tâche doit traiter ; des déclencheurs refusent tout changement du trop retenu, de la facture et de la société, ne laissent les sommes rendues que croître, la date du premier échec et l'entrée de « À traiter » que s'écrire une seule fois ; `trop_retenus_mouvements`, table de la société (`BelongsToSociete`), en ajout seul, chaque ajout verrouillant d'abord la ligne de son en-tête : une ligne par remboursement de PILIQI noté, par tentative en échec, par virement noté et par part rendue hors de PILIQI notée : sorte, montant en centimes (plus grand que zéro, nul pour un échec), rang et clé d'idempotence de la tentative, identifiant du remboursement chez Stripe (`fr_`), code de l'erreur, référence du virement ou de la part rendue et uuid des deux opérateurs ; clés composées (societe_id, trop_retenu_id) vers l'unicité (societe_id, id) de l'en-tête et (societe_id, commission_id), nulle pour un virement et une part rendue hors de PILIQI, vers l'unicité (societe_id, id) de `commissions_paiement_en_ligne` ; une contrainte par sorte : un remboursement a sa commission et son `fr_`, un échec sa commission, son rang et son code, un virement et une part rendue hors de PILIQI leur référence et leurs deux opérateurs, sans commission ni `fr_` ; unicités (societe_id, id) et, quand il est connu, (societe_id, `fr_`) ; index (societe_id, trop_retenu_id) et (societe_id, commission_id) ; un remboursement noté change, dans la même transaction, l'en-tête, la commission et `commissions_mois`, verrouillés dans cet ordre ; un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête, hors la fin de son entrée de « À traiter » à « rendu ».
> - Base des tables de la commission (décision de Claude, option recommandée) : les quatre tables ont leur sécurité au niveau des lignes, activée et forcée ; le rôle de PILIQI n'a que la lecture, l'ajout et la mise à jour sur `commissions_paiement_en_ligne`, `commissions_mois` et `trop_retenus_commissions`, la lecture et l'ajout sur `trop_retenus_mouvements`, jamais la suppression ; les fonctions de « Naissance », du rapprochement et du compte connecté, et celles qui listent les sociétés de la facture du mois et de la file du trop retenu, sont, comme celle de l'éditeur, `SECURITY DEFINER`, propriété du rôle des migrations, avec `SET search_path = pg_catalog, public, pg_temp`, exécutées par le seul rôle de PILIQI, et ont, sur chaque table qu'elles lisent, leur politique `FOR SELECT` du rôle des migrations, limitée aux lignes que leur règle permet, sans laquelle, sous la sécurité forcée, elles ne rendraient aucune ligne, sans erreur (voir « Tables de la base ») ; `app:verifier-isolation` contrôle leurs clés et la société de chaque ligne ; elles se gardent dix ans sans purge, comme les factures de PILIQI qu'elles justifient (voir « Conservation et effacements »), et les notifications de Stripe qui les font naître suivent les durées de « Intégrations et paiement en ligne » (« Une notification se reçoit ») et de « Conservation et effacements ».
> - Lecture de l'éditeur (chaque commission montrée dans l'espace de l'éditeur : décision de l'éditeur ; colonnes, index et fonction : décision de Claude, option recommandée) : l'onglet « Commissions » de « Factures de PILIQI », dans l'espace de l'éditeur, lu par tout opérateur, jamais par un compte limité à l'approbation, montre les totaux de chaque mois, de toutes les sociétés et par société (`commissions_mois`), et la liste des commissions d'un mois, de toutes les sociétés par date ou d'une société, lue par page, après la dernière ligne vue, sur l'index (mois, date, id) ou (societe_id, mois, date, id) de `commissions_paiement_en_ligne` ; chaque ligne dit : date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture ; jamais un client, un identifiant de Stripe, le montant du paiement ni une facture de vente de la société ; une société s'y cherche comme dans le reste de l'espace de l'éditeur (SIREN, dénomination) ; chaque lecture passe par une seule fonction de la base, `SECURITY DEFINER`, propriété du rôle des migrations, avec son `search_path` fixé, que seul le rôle de PILIQI exécute (voir « Tables de la base ») : elle vérifie elle-même que le contexte est celui de l'espace de l'éditeur, avec un opérateur qui n'est pas limité à l'approbation, et refuse sinon ; elle lit par les politiques `FOR SELECT` du rôle des migrations sur `commissions_paiement_en_ligne`, `commissions_mois`, les sociétés (uuid, dénomination, SIREN) et `factures_editeur` (numéro), limitées à ce même contexte ; elle ne rend que ces colonnes, et chaque lecture s'inscrit au journal de l'éditeur.
> - Rapprochement de chaque nuit (décision de Claude, option recommandée) : chaque nuit, et avant chaque facture du mois, la tâche lit chez Stripe, par page, les commissions du compte de la plateforme créées depuis son dernier passage, avec une marge (`GET /v1/application_fees`, par date de création), et celles que nomme un événement `application_fee.refunded` de ce compte créé depuis ce passage, avec la même marge (`GET /v1/events`, gardés trente jours par Stripe), car elle ne voit les remboursements que des commissions qu'elle lit ; elle trouve chacune comme la notification (ci-dessus, « Naissance »), complète `ch_` et `fee_`, note ou traite, comme le dit « Arrondi et trop retenu », les remboursements de PILIQI qu'elle ne connaît pas encore et ceux faits hors de PILIQI, et compare la somme retenue, celle qui diffère entrant dans la file « À traiter » de l'éditeur avec la société et la référence de sa commission ; une commission introuvable fait chercher son passage : la tâche lit, sur le compte connecté, la session de ce `payment_intent` (`GET /v1/checkout/sessions`, filtrée par `payment_intent`) et trouve le passage par la seule fonction de la base `SECURITY DEFINER` qui, sur l'index (identifiant du compte connecté, session) de `paiements_en_ligne`, ne rend que l'uuid de la société, de l'établissement et du passage ; passage trouvé, la commission naît sur lui, dans le contexte de sa société et de son établissement, au prix HT figé de ce passage, au taux du jour du paiement et à la somme que Stripe a retenue, et va sur la facture de son mois ou sur une facture complémentaire (ci-dessus, « Facture du mois ») ; sa référence est inconnue quand aucun passage ne se trouve, ou quand le paiement ou sa session ne se lit plus sur le compte connecté (compte déconnecté) : rien ne naît ni ne se complète, et le cas entre dans cette file, « Aucun passage » ou « Paiement illisible, compte déconnecté » (avec ses commissions possibles : voir « Administration de l'éditeur »), avec la société que rend la seule fonction de la base `SECURITY DEFINER` du compte connecté, qui, sur l'unicité de l'identifiant d'un compte encore connecté de `comptes_paiement_en_ligne`, ne rend que l'uuid de sa société, et seulement si ce compte n'est pas « à confirmer » et que sa dernière confirmation, que seule une reconnexion confirmée renouvelle, précède le paiement, sinon « compte inconnu » ; les unicités de « Naissance » font qu'un passage n'a jamais deux commissions, que la notification ou le rapprochement passe le premier.
> - Lectures hors portée (décision de Claude, option recommandée) : chacune fait partie de celles de `isolation-et-lectures.md` : la notification `application_fee.*`, qui ne lit chez Stripe que le paiement qu'elle nomme, sur le compte connecté qu'elle nomme, et dans la base que par la fonction de « Naissance » ; le rapprochement de chaque nuit, qui lit chez Stripe les commissions et les événements `application_fee.refunded` de la plateforme et, pour chaque commission, son paiement ou sa session sur le compte connecté qu'elle nomme, et dans la base que par les fonctions de « Naissance », du rapprochement et du compte connecté, puis travaille une société à la fois, dans son contexte ; la tâche de la facture du mois, qui lit les sociétés du mois sur `commissions_mois` par la fonction qui liste les sociétés qu'une tâche doit traiter, puis travaille une société à la fois ; l'expiration des passages ouverts à un nouveau prix ou à un nouveau taux, qui lit leur identifiant, leur société et leur établissement, puis travaille dans le contexte de chacun ; le remboursement d'un trop retenu, qui lit les sociétés sur l'index de la file de `trop_retenus_commissions` par la même fonction, puis travaille une société à la fois ; la note du virement d'un trop retenu, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur dans le contexte de la seule société visée ; chaque entrée de la commission dans « À traiter », qui ne dit que ce que dit « Administration de l'éditeur » (« Lectures permises hors portée ») ; l'onglet « Commissions » de l'éditeur (ci-dessus, « Lecture de l'éditeur ») ; chaque lecture filtrée, limitée aux champs nécessaires et testée.
> - Comptes de la société (décision de Claude, option recommandée ; à vérifier par un expert-comptable : `lois-a-relire-suite.md`, W30-5) : avec « Comptabilité », à l'affectation du versement de Stripe, la commission retenue va en `4711`, motif « Commission de PILIQI, facture attendue », comme les frais du prestataire (voir « Intégrations et paiement en ligne »), le trop retenu, une fois rendu, la diminuant ; la facture du mois arrive comme toute facture de PILIQI (voir « Abonnements », « Réception par la société ») : avec « Charges », elle s'importe en charge de « Toute la société », le type « Frais bancaires » (`627`) proposé, marquée payée par la retenue, son paiement soldant `4711` ; sans « Charges », elle se lit et se télécharge dans les factures reçues, comme toute facture de PILIQI ; sa TVA va en `44566` seulement quand la société la déduit, sinon tout son TTC est une charge (franchise en base, société sans droit à déduction) ; une facture sans TVA (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon) n'a que sa charge ; la commission du dernier mois d'un exercice, facturée le 1er du mois suivant, se rattache à l'exercice de ses paiements par les travaux d'inventaire (voir « Comptabilité de la société : clôture, banque et trésorerie »).
> - Cabinet (commission due par le cabinet : décision de l'éditeur ; ligne sans prix : décision de Claude, option recommandée) : un cabinet d'expertise comptable, qui a PILIQI gratuit, paie de la même façon la commission de ses propres paiements en ligne ; sa facture du mois se range sous sa ligne d'abonnement, sans prix ni moyen de paiement (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable »).
> - Tests (décision de Claude, option recommandée) : un test par cas : somme retenue par territoire, au prix HT et au taux du jour de la session, et commission au prix HT figé et au taux du jour du paiement, à 0 € (ni commission, ni case, bulle de 0 €) et au prix d'un forfait propre (bulle, case et page « Paiement en ligne » à ce prix) ; prix de 0 € qui prend fin : annonce, puis case pour un compte connecté ensuite ; date et mois au calendrier de Paris, dont un paiement fait à 22 h, heure de la Guadeloupe, le dernier jour d'un mois, facturé le mois suivant ; nouveau prix et nouveau taux : passage ouvert expiré à la date d'effet, passage payé juste avant, facturé au prix HT figé à son passage et au taux du jour du paiement, un taux plus bas laissant un trop retenu rendu, un taux plus haut une remise, la plus petite en centimes, qui garde le TTC de ce taux au plus ce que Stripe a retenu sur ses lignes ; facture à deux taux, 100 paiements à 8,5 % retenus 0,22 € et 100 à 21 % retenus 0,24 € : remise de 0,17 € HT sur le seul taux de 21 % et 0,31 € à rendre, jamais une remise nulle et 0,10 € ; une seule commission par passage : notification rejouée, deux événements, session puis rapprochement, `application_fee.created` avant la session (rien ne naît ni ne se garde, aucun nouvel essai, et le rapprochement de la nuit complète la commission née depuis) ; rapprochement : commission introuvable née sur son passage, commission sans passage entrée une seule fois dans « À traiter » sans rien créer, même lue deux nuits de suite et après « Marquer traitée », avec sa société quand la dernière confirmation de son compte précède le paiement, avec « compte inconnu » pour un compte inconnu, « à confirmer » ou connecté depuis à une autre société, dont un compte connecté par une société, débranché, connecté par une autre qui reçoit le paiement, débranché, puis reconnecté par la première sur sa ligne, paiement illisible d'un compte déconnecté entré dans « À traiter » sans rien créer ni compléter, chaque entrée, son texte et sa fin testés comme le dit « Administration de l'éditeur » ; compte connecté depuis à une autre société et commission trouvée dans sa propre société ; paiement du plus petit montant que Stripe accepte, sa commission comprise ; acompte puis solde ; trop-perçu ; plusieurs factures ; refus, abandon, expiration ; litige gagné ; paiement non enregistré (établissement fermé) ; facture du mois par taux, avec et sans trop retenu, « Trop retenu à rendre » écrit, jamais « rendu » ; statut « Encaissée » par jour de retenue, ses montants par taux faisant le TTC de la facture ; remboursement partiel réparti, une commission rendue en entier puis une autre en partie, commission relue chez Stripe avant chaque tentative, réponse perdue puis nouvelle tentative sans second remboursement, erreur 500 rejouée sous la même clé puis tentative de rang suivant, tentative en cours reprise au bout d'une heure, même `fr_` noté une seule fois par la tentative et par `application_fee.refunded`, remboursement fait hors de PILIQI (`fr_` sans l'uuid de l'en-tête), avant la facture, après elle et sur une commission sans trop retenu, vu par la relecture, la notification et le rapprochement, celui-ci par l'événement, notification perdue, d'une commission plus ancienne que sa marge : jamais noté, entré une seule fois dans « À traiter », l'en-tête passé à « à traiter » sans plus aucune tentative, puis sa part rendue notée par deux opérateurs ; fait pendant une tentative à réponse perdue ou en erreur 500 : l'en-tête passé à « à traiter » seulement après la relecture, le `fr_` de PILIQI noté, puis le virement du seul reste noté, la note refusée sur un en-tête qui n'est pas « à traiter » ; tentative limitée au plus petit du reste et de ce que Stripe peut encore rendre ; en échec puis retenté, trente jours après le premier échec, compte déconnecté, plus aucune tentative après l'entrée dans « À traiter », virement noté par deux opérateurs dans le contexte de la seule société visée, puis vérification de la nuit sans écart de `commissions_mois` ; commission trouvée après la facture de son mois, sur une facture complémentaire ; société suspendue, résiliée, à l'année, cabinet ; contraintes et déclencheurs de chaque table : changement refusé du prix HT, du taux, de la somme retenue, des références, de la date, du mois, de l'établissement et du passage, facture écrite une seule fois, état qui recule refusé, état « facturée » sans facture refusé, mouvement changé ou supprimé refusé, virement ou part rendue hors de PILIQI avec un `fr_` refusés, sommes rendues au-delà du trop retenu refusées, état « à traiter » avec une tentative en cours refusé, seconde entrée de même nature et de même référence refusée ; notification `application_fee.*` d'un compte connecté inconnu ou d'une autre société, ignorée ; isolation (une commission, un trop retenu ou un mouvement d'un autre établissement ou d'une autre société jamais lu ni changé), `app:verifier-isolation` sur les quatre tables ; fonctions de « Naissance », du rapprochement, du compte connecté et des listes des tâches, chacune avec sa politique, qui ne rendent que leurs uuid ; fonction de l'éditeur qui ne rend que ses colonnes, sur chaque liste et chaque total, chaque lecture au journal, refusée hors du contexte de l'espace de l'éditeur et à un compte limité à l'approbation ; jamais la commission sur la page du lien, sa fenêtre ni son e-mail ; comptes : `4711` soldé, avec et sans « Charges », avec et sans TVA déductible, territoire sans TVA ; concurrence (groupe `concurrence`) : deux notifications du même paiement, une notification et le rapprochement de la nuit, `application_fee.created` et la notification de la session en même temps, deux tentatives de remboursement du même trop retenu, une seule partant, `application_fee.refunded` pendant une tentative, deux « Marquer traitée » de la même entrée, un seul inscrit ; chaque geste en navigateur (bulle, case de la connexion, page « Paiement en ligne », onglet « Commissions » et sa liste, entrées de la commission dans « À traiter » de l'éditeur et leur « Marquer traitée », note du virement ou de la part rendue hors de PILIQI par deux opérateurs).
> - Écrans (décision de Claude, option recommandée) : la bulle, la case de la connexion, la page « Paiement en ligne », le PDF de la facture des commissions (somme retenue, trop retenu à rendre, remise d'une hausse du taux) et celui de la facture complémentaire, la phrase du trop retenu de la page « Abonnement », les entrées de la commission dans « À traiter » de l'éditeur, avec « Marquer traitée », la note du virement ou de la part rendue hors de PILIQI par deux opérateurs et l'onglet « Commissions » attendent chacun leur image acceptée par l'éditeur (voir « Écrans »).

**Raison** : Point NEW-commission-paiement-en-ligne. Fichier à part pour la commission (option a de Claude sur le fichier de règles, appliquée). Décisions de l'éditeur (P1 à P8 acceptés, écrits sans marque de Claude) : commission de 0,20 € HT par paiement réussi, cabinet compris, retenue par Stripe, facture du mois à part, gardée sur un remboursement ou une contestation, sans remise de 15 %, hors plafond, prix gardé et préavis, forfait propre, chaque commission montrée dans l'espace de l'éditeur, bulle de « Paiement par lien ». Le reste porte « (décision de Claude, option recommandée) », QW30-1 pour l'arrondi et le trop retenu (option a), QW30-3 pour la remise d'une hausse légale du taux (option a) ; la date et le mois au calendrier de Paris portent « (décision de Claude) ». Écarts au plan, voulus : `paths` au pluriel (`app/Domain/Abonnements/**`, `tests/Feature/Abonnements/**`, comme dans abonnements.md) ; l'onglet « Commissions » est rangé dans « Factures de PILIQI » (l'écran « Abonnements et factures » n'existe pas dans l'espace de l'éditeur), lu par tout opérateur, jamais par un compte limité à l'approbation, comme les factures de PILIQI ; la commission vise sa facture par la clé composée (societe_id, facture_editeur_id) vers `factures_editeur` (protocole n° 2), non par un uuid ; `commissions_mois` reçoit l'unicité (societe_id, mois), l'index (mois, societe_id), la sécurité au niveau des lignes et les droits du rôle de PILIQI ; date et mois au calendrier de Paris, celui de l'éditeur (outillage.md), pour que la facture récapitulative ne réunisse que des commissions exigibles dans le même mois civil ; « Annonce » ne montre la commission sur aucune autre page d'un établissement que « Paiement en ligne » (abonnements.md l. 37) et jamais dans la fenêtre du lien ; la conservation des notifications renvoie aux durées d'« Intégrations et paiement en ligne » et de « Conservation et effacements » (dix ans pour une notification qui a fait ou changé un paiement, un an sinon), au lieu d'« un an » pour toutes ; « Comptes de la société » : `4711` seulement avec « Comptabilité » (qui ajoute « Charges ») et, sans « Charges », la facture se lit dans les factures reçues, sans écriture générée, comme toute facture de PILIQI ; les renvois « (4) », « (5) » deviennent des titres de règle ; une règle « Lectures hors portée » nomme chaque lecture qui contourne un scope (protocole n° 2) ; la commission se code au lot L83, les sessions de l'étape 11 restant sans commission (décision de Claude, comme fr26 de G2). Points de droit DROIT-a à DROIT-f écrits dans « Arrondi et trop retenu », « TVA et territoire », « Comptes de la société », « Annonce », « Lecture de l'éditeur » et « Facture du mois ». À la fusion : « Tests » et « Écrans » nomment aussi l'entrée du trop retenu dans « À traiter » de l'éditeur et la note de son virement par deux opérateurs, que « Arrondi et trop retenu », administration-de-l-editeur.md (l. 30 et 91) et abonnements.md (l. 85) créent : chaque geste a son test en navigateur et attend son image (protocole n° 3 et n° 8). À la fusion aussi : la marque de « Facture du mois » range « une ligne par paiement » dans la part de l'éditeur (montant retenu, une ligne par paiement, accepté par l'éditeur) ; « Tests » ajoute le paiement du plus petit montant que Stripe accepte (critique du relevé, § 2.3 et 2.4). Tour 1 : « Commission » sépare les marques (session payée, trop-perçu et passage en attente : options de Claude) ; « Naissance » définit la clé : la commission naît sans appel à Stripe avec le `payment_intent` de la session et l'identifiant du compte connecté, unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id), une par passage, et la notification `application_fee.created` comme le rapprochement la retrouvent par le paiement lu sur le compte connecté, par une fonction nommée et limitée, sans jamais la créer ; « Montant et retenue » fige le prix HT et le taux au passage, et la ligne se facture au prix HT figé et au taux du jour du paiement, une hausse légale du taux donnant une remise au niveau de la facture (QW30-3) ; « Facture du mois » n'attend plus la fin du mois dans chaque territoire ; « Arrondi et trop retenu » relit chaque commission chez Stripe avant chaque tentative, prend une clé par tentative, n'en lance qu'une à la fois et fait dire à la facture « Trop retenu à rendre », jamais « rendu » ; « TVA et territoire » transmet un statut « Encaissée » par jour de retenue, avec son montant par taux ; « Prix » dit qu'un prix de 0 € qui prend fin est une hausse annoncée trois mois avant, l'annonce tenant lieu d'acceptation ; « Annonce » dit « paiement en ligne » ou « paiement réussi par un lien », jamais « transaction », et ne vise plus que les textes qui disent PILIQI gratuit pour un cabinet ; « Tables » devient « Tables de la commission », « Tables du trop retenu » (en-tête par facture et mouvements, chacun avec ses clés, contraintes, index, déclencheurs) et « Base des tables de la commission », avec les unicités (societe_id, id), (etablissement_id, uuid), les index des clés étrangères, les index (mois, date, id) et (societe_id, mois, date, id), et les déclencheurs de ce qui ne change plus ; « Lecture de l'éditeur » nomme le propriétaire, le `search_path`, les politiques et le contrôle du contexte de sa fonction ; « Rapprochement de chaque nuit » ne crée une commission que sur un passage retrouvé, sinon « À traiter » ; « Tests » ajoute chaque cas de ces règles. Tour 2 : un virement noté et une part rendue hors de PILIQI n'écrivent plus `commissions_mois`, qui ne compte que les remboursements de PILIQI notés et se recompte contre les seules commissions de son mois, sans faux écart la nuit (« Tables de la commission », « Tables du trop retenu », « Arrondi et trop retenu »), avec son test ; la remise d'une hausse légale du taux se décide taux par taux, chaque taux comparé à ce que Stripe a retenu sur ses seules lignes, le trop retenu d'un taux ne couvrant jamais le manque d'un autre (« Facture du mois », QW30-3), avec le test d'une facture à deux taux (0,30 € de trop à 8,5 % et 0,20 € de manque à 21 % : remise de 0,17 € HT et 0,31 € rendus) ; la notification `application_fee.*` qui ne trouve pas sa commission n'a plus de nouvel essai : seul le rapprochement de la nuit tranche entre commission née depuis, née sur son passage et référence inconnue (aucun passage, ou paiement illisible d'un compte déconnecté) ; l'entrée de « À traiter » d'une commission sans passage dit la date, la somme retenue et la société que rend une fonction nommée, celle du compte connecté, sur l'unicité de l'identifiant d'un compte encore connecté et seulement si ce compte n'est pas « à confirmer » et que sa dernière confirmation précède le paiement (Tour 3 ci-dessous), sinon « compte inconnu » ; chaque remboursement de PILIQI porte dans ses métadonnées chez Stripe l'uuid de l'en-tête (paramètre `metadata` de la création d'un remboursement de commission, relu sur la documentation de Stripe) ; un `fr_` sans cette marque, fait hors de PILIQI, n'est jamais noté, entre une fois dans « À traiter » et passe l'en-tête à « à traiter », que deux opérateurs soldent en notant un virement ou la part déjà rendue ; chaque tentative rembourse au plus le plus petit du reste et de ce que Stripe peut encore rendre. Tour 3 : la société d'une commission sans passage se lit par la dernière confirmation du compte, que seule une reconnexion confirmée renouvelle, jamais par la date de création de sa ligne, qu'une reconnexion reprend, et jamais pour un compte « à confirmer » ; l'entrée dit son cas (« Aucun passage » ou « Paiement illisible, compte déconnecté », avec son avertissement) ; l'en-tête d'un trop retenu ne passe à « à traiter » qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite (contrainte de l'en-tête), pour qu'aucun virement ne se note avant un remboursement de PILIQI déjà fait ; la relecture se fait sur le compte de la plateforme ; le rapprochement lit aussi les événements `application_fee.refunded` de la plateforme, que Stripe garde trente jours, et voit ainsi un remboursement fait hors de PILIQI sur une commission plus ancienne que sa marge ; ce que dit chaque entrée de « À traiter », son unicité et sa fin (« Marquer traitée », ou fin d'elle-même pour un trop retenu) passent dans « Administration de l'éditeur », qui garde la file ; tests et écrans suivent. Tour 4 : la note du virement d'un trop retenu écrit aussi la fin de son entrée de « À traiter », par la fonction qui écrit une alerte de l'éditeur (« Arrondi et trop retenu ») ; une somme retenue qui diffère entre dans la file avec la société et la référence de sa commission, jamais par la fonction du compte connecté, et l'entrée d'un paiement illisible avec ses commissions possibles (« Rapprochement de chaque nuit ») ; le texte, la fin et les tests de chaque entrée sont dans « Administration de l'éditeur » (l. 91), ce qui garde le fichier sous 40 000 caractères. Tour 5 : « Tables du trop retenu » dit qu'un échec, un virement et une part rendue hors de PILIQI ne changent que l'en-tête, « hors la fin de son entrée de « À traiter » à « rendu » », que la note ou le remboursement noté qui fait passer l'en-tête à « rendu » écrit par la fonction de l'alerte de l'éditeur (« Administration de l'éditeur », qui place cette fin juste après l'en-tête, `commissions_mois` restant verrouillée en dernier) ; « Lectures hors portée » ne dit plus « jamais un identifiant de Stripe » d'une entrée de « À traiter », dont « Administration de l'éditeur » dit seul le texte : les entrées « Aucun passage » et « Paiement illisible » y montrent le `fee_` de la commission de Stripe, pour que l'éditeur la retrouve sur le compte de sa plateforme. Tour 6 : « Tables de la commission » nomme aussi, parmi les index lus par la seule fonction de « Naissance », l'index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul, écrit dans « Vitesse et tables de totaux », pour que la fiche de la table nomme chacun de ses index ; le fichier reste sous 40 000 caractères. Tour 7 : l'en-tête ne passe à « à traiter » qu'après une relecture, même quand le résultat de la tentative est noté : Stripe dit qu'une réponse 500 est d'issue inconnue, qu'il la rejoue telle quelle sous la même clé et qu'il peut créer l'objet plus tard, à la reprise d'un incident, de sorte qu'un échec noté peut cacher un remboursement fait ; la relecture le note avant tout virement (une lecture de plus, aucune règle d'argent changée), et « Tests » le vérifie après une erreur 500. Un `fr_` de PILIQI qui dépasse le reste de son en-tête (créé par Stripe après la relecture, puis vu quand le reste est déjà rendu par un virement ou par une tentative suivante, ou après une note partielle) n'est jamais noté, ne change aucune somme et entre une seule fois dans « À traiter », au lieu d'échouer à chaque passage sur la contrainte de « Tables du trop retenu » : c'est la seule part sans argent de QW30-5 (décision de Claude, option recommandée) ; ce que l'éditeur fait de ces centimes rendus deux fois (les laisser, les noter au-delà du trop retenu, les reprendre) est soumis à l'éditeur par QW30-5 et n'est pas écrit. « Rapprochement de chaque nuit » renvoie, pour les remboursements de PILIQI comme pour ceux faits hors de PILIQI, à « Arrondi et trop retenu », qui porte cette exception. « Tests » et « Écrans » nomment « les entrées de la commission dans « À traiter » », que « Administration de l'éditeur » énumère, ce qui comprend l'entrée nouvelle et raccourcit le fichier. Le test de cette entrée est dans « Tables de la base » (fonction qui écrit une alerte de l'éditeur).

**Question** : QW30-1, QW30-3, QW30-5

### `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md`

#### Ligne 37

**Ce qui change**

- après « …(`5118`, frais de Stripe ou » : − « `4711`) » ; + « `4711`), la commission de PILIQI attendant sa facture du mois en `4711`, motif « Commission de PILIQI, facture attendue », que solde le paiement de cette facture (voir « Commission du paiement en ligne », « Comptes de la société ») »

**Avant**

>     - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propose aussi contre un versement de Stripe, du compte Stripe de la société ou de celui d'un établissement, à qui a dans sa portée chaque établissement dont ce versement compte un paiement, ses parts remplies (`5118`, frais de Stripe ou `4711`) (décision de Claude, option recommandée).

**Après**

>     - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propose aussi contre un versement de Stripe, du compte Stripe de la société ou de celui d'un établissement, à qui a dans sa portée chaque établissement dont ce versement compte un paiement, ses parts remplies (`5118`, frais de Stripe ou `4711`), la commission de PILIQI attendant sa facture du mois en `4711`, motif « Commission de PILIQI, facture attendue », que solde le paiement de cette facture (voir « Commission du paiement en ligne », « Comptes de la société ») (décision de Claude, option recommandée).

**Raison** : Point cc37. Commission en `4711` à l'affectation d'un versement de Stripe (option a de Claude, Q6, point de droit DROIT-c ; à vérifier par un expert-comptable, W30-5), sous la marque existante.

#### Ligne 40

**Ce qui change**

- après « …et en sort par son » : − « affectation » ; + « affectation, hors les parts d'un versement de Stripe qui attendent leur facture (frais du prestataire, commission de PILIQI), qui y vont à l'affectation du versement avec leur motif et en sortent par le paiement de leur facture (voir « Intégrations et paiement en ligne » et « Commission du paiement en ligne ») (décision de Claude, option recommandée) »
- après « …(PCG, art. 1214-47) (décision de » : − « Claude). » ; + « Claude) ; la commission du dernier mois d'un exercice, facturée le 1er du mois suivant, sort de `4711` à la réception de sa facture, avant la clôture, et se rattache à l'exercice de ses paiements par les travaux d'inventaire (décision de Claude, option recommandée). »

**Avant**

>   - Compte d'attente : une opération bancaire ne va en `4711` que par « Mettre en attente », avec un motif écrit, et en sort par son affectation ; en attente après la fin du mois qui suit son mois, elle entre à l'« À faire » de qui tient la comptabilité ; la clôture de l'exercice est refusée tant que `4711` n'est pas soldé : « Le compte 4711 n'est pas soldé : [n] opérations à classer avant la clôture. » (PCG, art. 1214-47) (décision de Claude).

**Après**

>   - Compte d'attente : une opération bancaire ne va en `4711` que par « Mettre en attente », avec un motif écrit, et en sort par son affectation, hors les parts d'un versement de Stripe qui attendent leur facture (frais du prestataire, commission de PILIQI), qui y vont à l'affectation du versement avec leur motif et en sortent par le paiement de leur facture (voir « Intégrations et paiement en ligne » et « Commission du paiement en ligne ») (décision de Claude, option recommandée) ; en attente après la fin du mois qui suit son mois, elle entre à l'« À faire » de qui tient la comptabilité ; la clôture de l'exercice est refusée tant que `4711` n'est pas soldé : « Le compte 4711 n'est pas soldé : [n] opérations à classer avant la clôture. » (PCG, art. 1214-47) (décision de Claude) ; la commission du dernier mois d'un exercice, facturée le 1er du mois suivant, sort de `4711` à la réception de sa facture, avant la clôture, et se rattache à l'exercice de ses paiements par les travaux d'inventaire (décision de Claude, option recommandée).

**Raison** : Point cc40. Exception à « ne va en `4711` que par « Mettre en attente » » pour les parts d'un versement de Stripe qui attendent leur facture (la ligne in48 le faisait déjà pour les frais), et rattachement de la commission du dernier mois (options a de Claude, Q6, DROIT-c, W30-5). La marque « (décision de Claude) » de la ligne est gardée ; chaque partie ajoutée porte « (décision de Claude, option recommandée) ».

### `.claude/rules/conservation-et-effacements.md`

#### Ligne 41

**Ce qui change**

- après « …La place ne baisse que » : − « ») » ; + « »), hors la ligne d'envoi d'une pièce jointe acceptée qu'un compte de la société a mise dans un échange du dossier de son cabinet, qui seule la compte dans la place de la société et s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet (voir « Place des documents déposés », QW30-2) »
- après « …Claude ; fichier jamais joint » : + « et ligne d'envoi d'une pièce jointe d'un échange du cabinet »

**Avant**

>       - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ;

**Après**

>       - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que »), hors la ligne d'envoi d'une pièce jointe acceptée qu'un compte de la société a mise dans un échange du dossier de son cabinet, qui seule la compte dans la place de la société et s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet (voir « Place des documents déposés », QW30-2) (décision de Claude ; fichier jamais joint et ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée) ;

**Raison** : Point ce41, ajouté au tour 1 (défaut des pièces jointes de la société dans les échanges de son cabinet). La pièce jointe que le propriétaire met dans un échange du dossier de son cabinet se range chez le cabinet et se compte chez la société par sa ligne d'envoi ; cette ligne ne s'efface donc plus au bout de 30 jours, mais se garde dix ans après son écriture, pour que la vérification de chaque nuit la recompte sans rien lire chez le cabinet (QW30-2, option a, appliquée en attendant la réponse). Marque : « fichier jamais joint et ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée ». Tour 2 : l'exception va en fin de phrase, pour que « avec le fichier accepté qui n'a rejoint aucune pièce » se lise sans ambiguïté avec la ligne effacée au bout des 30 jours ; elle ne vise que la pièce jointe acceptée et mise dans un échange (un envoi abandonné part toujours à 30 jours) ; la ligne gardée s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet (place-des-documents.md l. 17).

**Question** : QW30-2

#### Ligne 48

**Ce qui change**

- après « …factures et avoirs de PILIQI, » : + « factures des commissions comprises, »
- après « …paiements, leurs relances, l'abonnement, ses » : − « suspensions et » ; + « suspensions, »
- après « …moyen de paiement de l'abonnement, » : + « les commissions de chaque paiement en ligne, leurs totaux du mois, le trop retenu de chaque facture des commissions et ses mouvements (`trop_retenus_commissions`, `trop_retenus_mouvements`), »

**Avant**

>       - les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement de l'abonnement, dix ans après la fin de l'exercice de l'éditeur où ils sont nés, même après « Effacer maintenant », par la même fonction, une société à la fois, et les notifications du prestataire d'encaissement qui n'ont fait ni changé aucun paiement, un an après leur réception (voir « Abonnements ») (décision de Claude) ;

**Après**

>       - les factures et avoirs de PILIQI, factures des commissions comprises, leurs paiements, leurs relances, l'abonnement, ses suspensions, les références d'un moyen de paiement de l'abonnement, les commissions de chaque paiement en ligne, leurs totaux du mois, le trop retenu de chaque facture des commissions et ses mouvements (`trop_retenus_commissions`, `trop_retenus_mouvements`), dix ans après la fin de l'exercice de l'éditeur où ils sont nés, même après « Effacer maintenant », par la même fonction, une société à la fois, et les notifications du prestataire d'encaissement qui n'ont fait ni changé aucun paiement, un an après leur réception (voir « Abonnements ») (décision de Claude) ;

**Raison** : Point ce48. Les commissions, leurs totaux du mois et leurs remboursements justifient les factures de PILIQI (facture du mois : décision de l'éditeur ; tables gardées dix ans : nouveau fichier, règle des tables) : ils se gardent et s'effacent comme elles. Le trop retenu suit l'option a de QW30-1. Extension d'une règle de Claude : la marque « (décision de Claude) » de la ligne la couvre. Tour 1 : les deux tables du trop retenu (en-tête par facture et mouvements) sont nommées, comme dans « Tables du trop retenu » du nouveau fichier.

**Question** : QW30-1

### `.claude/rules/demandes-repetees.md`

#### Ligne 31

**Ce qui change**

- après « …d'audit de la société : » : + « accepter la commission de PILIQI avant la connexion, »
- après « …ou en attente par facture » : + « ; chaque tentative de remboursement d'un trop retenu de commission part, après la relecture chez Stripe de chaque commission de la facture, sous sa propre clé d'idempotence de Stripe (facture, commission, rang de la tentative), jamais celle d'une tentative passée, et chaque remboursement que PILIQI a fait chez Stripe, reconnu à l'uuid de l'en-tête du trop retenu dans ses métadonnées, se note une seule fois, unique par son identifiant, hors celui, pas encore noté, qui dépasse le reste de son en-tête, jamais noté, un remboursement fait hors de PILIQI ne se notant jamais comme un remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` (voir « Commission du paiement en ligne », QW30-1, QW30-5) »

**Avant**

>   - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : connecter, confirmer, reconnecter et couper le compte Stripe de la société ou celui d'un établissement, créer un lien, « Nouveau lien » et retirer un lien, contre-passer à la main un paiement en ligne d'un compte débranché chez Stripe ; le retour de Stripe est protégé par son `state`, à usage unique ; un lien créé avec l'envoi d'une facture ou d'une relance l'est sous le jeton de cet envoi ; la note d'un remboursement signalé par le prestataire porte le jeton du remboursement, et l'affectation d'un versement du prestataire celui de l'affectation d'une opération de banque ; une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe, chaque écriture qu'elle fait par l'objet de Stripe et le type de l'événement, et un passage par l'unicité d'un passage ouvert ou en attente par facture (décision de Claude, option recommandée). Le lien créé depuis la fenêtre du paiement d'une facture porte le jeton de « créer un lien », et son envoi par e-mail avec son QR code celui de l'envoi d'un document, avec ou sans le PDF de la facture ; le reçu que PILIQI envoie de lui-même après le paiement d'un lien parti par e-mail porte le jeton de ce paiement, l'identifiant de l'événement de Stripe, et ne part qu'une fois ; montrer de nouveau un lien ouvert n'écrit rien (décision de Claude).

**Après**

>   - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : accepter la commission de PILIQI avant la connexion, connecter, confirmer, reconnecter et couper le compte Stripe de la société ou celui d'un établissement, créer un lien, « Nouveau lien » et retirer un lien, contre-passer à la main un paiement en ligne d'un compte débranché chez Stripe ; le retour de Stripe est protégé par son `state`, à usage unique ; un lien créé avec l'envoi d'une facture ou d'une relance l'est sous le jeton de cet envoi ; la note d'un remboursement signalé par le prestataire porte le jeton du remboursement, et l'affectation d'un versement du prestataire celui de l'affectation d'une opération de banque ; une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe, chaque écriture qu'elle fait par l'objet de Stripe et le type de l'événement, et un passage par l'unicité d'un passage ouvert ou en attente par facture ; chaque tentative de remboursement d'un trop retenu de commission part, après la relecture chez Stripe de chaque commission de la facture, sous sa propre clé d'idempotence de Stripe (facture, commission, rang de la tentative), jamais celle d'une tentative passée, et chaque remboursement que PILIQI a fait chez Stripe, reconnu à l'uuid de l'en-tête du trop retenu dans ses métadonnées, se note une seule fois, unique par son identifiant, hors celui, pas encore noté, qui dépasse le reste de son en-tête, jamais noté, un remboursement fait hors de PILIQI ne se notant jamais comme un remboursement de PILIQI, la part qu'il a rendue se notant par deux opérateurs, sans son `fr_` (voir « Commission du paiement en ligne », QW30-1, QW30-5) (décision de Claude, option recommandée). Le lien créé depuis la fenêtre du paiement d'une facture porte le jeton de « créer un lien », et son envoi par e-mail avec son QR code celui de l'envoi d'un document, avec ou sans le PDF de la facture ; le reçu que PILIQI envoie de lui-même après le paiement d'un lien parti par e-mail porte le jeton de ce paiement, l'identifiant de l'événement de Stripe, et ne part qu'une fois ; montrer de nouveau un lien ouvert n'écrit rien (décision de Claude).

**Raison** : Point dr31. L'acceptation de la commission porte son jeton (option a de Claude, Q1) ; remboursement du trop retenu idempotent (QW30-1, option a). Sous la marque existante. Tour 1 : Stripe rejoue sous une même clé la première réponse, erreur comprise, et oublie la clé après au moins vingt-quatre heures, après quoi elle ferait un second remboursement : chaque tentative relit donc la commission chez Stripe, ne rembourse que le reste et prend sa propre clé. Tour 2 : seul un remboursement de PILIQI, marqué dans ses métadonnées chez Stripe, se note ; un remboursement fait hors de PILIQI ne se note jamais (commission, « Arrondi et trop retenu »). Tour 3 : un remboursement fait hors de PILIQI ne se note jamais comme un remboursement de PILIQI, mais la part qu'il a rendue se note par deux opérateurs, sans son `fr_` (commission, « Arrondi et trop retenu » ; `abonnements.md` l. 85 ; `administration-de-l-editeur.md` l. 30) ; la relecture vise chaque commission de la facture. Tour 7 : un remboursement de PILIQI qui dépasse le reste de son en-tête, que Stripe a pu créer après la relecture (réponse 500 d'issue inconnue, objet créé à la reprise d'un incident), n'est jamais noté et entre une seule fois dans « À traiter » (voir « Commission du paiement en ligne », « Arrondi et trop retenu ») : la ligne le dit, pour que « se note une seule fois » ne devienne pas faux ; part sans argent de QW30-5, sous la marque de la ligne.

**Question** : QW30-1, QW30-5

### `.claude/rules/demonstration.md`

#### Ligne 40

**Ce qui change**

- après « …forfait seul, une société avec » : − « des fonctions dont »
- après « …dont le forfait et les » : − « fonctions dépassent » ; + « huit fonctions, ramenés au plafond de »
- après « …« Ajouter cette fonction », » : + « la bulle « i » de « Paiement par lien », qui dit la commission de chaque paiement en ligne au prix de ses données fixes (voir « Commission du paiement en ligne »), »

**Avant**

> - La démonstration montre la carte : une société au forfait seul, une société avec des fonctions dont le forfait et les fonctions dépassent 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », et la page publique des abonnements (voir « Abonnements · forfait et fonctions ») (décision de Claude, option recommandée).

**Après**

> - La démonstration montre la carte : une société au forfait seul, une société avec le forfait et les huit fonctions, ramenés au plafond de 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », la bulle « i » de « Paiement par lien », qui dit la commission de chaque paiement en ligne au prix de ses données fixes (voir « Commission du paiement en ligne »), et la page publique des abonnements (voir « Abonnements · forfait et fonctions ») (décision de Claude, option recommandée).

**Raison** : Point de40 (Q1, critique du plan N4). « Paiement par lien » sort de la carte (décision de l'éditeur) : il reste huit fonctions, et seule une société qui les a toutes dépasse le plafond ; le total n'est pas écrit, le prix de « Stockage » restant à confirmer par l'éditeur. La démonstration montre la bulle qui annonce la commission (décision de l'éditeur), au prix de ses données fixes, jamais écrit dans le code. Marque existante gardée.

### `.claude/rules/donnees-personnelles.md`

#### Ligne 39

**Ce qui change**

- après « …connecter le compte de la » : − « société et » ; + « société, »
- après « …à y agir pour elle » : + « et à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement (voir « Commission du paiement en ligne ») (commission retenue par Stripe : décision de l'éditeur ; aucune donnée du payeur : décision de Claude, option recommandée) »

**Avant**

>   - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; le compte Stripe de plateforme de l'éditeur ne sert qu'à connecter le compte de la société et à y agir pour elle ; la politique de confidentialité le dit (voir « Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28). La politique de confidentialité, et la mention que la page d'un lien de paiement lie, disent des traceurs de Stripe : leur finalité, la lutte contre la fraude au paiement par carte ; les données lues (appareil, navigateur, activité sur la page, adresse IP) ; leurs noms et durées (voir « Écrans ») ; leur destinataire, Stripe, qui déclare n'en faire que la lutte contre la fraude et la sécurité, avec les liens vers sa politique de confidentialité et ses réglages des témoins ; leurs responsables, l'éditeur de PILIQI, qui sert la page, et Stripe, conjointement (CNIL, lignes directrices du 17/09/2020, § 38) ; les droits de la personne (décision de Claude). Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude, option recommandée).

**Après**

>   - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; le compte Stripe de plateforme de l'éditeur ne sert qu'à connecter le compte de la société, à y agir pour elle et à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement (voir « Commission du paiement en ligne ») (commission retenue par Stripe : décision de l'éditeur ; aucune donnée du payeur : décision de Claude, option recommandée) ; la politique de confidentialité le dit (voir « Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28). La politique de confidentialité, et la mention que la page d'un lien de paiement lie, disent des traceurs de Stripe : leur finalité, la lutte contre la fraude au paiement par carte ; les données lues (appareil, navigateur, activité sur la page, adresse IP) ; leurs noms et durées (voir « Écrans ») ; leur destinataire, Stripe, qui déclare n'en faire que la lutte contre la fraude et la sécurité, avec les liens vers sa politique de confidentialité et ses réglages des témoins ; leurs responsables, l'éditeur de PILIQI, qui sert la page, et Stripe, conjointement (CNIL, lignes directrices du 17/09/2020, § 38) ; les droits de la personne (décision de Claude). Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude, option recommandée).

**Raison** : Point dp39 (P1 accepté : Stripe retient la commission sur chaque paiement). La phrase « ne sert qu'à » deviendrait fausse : le compte de plateforme reçoit aussi la commission. Ni l'onglet de l'éditeur ni les tables de la commission ne gardent le payeur (Q3, Q4). Marques séparées : la commission est de l'éditeur, l'absence de donnée du payeur de Claude.

### `.claude/rules/ecrans.md`

#### Ligne 96

**Ce qui change**

- après « …et paiement en ligne ») » : + « ; elle dit la commission de PILIQI sur chaque paiement réussi, au prix lu au moment de l'affichage, en plus des frais de Stripe, sans autre prix (texte : voir « Commission du paiement en ligne », « Annonce ») »

**Avant**

>     - « Paiement en ligne » du panneau d'un établissement se montre au propriétaire et au responsable, qui la lit sans brancher, couper ni changer le compte, jamais à un administrateur, qui lit l'état du compte à la page « Intégrations » quand il y a accès (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).

**Après**

>     - « Paiement en ligne » du panneau d'un établissement se montre au propriétaire et au responsable, qui la lit sans brancher, couper ni changer le compte, jamais à un administrateur, qui lit l'état du compte à la page « Intégrations » quand il y a accès (voir « Intégrations et paiement en ligne ») ; elle dit la commission de PILIQI sur chaque paiement réussi, au prix lu au moment de l'affichage, en plus des frais de Stripe, sans autre prix (texte : voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée).

**Raison** : Point ec96. La page « Paiement en ligne » de l'établissement dit la commission (option a de Claude, Q1, point de droit DROIT-d), sous la marque existante ; l'image de l'écran attend son acceptation (« Écrans » du nouveau fichier).

### `.claude/rules/emails-audit-fichiers.md`

#### Ligne 46

**Ce qui change**

- après « …et paiement en ligne ») » : + « ; une notification `application_fee.*` du compte de la plateforme s'y garde de même, réduite, dans le journal de la société de la commission qu'elle vise, trouvée par la fonction de « Commission du paiement en ligne », « Naissance », et, sans commission trouvée, ne s'y garde pas, le rapprochement de la nuit reprenant ce paiement »

**Avant**

>     - Une notification de Stripe s'y garde réduite (type, références, montant, état, dates), jamais son corps, qui peut nommer le payeur ou montrer une partie de sa carte ; l'échange du code de connexion de Stripe ne s'y garde que réduit (date, compte visé, identifiant Stripe obtenu, résultat), jamais sa réponse ni ses jetons ; une notification d'un compte inconnu ne s'y garde pas (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).

**Après**

>     - Une notification de Stripe s'y garde réduite (type, références, montant, état, dates), jamais son corps, qui peut nommer le payeur ou montrer une partie de sa carte ; l'échange du code de connexion de Stripe ne s'y garde que réduit (date, compte visé, identifiant Stripe obtenu, résultat), jamais sa réponse ni ses jetons ; une notification d'un compte inconnu ne s'y garde pas (voir « Intégrations et paiement en ligne ») ; une notification `application_fee.*` du compte de la plateforme s'y garde de même, réduite, dans le journal de la société de la commission qu'elle vise, trouvée par la fonction de « Commission du paiement en ligne », « Naissance », et, sans commission trouvée, ne s'y garde pas, le rapprochement de la nuit reprenant ce paiement (décision de Claude, option recommandée).

**Raison** : Point em46. Notifications de commission gardées réduites, comme celles des comptes connectés (option a de Claude, Q5), sous la marque existante. Tour 1 : la société est celle de la commission, trouvée par le compte connecté et le `payment_intent`, jamais par le compte connecté seul, qui a pu être reconnecté depuis à une autre société. Tour 2 : une notification `application_fee.*` qui ne trouve pas sa commission n'a la société d'aucune commission : elle ne se garde dans aucun journal de société.

#### Ligne 49

**Ce qui change**

- après « …suspension pour impayé et sa » : − « levée (voir « Abonnements » ; + « levée, et, pour la commission de chaque paiement en ligne, son acceptation à la connexion du compte Stripe, chaque facture des commissions émise, avec son trop retenu à rendre, et chaque somme rendue, chez Stripe, par virement ou hors de PILIQI (voir « Abonnements » et « Commission du paiement en ligne »

**Avant**

>   - S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, facture due réglée, fonctions, options, nombre de factures ou paiement changés, avec l'avant et l'après, retrait à venir annulé, résiliation, résiliation à venir annulée, réactivation), la suspension pour impayé et sa levée (voir « Abonnements ») (décision de Claude, option recommandée).

**Après**

>   - S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, facture due réglée, fonctions, options, nombre de factures ou paiement changés, avec l'avant et l'après, retrait à venir annulé, résiliation, résiliation à venir annulée, réactivation), la suspension pour impayé et sa levée, et, pour la commission de chaque paiement en ligne, son acceptation à la connexion du compte Stripe, chaque facture des commissions émise, avec son trop retenu à rendre, et chaque somme rendue, chez Stripe, par virement ou hors de PILIQI (voir « Abonnements » et « Commission du paiement en ligne ») (décision de Claude, option recommandée).

**Raison** : Point em49. Journal d'audit de la société pour la commission (option a de Claude, Q1 ; trop retenu : QW30-1, option a), sous la marque existante. Tour 1 : la facture dit le trop retenu à rendre ; chaque somme rendue s'inscrit quand elle l'est. Tour 2 : la part rendue par un remboursement fait hors de PILIQI, notée par deux opérateurs, s'inscrit de même.

**Question** : QW30-1

### `.claude/rules/facture-electronique.md`

#### Ligne 45

**Ce qui change**

- après « …» pour une facture de » : − « PILIQI » ; + « PILIQI, « Frais bancaires » pour celle des commissions du paiement en ligne (voir « Commission du paiement en ligne », « Comptes de la société ») »

**Avant**

>       - « Importer en charge », sur une facture reçue de frais ou de matières premières (matières premières : décision de Claude), crée dans « Charges » une charge « à valider » de l'établissement auquel la facture est attribuée : ses lignes, la TVA déductible proposée selon la nature de chaque ligne, le mois de TVA proposé et la facture reçue jointe comme pièce ; le geste s'ouvre à qui peut ajouter une charge dans cet établissement, porte son jeton, et la facture reçue passe à « Importée en charge » ; le comptable confirme ou corrige la charge comme toute charge. Ce geste, comme celui de « À attribuer », ouvre une fenêtre qui demande le type de la charge, sans lequel elle ne se crée pas, prérempli : « Abonnements et logiciels » pour une facture de PILIQI ; sinon le type de la dernière charge validée du même fournisseur (même fiche, à défaut même SIREN), cherchée parmi les seules charges que la personne voit, jamais un type archivé ; sinon rien, la personne choisissant, pour une facture de matières premières ou d'approvisionnements, « Matières premières et fournitures » ou « Autres approvisionnements », ou un type de la société qui les précise. Il en va de même quand une charge naît d'un justificatif déposé (voir « Comptabilité de la société », page « Pièces ») : aucune de ces charges n'existe sans type, et qui la valide le corrige au besoin (décision de Claude, option recommandée).

**Après**

>       - « Importer en charge », sur une facture reçue de frais ou de matières premières (matières premières : décision de Claude), crée dans « Charges » une charge « à valider » de l'établissement auquel la facture est attribuée : ses lignes, la TVA déductible proposée selon la nature de chaque ligne, le mois de TVA proposé et la facture reçue jointe comme pièce ; le geste s'ouvre à qui peut ajouter une charge dans cet établissement, porte son jeton, et la facture reçue passe à « Importée en charge » ; le comptable confirme ou corrige la charge comme toute charge. Ce geste, comme celui de « À attribuer », ouvre une fenêtre qui demande le type de la charge, sans lequel elle ne se crée pas, prérempli : « Abonnements et logiciels » pour une facture de PILIQI, « Frais bancaires » pour celle des commissions du paiement en ligne (voir « Commission du paiement en ligne », « Comptes de la société ») ; sinon le type de la dernière charge validée du même fournisseur (même fiche, à défaut même SIREN), cherchée parmi les seules charges que la personne voit, jamais un type archivé ; sinon rien, la personne choisissant, pour une facture de matières premières ou d'approvisionnements, « Matières premières et fournitures » ou « Autres approvisionnements », ou un type de la société qui les précise. Il en va de même quand une charge naît d'un justificatif déposé (voir « Comptabilité de la société », page « Pièces ») : aucune de ces charges n'existe sans type, et qui la valide le corrige au besoin (décision de Claude, option recommandée).

**Raison** : Ajout à la fusion (signalé par notes-G1.md, « À signaler ») : la ligne préremplissait « Abonnements et logiciels » pour toute facture de PILIQI, alors que ab54, ch32 et « Comptes de la société » proposent « Frais bancaires » (`627`) pour la facture des commissions : option a de Claude (Q6), à vérifier par un expert-comptable (`lois-a-relire-suite.md`, W30-5). Conflit de sens réglé en gardant les deux besoins dans la même ligne : le type de toute facture de PILIQI et l'exception de la facture des commissions. La marque de fin de ligne, « (décision de Claude, option recommandée) », couvre l'exception.

#### Ligne 50

**Ce qui change**

- après « …» proposé (voir « Abonnements » : − « ») (décision » ; + « »), « Frais bancaires » pour celle des commissions du paiement en ligne (voir « Commission du paiement en ligne », « Comptes de la société ») (type de la facture des commissions : décision de Claude, option recommandée ; le reste : décision »

**Avant**

>       - Une facture reçue de frais adressée au seul SIREN de la société s'importe aussi, depuis « À attribuer », en charge « à valider » de « Toute la société », par qui voit « À attribuer » et peut ajouter une charge de « Toute la société » ; le geste porte son jeton et la facture passe à « Importée en charge » ; c'est le cas de chaque facture de PILIQI, que seuls voient et importent le propriétaire et l'administrateur qui a accès à tous les établissements, ses lignes nommant chacun d'eux, le type « Abonnements et logiciels » proposé (voir « Abonnements ») (décision de Claude).

**Après**

>       - Une facture reçue de frais adressée au seul SIREN de la société s'importe aussi, depuis « À attribuer », en charge « à valider » de « Toute la société », par qui voit « À attribuer » et peut ajouter une charge de « Toute la société » ; le geste porte son jeton et la facture passe à « Importée en charge » ; c'est le cas de chaque facture de PILIQI, que seuls voient et importent le propriétaire et l'administrateur qui a accès à tous les établissements, ses lignes nommant chacun d'eux, le type « Abonnements et logiciels » proposé (voir « Abonnements »), « Frais bancaires » pour celle des commissions du paiement en ligne (voir « Commission du paiement en ligne », « Comptes de la société ») (type de la facture des commissions : décision de Claude, option recommandée ; le reste : décision de Claude).

**Raison** : Ajout à la fusion : le relevé (C24) laissait la ligne en disant « rien, sauf le type proposé (voir abonnements.md:54) » ; le type proposé est celui de facture-electronique.md l. 45 et de ab54 : « Frais bancaires » (`627`) pour la facture des commissions, option a de Claude (Q6), à vérifier par un expert-comptable (W30-5). La marque se sépare : l'exception est une option recommandée, le reste de la ligne garde « décision de Claude ».

### `.claude/rules/integrations-et-paiement-en-ligne.md`

#### Ligne 12

**Ce qui change**

- après « …: une opération bancaire »), » : + « commission de PILIQI sur chaque paiement (« Commission du paiement en ligne »), »

**Avant**

> Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée. Ce que d'autres thèmes tiennent ne se répète pas ici : le paiement lui-même (« Paiements et avoirs, demandes répétées », « Paiement en ligne »), jetons des demandes répétées (même fichier), double authentification et alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), lecture seule d'une société suspendue (« Société et établissements »), caisse sécurisée (« Caisse et clôtures ») et liste fermée des effacements (« Conservation et effacements »), `5118` (« Comptabilité de la société »), banque (`comptabilite-cloture-banque-et-tresorerie.md`, « La banque de la société entre dans PILIQI ») et `4711` (même fichier, « Compte d'attente : une opération bancaire »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, fichiers reçus »). Le paiement d'une facture émise par un lien se fait avec Stripe, que l'éditeur a accepté avant le code, comme chaque service extérieur du cahier (voir « Outillage ») ; partout où ce fichier dit « le prestataire », c'est Stripe ; les écrans disent « connecter » le compte Stripe, et « brancher », dans les autres règles, veut dire « connecter » (décision de Claude, option recommandée). Les connecteurs d'outils comptables, la lecture automatique des pièces et l'API ne se font pas (`outillage.md`, `nouveau-piliqi.md`) (décision de Claude, option recommandée).

**Après**

> Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée. Ce que d'autres thèmes tiennent ne se répète pas ici : le paiement lui-même (« Paiements et avoirs, demandes répétées », « Paiement en ligne »), jetons des demandes répétées (même fichier), double authentification et alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), lecture seule d'une société suspendue (« Société et établissements »), caisse sécurisée (« Caisse et clôtures ») et liste fermée des effacements (« Conservation et effacements »), `5118` (« Comptabilité de la société »), banque (`comptabilite-cloture-banque-et-tresorerie.md`, « La banque de la société entre dans PILIQI ») et `4711` (même fichier, « Compte d'attente : une opération bancaire »), commission de PILIQI sur chaque paiement (« Commission du paiement en ligne »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, fichiers reçus »). Le paiement d'une facture émise par un lien se fait avec Stripe, que l'éditeur a accepté avant le code, comme chaque service extérieur du cahier (voir « Outillage ») ; partout où ce fichier dit « le prestataire », c'est Stripe ; les écrans disent « connecter » le compte Stripe, et « brancher », dans les autres règles, veut dire « connecter » (décision de Claude, option recommandée). Les connecteurs d'outils comptables, la lecture automatique des pièces et l'API ne se font pas (`outillage.md`, `nouveau-piliqi.md`) (décision de Claude, option recommandée).

**Raison** : Point in12. En-tête : la commission se lit dans son propre fichier (option a de Claude, Q7) ; renvoi seul.

#### Ligne 16

**Ce qui change**

- après « …; elle paie elle-même ses » : − « commissions » ; + « frais »
- après « …; PILIQI ne touche jamais » : − « l'argent. » ; + « l'argent du paiement : Stripe retient sur chaque paiement réussi la commission de PILIQI et la verse au compte de plateforme (voir « Commission du paiement en ligne »). »
- après « …à PILIQI (voir « Abonnements » : − « »), et un paiement ne porte ni frais de plateforme ni » ; + « ») et ces commissions, et un paiement porte cette commission, sans »
- après « …Claude, option recommandée ; abonnements » : + « et commission »

**Avant**

> - Prestataire accepté : Stripe, pour le seul paiement d'une facture émise par un lien envoyé par e-mail ou montré sur place avec son QR code ; chaque société a son propre compte Stripe, à son nom et sous son propre contrat, qu'elle branche à PILIQI ; elle paie elle-même ses commissions à Stripe et reçoit son argent sur son compte Stripe, qu'elle gère dans l'administration de Stripe ; PILIQI ne touche jamais l'argent. Partout où ce fichier dit « le prestataire », c'est Stripe. Stripe Connect : chaque société a son compte chez Stripe, un compte Standard, et le connecte à PILIQI pour faire les paiements, des paiements directs sur son compte ; l'éditeur a pour cela un compte Stripe de plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme »). Ce compte de plateforme, au nom de l'éditeur, ne reçoit aucun paiement d'un client d'une société, seulement les abonnements à PILIQI (voir « Abonnements »), et un paiement ne porte ni frais de plateforme ni transfert (décision de Claude, option recommandée ; abonnements de PILIQI : décision de l'éditeur).

**Après**

> - Prestataire accepté : Stripe, pour le seul paiement d'une facture émise par un lien envoyé par e-mail ou montré sur place avec son QR code ; chaque société a son propre compte Stripe, à son nom et sous son propre contrat, qu'elle branche à PILIQI ; elle paie elle-même ses frais à Stripe et reçoit son argent sur son compte Stripe, qu'elle gère dans l'administration de Stripe ; PILIQI ne touche jamais l'argent du paiement : Stripe retient sur chaque paiement réussi la commission de PILIQI et la verse au compte de plateforme (voir « Commission du paiement en ligne »). Partout où ce fichier dit « le prestataire », c'est Stripe. Stripe Connect : chaque société a son compte chez Stripe, un compte Standard, et le connecte à PILIQI pour faire les paiements, des paiements directs sur son compte ; l'éditeur a pour cela un compte Stripe de plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme »). Ce compte de plateforme, au nom de l'éditeur, ne reçoit aucun paiement d'un client d'une société, seulement les abonnements à PILIQI (voir « Abonnements ») et ces commissions, et un paiement porte cette commission, sans transfert (décision de Claude, option recommandée ; abonnements et commission de PILIQI : décision de l'éditeur).

**Raison** : Point in16. Décision de l'éditeur (P1 à P8 acceptés) : Stripe retient la commission de PILIQI sur chaque paiement ; la ligne disait qu'un paiement ne portait aucun frais de plateforme, ce qui devient faux. « Ses commissions à Stripe » devient « ses frais », pour ne pas confondre avec la commission de PILIQI. La commission s'ajoute à la partie de l'éditeur de la marque.

#### Ligne 18

**Ce qui change**

- après « …(UE) 2015/2366, art. 3, j) » : + « ; la commission de PILIQI, Stripe la retient sur le paiement fait au compte de la société et la verse au compte de plateforme : PILIQI ne détient jamais les fonds du paiement (voir `lois-a-relire-suite.md`, W30-7) »

**Avant**

> - Hors des services de paiement (décision de Claude) : l'argent va du client au compte Stripe qui sert à l'établissement de la facture, toujours au nom de la société, jamais à un compte de l'éditeur ; le client choisit son moyen, saisit ses données, donne son ordre et son consentement sur la page du prestataire, jamais sur une page de PILIQI ; PILIQI n'initie aucun paiement, ne lit aucun compte bancaire, ne voit ni ne garde aucune donnée de carte, même tronquée, ni le nom du titulaire, ni l'IBAN, ni le mandat du payeur (code monétaire et financier, L. 314-1, III, 7°, et L. 521-2 ; directive (UE) 2015/2366, art. 3, j) (décision de Claude, option recommandée).

**Après**

> - Hors des services de paiement (décision de Claude) : l'argent va du client au compte Stripe qui sert à l'établissement de la facture, toujours au nom de la société, jamais à un compte de l'éditeur ; le client choisit son moyen, saisit ses données, donne son ordre et son consentement sur la page du prestataire, jamais sur une page de PILIQI ; PILIQI n'initie aucun paiement, ne lit aucun compte bancaire, ne voit ni ne garde aucune donnée de carte, même tronquée, ni le nom du titulaire, ni l'IBAN, ni le mandat du payeur (code monétaire et financier, L. 314-1, III, 7°, et L. 521-2 ; directive (UE) 2015/2366, art. 3, j) ; la commission de PILIQI, Stripe la retient sur le paiement fait au compte de la société et la verse au compte de plateforme : PILIQI ne détient jamais les fonds du paiement (voir `lois-a-relire-suite.md`, W30-7) (décision de Claude, option recommandée).

**Raison** : Point in18. La commission retenue par Stripe laisse PILIQI hors des services de paiement : analyse de Claude, à relire au lot (W30-7), sous la marque existante.

#### Ligne 20

**Ce qui change**

- après « …la facture, le montant, la » : − « devise et le nom de l'établissement, » ; + « devise, le nom de l'établissement et la commission de PILIQI, »
- après « …contestations de ce paiement ; » : + « l'identifiant de la commission de PILIQI retenue sur ce paiement et ses remboursements ; »
- après « …son net et, par paiement, » : − « remboursement ou contestation » ; + « remboursement, contestation ou trop retenu de commission rendu »
- après « …qu'il porte, sa référence, son » : − « montant et les frais retenus » ; + « montant, les frais retenus et la commission de PILIQI retenue »

**Avant**

>   - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise et le nom de l'établissement, et, pour connecter un compte, que l'identifiant de la plateforme, l'adresse de retour et le `state`, jamais une donnée de la société ni du propriétaire ; il n'en reçoit que l'identifiant du compte connecté, son mode, son nom légal et son état (`details_submitted`, `charges_enabled`, `payouts_enabled`) ; l'état du paiement, son montant, ses dates, ses références et la famille du moyen (toujours « carte », Apple Pay et Google Pay compris ; décision de Claude, option recommandée) ; les remboursements et les contestations de ce paiement ; et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement ou contestation qu'il porte, sa référence, son montant et les frais retenus (décision de Claude, option recommandée).

**Après**

>   - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise, le nom de l'établissement et la commission de PILIQI, et, pour connecter un compte, que l'identifiant de la plateforme, l'adresse de retour et le `state`, jamais une donnée de la société ni du propriétaire ; il n'en reçoit que l'identifiant du compte connecté, son mode, son nom légal et son état (`details_submitted`, `charges_enabled`, `payouts_enabled`) ; l'état du paiement, son montant, ses dates, ses références et la famille du moyen (toujours « carte », Apple Pay et Google Pay compris ; décision de Claude, option recommandée) ; les remboursements et les contestations de ce paiement ; l'identifiant de la commission de PILIQI retenue sur ce paiement et ses remboursements ; et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement, contestation ou trop retenu de commission rendu qu'il porte, sa référence, son montant, les frais retenus et la commission de PILIQI retenue (décision de Claude, option recommandée).

**Raison** : Point in20. Données échangées avec Stripe pour la commission (montant envoyé, identifiant et remboursements reçus, part du versement) : option a de Claude, sous les marques existantes.

#### Ligne 21

**Ce qui change**

- après « …société (créer les sessions de » : − « paiement » ; + « paiement, avec la commission de PILIQI que Stripe retient sur chaque paiement réussi ; rembourser le trop retenu de cette commission »
- après « …écrit cette clause, l'éditeur la » : − « valide. » ; + « valide (commission et trop retenu dans la clause : décision de Claude, option recommandée). »

**Avant**

>   - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des données, responsable de ses traitements, jamais un sous-traitant de PILIQI ; la politique de confidentialité le dit (RGPD, art. 4, 7° à 9°, et 28) (voir « Données personnelles »). Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société (créer les sessions de paiement ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y autorisent (conditions de Stripe Connect, Infrastructure, art. 3.4) ; Claude écrit cette clause, l'éditeur la valide.

**Après**

>   - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des données, responsable de ses traitements, jamais un sous-traitant de PILIQI ; la politique de confidentialité le dit (RGPD, art. 4, 7° à 9°, et 28) (voir « Données personnelles »). Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société (créer les sessions de paiement, avec la commission de PILIQI que Stripe retient sur chaque paiement réussi ; rembourser le trop retenu de cette commission ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y autorisent (conditions de Stripe Connect, Infrastructure, art. 3.4) ; Claude écrit cette clause, l'éditeur la valide (commission et trop retenu dans la clause : décision de Claude, option recommandée).

**Raison** : Point in21. Les conditions générales disent la commission et le remboursement du trop retenu (option a de Claude, Q1 ; trop retenu : QW30-1, option a). Marque ajoutée sur la seule partie ajoutée.

**Question** : QW30-1

#### Ligne 24

**Ce qui change**

- après « …ne créant aucun compte) : » : + « le propriétaire coche d'abord la case d'acceptation de la commission de PILIQI, au prix HT lu au moment de l'affichage, plus la TVA du territoire de chaque établissement (texte : voir « Commission du paiement en ligne », « Annonce »), sans laquelle le bouton reste grisé, la case n'existant pas à 0 € ; puis, »
- après « …sur ce compte (en-tête `Stripe-Account`), » : − « sans `application_fee_amount`, » ; + « avec la commission de PILIQI dans `payment_intent_data[application_fee_amount]`, absente à 0 € (voir « Commission du paiement en ligne »), sans »
- après « …son expiration ou son usage » : − « (décision » ; + « (commission retenue sur chaque paiement : décision de l'éditeur ; le reste : décision »

**Avant**

>   - Connexion (Stripe Connect ; un seul bouton, PILIQI ne créant aucun compte) : par le bouton « Connecter votre compte Stripe », le propriétaire, après sa double authentification, va sur la page d'autorisation de Stripe (Stripe Connect, OAuth des comptes Standard), y choisit le compte de la société ou en crée un, puis revient dans PILIQI ; PILIQI ne crée aucun compte chez Stripe, n'y préremplit rien et ne voit jamais le mot de passe Stripe. Le compte reste celui de la société, avec son tableau de bord Stripe complet : elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien. Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), sans `application_fee_amount`, `transfer_data` ni `on_behalf_of`. Le retour de Stripe : le `state` envoyé à Stripe porte l'uuid public d'une connexion en cours et un secret de 32 octets tirés au hasard, dont seule l'empreinte se garde, comparée en temps constant ; il est lié à la société, au compte visé (celui de la société ou celui d'un établissement), au propriétaire et à sa session ; il vaut dix minutes et sert une fois ; il se marque utilisé dans la transaction qui le lit, avant l'échange du code. Le code ne s'échange qu'une fois, sans jamais de nouvel essai, car Stripe coupe la connexion d'un code échangé deux fois. Un `state` faux, expiré, déjà servi ou d'une autre session, un refus chez Stripe (`access_denied`) ou un échange en échec rendent « La connexion à Stripe n'a pas abouti. Recommencez depuis « Intégrations ». », sans rien enregistrer. Le retour, qui porte le code, renvoie aussitôt (303) à la page de confirmation, sans le code ni le `state` dans l'adresse ; son adresse complète ne s'écrit dans aucun journal, ni dans celui du serveur web. La connexion en cours est une ligne de `connexions_stripe_en_cours` (table : voir « Vitesse et tables de totaux », « Paiement en ligne ») ; elle s'efface un jour après son expiration ou son usage (décision de Claude, option recommandée).

**Après**

>   - Connexion (Stripe Connect ; un seul bouton, PILIQI ne créant aucun compte) : le propriétaire coche d'abord la case d'acceptation de la commission de PILIQI, au prix HT lu au moment de l'affichage, plus la TVA du territoire de chaque établissement (texte : voir « Commission du paiement en ligne », « Annonce »), sans laquelle le bouton reste grisé, la case n'existant pas à 0 € ; puis, par le bouton « Connecter votre compte Stripe », le propriétaire, après sa double authentification, va sur la page d'autorisation de Stripe (Stripe Connect, OAuth des comptes Standard), y choisit le compte de la société ou en crée un, puis revient dans PILIQI ; PILIQI ne crée aucun compte chez Stripe, n'y préremplit rien et ne voit jamais le mot de passe Stripe. Le compte reste celui de la société, avec son tableau de bord Stripe complet : elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien. Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), avec la commission de PILIQI dans `payment_intent_data[application_fee_amount]`, absente à 0 € (voir « Commission du paiement en ligne »), sans `transfer_data` ni `on_behalf_of`. Le retour de Stripe : le `state` envoyé à Stripe porte l'uuid public d'une connexion en cours et un secret de 32 octets tirés au hasard, dont seule l'empreinte se garde, comparée en temps constant ; il est lié à la société, au compte visé (celui de la société ou celui d'un établissement), au propriétaire et à sa session ; il vaut dix minutes et sert une fois ; il se marque utilisé dans la transaction qui le lit, avant l'échange du code. Le code ne s'échange qu'une fois, sans jamais de nouvel essai, car Stripe coupe la connexion d'un code échangé deux fois. Un `state` faux, expiré, déjà servi ou d'une autre session, un refus chez Stripe (`access_denied`) ou un échange en échec rendent « La connexion à Stripe n'a pas abouti. Recommencez depuis « Intégrations ». », sans rien enregistrer. Le retour, qui porte le code, renvoie aussitôt (303) à la page de confirmation, sans le code ni le `state` dans l'adresse ; son adresse complète ne s'écrit dans aucun journal, ni dans celui du serveur web. La connexion en cours est une ligne de `connexions_stripe_en_cours` (table : voir « Vitesse et tables de totaux », « Paiement en ligne ») ; elle s'efface un jour après son expiration ou son usage (commission retenue sur chaque paiement : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point in24. Décision de l'éditeur (P1 à P8 acceptés) : la commission est retenue par Stripe sur chaque paiement, d'où `application_fee_amount`. Case d'acceptation avant la connexion et son texte : option a de Claude (Q1). La marque de fin se sépare.

#### Ligne 31

**Ce qui change**

- après « …- Connexion, » : + « acceptation de la commission de PILIQI qui la précède, »
- après « …vers Stripe et le retour, » : − « simulés. » ; + « simulés ; les tests de la commission : voir « Commission du paiement en ligne », « Tests ». »

**Avant**

>   - Connexion, confirmation, abandon, coupure, débranchement chez Stripe (par la société, par Stripe ou par PILIQI au terme des quinze mois), reconnexion, création et retrait d'un lien s'inscrivent au journal d'audit de la société ; la connexion, la coupure et le débranchement envoient une alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée). Tests du compte Stripe (décision de Claude, option recommandée) : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test : connexion acceptée ou refusée chez Stripe, `state` faux, expiré, déjà servi, d'une autre session, d'une autre société ou d'un autre établissement, code refusé ou échangé deux fois ; compte refusé, déjà connecté pour une autre société (même message, rien sur elle, aucun débranchement), contrôlé par une autre plateforme ou en mode test ; nom lu différent ou absent ; confirmation faite, abandonnée, délai de trente minutes passé ; droits : propriétaire seul, double authentification, poste reconnu refusé ; notification à la signature fausse ou trop ancienne, d'un autre mode, d'un compte inconnu, débranché ou coupé, en double, en désordre, deux événements pour un même objet ; débranchement chez Stripe et reconnexion ; coupure, puis débranchement au terme ; isolation de chaque lecture et de chaque écriture (sociétés, établissements, compte de la société et compte d'un établissement) ; concurrence (groupe `concurrence`) : deux retours du même `state`, deux sociétés qui connectent le même compte, deux notifications du même événement ; chaque geste de chaque écran en navigateur, sous Chromium, dont l'aller vers Stripe et le retour, simulés.

**Après**

>   - Connexion, acceptation de la commission de PILIQI qui la précède, confirmation, abandon, coupure, débranchement chez Stripe (par la société, par Stripe ou par PILIQI au terme des quinze mois), reconnexion, création et retrait d'un lien s'inscrivent au journal d'audit de la société ; la connexion, la coupure et le débranchement envoient une alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée). Tests du compte Stripe (décision de Claude, option recommandée) : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test : connexion acceptée ou refusée chez Stripe, `state` faux, expiré, déjà servi, d'une autre session, d'une autre société ou d'un autre établissement, code refusé ou échangé deux fois ; compte refusé, déjà connecté pour une autre société (même message, rien sur elle, aucun débranchement), contrôlé par une autre plateforme ou en mode test ; nom lu différent ou absent ; confirmation faite, abandonnée, délai de trente minutes passé ; droits : propriétaire seul, double authentification, poste reconnu refusé ; notification à la signature fausse ou trop ancienne, d'un autre mode, d'un compte inconnu, débranché ou coupé, en double, en désordre, deux événements pour un même objet ; débranchement chez Stripe et reconnexion ; coupure, puis débranchement au terme ; isolation de chaque lecture et de chaque écriture (sociétés, établissements, compte de la société et compte d'un établissement) ; concurrence (groupe `concurrence`) : deux retours du même `state`, deux sociétés qui connectent le même compte, deux notifications du même événement ; chaque geste de chaque écran en navigateur, sous Chromium, dont l'aller vers Stripe et le retour, simulés ; les tests de la commission : voir « Commission du paiement en ligne », « Tests ».

**Raison** : Point in31. L'acceptation de la commission s'inscrit au journal d'audit (option a de Claude, Q1) ; renvoi aux tests de la commission. Sous les marques existantes.

#### Ligne 34

**Ce qui change**

- après « …au plus quinze minutes. Sans » : − « « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il » ; + « compte connecté, le mode »

**Avant**

>   - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire dans chaque établissement ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

**Après**

>   - Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire dans chaque établissement ; il part avec l'e-mail de la facture ou de sa relance, par qui peut l'envoyer, case « Joindre le lien de paiement en ligne » cochée par défaut ; s'il n'y en a pas, il se crée avec l'envoi, sous le jeton de l'envoi, pour qui peut le créer ; il se copie (décision de Claude, option recommandée). Dans la fenêtre du paiement d'une facture (« Nouveau paiement »), le mode « Paiement en ligne », offert à qui peut créer le lien, ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : elle montre le restant dû, le lien et son QR code, fait par PILIQI sans aucun service extérieur, que le client scanne sur place avec l'appareil photo de son téléphone pour arriver sur la page du lien, avec « Copier le lien » et « Envoyer par e-mail », qui envoie au client le lien et son QR code ; rien ne s'enregistre avant la confirmation de Stripe. L'e-mail, « Payer la facture [numéro] en ligne », part à l'adresse du client de la facture, modifiable, avec le lien et son QR code en image jointe, sous le jeton de l'envoi, se garde dans les envois de la facture et compte dans les plafonds ; il ne joint le PDF de la facture, et ne compte alors comme son envoi, que si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, car la facture se remet dès la vente, jamais après le paiement (code de commerce, L. 441-9, I), et, pour un service de 25,00 € TTC ou plus à un particulier, avant le paiement (arrêté n° 83-50/A du 03/10/1983) ; sans PDF, c'est un envoi de nature `lien_paiement`. Dès que Stripe confirme le paiement d'un lien parti par e-mail, PILIQI envoie de lui-même, à la dernière adresse où ce lien est parti, « Paiement reçu : facture [numéro] », avec le reçu de ce paiement en PDF, au nom de l'établissement, sans membre, sous le jeton du paiement, gardé dans les envois de la facture comme l'envoi d'un document et compté dans le plafond de l'établissement ; un lien payé sur place, sans e-mail, n'envoie rien de lui-même (décision de Claude). Le lien paie toujours tout le restant dû, sans montant saisi, et « Paiement en ligne » se choisit seul : une part d'un autre mode s'enregistre avant ou après, le lien proposant ce qui reste (décision de Claude, option recommandée). Ouverte, la fenêtre suit le paiement : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme, en relisant l'état du lien toutes les cinq secondes, au plus quinze minutes. Sans compte connecté, le mode se montre grisé : « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». ».

**Raison** : Point in34. Décision de l'éditeur : « Paiement par lien » est au forfait, ce n'est plus une fonction ; seul compte l'état du compte Stripe. Le message qui suit est gardé.

#### Ligne 39

**Ce qui change**

- après « …au restant dû de ce » : − « moment » ; + « moment, et la somme que Stripe retiendra pour la commission au prix HT et au taux de TVA de ce jour, figés sur le passage, »
- après « …les passages ouverts de la » : − « facture. » ; + « facture ; à la date d'effet d'un nouveau prix de la commission ou d'un nouveau taux de TVA, les passages encore ouverts expirent de même, le client recommençant sur un nouveau passage ; la page du lien, sa fenêtre et le passage ne montrent jamais la commission (voir « Commission du paiement en ligne ») (commission au passage, jamais montrée, et passages expirés : décision de Claude, option recommandée). »

**Avant**

>   - Au passage, PILIQI relit la facture dans son établissement, fixe le montant au restant dû de ce moment et crée chez le prestataire une page valable une heure ; un passage encore ouvert se reprend ; un paiement au comptoir, un avoir ou le retrait du lien fait expirer chez le prestataire les passages ouverts de la facture.

**Après**

>   - Au passage, PILIQI relit la facture dans son établissement, fixe le montant au restant dû de ce moment, et la somme que Stripe retiendra pour la commission au prix HT et au taux de TVA de ce jour, figés sur le passage, et crée chez le prestataire une page valable une heure ; un passage encore ouvert se reprend ; un paiement au comptoir, un avoir ou le retrait du lien fait expirer chez le prestataire les passages ouverts de la facture ; à la date d'effet d'un nouveau prix de la commission ou d'un nouveau taux de TVA, les passages encore ouverts expirent de même, le client recommençant sur un nouveau passage ; la page du lien, sa fenêtre et le passage ne montrent jamais la commission (voir « Commission du paiement en ligne ») (commission au passage, jamais montrée, et passages expirés : décision de Claude, option recommandée).

**Raison** : Point in39. La somme retenue se fixe au passage ; les passages ouverts expirent à la date d'un nouveau prix ou d'un nouveau taux ; la commission ne se montre jamais au client (options a de Claude, Q1, et QW30-1, option a, sur le prix au jour du paiement). Marque sur la seule partie ajoutée. Tour 1 : le prix HT et le taux du jour du passage ne fixent que la somme retenue ; la ligne de la facture prend le taux du jour du paiement (voir « Montant et retenue » du nouveau fichier, QW30-3). Tour 3 : la liste « questions » nomme aussi QW30-3, que la raison cite.

**Question** : QW30-1, QW30-3

#### Ligne 42

**Ce qui change**

- après « …ne fait rien de plus. » : + « Un `checkout.session.completed` payé fait aussi naître la commission de PILIQI, même quand le paiement ne s'enregistre pas (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée). »
- après « …d'audit, téléchargements, fichiers reçus »). » : + « Les événements `application_fee.*` sont ceux du compte de la plateforme : ils n'arrivent jamais à cette adresse, mais à celle des seuls événements du compte de la plateforme, abonnée sans les comptes connectés et vérifiée par son propre secret (voir « Abonnements », réception des notifications du prestataire d'encaissement, et « Commission du paiement en ligne », « Naissance ») (décision de Claude, option recommandée). »

**Avant**

>   - Une notification se reçoit à la seule adresse de la plateforme (`/stripe/notifications`), qui reçoit des comptes connectés les événements `checkout.session.completed`, `checkout.session.expired`, `charge.refunded`, `refund.failed`, `charge.dispute.created`, `charge.dispute.funds_withdrawn`, `charge.dispute.funds_reinstated`, `charge.dispute.closed`, `payout.paid`, `payout.failed`, `account.updated` et `account.application.deauthorized` ; à son arrivée, sa signature est d'abord vérifiée par le secret de la plateforme, sur le corps brut, avant toute autre lecture, puis son mode (`livemode`) est comparé à celui du site, puis son compte (`account`) est cherché parmi les comptes encore connectés chez Stripe, sur l'unicité de leur identifiant : « à confirmer », « à compléter », connecté, « en erreur », et coupé pendant ses quinze mois (voir « Vitesse et tables de totaux », « Paiement en ligne »). Une notification d'un compte hors de cet ensemble (inconnu, « à reconnecter », « abandonné » ou « débranché »), ou d'un autre mode, reçoit une réponse 2xx et ne se garde pas. Les autres se rangent dans la société de leur compte et se traitent en tâche de fond. Rejouée, une notification ne fait rien de plus. Elle se garde réduite (type, références, montant, état, dates), jamais son corps : dix ans quand elle a fait ou changé un paiement, un an sinon (voir « E-mails, journal d'audit, téléchargements, fichiers reçus »).

**Après**

>   - Une notification se reçoit à la seule adresse de la plateforme (`/stripe/notifications`), qui reçoit des comptes connectés les événements `checkout.session.completed`, `checkout.session.expired`, `charge.refunded`, `refund.failed`, `charge.dispute.created`, `charge.dispute.funds_withdrawn`, `charge.dispute.funds_reinstated`, `charge.dispute.closed`, `payout.paid`, `payout.failed`, `account.updated` et `account.application.deauthorized` ; à son arrivée, sa signature est d'abord vérifiée par le secret de la plateforme, sur le corps brut, avant toute autre lecture, puis son mode (`livemode`) est comparé à celui du site, puis son compte (`account`) est cherché parmi les comptes encore connectés chez Stripe, sur l'unicité de leur identifiant : « à confirmer », « à compléter », connecté, « en erreur », et coupé pendant ses quinze mois (voir « Vitesse et tables de totaux », « Paiement en ligne »). Une notification d'un compte hors de cet ensemble (inconnu, « à reconnecter », « abandonné » ou « débranché »), ou d'un autre mode, reçoit une réponse 2xx et ne se garde pas. Les autres se rangent dans la société de leur compte et se traitent en tâche de fond. Rejouée, une notification ne fait rien de plus. Un `checkout.session.completed` payé fait aussi naître la commission de PILIQI, même quand le paiement ne s'enregistre pas (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée). Elle se garde réduite (type, références, montant, état, dates), jamais son corps : dix ans quand elle a fait ou changé un paiement, un an sinon (voir « E-mails, journal d'audit, téléchargements, fichiers reçus »). Les événements `application_fee.*` sont ceux du compte de la plateforme : ils n'arrivent jamais à cette adresse, mais à celle des seuls événements du compte de la plateforme, abonnée sans les comptes connectés et vérifiée par son propre secret (voir « Abonnements », réception des notifications du prestataire d'encaissement, et « Commission du paiement en ligne », « Naissance ») (décision de Claude, option recommandée).

**Raison** : Point in42. Naissance de la commission sur la notification du paiement (option a de Claude, Q2, Q5). La conservation des notifications (dix ans quand elle a fait ou changé un paiement, un an sinon) reste celle de la ligne ; la règle « Tables » du nouveau fichier y renvoie. Tour 1 : les événements `application_fee.*` sont des événements de la plateforme, reçus à une autre adresse avec un autre secret (abonnements.md l. 93) ; la phrase le dit pour que nul ne les attende à `/stripe/notifications`.

#### Ligne 45

**Ce qui change**

- après « …l'excédent suivant la ligne qui » : − « précède. » ; + « précède ; la commission de PILIQI du paiement contesté reste due, sans avoir, et le litige gagné, qui n'est pas un paiement par un lien, n'en fait aucune (voir « Commission du paiement en ligne »). »

**Avant**

>   - Une contestation s'enregistre à toute date par la contre-passation que fait PILIQI, sans vendeur, motif « Paiement en ligne contesté », sous le jeton de l'événement, datée du jour où le prestataire retire la somme ; l'« À faire » du propriétaire et du responsable et un e-mail à eux deux disent : « Paiement en ligne de [montant] contesté par la banque du client : la facture [numéro] est de nouveau due. » ; un litige gagné est un nouveau paiement de la même facture, daté du jour où le prestataire rend la somme, l'excédent suivant la ligne qui précède.

**Après**

>   - Une contestation s'enregistre à toute date par la contre-passation que fait PILIQI, sans vendeur, motif « Paiement en ligne contesté », sous le jeton de l'événement, datée du jour où le prestataire retire la somme ; l'« À faire » du propriétaire et du responsable et un e-mail à eux deux disent : « Paiement en ligne de [montant] contesté par la banque du client : la facture [numéro] est de nouveau due. » ; un litige gagné est un nouveau paiement de la même facture, daté du jour où le prestataire rend la somme, l'excédent suivant la ligne qui précède ; la commission de PILIQI du paiement contesté reste due, sans avoir, et le litige gagné, qui n'est pas un paiement par un lien, n'en fait aucune (voir « Commission du paiement en ligne »).

**Raison** : Point in45. Décision de l'éditeur (P1 à P8 acceptés) : commission gardée sur un paiement contesté ; aucune pour un litige gagné. Écrite sans marque, comme la ligne.

#### Ligne 47

**Ce qui change**

- après « …(décision de Claude, option recommandée). » : + « La commission de PILIQI du paiement remboursé reste due, sans avoir (voir « Commission du paiement en ligne ») (décision de l'éditeur). »

**Avant**

>   - Un remboursement signalé par le prestataire n'enregistre rien : il prépare, sur la facture et dans l'« À faire » de qui peut noter un remboursement, la note du remboursement de l'avoir, préremplie (mode « Paiement en ligne », date, montant, référence du prestataire), que fait un compte autorisé ; sans avoir : « Émettez d'abord l'avoir de cette facture, puis notez le remboursement. », hors le remboursement d'un trop-perçu, dont la note se prépare de même depuis son crédit, sans avoir (décision de Claude, option recommandée) (voir « Paiements et avoirs, demandes répétées », « Retours et remboursements »). Un remboursement en échec chez Stripe (`refund.failed`) retire la note préparée qui n'est pas encore faite ; si la note est déjà faite, l'« À faire » de qui peut noter un remboursement le dit (décision de Claude, option recommandée).

**Après**

>   - Un remboursement signalé par le prestataire n'enregistre rien : il prépare, sur la facture et dans l'« À faire » de qui peut noter un remboursement, la note du remboursement de l'avoir, préremplie (mode « Paiement en ligne », date, montant, référence du prestataire), que fait un compte autorisé ; sans avoir : « Émettez d'abord l'avoir de cette facture, puis notez le remboursement. », hors le remboursement d'un trop-perçu, dont la note se prépare de même depuis son crédit, sans avoir (décision de Claude, option recommandée) (voir « Paiements et avoirs, demandes répétées », « Retours et remboursements »). Un remboursement en échec chez Stripe (`refund.failed`) retire la note préparée qui n'est pas encore faite ; si la note est déjà faite, l'« À faire » de qui peut noter un remboursement le dit (décision de Claude, option recommandée). La commission de PILIQI du paiement remboursé reste due, sans avoir (voir « Commission du paiement en ligne ») (décision de l'éditeur).

**Raison** : Point in47. Décision de l'éditeur (P1 à P8 acceptés) : commission gardée sur un paiement remboursé. Phrase ajoutée après la marque de Claude, finie par sa propre marque « (décision de l'éditeur) », pour qu'elle ne se lise pas sous celle de Claude (comme abonnements.md l. 50).

#### Ligne 48

**Ce qui change**

- après « …(référence, net, paiements, remboursements, contestations, » : − « frais) » ; + « frais, commissions de PILIQI et trop retenus rendus) »
- après « …Frais du prestataire, facture attendue » : − « » » ; + « », et la commission de PILIQI retenue en attente en `4711`, motif « Commission de PILIQI, facture attendue », jusqu'à sa facture du mois, le trop retenu, une fois rendu, la diminuant (décision de Claude, option recommandée ; voir « Commission du paiement en ligne », « Comptes de la société ») »

**Avant**

>   - Le versement du prestataire à la banque se garde avec ce qu'il porte (référence, net, paiements, remboursements, contestations, frais) ; à l'affectation d'une opération de banque de même montant, il se propose : `512` au débit du net, `5118` au crédit des paiements et au débit des remboursements et des contestations, les frais vers la charge du prestataire saisie par la société, ou en attente en `4711`, motif « Frais du prestataire, facture attendue » ; l'« À faire » de qui tient la comptabilité dit : « [n] versements du prestataire à affecter. ».

**Après**

>   - Le versement du prestataire à la banque se garde avec ce qu'il porte (référence, net, paiements, remboursements, contestations, frais, commissions de PILIQI et trop retenus rendus) ; à l'affectation d'une opération de banque de même montant, il se propose : `512` au débit du net, `5118` au crédit des paiements et au débit des remboursements et des contestations, les frais vers la charge du prestataire saisie par la société, ou en attente en `4711`, motif « Frais du prestataire, facture attendue », et la commission de PILIQI retenue en attente en `4711`, motif « Commission de PILIQI, facture attendue », jusqu'à sa facture du mois, le trop retenu, une fois rendu, la diminuant (décision de Claude, option recommandée ; voir « Commission du paiement en ligne », « Comptes de la société ») ; l'« À faire » de qui tient la comptabilité dit : « [n] versements du prestataire à affecter. ».

**Raison** : Point in48. Commission en `4711` jusqu'à sa facture du mois (option a de Claude, Q6, point de droit DROIT-c, à vérifier par un expert-comptable, W30-5). Marque sur la seule partie ajoutée. Tour 1 : « une fois rendu », le trop retenu ne se rendant qu'après la facture, comme dans « Comptes de la société » du nouveau fichier.

#### Ligne 49

**Ce qui change**

- après « …code de commerce, L. 441-10, » : − « II). » ; + « II) ; la commission de PILIQI ne s'y ajoute jamais : elle reste à la charge de la société (décision de Claude, option recommandée). »

**Avant**

>   - Le lien ne propose jamais que le restant dû : ni frais de paiement, ni pénalité, ni indemnité forfaitaire, qui se facturent par une vente ordinaire, payable par son propre lien (code monétaire et financier, L. 112-12 ; directive (UE) 2015/2366, art. 62, § 4 ; code de commerce, L. 441-10, II).

**Après**

>   - Le lien ne propose jamais que le restant dû : ni frais de paiement, ni pénalité, ni indemnité forfaitaire, qui se facturent par une vente ordinaire, payable par son propre lien (code monétaire et financier, L. 112-12 ; directive (UE) 2015/2366, art. 62, § 4 ; code de commerce, L. 441-10, II) ; la commission de PILIQI ne s'y ajoute jamais : elle reste à la charge de la société (décision de Claude, option recommandée).

**Raison** : Point in49. La commission n'est jamais refacturée au client par le lien (C. mon. fin., L. 112-12) : option a de Claude, marquée sur la seule partie ajoutée.

#### Ligne 52

**Ce qui change**

- après « …société, la signale (décision de » : − « Claude). » ; + « Claude) ; la commission de PILIQI de ce paiement naît quand même, Stripe l'ayant retenue (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée). »

**Avant**

>   - Dans un établissement fermé, et après les clôtures finales d'une société résiliée ou révoquée, une notification se garde seulement, sans rien enregistrer, et l'« À faire » du propriétaire, dans l'espace de la société, la signale (décision de Claude).

**Après**

>   - Dans un établissement fermé, et après les clôtures finales d'une société résiliée ou révoquée, une notification se garde seulement, sans rien enregistrer, et l'« À faire » du propriétaire, dans l'espace de la société, la signale (décision de Claude) ; la commission de PILIQI de ce paiement naît quand même, Stripe l'ayant retenue (voir « Commission du paiement en ligne ») (décision de Claude, option recommandée).

**Raison** : Point in52. La commission naît même quand le paiement ne s'enregistre pas (option a de Claude, Q2). La marque « (décision de Claude) » de la ligne est gardée ; la partie ajoutée porte sa marque.

#### Ligne 64

**Ce qui change**

- après « …terme de ses quinze mois, » : − « effacements), » ; + « effacements, et, pour la commission de PILIQI, passages ouverts qui expirent à la date d'un nouveau prix ou d'un nouveau taux, rapprochement de chaque nuit, qui lit chez Stripe les commissions et les événements `application_fee.refunded` de la plateforme puis, sur le compte connecté que chaque commission nomme, son paiement et, à défaut de commission, la session de ce paiement, et chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture), »
- après « …par elle et par l'établissement » : − « (décision » ; + « (tâches de la commission : décision de Claude, option recommandée ; le reste : décision »

**Avant**

> - Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes, débranchement chez Stripe d'un compte coupé au terme de ses quinze mois, effacements), qui lisent dans tout le logiciel l'identifiant, la société et l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle et par l'établissement (décision de Claude).

**Après**

> - Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes, débranchement chez Stripe d'un compte coupé au terme de ses quinze mois, effacements, et, pour la commission de PILIQI, passages ouverts qui expirent à la date d'un nouveau prix ou d'un nouveau taux, rapprochement de chaque nuit, qui lit chez Stripe les commissions et les événements `application_fee.refunded` de la plateforme puis, sur le compte connecté que chaque commission nomme, son paiement et, à défaut de commission, la session de ce paiement, et chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture), qui lisent dans tout le logiciel l'identifiant, la société et l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle et par l'établissement (tâches de la commission : décision de Claude, option recommandée ; le reste : décision de Claude).

**Raison** : Point in64. Tâches planifiées de la commission, dont l'expiration des passages ouverts à un nouveau prix ou un nouveau taux (options a de Claude, Q5 ; trop retenu : QW30-1, option a). La marque « (décision de Claude) » se sépare de la partie ajoutée. Tour 1 : ce que lisent le rapprochement et le nouvel essai suit « Rapprochement de chaque nuit » et « Arrondi et trop retenu » du nouveau fichier (paiement et session lus sur le compte connecté, commission relue avant chaque tentative). Tour 3 : chaque tentative, première comprise, relit chaque commission de la facture, comme le dit « Arrondi et trop retenu » ; le rapprochement lit aussi les événements `application_fee.refunded` de la plateforme (« Rapprochement de chaque nuit »).

**Question** : QW30-1

### `.claude/rules/isolation-cabinets.md`

#### Ligne 33

**Ce qui change**

- après « …de Claude, option recommandée) ; » : + « le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après la relecture sous verrou du lien actif et du cabinet actif ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ; »

**Avant**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active, suspendue, résiliée, close), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ;

**Après**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active, suspendue, résiliée, close), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ; le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après la relecture sous verrou du lien actif et du cabinet actif ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ;

**Raison** : Point ic33 (critique du plan B4, protocole n° 2). Ce que le cabinet dépose chez un client compte dans la place de ce client et ne s'y refuse jamais (décision de l'éditeur) : c'est une écriture du cabinet hors de sa portée, qui s'écrit ici avec sa condition (lien actif et cabinet actif relus sous verrou), son chemin (la seule fonction de la base, dans le contexte de la société que pose le geste : tables-de-la-base.md l. 133), ce qu'elle rend (rien de la place) et son journal. « sa place des documents » reste parmi ce que le cabinet ne lit jamais. Marques séparées ; la marque de la lecture qui précède reste. Tour 1 : le dépôt de l'expert-comptable déclaré compte aussi (tables-de-la-base.md l. 127) ; la ligne dit qu'il passe par la même fonction, dans le contexte de la société, couvert par « le reste » de la marque.

#### Ligne 58

**Ce qui change**

- après « …société sur le lien ; » : + « chaque pièce jointe qu'il met dans un message, une réponse, une demande ou une question du dossier, « Paie » compris, compte dans la place de sa société, jamais dans celle du cabinet, et s'y refuse place pleine, avec son message, sans que rien ne s'écrive chez le cabinet : sa taille s'ajoute à `place_documents` de sa société, dans son contexte, par la fonction de la base qui ajoute un envoi, avant toute ligne du cabinet, et sa ligne d'envoi, ligne de sa société qui seule la compte, se garde dix ans après son écriture (voir « Place des documents déposés », « Conservation et effacements », QW30-2) ; »

**Avant**

>     - le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif, ses messages et ses réponses aux demandes et aux questions du dossier, les comptes qui lisent la paie y lisant un échange « Paie » sans y écrire (voir « Échanges entre le comptable et la société ») : chaque ligne, table du cabinet, vise le dossier par (societe_id, dossier_id), le lien par (societe_id, lien_id, client_societe_id) et son auteur par (client_societe_id, user_id) de la société cliente (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « Une ligne qui cite deux sociétés »), la base exigeant exactement un auteur, compte du cabinet ou compte de la société du lien ; ses dépôts, même à l'endroit d'une demande, sont des lignes de sa société sur le lien ; il n'y écrit rien d'autre du cabinet hors l'accord et la signature des deux lignes qui suivent, et n'en lit que ce que nomment les lignes de « Mon cabinet » (décision de Claude, option recommandée) ;

**Après**

>     - le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif, ses messages et ses réponses aux demandes et aux questions du dossier, les comptes qui lisent la paie y lisant un échange « Paie » sans y écrire (voir « Échanges entre le comptable et la société ») : chaque ligne, table du cabinet, vise le dossier par (societe_id, dossier_id), le lien par (societe_id, lien_id, client_societe_id) et son auteur par (client_societe_id, user_id) de la société cliente (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « Une ligne qui cite deux sociétés »), la base exigeant exactement un auteur, compte du cabinet ou compte de la société du lien ; ses dépôts, même à l'endroit d'une demande, sont des lignes de sa société sur le lien ; chaque pièce jointe qu'il met dans un message, une réponse, une demande ou une question du dossier, « Paie » compris, compte dans la place de sa société, jamais dans celle du cabinet, et s'y refuse place pleine, avec son message, sans que rien ne s'écrive chez le cabinet : sa taille s'ajoute à `place_documents` de sa société, dans son contexte, par la fonction de la base qui ajoute un envoi, avant toute ligne du cabinet, et sa ligne d'envoi, ligne de sa société qui seule la compte, se garde dix ans après son écriture (voir « Place des documents déposés », « Conservation et effacements », QW30-2) ; il n'y écrit rien d'autre du cabinet hors l'accord et la signature des deux lignes qui suivent, et n'en lit que ce que nomment les lignes de « Mon cabinet » (décision de Claude, option recommandée) ;

**Raison** : Point ic58, ajouté au tour 1 (défaut des pièces jointes de la société dans les échanges de son cabinet). La pièce jointe que le propriétaire met dans un échange du dossier de son cabinet lié se range chez le cabinet ; elle compte désormais dans la place de la société et s'y refuse place pleine (QW30-2, option a, appliquée en attendant la réponse). Cette ligne porte l'écriture de sa taille dans la place de la société : dans le contexte de la société, par la fonction de la base qui ajoute un envoi, avant toute ligne du cabinet, et sa ligne d'envoi gardée chez la société, pour que la vérification de chaque nuit la recompte sans rien lire chez le cabinet. Couverte par la marque de fin de ligne, « (décision de Claude, option recommandée) ». Tour 2 : la pièce jointe d'un échange « Paie » compte de même (place-des-documents.md l. 13 et 14) ; la ligne d'envoi se garde dix ans après son écriture, comme le disent « Conservation et effacements » l. 41 et place-des-documents.md l. 17, au lieu de « autant que la pièce jointe » ; la conséquence à la fin du lien est dite dans QW30-2.

**Question** : QW30-2

### `.claude/rules/isolation-et-lectures.md`

#### Ligne 42

**Ce qui change**

- après « …ses documents déposés, ses suspensions, » : + « ses commissions de chaque mois (`commissions_mois`), »
- après « …PILIQI qui lui sont adressés, » : + « factures des commissions comprises, »
- après « …(societe_id, etablissement_id) (voir « Abonnements » : − « ») (décision » ; + « » et « Commission du paiement en ligne ») (commissions : décision de Claude, option recommandée ; le reste : décision »

**Avant**

>   - son abonnement, ses fonctions prises, datées, ses réglages de l'abonnement (paiement, factures en plus), son forfait propre, la place utilisée par ses documents déposés, ses suspensions, les références de ses moyens de paiement de l'abonnement, et les factures et avoirs de PILIQI qui lui sont adressés, leurs lignes, leurs paiements et leurs relances, une ligne visant son établissement compté par (societe_id, etablissement_id) (voir « Abonnements ») (décision de Claude) ;

**Après**

>   - son abonnement, ses fonctions prises, datées, ses réglages de l'abonnement (paiement, factures en plus), son forfait propre, la place utilisée par ses documents déposés, ses suspensions, ses commissions de chaque mois (`commissions_mois`), les références de ses moyens de paiement de l'abonnement, et les factures et avoirs de PILIQI qui lui sont adressés, factures des commissions comprises, leurs lignes, leurs paiements et leurs relances, une ligne visant son établissement compté par (societe_id, etablissement_id) (voir « Abonnements » et « Commission du paiement en ligne ») (commissions : décision de Claude, option recommandée ; le reste : décision de Claude) ;

**Raison** : Point il42. Données de la société : totaux des commissions du mois et factures des commissions (option a de Claude, Q3). La marque « (décision de Claude) » se sépare de la partie ajoutée ; le « ; » final est gardé.

#### Ligne 78

**Ce qui change**

- après « …la société, page « Intégrations » : − « ») : voir `integrations-et-paiement-en-ligne.md`, » ; + « », commission de PILIQI sur chaque paiement et son rapprochement de chaque nuit) : voir `integrations-et-paiement-en-ligne.md` et `commission-paiement-en-ligne.md`, »

**Avant**

>   - Paiement en ligne (page publique d'un lien, notifications d'un prestataire, connexion d'un compte au retour de Stripe, passage à sa page, tâches planifiées, procédure d'une violation, versements à affecter dans la banque de la société, page « Intégrations ») : voir `integrations-et-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci (décision de Claude, option recommandée).

**Après**

>   - Paiement en ligne (page publique d'un lien, notifications d'un prestataire, connexion d'un compte au retour de Stripe, passage à sa page, tâches planifiées, procédure d'une violation, versements à affecter dans la banque de la société, page « Intégrations », commission de PILIQI sur chaque paiement et son rapprochement de chaque nuit) : voir `integrations-et-paiement-en-ligne.md` et `commission-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci (décision de Claude, option recommandée).

**Raison** : Point il78. Les lectures de la commission hors portée (notifications `application_fee.*`, rapprochement de chaque nuit, expiration des passages) sont nommées dans le nouveau fichier, règle « Lectures hors portée », et font partie de celles-ci (option a de Claude), sous la marque existante.

#### Ligne 79

**Ce qui change**

- après « …(tâche de facturation du mois, » : + « facture des commissions du mois et remboursement de leur trop retenu, »
- après « …de chaque nuit) : voir » : − « `abonnements.md`, » ; + « `abonnements.md` et `commission-paiement-en-ligne.md`, »
- après « …lecture fait partie de celles-ci » : − « (décision » ; + « (commissions : décision de Claude, option recommandée ; le reste : décision »

**Avant**

>   - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).

**Après**

>   - Abonnements (tâche de facturation du mois, facture des commissions du mois et remboursement de leur trop retenu, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md` et `commission-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci (commissions : décision de Claude, option recommandée ; le reste : décision de Claude).

**Raison** : Point il79. Lectures hors portée de la facture des commissions et du remboursement du trop retenu (option a de Claude ; trop retenu : QW30-1, option a). La marque « (décision de Claude) » se sépare de la partie ajoutée.

**Question** : QW30-1

#### Ligne 81

**Ce qui change**

- après « …partie de celles-ci (décision de » : − « Claude). » ; + « Claude) ; à l'onglet « Commissions » de « Factures de PILIQI », chaque commission d'une société (date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture) et ses totaux de chaque mois, lus par la seule fonction de la base qui ne rend que ces colonnes, sur `commissions_paiement_en_ligne` (table d'un établissement) et `commissions_mois` (table de la société), jamais un client, un identifiant de Stripe ni le montant du paiement, chaque lecture au journal de l'éditeur ; la note du virement qui rend un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur qui pose le contexte de la seule société visée et n'écrit que ses tables du trop retenu et, par la seule fonction qui écrit une alerte de l'éditeur, la fin de son entrée de « À traiter », jamais `commissions_mois` ; l'entrée de « À traiter » d'une commission sans passage ou d'un paiement illisible, dont la société se lit par la seule fonction de la base qui, sur l'unicité de l'identifiant d'un compte encore connecté, ne rend que son uuid, et seulement si ce compte n'est pas « à confirmer » et que sa dernière confirmation, que seule une reconnexion confirmée renouvelle, précède le paiement, jamais d'après la date de création de sa ligne, et, pour un paiement illisible, ses commissions possibles (référence PILIQI, société), que trouve la seule fonction de « Naissance », qui ne rend que leur uuid et celui de leur société, chaque référence lue dans le contexte de sa société ; l'entrée d'un écart, dont la société et la référence sont celles de sa commission ; le tout comme le disent « Commission du paiement en ligne » (« Arrondi et trop retenu », « Rapprochement de chaque nuit ») et « Administration de l'éditeur » (chaque commission montrée : décision de l'éditeur ; le reste : décision de Claude, option recommandée). »

**Avant**

>   - Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, ouvertures, file « À traiter », journaux, statistiques, opposition, demande de récupération, tâches de la nuit) : voir `administration-de-l-editeur.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).

**Après**

>   - Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, ouvertures, file « À traiter », journaux, statistiques, opposition, demande de récupération, tâches de la nuit) : voir `administration-de-l-editeur.md`, dont chaque lecture fait partie de celles-ci (décision de Claude) ; à l'onglet « Commissions » de « Factures de PILIQI », chaque commission d'une société (date, société (uuid, dénomination, SIREN), établissement tel que la facture des commissions le nomme (nom et code), référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état et numéro de sa facture) et ses totaux de chaque mois, lus par la seule fonction de la base qui ne rend que ces colonnes, sur `commissions_paiement_en_ligne` (table d'un établissement) et `commissions_mois` (table de la société), jamais un client, un identifiant de Stripe ni le montant du paiement, chaque lecture au journal de l'éditeur ; la note du virement qui rend un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur qui pose le contexte de la seule société visée et n'écrit que ses tables du trop retenu et, par la seule fonction qui écrit une alerte de l'éditeur, la fin de son entrée de « À traiter », jamais `commissions_mois` ; l'entrée de « À traiter » d'une commission sans passage ou d'un paiement illisible, dont la société se lit par la seule fonction de la base qui, sur l'unicité de l'identifiant d'un compte encore connecté, ne rend que son uuid, et seulement si ce compte n'est pas « à confirmer » et que sa dernière confirmation, que seule une reconnexion confirmée renouvelle, précède le paiement, jamais d'après la date de création de sa ligne, et, pour un paiement illisible, ses commissions possibles (référence PILIQI, société), que trouve la seule fonction de « Naissance », qui ne rend que leur uuid et celui de leur société, chaque référence lue dans le contexte de sa société ; l'entrée d'un écart, dont la société et la référence sont celles de sa commission ; le tout comme le disent « Commission du paiement en ligne » (« Arrondi et trop retenu », « Rapprochement de chaque nuit ») et « Administration de l'éditeur » (chaque commission montrée : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Point il81. Décision de l'éditeur : chaque commission s'affiche dans l'espace de l'éditeur ; exception d'isolation écrite ici (protocole n° 2, point de droit DROIT-e), mêmes colonnes que le nouveau fichier et administration-de-l-editeur.md. Écart au plan, voulu : onglet dans « Factures de PILIQI ». Les marques se séparent. Tour 1 : la note du virement d'un trop retenu, écriture de l'éditeur dans le contexte de la société (option a de QW30-1). Tour 2 : la note du virement n'écrit plus `commissions_mois` ; la lecture de la société d'une commission sans passage, par la fonction du compte connecté, s'ajoute aux lectures hors portée. Tour 3 : la fonction du compte connecté compare le paiement à la dernière confirmation du compte, jamais à la date de création de sa ligne, qu'une reconnexion reprend, et ne rend rien pour un compte « à confirmer » ; l'entrée d'un paiement illisible est nommée ; les renvois nomment la règle du rapprochement et « Administration de l'éditeur ». Tour 4 : la note du virement ferme aussi l'entrée de son trop retenu, par la seule fonction qui écrit une alerte de l'éditeur ; l'entrée d'un paiement illisible nomme ses commissions possibles, trouvées par la fonction de « Naissance » (« Administration de l'éditeur », l. 91) ; l'entrée d'un écart prend la société et la référence de sa commission, jamais par la fonction du compte connecté.

**Question** : QW30-1

### `.claude/rules/lois-a-relire-suite.md`

#### Fichier nouveau

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/**"
  - "database/**"
  - "tests/**"
  - "resources/**"
  - "routes/**"
  - "config/**"
---
```

Contenu :

> ## Lois à relire avant leur lot (suite)
>
> - Ce fichier suit `lois-a-relire.md`, dont la règle commune, les sources officielles, l'interdit des sources secondaires, les lots et le retrait d'un élément valent ici : chaque élément se relit au début du premier lot qui code la règle qu'il vise, sur la source qu'il nomme.
>
> ### Commission du paiement en ligne et cabinet gratuit (lot L83)
>
> - **W30-1** · Conditions de Stripe Connect et documentation de Stripe : frais de la plateforme sur un paiement direct (`application_fee_amount`), objet et notifications `application_fee` (événements du compte de la plateforme, reçus à son adresse à part, abonnée sans les comptes connectés), lecture d'une commission et de ses remboursements, sur le compte de la plateforme, même après la déconnexion du compte connecté, liste des événements du compte de la plateforme (`GET /v1/events`, filtre par type, trente jours gardés), paiement d'une commission lu sur le compte connecté, session d'un `payment_intent`, remboursement d'une commission et ses métadonnées, clés d'idempotence (réponse rejouée, durée de garde), expiration d'une session de paiement, montant minimal d'un paiement et commission toujours plus petite que lui, information de la société sur les frais de la plateforme ; un contrat et une documentation, non une loi, seule source pour Stripe, relus sur le site de Stripe dans leur version du jour du lot. Règles : `commission-paiement-en-ligne.md`, « Naissance », « Montant et retenue », « Arrondi et trop retenu », « Rapprochement de chaque nuit » et « Annonce » ; `administration-de-l-editeur.md`, « Compte Stripe de la plateforme ».
> - **W30-2** · CGI, art. 289, I, 3, troisième alinéa, relu avec le CIBS au lot qui le code, et BOI-TVA-DECLA-30-20-10-40, § 80 à 110 : facture récapitulative du mois, émise au plus tard à la fin du mois, facture complémentaire d'une commission trouvée après, et mois civil de l'exigibilité pris au calendrier de Paris, celui de l'éditeur, pour un paiement fait outre-mer un autre jour qu'à Paris. Règles : `commission-paiement-en-ligne.md`, « Naissance » et « Facture du mois ».
> - **W30-3** · CGI, ann. II, art. 242 nonies A, I, 8° et 11°, BOI-TVA-DECLA-30-20-20-10, § 300 à 330, et spécifications externes de la facturation électronique, paquet v3.3 publié sur impots.gouv.fr, annexe 7 « Règles de gestion » V2.0, règle BR-CO-17, ou les textes qui les reprennent : TVA de chaque taux de la facture des commissions, calculée sur le total HT de ce taux, et remise au niveau de la facture sur un taux, qui en baisse la base. Règles : `commission-paiement-en-ligne.md`, « Facture du mois » et « Arrondi et trop retenu ».
> - **W30-4** · CGI, art. 259, 1°, 269, 2, c, 283, 3, 294 et 296, relus avec le CIBS au lot qui les code, CIBS, art. L. 211-92, BOI-TVA-GEO-20-40 et BOI-TVA-CHAMP-20-10, remarque 3 : territoire, taux, mention et exigibilité de la TVA de la commission, et jour de l'exigibilité au calendrier de Paris ; CGI, art. 261 C, 1°, d, et l'article du CIBS qui le reprend, CJUE, C-607/14, Bookit, et C-5/17, DPAS : la commission, prestation technique, reste hors de l'exonération des opérations de paiement et taxable ; une ligne pour un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon : facture électronique ou e-reporting (voir `facture-electronique.md`). Règles : `commission-paiement-en-ligne.md`, « Naissance » et « TVA et territoire » ; `abonnements.md`, « TVA ».
> - **W30-5** · Plan comptable général, comptes `627`, `6278`, `6511`, `44566`, `4711`, `401` et `4091` : imputation de la commission par la société, date de l'écriture de la facture du mois, rattachement de la commission du dernier mois d'un exercice, cas sans TVA déductible, à vérifier par un expert-comptable (aussi dans l'onglet « À faire vérifier par un professionnel » du pilotage). Règles : `commission-paiement-en-ligne.md`, « Comptes de la société » ; `charges-et-tva.md`, « Frais bancaires » ; `comptabilite-cloture-banque-et-tresorerie.md`, « Compte d'attente ».
> - **W30-6** · Code de la consommation, L. 121-4, 19°, et L. 121-5 : le mot « gratuit » dit avec ce qui reste à payer. Règles : `commission-paiement-en-ligne.md`, « Annonce » ; `abonnements-formules.md`, « Un cabinet d'expertise comptable ».
> - **W30-7** · Code monétaire et financier, L. 314-1 et L. 521-2, et directive (UE) 2015/2366, art. 3 : PILIQI reste hors des services de paiement quand Stripe retient la commission sur le paiement fait au compte de la société et la verse au compte de la plateforme. Règle : `integrations-et-paiement-en-ligne.md`, « Hors des services de paiement ».
> - **W30-8** · Ordonnance n° 45-2138, art. 22 et 24 (honoraires exclusifs de toute rémunération indirecte d'un tiers), et décret n° 2012-432, art. 145, 146 et 155 à 157 (indépendance, conflit d'intérêts, devoirs envers le client), dans leur version d'aujourd'hui sur Légifrance ou, si Légifrance refuse, dans la base LEGI de la DILA : accès gratuit, sans condition ni contrepartie, offert par l'éditeur à tout cabinet d'expertise comptable, hors la commission de ses paiements en ligne, ni rémunération d'un tiers ni acte d'intermédiaire ; une question écrite au Conseil de l'Ordre des experts-comptables (conseil régional ou Conseil national), sans nommer l'éditeur ni le logiciel, est conseillée à l'éditeur. Règles : `abonnements-formules.md`, « Un cabinet d'expertise comptable » et « Les conditions générales ».

**Raison** : Point NEW-lois-a-relire-suite. lois-a-relire.md (389 caractères de marge) ne se partage pas en déplaçant des lignes (option a de Claude, appliquée) : ses entrées nouvelles vont ici, même clé `paths`, chaque entrée dans la forme de lois-a-relire.md, sans marque de décision, avec la règle qu'elle vise. Section nommée avec son lot (L83), où la commission se code. W30-8 n'a pas la mention « (source non officielle) » : ses textes ont été relus dans la base LEGI de la DILA, source officielle quand Légifrance refuse ; il cite les art. 145, 146 et 155 à 157 du décret (indépendance, conflit d'intérêts, devoirs envers le client), l'art. 24 de l'ordonnance étant le risque principal, et garde le conseil d'une question écrite à l'Ordre. À la fusion : W30-1 nomme aussi le montant minimal d'un paiement chez Stripe et la commission toujours plus petite que lui, jamais cherchés (critique du relevé, § 2.4), à relire sur la documentation de Stripe au lot. Tour 1 : W30-1 nomme aussi les lectures de Stripe de la clé de la commission, du trop retenu et de l'adresse de la plateforme ; W30-2 et W30-4 font relire le calendrier de Paris du mois de l'exigibilité ; W30-3 cite le paquet v3.3 des spécifications externes et son annexe 7 « Règles de gestion » V2.0, et la remise au niveau de la facture ; W30-4 ajoute l'exonération des opérations de paiement (CGI, art. 261 C, 1°, d ; arrêts Bookit et DPAS) et la place des lignes sans TVA (facture électronique ou e-reporting) ; W30-8 dit le cabinet gratuit hors la commission. Tour 2 : W30-1 nomme aussi les métadonnées d'un remboursement de commission, qui distinguent un remboursement de PILIQI d'un remboursement fait hors de PILIQI. Tour 3 : W30-1 fait relire aussi la liste des événements du compte de la plateforme (trente jours gardés, relu dans la documentation de Stripe : « List events, going back up to 30 days »), dont se sert le rapprochement, et la lecture d'une commission d'un compte déconnecté, dont se sert la relecture qui précède le passage d'un en-tête à « à traiter ».

### `.claude/rules/lois-a-relire.md`

#### Ligne 203

**Ce qui change**

- après « …lettre de mission ; et » : − « toute règle future de l'abonnement des cabinets. » ; + « la gratuité des cabinets (`abonnements-formules.md`, aussi W30-8 de `lois-a-relire-suite.md`). »

**Avant**

> - **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, dans sa version d'aujourd'hui sur Légifrance (lue seulement dans sa version en vigueur au 10/01/2022) ; code de déontologie des experts-comptables (décret n° 2012-432) après les décrets n° 2025-483 et n° 2025-506 ; code de la consommation, L. 616-1 : honoraires exclusifs de toute rémunération indirecte d'un tiers, honoraire lié à un résultat, médiateur de la consommation. Règles : `production-comptable-du-cabinet.md`, « Honoraires à facturer » ; `equipe-du-cabinet.md`, lettre de mission ; et toute règle future de l'abonnement des cabinets.

**Après**

> - **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, dans sa version d'aujourd'hui sur Légifrance (lue seulement dans sa version en vigueur au 10/01/2022) ; code de déontologie des experts-comptables (décret n° 2012-432) après les décrets n° 2025-483 et n° 2025-506 ; code de la consommation, L. 616-1 : honoraires exclusifs de toute rémunération indirecte d'un tiers, honoraire lié à un résultat, médiateur de la consommation. Règles : `production-comptable-du-cabinet.md`, « Honoraires à facturer » ; `equipe-du-cabinet.md`, lettre de mission ; et la gratuité des cabinets (`abonnements-formules.md`, aussi W30-8 de `lois-a-relire-suite.md`).

**Raison** : Point lr203. Décision de l'éditeur : l'abonnement des cabinets n'est plus « une règle future » : le cabinet a PILIQI gratuit. W28-1 vise désormais cette règle ; l'entrée nouvelle (W30-8) est dans lois-a-relire-suite.md. Ajout net sous 80 caractères (marge du fichier : 389) ; aucune autre ligne ne change.

### `.claude/rules/nouveau-piliqi.md`

#### Ligne 31

**Ce qui change**

- après « …Stripe de la société, Stripe » : − « seul) et L83 (forfait, » ; + « seul, ses sessions de paiement créées sans commission) et L83 (forfait, « Paiement par lien » compris, »
- après « …des documents déposés, paiement à » : − « l'année), » ; + « l'année, et toute la commission de chaque paiement en ligne : case d'acceptation, retenue, facture du mois et facture complémentaire, remboursement du trop retenu, rapprochement de chaque nuit, onglet « Commissions » de l'éditeur), »

**Avant**

> - Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan-de-construction.md`, partie 4, refaite une fois) range chaque section de chaque fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année), et ajoute les lots qui manquent, au moins : tables de totaux et vérification de chaque nuit ; comptabilité générale de la société (journaux, écritures générées, clôture, comptes annuels, FEC) ; factures répétées et bon de livraison ; déclinaisons par modèle et remise de fidélité ; rapprochement des achats et de la banque ; commandes aux fournisseurs ; barème kilométrique et notes de frais ; pages d'aide et « Écrire à l'éditeur » ; compteurs des listes ; hébergement chez Scaleway et test de restauration trimestriel (sans page de l'état du service) ; passage sous faketime aux changements d'heure et d'année ; réservation non honorée ; éco-contribution et copie privée ; garantie légale de conformité sur le ticket ; devis signé hors de l'établissement et rétractation ; registre des métaux précieux et fiche individuelle de police ; procédures à l'écran de l'éditeur. Ensuite, chaque lot suit le fichier de sa partie dans le plan par partie et, à son début, y vérifie les lois en vigueur ; « le plan » de `CLAUDE.md` et de `organisation-du-travail.md` est ce plan par partie (décision de Claude).

**Après**

> - Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan-de-construction.md`, partie 4, refaite une fois) range chaque section de chaque fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte Stripe de la société, Stripe seul, ses sessions de paiement créées sans commission) et L83 (forfait, « Paiement par lien » compris, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année, et toute la commission de chaque paiement en ligne : case d'acceptation, retenue, facture du mois et facture complémentaire, remboursement du trop retenu, rapprochement de chaque nuit, onglet « Commissions » de l'éditeur), et ajoute les lots qui manquent, au moins : tables de totaux et vérification de chaque nuit ; comptabilité générale de la société (journaux, écritures générées, clôture, comptes annuels, FEC) ; factures répétées et bon de livraison ; déclinaisons par modèle et remise de fidélité ; rapprochement des achats et de la banque ; commandes aux fournisseurs ; barème kilométrique et notes de frais ; pages d'aide et « Écrire à l'éditeur » ; compteurs des listes ; hébergement chez Scaleway et test de restauration trimestriel (sans page de l'état du service) ; passage sous faketime aux changements d'heure et d'année ; réservation non honorée ; éco-contribution et copie privée ; garantie légale de conformité sur le ticket ; devis signé hors de l'établissement et rétractation ; registre des métaux précieux et fiche individuelle de police ; procédures à l'écran de l'éditeur. Ensuite, chaque lot suit le fichier de sa partie dans le plan par partie et, à son début, y vérifie les lois en vigueur ; « le plan » de `CLAUDE.md` et de `organisation-du-travail.md` est ce plan par partie (décision de Claude).

**Raison** : Point np31 (critique du plan N1). « Paiement par lien » est au forfait (décision de l'éditeur) ; la commission va tout entière au lot du forfait (L83, étape 12), avec la facturation de PILIQI dont dépend sa facture du mois, et les sessions de L82 se créent sans elle (ordre des lots : décision de Claude, couverte par la marque « (décision de Claude) » de la ligne). Le trop retenu suit l'option a de QW30-1.

**Question** : QW30-1

#### Ligne 37

**Ce qui change**

- après « …forfait, les fonctions et leurs » : − « prix » ; + « prix, la commission de chaque paiement en ligne avec la bulle « i » de « Paiement par lien » (bulle qui dit la commission : décision de l'éditeur ; sur le site public : décision de Claude, option recommandée), »

**Avant**

> - Site public : il n'a ni droits ni rôles à montrer, seulement des textes, le forfait, les fonctions et leurs prix et la présentation du logiciel, fluide, simple, moderne et convaincante pour les sociétés.

**Après**

> - Site public : il n'a ni droits ni rôles à montrer, seulement des textes, le forfait, les fonctions et leurs prix, la commission de chaque paiement en ligne avec la bulle « i » de « Paiement par lien » (bulle qui dit la commission : décision de l'éditeur ; sur le site public : décision de Claude, option recommandée), et la présentation du logiciel, fluide, simple, moderne et convaincante pour les sociétés.

**Raison** : Point np37 (Q1 : le coût s'annonce sur la carte et la page publique, avec la bulle). La ligne, sans marque, est de l'éditeur. La bulle de « Paiement par lien » qui dit la commission est une décision de l'éditeur ; la montrer sur le site public est l'option a de Q1 : marques séparées, posées sur le seul membre ajouté.

#### Ligne ajoutée à la fin du fichier

**Après**

> - Écrans de la commission et du cabinet gratuit en attente d'image : l'onglet « Commissions » de l'éditeur et sa liste, la case d'acceptation de la commission à la connexion du compte Stripe, la bulle « i » de « Paiement par lien », la page « Paiement en ligne » de l'établissement avec sa commission, le PDF de la facture des commissions et de la facture complémentaire, la page « Abonnement » du cabinet (ligne sans prix, factures des commissions, place utilisée sans barre), la barre de la place au-delà de 100 %, l'alerte de la place pleine née d'un envoi du comptable, les phrases de la place sur la page « Abonnement » et sur la page de l'invitation d'un cabinet, la phrase du trop retenu de commission sur la page « Abonnement », les entrées du trop retenu, d'un remboursement fait hors de PILIQI, d'un remboursement de PILIQI qui dépasse le reste, d'une commission sans passage, d'un paiement illisible et d'un écart dans « À traiter » de l'éditeur, avec « Marquer traitée », et la note du virement ou de la part rendue hors de PILIQI par deux opérateurs : aucun ne se code avant son image acceptée par l'éditeur.

**Raison** : Point np-fin (protocole de rigueur n° 8, critique du plan N11). Les écrans nouveaux ou changés du lot 1 attendent leur image acceptée ; rappel du protocole, sans marque de décision. Ligne nouvelle ajoutée à la fin du fichier (aucune ligne ne s'ajoute au milieu). La phrase du trop retenu suit l'option a de QW30-1. À la fusion : la liste nomme aussi l'entrée du trop retenu dans « À traiter » de l'éditeur et la note de son virement par deux opérateurs, comme la règle « Écrans » de commission-paiement-en-ligne.md. Tour 2 : la liste suit la règle « Écrans » de commission-paiement-en-ligne.md (entrées d'un remboursement fait hors de PILIQI et d'une commission sans passage, part rendue hors de PILIQI). Tour 3 : la liste suit la règle « Écrans » de commission-paiement-en-ligne.md (entrées d'un paiement illisible et d'un écart, « Marquer traitée »). Tour 7 : la liste nomme aussi l'entrée d'un remboursement de PILIQI qui dépasse le reste (QW30-5), écran nouveau de « À traiter » de l'éditeur, que la règle « Écrans » de commission-paiement-en-ligne.md comprend désormais dans « les entrées de la commission dans « À traiter » ».

**Question** : QW30-1, QW30-5

### `.claude/rules/outillage.md`

#### Ligne 28

**Ce qui change**

- après « …un lien, par Stripe Connect, » : + « avec la commission de PILIQI que Stripe retient sur chaque paiement (décision de l'éditeur), par `application_fee_amount`, »
- après « …Connect, voir « Intégrations et » : + « paiement en ligne » et « Commission du »

**Avant**

>     - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du code ; leur état se lit ici : acceptés, SUPER PDP (plateforme agréée) et Stripe (paiement d'une facture par un lien, par Stripe Connect, voir « Intégrations et paiement en ligne » ; encaissement des abonnements de l'éditeur sur son propre compte Stripe, voir « Abonnements ») ; refusés, l'API publique, ses webhooks et OAuth 2.0 (PILIQI n'offre aucun OAuth ; il n'est que client de celui de Stripe pour connecter le compte d'une société), les connecteurs vers d'autres outils et la lecture automatique des pièces (OCR), qui restent hors de PILIQI, leurs écrans sortis de la maquette ; ouverts, la signature électronique eIDAS, l'agrégateur bancaire, la réception d'e-mails, les plateformes agréées autres que SUPER PDP, l'authentification unique (SSO), les outils de l'éditeur (Q25.7, ci-dessous) et la plateforme agréée des propres factures de l'éditeur (Q24.5) (voir « Abonnements ») ; un service ouvert reste hors de PILIQI, simulé seulement dans la maquette ; le site de chaque service accepté s'inscrit dans la règle des formulaires (`ecrans.md`) (décision de Claude, option recommandée) ; Stripe : la version d'API est fixée dans la configuration, `2026-09-30.endive` au moins, et relue sur docs.stripe.com au lot qui code le paiement en ligne ; Stripe est simulé dans la CI, qui ne l'appelle jamais (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>     - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du code ; leur état se lit ici : acceptés, SUPER PDP (plateforme agréée) et Stripe (paiement d'une facture par un lien, par Stripe Connect, avec la commission de PILIQI que Stripe retient sur chaque paiement (décision de l'éditeur), par `application_fee_amount`, voir « Intégrations et paiement en ligne » et « Commission du paiement en ligne » ; encaissement des abonnements de l'éditeur sur son propre compte Stripe, voir « Abonnements ») ; refusés, l'API publique, ses webhooks et OAuth 2.0 (PILIQI n'offre aucun OAuth ; il n'est que client de celui de Stripe pour connecter le compte d'une société), les connecteurs vers d'autres outils et la lecture automatique des pièces (OCR), qui restent hors de PILIQI, leurs écrans sortis de la maquette ; ouverts, la signature électronique eIDAS, l'agrégateur bancaire, la réception d'e-mails, les plateformes agréées autres que SUPER PDP, l'authentification unique (SSO), les outils de l'éditeur (Q25.7, ci-dessous) et la plateforme agréée des propres factures de l'éditeur (Q24.5) (voir « Abonnements ») ; un service ouvert reste hors de PILIQI, simulé seulement dans la maquette ; le site de chaque service accepté s'inscrit dans la règle des formulaires (`ecrans.md`) (décision de Claude, option recommandée) ; Stripe : la version d'API est fixée dans la configuration, `2026-09-30.endive` au moins, et relue sur docs.stripe.com au lot qui code le paiement en ligne ; Stripe est simulé dans la CI, qui ne l'appelle jamais (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point ou28. Le service Stripe accepté porte désormais la commission de la plateforme sur chaque paiement (décision de l'éditeur ; P1 accepté). La part des services de la ligne est marquée « (décision de Claude, option recommandée) » : la marque « (décision de l'éditeur) » se pose sur la commission pour que celle de Claude ne la couvre pas.

### `.claude/rules/paiements-et-avoirs.md`

#### Ligne 34

**Ce qui change**

- après « …à la société, jamais à » : − « l'éditeur » ; + « l'éditeur, Stripe en retenant seulement la commission de PILIQI (décision de l'éditeur ; voir « Commission du paiement en ligne ») »

**Avant**

>     - À distance, ou sur place en scannant le QR code du lien avec son téléphone, le client paie une facture émise par un lien, sur la page de Stripe, par carte bancaire seulement (Apple Pay et Google Pay compris), sur le compte Stripe de la société, ou celui que le propriétaire a branché pour l'établissement de la facture : l'argent va directement à la société, jamais à l'éditeur ; le lien ne propose que le restant dû et cesse quand la facture est soldée (le restant dû et la fin du lien : décision de Claude ; carte seule : décision de Claude, option recommandée) (décision de Claude, option recommandée).

**Après**

>     - À distance, ou sur place en scannant le QR code du lien avec son téléphone, le client paie une facture émise par un lien, sur la page de Stripe, par carte bancaire seulement (Apple Pay et Google Pay compris), sur le compte Stripe de la société, ou celui que le propriétaire a branché pour l'établissement de la facture : l'argent va directement à la société, jamais à l'éditeur, Stripe en retenant seulement la commission de PILIQI (décision de l'éditeur ; voir « Commission du paiement en ligne ») ; le lien ne propose que le restant dû et cesse quand la facture est soldée (le restant dû et la fin du lien : décision de Claude ; carte seule : décision de Claude, option recommandée) (décision de Claude, option recommandée).

**Raison** : Point pa34. Décision de l'éditeur (P1 à P8 acceptés) : Stripe retient la commission sur le paiement ; marquée à sa place, séparée des marques de Claude de la ligne.

#### Ligne 38

**Ce qui change**

- après « …pour l'établissement ; PILIQI ne » : − « prend rien sur les paiements. » ; + « prend, sur chaque paiement réussi par un lien, que sa commission (0,20 € HT, sauf forfait propre ; voir « Commission du paiement en ligne »), plus la TVA du territoire de l'établissement, que Stripe retient (décision de l'éditeur). »
- après « …les frais que retient le » : − « prestataire » ; + « prestataire, et la commission de PILIQI, »

**Avant**

>     - La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire a branché pour l'établissement ; PILIQI ne prend rien sur les paiements. Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire sont une charge de la société, jamais déduits du paiement (décision de Claude, option recommandée).

**Après**

>     - La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire a branché pour l'établissement ; PILIQI ne prend, sur chaque paiement réussi par un lien, que sa commission (0,20 € HT, sauf forfait propre ; voir « Commission du paiement en ligne »), plus la TVA du territoire de l'établissement, que Stripe retient (décision de l'éditeur). Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire, et la commission de PILIQI, sont une charge de la société, jamais déduits du paiement (décision de Claude, option recommandée).

**Raison** : Point pa38. Décision de l'éditeur (P1 à P8 acceptés) : commission de 0,20 € HT par paiement, retenue par Stripe ; « PILIQI ne prend rien » devient faux. La part de l'éditeur porte sa marque, à sa place ; la commission est une charge de la société, jamais déduite du paiement (sous la marque de Claude de la ligne). Tour 1 : « sauf forfait propre », un forfait propre pouvant fixer une autre commission, 0 € compris.

#### Ligne 40

**Ce qui change**

- après « …et paiement en ligne » » : + « ; la commission de PILIQI sur chaque paiement : voir « Commission du paiement en ligne » »

**Avant**

>     - Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne » (décision de Claude, option recommandée).

**Après**

>     - Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne » ; la commission de PILIQI sur chaque paiement : voir « Commission du paiement en ligne » (décision de Claude, option recommandée).

**Raison** : Point pa40. Renvoi seul vers le fichier de la commission ; marque existante gardée.

### `.claude/rules/place-des-documents.md`

#### Ligne 13

**Ce qui change**

- après « …déposent les comptes de la » : − « société » ; + « société, son cabinet lié et son expert-comptable déclaré, »
- après « …pièces, échanges avec l'expert-comptable déclaré) » : − « (décision » ; + « ; les pièces jointes que ses comptes mettent dans un fil, un message, une demande ou une question du dossier de son cabinet, « Paie » compris, rangées chez le cabinet mais comptées chez elle par leur ligne d'envoi, qu'elle garde dix ans (voir « Conservation et effacements » ; ci-dessous, « Cabinet d'expertise comptable ») ; ce que dépose chez la société son cabinet lié, par le lien actif (pièce d'une charge ou d'une note de frais, fichier d'un livrable qu'il dépose lui-même et qu'une tâche de PILIQI copie chez elle, jamais un document fait par PILIQI), ou son expert-comptable déclaré, compté et jamais refusé (ci-dessous, « Le contrôle se fait »), hors les natures qui ne comptent jamais, même déposées par eux (ci-dessous, « Ne comptent jamais ») (dépôts du cabinet lié comptés et jamais refusés : décision de l'éditeur ; pièces jointes de la société dans les échanges de son cabinet : décision de Claude, option recommandée, QW30-2 ; le reste : décision »

**Avant**

>   - Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) (décision de Claude, option recommandée).

**Après**

>   - Comptent, seuls, les fichiers que déposent les comptes de la société, son cabinet lié et son expert-comptable déclaré, et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) ; les pièces jointes que ses comptes mettent dans un fil, un message, une demande ou une question du dossier de son cabinet, « Paie » compris, rangées chez le cabinet mais comptées chez elle par leur ligne d'envoi, qu'elle garde dix ans (voir « Conservation et effacements » ; ci-dessous, « Cabinet d'expertise comptable ») ; ce que dépose chez la société son cabinet lié, par le lien actif (pièce d'une charge ou d'une note de frais, fichier d'un livrable qu'il dépose lui-même et qu'une tâche de PILIQI copie chez elle, jamais un document fait par PILIQI), ou son expert-comptable déclaré, compté et jamais refusé (ci-dessous, « Le contrôle se fait »), hors les natures qui ne comptent jamais, même déposées par eux (ci-dessous, « Ne comptent jamais ») (dépôts du cabinet lié comptés et jamais refusés : décision de l'éditeur ; pièces jointes de la société dans les échanges de son cabinet : décision de Claude, option recommandée, QW30-2 ; le reste : décision de Claude, option recommandée).

**Raison** : Point pd13 (critique du plan B4, N9). Ce que le cabinet lié dépose chez un client compte dans la place de ce client et ne s'y refuse jamais (décision de l'éditeur) ; l'expert-comptable déclaré suit la même règle, et les natures qui ne comptent jamais ne comptent pas non plus déposées par eux (K8) (décisions de Claude, options recommandées). Les chemins de dépôt du cabinet sont nommés. Marques séparées. Tour 1 : les pièces jointes que la société met dans les échanges du dossier de son cabinet comptent dans sa place et s'y refusent place pleine, même rangées chez le cabinet (QW30-2, option a) : sinon la société déposerait sans limite par ces échanges, alors que ses propres dépôts se refusent place pleine ; elles se comptent par leur ligne d'envoi, ligne de la société, pour que la place se recompte sans rien lire chez le cabinet. Tour 2 : la pièce jointe d'un échange « Paie » compte comme toute pièce jointe d'un échange, ce qui compte se fixant à la réception d'après le geste (l. 15), jamais d'après une marque « Paie » posée ensuite, et « Concerne la paie » ne devant pas ouvrir un dépôt sans limite (QW30-2, option a) ; la ligne d'envoi se garde dix ans après son écriture, puis s'efface par la fonction unique des effacements, au lieu de « autant qu'elles ».

**Question** : QW30-2

#### Ligne 14

**Ce qui change**

- après « …la place de la société, » : + « même déposés par son cabinet lié ou son expert-comptable déclaré, »
- après « …jamais sur le formulaire ; » : − « ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet (ci-dessous, « Cabinet d'expertise comptable ») ; »
- après « …une écriture, déclarations et accusés, » : − « paie, » ; + « pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), »

**Avant**

>   - Ne comptent jamais dans la place de la société, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet (ci-dessous, « Cabinet d'expertise comptable ») ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée).

**Après**

>   - Ne comptent jamais dans la place de la société, même déposés par son cabinet lié ou son expert-comptable déclaré, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), décisions des associés) (décision de Claude, option recommandée).

**Raison** : Point pd14 (K8, critique du plan N9). Les dépôts du cabinet lié et de l'expert-comptable déclaré sortent de la liste (ils comptent désormais : pd13, décision de l'éditeur) ; toutes les autres natures restent et ne comptent pas non plus quand eux les déposent (déclarations et accusés, paie, décisions des associés…), ce que dit le début de la ligne. La marque « (décision de Claude, option recommandée) » couvre ce qui reste. Tour 1 : la pièce jointe que la société met dans un échange du dossier de son cabinet sort aussi de la liste : elle compte désormais chez la société (pd13, QW30-2, option a). Tour 2 : « paie » nomme les pièces de paie (bulletins, journal de paie, DSN et son compte rendu, comme « Conservation et effacements »), jamais la pièce jointe d'un échange « Paie », qui compte (l. 13, QW30-2, option a). Tour 3 : la ligne commence par « même déposés par son cabinet lié » ; l'exception ne vise donc que la pièce jointe qu'un compte de la société met dans un échange « Paie », jamais celle du cabinet, qui compte dans la place du cabinet (l. 25).

**Question** : QW30-2

#### Ligne 16

**Ce qui change**

- après « …elle la dépasse, tout l'envoi » : + « d'un compte de la société »
- après « …la place comprise passant ; » : + « un envoi du cabinet lié ou de l'expert-comptable déclaré ne se refuse jamais : ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, même au-delà de la place comprise, la fonction de la base notant chaque seuil atteint, et, une fois la place pleine, seuls les envois des comptes de la société se refusent, les limites de chaque envoi (10 Mo par fichier, dix fichiers par envoi : voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») valant pour le comptable comme pour la société, sans autre limite (QW30-4) ; »
- après « …deux fois (refus de tout » : − « l'envoi » ; + « l'envoi, envoi de l'expert-comptable déclaré jamais refusé, limites de l'envoi du comptable »
- après « …: décision de Claude, option » : − « recommandée). » ; + « recommandée ; envoi du cabinet lié jamais refusé : décision de l'éditeur). »

**Avant**

>   - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux », « `place_documents` (table de la société ») se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que tout geste qui change la place (effacement d'un fichier, fin de « Stockage », vérification de chaque nuit), puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; le refus s'enregistre sous le jeton de l'envoi comme toute réponse (voir « Demandes répétées »), et l'écran qui le montre donne un jeton neuf : l'envoi refait, après l'ajout de « Stockage » ou un effacement, est une demande neuve ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus ; les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; un envoi rejoué sous son jeton ne compte jamais deux fois (refus de tout l'envoi : décision de Claude, option recommandée).

**Après**

>   - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux », « `place_documents` (table de la société ») se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que tout geste qui change la place (effacement d'un fichier, fin de « Stockage », vérification de chaque nuit), puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi d'un compte de la société se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; le refus s'enregistre sous le jeton de l'envoi comme toute réponse (voir « Demandes répétées »), et l'écran qui le montre donne un jeton neuf : l'envoi refait, après l'ajout de « Stockage » ou un effacement, est une demande neuve ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; un envoi du cabinet lié ou de l'expert-comptable déclaré ne se refuse jamais : ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, même au-delà de la place comprise, la fonction de la base notant chaque seuil atteint, et, une fois la place pleine, seuls les envois des comptes de la société se refusent, les limites de chaque envoi (10 Mo par fichier, dix fichiers par envoi : voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») valant pour le comptable comme pour la société, sans autre limite (QW30-4) ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus ; les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; un envoi rejoué sous son jeton ne compte jamais deux fois (refus de tout l'envoi, envoi de l'expert-comptable déclaré jamais refusé, limites de l'envoi du comptable : décision de Claude, option recommandée ; envoi du cabinet lié jamais refusé : décision de l'éditeur).

**Raison** : Point pd16 (critique du plan B3, N9). Un dépôt du cabinet lié ne se refuse jamais, même place pleine ou dépassée, et seuls les dépôts de la société se refusent (décision de l'éditeur) ; l'expert-comptable déclaré suit la même règle (décision de Claude, option recommandée). Le refus de tout l'envoi vise désormais un envoi d'un compte de la société, pour que « aucune ligne de fichier ne s'écrit » ne décrive jamais un envoi du comptable ; l'exception se place après l'envoi accepté. La fonction note chaque seuil (alertes : pd21). Tour 1 : un cabinet peut remplir la place d'un client, dont les dépôts se refusent ensuite ; sans toucher à la décision de l'éditeur (jamais refusé) ni inventer un seuil, la ligne rappelle que les limites de chaque envoi valent pour le comptable, et le point est soumis à l'éditeur (QW30-4, option a).

**Question** : QW30-4

#### Ligne 17

**Ce qui change**

- après « …; ou au départ ; » : + « et dans celle qui efface, dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sans rien lire chez le cabinet, la ligne d'envoi gardée d'une pièce jointe qu'un compte de la société a mise dans un échange du dossier de son cabinet, seule à la compter (voir « Conservation et effacements ») ; »
- après « …pas (décision de Claude, option » : − « recommandée). » ; + « recommandée ; ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée, QW30-2). »

**Avant**

>   - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles, comme doublon (même empreinte de l'original, voir « Achats et stock ») ou sans réponse de l'antivirus ; d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé ; accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements ») ; d'un exercice effacé au bout des dix ans ; ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée).

**Après**

>   - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles, comme doublon (même empreinte de l'original, voir « Achats et stock ») ou sans réponse de l'antivirus ; d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé ; accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements ») ; d'un exercice effacé au bout des dix ans ; ou au départ ; et dans celle qui efface, dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sans rien lire chez le cabinet, la ligne d'envoi gardée d'une pièce jointe qu'un compte de la société a mise dans un échange du dossier de son cabinet, seule à la compter (voir « Conservation et effacements ») ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée ; ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée, QW30-2).

**Raison** : Point pd17, ajouté au tour 2. La liste fermée des baisses de la place nomme l'effacement de la ligne d'envoi gardée d'une pièce jointe que la société met dans un échange du dossier de son cabinet (l. 13) : dix ans après son écriture, par la fonction unique des effacements (`donnees-personnelles.md`), dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet, comme le dit « Conservation et effacements » (l. 41) (QW30-2, option a, appliquée en attendant la réponse). La marque de la ligne reste ; la part nouvelle porte la sienne, avec QW30-2.

**Question** : QW30-2

#### Ligne 21

**Ce qui change**

- après « …place, sans « Stockage » » : − « (décision » ; + « (dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision »
- après « …premier envoi refusé faute de » : − « place, » ; + « place ou au premier envoi du cabinet lié ou de l'expert-comptable déclaré qui porte la place utilisée à la place comprise ou au-delà, »
- après « …sur [1 Go] compris. Au-delà, » : − « les » ; + « vos »
- après « …électroniques reçues continuent sans limite. » : − « » » ; + « », ou, quand elle naît d'un envoi du comptable, « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; l'alerte part dans le contexte de la société, jamais au cabinet lié ni à l'expert-comptable déclaré »

**Avant**

> - Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change les fonctions et les options. », à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est ajouté ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée, dans la même transaction : celui de 80 % part s'il est atteint, celui de la place pleine part, avec son message de fin de « Stockage » (ci-dessous, « Place au-delà de la place comprise »), si la place utilisée atteint la place comprise ; l'entrée de l'« À faire » s'arrête quand son fait cesse.

**Après**

> - Alertes de la place, sans « Stockage » (dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place ou au premier envoi du cabinet lié ou de l'expert-comptable déclaré qui porte la place utilisée à la place comprise ou au-delà, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change les fonctions et les options. », à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. », ou, quand elle naît d'un envoi du comptable, « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; l'alerte part dans le contexte de la société, jamais au cabinet lié ni à l'expert-comptable déclaré ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est ajouté ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée, dans la même transaction : celui de 80 % part s'il est atteint, celui de la place pleine part, avec son message de fin de « Stockage » (ci-dessous, « Place au-delà de la place comprise »), si la place utilisée atteint la place comprise ; l'entrée de l'« À faire » s'arrête quand son fait cesse.

**Raison** : Point pd21 (PO12, option a ; critique du plan B2, B3). Les alertes de la place du client comptent aussi les dépôts de son comptable (décision de l'éditeur) : le seuil de la place pleine part aussi quand un envoi du comptable, jamais refusé, porte la place à la place comprise ou au-delà, avec un texte propre, aucun envoi n'ayant été refusé ; le texte de 80 % dit « vos nouveaux dépôts », ceux du comptable continuant. Tour 2 : la marque se partage : « dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision de Claude, option recommandée » ; l'expert-comptable déclaré et les textes des alertes restent des décisions de Claude.

#### Ligne 22

**Ce qui change**

- après « …80 % et pleine ; » : + « au-delà de la place comprise, elle reste pleine, avec « [1,2 Go] utilisés sur [1 Go] compris » et « 0 Mo restant », jamais un nombre négatif ; »
- après « …comme le livre de police. » : + « » ; quand la société a un cabinet lié ou un expert-comptable déclaré : « Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés. » ; la page de l'invitation d'un cabinet (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») dit de même « Les documents que [Cabinet] déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. »

**Avant**

> - Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre, chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi (ci-dessus, « Refus faute de place ») ; chaque écran attend son image acceptée (voir « Écrans »).

**Après**

> - Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre, chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; au-delà de la place comprise, elle reste pleine, avec « [1,2 Go] utilisés sur [1 Go] compris » et « 0 Mo restant », jamais un nombre négatif ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; quand la société a un cabinet lié ou un expert-comptable déclaré : « Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés. » ; la page de l'invitation d'un cabinet (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») dit de même « Les documents que [Cabinet] déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi (ci-dessus, « Refus faute de place ») ; chaque écran attend son image acceptée (voir « Écrans »).

**Raison** : Point pd22 (PO12, option a ; critique du plan N3, N15). Place au-delà de 100 % (dépôts du comptable jamais refusés : décision de l'éditeur) : barre pleine, jamais un reste négatif ; le client est prévenu, sur la page « Abonnement » et sur la page de l'invitation, que les dépôts de son comptable comptent dans sa place (écrit ici, cabinets.md n'ayant que 537 caractères de marge). La marque de début de ligne, « (décision de Claude, option recommandée) », couvre ces textes. Tour 1 : la phrase du trop retenu de commission n'est pas écrite ici : « Arrondi et trop retenu » du nouveau fichier la porte seul, et nouveau-piliqi.md la nomme parmi les écrans en attente.

#### Ligne 23

**Ce qui change**

- après « …retrait de « Stockage » » : − « (décision » ; + « (envoi du cabinet lié jamais refusé : décision de l'éditeur ; le reste : décision »
- après « …plus l'envoi dépasse la place » : − « comprise » ; + « comprise, hors un envoi du cabinet lié ou de l'expert-comptable déclaré, compté et jamais refusé »
- après « …et, en pratique, les dépôts » : + « de la société »
- après « …», rien ne s'efface, mais » : − « aucun nouveau document ne se déposera » ; + « vos nouveaux dépôts seront refusés »
- après « …compris. Sans « Stockage », » : − « les » ; + « vos »
- après « …pour [1 Go] compris ; » : − « les » ; + « vos »

**Avant**

> - Place au-delà de la place comprise après le retrait de « Stockage » (décision de Claude, option recommandée) : le retrait n'efface rien, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit dès que la place utilisée atteint 80 % de la place comprise, à la place comprise ou au-delà : « Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. », et entre 80 % et la place comprise : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », les nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. ».

**Après**

> - Place au-delà de la place comprise après le retrait de « Stockage » (envoi du cabinet lié jamais refusé : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le retrait n'efface rien, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise, hors un envoi du cabinet lié ou de l'expert-comptable déclaré, compté et jamais refusé ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts de la société restent refusés ; la confirmation du retrait le dit dès que la place utilisée atteint 80 % de la place comprise, à la place comprise ou au-delà : « Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront refusés à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. », et entre 80 % et la place comprise : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; vos nouveaux dépôts sont refusés. Rien ne s'efface. ».

**Raison** : Point pd23 (critique du plan B2, N9). Après le retrait de « Stockage », un envoi du cabinet lié reste compté et jamais refusé (décision de l'éditeur), comme celui de l'expert-comptable déclaré (décision de Claude, option recommandée) : seuls les dépôts de la société restent refusés, et les trois messages disent « vos nouveaux dépôts », le comptable pouvant continuer. Marques séparées au début de la ligne.

#### Ligne 25

**Ce qui change**

- après « …- Cabinet d'expertise » : − « comptable, dont l'abonnement est à part (décision » ; + « comptable (place sans limite, aucune alerte, dépôts chez un client comptés chez lui sans refus : décision de l'éditeur ; pièces jointes de ses clients comptées chez eux : décision de Claude, option recommandée, QW30-2 ; le reste : décision »
- après « …pièces jointes de ses échanges, » : − « celles que ses clients y mettent comprises, » ; + « jamais celles qu'y mettent ses clients, qui comptent dans leur place (ci-dessus, « Comptent, seuls »), »
- après « …dépose dans ses dossiers ; » : − « tant que son abonnement ne fixe pas sa place comprise, » ; + « sa place n'a pas de limite : »
- après « …range chez le client et » : − « ne compte dans aucune place » ; + « compte dans la place de ce client, sans jamais s'y refuser (ci-dessus, « Comptent, seuls »), hors les natures qui ne comptent jamais »

**Avant**

> - Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).

**Après**

> - Cabinet d'expertise comptable (place sans limite, aucune alerte, dépôts chez un client comptés chez lui sans refus : décision de l'éditeur ; pièces jointes de ses clients comptées chez eux : décision de Claude, option recommandée, QW30-2 ; le reste : décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, jamais celles qu'y mettent ses clients, qui comptent dans leur place (ci-dessus, « Comptent, seuls »), et les fichiers que son équipe dépose dans ses dossiers ; sa place n'a pas de limite : aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et compte dans la place de ce client, sans jamais s'y refuser (ci-dessus, « Comptent, seuls »), hors les natures qui ne comptent jamais (ci-dessus, « Ne comptent jamais »).

**Raison** : Point pd25 (critique du plan N7, N9, B6). Le cabinet a sa place sans limite, sans alerte (décision de l'éditeur) ; ce qu'il dépose chez un client compte chez ce client, sans refus (décision de l'éditeur), hors les natures qui ne comptent jamais (K8). Seuls trois passages et la marque changent : la liste de ce qui compte dans sa place, « aucune alerte » et « « [x] utilisés », sans barre » restent (décision de Claude, option recommandée). Tour 1 : les pièces jointes que ses clients mettent dans ses échanges sortent de la place du cabinet et comptent dans celle du client (QW30-2, option a) ; leur marque se sépare.

**Question** : QW30-2

#### Ligne 26

**Ce qui change**

- après « …un envoi permis et un » : − « refusé » ; + « refusé, par un compte de la société, »
- après « …d'une charge enregistrée avec l'autoliquidation, » : − « dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place) » ; + « déclaration, pièce de paie et décision des associés déposées chez la société par le cabinet lié) »
- après « …; la pièce jointe d'un » : − « client dans un fil du cabinet, » ; + « compte de la société dans un fil, un message, une demande ou une question du dossier de son cabinet, comptée chez la société par sa ligne d'envoi, jamais dans la place du cabinet, refusée place pleine avec son message, sans rien écrire chez le cabinet, et comptée dans la somme de la nuit sans rien lire chez le cabinet, sa ligne d'envoi gardée au-delà des 30 jours, puis effacée dix ans après son écriture, sa place rendue, sans rien lire chez le cabinet ; la pièce jointe du propriétaire dans un échange « Paie », comptée et refusée place pleine comme toute pièce jointe, et un échange passé en « Paie » après l'envoi, sa place inchangée ; la pièce jointe du cabinet dans un échange « Paie » (un bulletin), »
- après « …refus, sans alerte et sans » : − « barre, tant que son abonnement ne fixe pas sa place comprise » ; + « barre ; un envoi du cabinet lié (pièce d'une charge par le lien actif, livrable copié par la tâche) et un de l'expert-comptable déclaré, comptés chez la société et acceptés à place pleine, puis un dépôt de la société refusé ; les limites de chaque envoi, pour le comptable comme pour la société, place libre ou pleine : un fichier de 10 Mo accepté et un d'un octet de plus refusé, dix fichiers acceptés et onze refusés ; la place de la société au-delà de 100 %, sa barre pleine et « 0 Mo restant » ; le seuil de 80 % et celui de la place pleine notés par un envoi du comptable, avec le texte propre de l'alerte, partie dans le contexte de la société, jamais au cabinet ; après le retrait de « Stockage », un envoi du comptable accepté, un dépôt de la société refusé et les messages qui disent « vos nouveaux dépôts » ; la ligne de la société cliente verrouillée et changée, celle du cabinet jamais ; un envoi du cabinet sans lien, après la fin du lien, d'un cabinet qui n'est plus actif ou vers un autre client que celui du lien, refusé sans rien écrire ; la place, son pourcentage et ses seuils jamais rendus au cabinet, la lecture de `place_documents` refusée dans le contexte que pose un geste du cabinet, `app:verifier-isolation` sur ces cas ; un envoi du cabinet et un dépôt de la société simultanés qui ne tiennent pas ensemble, l'envoi du cabinet toujours accepté, le dépôt de la société accepté ou refusé selon l'ordre de leurs verrous, sans interblocage ni écart (groupe `concurrence`) »
- après « …l'alerte de l'« À faire » : − « ». » ; + « », la phrase du comptable de la page « Abonnement » et celle de la page de l'invitation d'un cabinet. »

**Avant**

> - Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police et bon de rachat, assurance, avoir sur une charge validée, pièce de « Corriger », pièce d'une charge enregistrée avec l'autoliquidation, dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place) ; les copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») jamais comptées, seul l'original comptant, à la taille mesurée par le serveur, jamais celle qu'annonce le navigateur ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne de fichier ni objet gardé, avec sa ligne d'audit et son seuil gardés ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté, un dépôt pendant la vérification de la nuit et un dépôt en même temps qu'un effacement, sans interblocage ni écart, un fichier accepté pendant la vérification de la nuit compté une seule fois (groupe `concurrence`) ; un fichier refusé par ses contrôles, comme doublon ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend, un document supprimé pendant le contrôle de son fichier et un formulaire abandonné, place rendue au bout des 30 jours, objet effacé et aucun écart la nuit, un exercice effacé au bout des dix ans qui la baisse ; un objet du compartiment sans verrou resté sans ligne, effacé par la tâche de la nuit, une société à la fois ; un jeton rejoué qui ne compte pas deux fois, et l'envoi refait sous un jeton neuf après l'ajout de « Stockage », accepté ; « Stockage » ajouté (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé), retiré en paiement à l'année (fin à la fin de l'année payée), retrait annulé, choisi avant la validation (place comprise jusqu'à la validation) ; chaque seuil une seule fois, réarmé sous 80 %, réévalué à la fin de « Stockage » entre 80 % et 100 % et au-delà, et après une correction de la nuit ; chaque message selon l'écran et le compte : dans un établissement, le propriétaire, l'administrateur qui a accès à tous les établissements et le vendeur chacun son texte, aucun chiffre pour personne, aucun mot sur la place pour le vendeur, les chiffres dans l'espace de la société pour le propriétaire et cet administrateur seuls ; un fichier effacé sur une place déjà à zéro qui s'efface quand même ; un refus dans l'espace de la société après le retrait de « Stockage » au-delà de la place comprise, qui dit « Il reste 0 Mo », jamais un nombre négatif, et un envoi refusé qui dépasse de peu la place restante, sa taille écrite au dixième du dessus et toujours plus grande que la place restante écrite (« Il reste 5 Mo ; cet envoi pèse 5,1 Mo. ») ; les messages du retrait et de la fin de « Stockage » à la place comprise exactement, à 1,05 Go et au-delà, qui disent « pour [1 Go] compris » ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement, la lecture de `place_documents` refusée dans le contexte d'un établissement, `app:verifier-isolation` sur `place_documents` ; la ligne née avec la société, gardée à zéro quand la société est effacée et sautée par la nuit ; un établissement fermé ou cédé dont les fichiers restent dans la somme de la nuit ; la pièce jointe d'un client dans un fil du cabinet, jamais comptée chez le client, comptée dans la place du cabinet ; un cabinet d'expertise comptable au-delà de 1 Go dont chaque envoi est accepté, sans refus, sans alerte et sans barre, tant que son abonnement ne fixe pas sa place comprise ; la vérification de chaque nuit qui corrige un écart sous verrou ; la somme de l'éditeur cachée sous 10 sociétés ; en navigateur, chaque geste : envoi refusé et son message, « Ajouter « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire ».

**Après**

> - Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé, par un compte de la société, de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police et bon de rachat, assurance, avoir sur une charge validée, pièce de « Corriger », pièce d'une charge enregistrée avec l'autoliquidation, déclaration, pièce de paie et décision des associés déposées chez la société par le cabinet lié) ; les copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») jamais comptées, seul l'original comptant, à la taille mesurée par le serveur, jamais celle qu'annonce le navigateur ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne de fichier ni objet gardé, avec sa ligne d'audit et son seuil gardés ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté, un dépôt pendant la vérification de la nuit et un dépôt en même temps qu'un effacement, sans interblocage ni écart, un fichier accepté pendant la vérification de la nuit compté une seule fois (groupe `concurrence`) ; un fichier refusé par ses contrôles, comme doublon ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend, un document supprimé pendant le contrôle de son fichier et un formulaire abandonné, place rendue au bout des 30 jours, objet effacé et aucun écart la nuit, un exercice effacé au bout des dix ans qui la baisse ; un objet du compartiment sans verrou resté sans ligne, effacé par la tâche de la nuit, une société à la fois ; un jeton rejoué qui ne compte pas deux fois, et l'envoi refait sous un jeton neuf après l'ajout de « Stockage », accepté ; « Stockage » ajouté (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé), retiré en paiement à l'année (fin à la fin de l'année payée), retrait annulé, choisi avant la validation (place comprise jusqu'à la validation) ; chaque seuil une seule fois, réarmé sous 80 %, réévalué à la fin de « Stockage » entre 80 % et 100 % et au-delà, et après une correction de la nuit ; chaque message selon l'écran et le compte : dans un établissement, le propriétaire, l'administrateur qui a accès à tous les établissements et le vendeur chacun son texte, aucun chiffre pour personne, aucun mot sur la place pour le vendeur, les chiffres dans l'espace de la société pour le propriétaire et cet administrateur seuls ; un fichier effacé sur une place déjà à zéro qui s'efface quand même ; un refus dans l'espace de la société après le retrait de « Stockage » au-delà de la place comprise, qui dit « Il reste 0 Mo », jamais un nombre négatif, et un envoi refusé qui dépasse de peu la place restante, sa taille écrite au dixième du dessus et toujours plus grande que la place restante écrite (« Il reste 5 Mo ; cet envoi pèse 5,1 Mo. ») ; les messages du retrait et de la fin de « Stockage » à la place comprise exactement, à 1,05 Go et au-delà, qui disent « pour [1 Go] compris » ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement, la lecture de `place_documents` refusée dans le contexte d'un établissement, `app:verifier-isolation` sur `place_documents` ; la ligne née avec la société, gardée à zéro quand la société est effacée et sautée par la nuit ; un établissement fermé ou cédé dont les fichiers restent dans la somme de la nuit ; la pièce jointe d'un compte de la société dans un fil, un message, une demande ou une question du dossier de son cabinet, comptée chez la société par sa ligne d'envoi, jamais dans la place du cabinet, refusée place pleine avec son message, sans rien écrire chez le cabinet, et comptée dans la somme de la nuit sans rien lire chez le cabinet, sa ligne d'envoi gardée au-delà des 30 jours, puis effacée dix ans après son écriture, sa place rendue, sans rien lire chez le cabinet ; la pièce jointe du propriétaire dans un échange « Paie », comptée et refusée place pleine comme toute pièce jointe, et un échange passé en « Paie » après l'envoi, sa place inchangée ; la pièce jointe du cabinet dans un échange « Paie » (un bulletin), jamais comptée chez le client, comptée dans la place du cabinet ; un cabinet d'expertise comptable au-delà de 1 Go dont chaque envoi est accepté, sans refus, sans alerte et sans barre ; un envoi du cabinet lié (pièce d'une charge par le lien actif, livrable copié par la tâche) et un de l'expert-comptable déclaré, comptés chez la société et acceptés à place pleine, puis un dépôt de la société refusé ; les limites de chaque envoi, pour le comptable comme pour la société, place libre ou pleine : un fichier de 10 Mo accepté et un d'un octet de plus refusé, dix fichiers acceptés et onze refusés ; la place de la société au-delà de 100 %, sa barre pleine et « 0 Mo restant » ; le seuil de 80 % et celui de la place pleine notés par un envoi du comptable, avec le texte propre de l'alerte, partie dans le contexte de la société, jamais au cabinet ; après le retrait de « Stockage », un envoi du comptable accepté, un dépôt de la société refusé et les messages qui disent « vos nouveaux dépôts » ; la ligne de la société cliente verrouillée et changée, celle du cabinet jamais ; un envoi du cabinet sans lien, après la fin du lien, d'un cabinet qui n'est plus actif ou vers un autre client que celui du lien, refusé sans rien écrire ; la place, son pourcentage et ses seuils jamais rendus au cabinet, la lecture de `place_documents` refusée dans le contexte que pose un geste du cabinet, `app:verifier-isolation` sur ces cas ; un envoi du cabinet et un dépôt de la société simultanés qui ne tiennent pas ensemble, l'envoi du cabinet toujours accepté, le dépôt de la société accepté ou refusé selon l'ordre de leurs verrous, sans interblocage ni écart (groupe `concurrence`) ; la vérification de chaque nuit qui corrige un écart sous verrou ; la somme de l'éditeur cachée sous 10 sociétés ; en navigateur, chaque geste : envoi refusé et son message, « Ajouter « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire », la phrase du comptable de la page « Abonnement » et celle de la page de l'invitation d'un cabinet.

**Raison** : Point pd26 (protocole n° 3 ; K8 ; critique du plan B1, B4). Le premier test, « un envoi permis et un refusé de chaque sorte qui compte », vise désormais un envoi d'un compte de la société, celui du comptable n'étant jamais refusé. Les deux tests contraires tombent : le dépôt du comptable « sans un mot sur la place » et le cabinet « tant que son abonnement ne fixe pas sa place comprise ». Les tests des dépôts du comptable s'ajoutent : comptés, jamais refusés, place au-delà de 100 %, seuils et alerte, retrait de « Stockage », isolation (lien actif, cabinet actif, autre client, rien de la place rendu, ligne du cabinet jamais changée) et concurrence. En concurrence, l'ordre des verrous décide du seul dépôt de la société : si le sien passe d'abord, les deux sont acceptés. Marque de début de ligne inchangée. Tour 1 : le test de la pièce jointe d'un client dans un échange de son cabinet s'inverse (QW30-2, option a) : comptée chez la société, refusée place pleine, jamais dans la place du cabinet. Tour 2 : s'ajoutent les tests de la ligne d'envoi gardée d'une pièce jointe d'un échange du cabinet (au-delà des 30 jours, puis effacée dix ans après son écriture, place rendue, rien lu chez le cabinet), de la pièce jointe d'un échange « Paie » et de l'échange passé en « Paie » après l'envoi, et des limites de chaque envoi du comptable comme de la société, de part et d'autre (QW30-2, QW30-4). Tour 3 : s'ajoute le test de la pièce jointe du cabinet dans un échange « Paie », jamais comptée chez le client (l. 14 et 25).

**Question** : QW30-2, QW30-4

### `.claude/rules/societe-et-etablissements.md`

#### Ligne 54

**Ce qui change**

- après « …société « Entreprise » ; » : − « celui d'un cabinet d'expertise comptable suit sa page dédiée » ; + « un cabinet d'expertise comptable, dont aucun établissement ne se compte, ne paie que la commission de ses paiements en ligne »
- après « …« Un cabinet d'expertise comptable » : − « a son abonnement à part »

**Avant**

>   - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; celui d'un cabinet d'expertise comptable suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »).

**Après**

>   - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; un cabinet d'expertise comptable, dont aucun établissement ne se compte, ne paie que la commission de ses paiements en ligne (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable »).

**Raison** : Point se54. Le cabinet a PILIQI gratuit, sans limite, et ne paie que la commission de 0,20 € HT de ses paiements Stripe (décision de l'éditeur, sans marque) ; le renvoi vise la règle réécrite par G1, « Un cabinet d'expertise comptable ».

#### Ligne 93

**Ce qui change**

- après « …territoire (décision de Claude, option » : − « recommandée). » ; + « recommandée) ; une ligne de la facture des commissions prend le territoire de l'établissement du paiement, jamais celui du siège (voir « Commission du paiement en ligne ») (décision de l'éditeur). »

**Avant**

>     - Territoire du siège : il se lit au répertoire Sirene, au code de la commune de l'établissement siège, comme celui d'un établissement (voir `inscription-et-verification.md`, « Il se lit au code de la commune »), à l'inscription puis à chaque revérification, et se garde daté sur la société ; un transfert du siège vers un autre territoire prend effet à la date que donne le répertoire et s'inscrit au journal d'audit ; les lignes de la société d'une facture de PILIQI prennent le territoire du siège en vigueur le dernier jour de la période facturée, et leurs jours se comptent au calendrier de ce territoire (décision de Claude, option recommandée).

**Après**

>     - Territoire du siège : il se lit au répertoire Sirene, au code de la commune de l'établissement siège, comme celui d'un établissement (voir `inscription-et-verification.md`, « Il se lit au code de la commune »), à l'inscription puis à chaque revérification, et se garde daté sur la société ; un transfert du siège vers un autre territoire prend effet à la date que donne le répertoire et s'inscrit au journal d'audit ; les lignes de la société d'une facture de PILIQI prennent le territoire du siège en vigueur le dernier jour de la période facturée, et leurs jours se comptent au calendrier de ce territoire (décision de Claude, option recommandée) ; une ligne de la facture des commissions prend le territoire de l'établissement du paiement, jamais celui du siège (voir « Commission du paiement en ligne ») (décision de l'éditeur).

**Raison** : Point se93 (P2 accepté ; point de droit b : CGI, art. 259, 1°). La commission prend la TVA du territoire de l'établissement du paiement, pas celle du siège qui vaut pour les lignes de l'abonnement. Marque propre au membre ajouté, pour que celle de Claude ne le couvre pas.

### `.claude/rules/tableau-de-bord.md`

#### Ligne 59

**Ce qui change**

- après « …de rattachement reçue ») ; » : + « un cabinet d'expertise comptable, dont l'abonnement n'a ni prix, ni moyen de paiement, ni limite, n'y a jamais d'entrée du moyen de paiement, de la carte, du mandat, d'une facture en retard, d'une suspension annoncée pour impayé, des seuils des factures, du renouvellement de l'année, du compte de plus ni de la place ; il garde « changement de prix annoncé », pour la commission de ses paiements en ligne ; »

**Avant**

>   - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « Place des documents déposés » (seuils de la place : « Alertes de la place ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.

**Après**

>   - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « Place des documents déposés » (seuils de la place : « Alertes de la place ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue ») ; un cabinet d'expertise comptable, dont l'abonnement n'a ni prix, ni moyen de paiement, ni limite, n'y a jamais d'entrée du moyen de paiement, de la carte, du mandat, d'une facture en retard, d'une suspension annoncée pour impayé, des seuils des factures, du renouvellement de l'année, du compte de plus ni de la place ; il garde « changement de prix annoncé », pour la commission de ses paiements en ligne ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.

**Raison** : Point td59 (critique du plan B7, N19). Le cabinet n'a ni prix, ni moyen de paiement, ni forfait, ni option, ni limite de place (décision de l'éditeur ; commission retenue par Stripe) : aucune entrée qui suppose un paiement ou une limite ne naît pour lui ; il garde « changement de prix annoncé », le prix de la commission pouvant changer avec son préavis. L'entrée « plateforme agréée à désigner » après la résiliation reste, le départ du cabinet étant au lot 2. Marque existante gardée, « (décision de Claude) ».

### `.claude/rules/tables-de-la-base.md`

#### Ligne 146

**Ce qui change**

- après « …(recherche d'une société, sa fiche, » : − « statistiques), » ; + « statistiques, onglet « Commissions » de « Factures de PILIQI »), »

**Avant**

>   - les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques), chacune ne rendant que les colonnes et les nombres que permet `administration-de-l-editeur.md` ;

**Après**

>   - les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques, onglet « Commissions » de « Factures de PILIQI »), chacune ne rendant que les colonnes et les nombres que permet `administration-de-l-editeur.md` ;

**Raison** : Point tb146. Renvoi : l'onglet « Commissions » est une lecture de l'espace de l'éditeur dont la fonction ne rend que les colonnes permises (administration-de-l-editeur.md). Marque existante gardée. Écart au plan, voulu : onglet dans « Factures de PILIQI ».

#### Ligne 147

**Ce qui change**

- après « …écrit, ne rendant que son » : − « uuid » ; + « uuid, et, pour une alerte de la commission d'un paiement en ligne, celui de l'alerte de même nature et de même référence qui existe déjà, ouverte ou fermée, la même fonction fermant l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu », et seulement l'alerte de cette nature dont la référence est l'uuid d'un en-tête de la société du contexte, lu par elle dans la transaction, sous son verrou, à l'état « rendu », et refusant toute autre fermeture, refus testé pour l'en-tête d'une autre société et pour un en-tête qui n'est pas « rendu » ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage ; un `fr_` de PILIQI pas encore noté qui dépasse le reste de son en-tête, jamais noté, a son alerte, écrite une seule fois, sa référence étant ce `fr_` (QW30-5), testé : le `fr_` d'une tentative en erreur 500, vu après le virement du reste, après une tentative qui l'a soldé ou, d'un centime au-delà du reste, après une note partielle, par la notification puis par le rapprochement, jamais noté, une seule alerte, aucune somme changée (voir « Administration de l'éditeur », « Lectures permises hors portée ») (alerte de la commission : décision de Claude, option recommandée) »

**Avant**

>   - une ligne d'une table de l'éditeur née hors de son espace (demande de récupération ou de transfert forcé, opposition, demande d'ouverture, choix du départ, alerte), qu'elle seule écrit, ne rendant que son uuid ; ce qu'une société lit d'une table de l'éditeur (ses ouvertures, l'état d'une procédure qui la vise), filtré par la société du contexte.

**Après**

>   - une ligne d'une table de l'éditeur née hors de son espace (demande de récupération ou de transfert forcé, opposition, demande d'ouverture, choix du départ, alerte), qu'elle seule écrit, ne rendant que son uuid, et, pour une alerte de la commission d'un paiement en ligne, celui de l'alerte de même nature et de même référence qui existe déjà, ouverte ou fermée, la même fonction fermant l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu », et seulement l'alerte de cette nature dont la référence est l'uuid d'un en-tête de la société du contexte, lu par elle dans la transaction, sous son verrou, à l'état « rendu », et refusant toute autre fermeture, refus testé pour l'en-tête d'une autre société et pour un en-tête qui n'est pas « rendu » ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage ; un `fr_` de PILIQI pas encore noté qui dépasse le reste de son en-tête, jamais noté, a son alerte, écrite une seule fois, sa référence étant ce `fr_` (QW30-5), testé : le `fr_` d'une tentative en erreur 500, vu après le virement du reste, après une tentative qui l'a soldé ou, d'un centime au-delà du reste, après une note partielle, par la notification puis par le rapprochement, jamais noté, une seule alerte, aucune somme changée (voir « Administration de l'éditeur », « Lectures permises hors portée ») (alerte de la commission : décision de Claude, option recommandée) ; ce qu'une société lit d'une table de l'éditeur (ses ouvertures, l'état d'une procédure qui la vise), filtré par la société du contexte.

**Raison** : Tour 3 (entrée ajoutée) : la fonction qui écrit une alerte de l'éditeur garde l'unicité des entrées de « À traiter » de la commission (nature et référence, fermées comprises) : un cas revu une autre nuit, par la marge du rapprochement, rend l'uuid de l'alerte qui existe déjà, sans en écrire une seconde. Marque sur la seule partie ajoutée. Tour 4 : la même fonction ferme l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu », seul chemin par lequel cette alerte se ferme, la table des alertes n'étant ouverte qu'au contexte de l'espace de l'éditeur (ci-dessus, « Niveaux »). Sous la marque ajoutée au tour 3. Tour 5 : la fonction vérifie elle-même ce qu'elle ferme : seule l'alerte d'un trop retenu dont la référence est l'uuid d'un en-tête de la société du contexte, qu'elle lit dans la transaction, sous son verrou, à l'état « rendu » ; sinon elle refuse, de sorte qu'aucune erreur du code qui l'appelle ni aucun uuid venu du navigateur ne ferme l'entrée d'une autre société ou d'un en-tête qui a encore un reste, entrée que son unicité, fermées comprises, ne laisserait jamais revenir ; tests des deux refus. Sous la marque ajoutée au tour 3. Tour 6 : la fermeture ne se demande que pour un en-tête qui a son entrée (uuid de son entrée non nul : « Tables du trop retenu »), un en-tête sans entrée, le cas le plus courant, passant à « rendu » sans elle ni refus, de sorte qu'un remboursement de PILIQI noté ne s'annule jamais faute d'entrée à fermer ; l'ordre des verrous (en-tête, puis entrée) a son test du groupe `concurrence` : deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage ; écrits ici, le fichier de la commission n'en ayant pas la place. Sous la marque ajoutée au tour 3. Tour 7 : le test de concurrence ne vise plus, pour la paire « une note et un remboursement de PILIQI noté », que le cas où les deux soldent ensemble le reste, dont l'issue ne dépend pas de l'ordre des transactions : quand ils le dépassent ensemble, l'issue dépend de qui prend le premier le verrou de l'en-tête, et le test serait instable. Un `fr_` de PILIQI qui dépasse le reste, que Stripe a pu créer après la relecture (réponse 500 d'issue inconnue, objet créé à la reprise d'un incident, d'après la documentation de Stripe), était refusé à chaque passage par la contrainte « rendu chez Stripe plus rendu par l'éditeur au plus le trop retenu » sans que personne le voie : il n'est plus noté et a son alerte dans « À traiter », écrite une seule fois par cette fonction, sa référence étant ce `fr_` ; tests séquentiels, après un virement et après une tentative qui a soldé le reste. C'est la part sans argent de QW30-5, sous la marque de la ligne (alerte de la commission : décision de Claude, option recommandée) ; ce que l'éditeur fait de ces centimes rendus deux fois est soumis par QW30-5 et n'est pas écrit. Écrit ici, comme le test du tour 6, le fichier de la commission ne portant que la règle.

**Question** : QW30-5

#### Ligne 226

**Ce qui change**

- après « …Fonctions prises et garde commune » : − « »). » ; + « ») ; la commission HT de chaque paiement en ligne est une ligne datée de `tarifs_abonnement`, ou de `tarifs_propres` pour une société ; `commissions_paiement_en_ligne` (table de l'établissement), `commissions_mois`, `trop_retenus_commissions` et `trop_retenus_mouvements` (tables de la société) ont leur fiche de création dans « Commission du paiement en ligne », « Tables de la commission », « Tables du trop retenu » et « Base des tables de la commission » ; la ligne d'abonnement d'un cabinet d'expertise comptable n'a ni prix ni moyen de paiement, ce que la base garantit ; la politique de lecture de `place_documents` du rôle de PILIQI exige aussi un contexte qui n'est pas posé par le geste d'un compte d'un cabinet, de sorte qu'un envoi du cabinet lié, fait dans le contexte de la société cliente, ne la lise jamais, la fonction qui ajoute un envoi relisant elle-même le lien actif et le cabinet actif, sans politique nouvelle du rôle de PILIQI. »

**Avant**

> - Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »), chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).

**Après**

> - Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »), chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune ») ; la commission HT de chaque paiement en ligne est une ligne datée de `tarifs_abonnement`, ou de `tarifs_propres` pour une société ; `commissions_paiement_en_ligne` (table de l'établissement), `commissions_mois`, `trop_retenus_commissions` et `trop_retenus_mouvements` (tables de la société) ont leur fiche de création dans « Commission du paiement en ligne », « Tables de la commission », « Tables du trop retenu » et « Base des tables de la commission » ; la ligne d'abonnement d'un cabinet d'expertise comptable n'a ni prix ni moyen de paiement, ce que la base garantit ; la politique de lecture de `place_documents` du rôle de PILIQI exige aussi un contexte qui n'est pas posé par le geste d'un compte d'un cabinet, de sorte qu'un envoi du cabinet lié, fait dans le contexte de la société cliente, ne la lise jamais, la fonction qui ajoute un envoi relisant elle-même le lien actif et le cabinet actif, sans politique nouvelle du rôle de PILIQI.

**Raison** : Point tb226. Prix daté de la commission (décision de l'éditeur, couverte par « chaque case dans une table : décision de l'éditeur ») ; fiches des tables de la commission ; ligne sans prix du cabinet ; lecture de `place_documents` refusée au geste d'un compte d'un cabinet (options a de Claude, « le reste » de la marque de tête). Tour 1 : les deux tables du trop retenu sont nommées, et les règles de leurs fiches avec leurs nouveaux titres.

### `.claude/rules/vitesse-et-tables-de-totaux.md`

#### Ligne 18

**Ce qui change**

- après « …(table de la société »), » : + « `commissions_mois`, table de la société (`BelongsToSociete`, voir « Commission du paiement en ligne »), »

**Avant**

>   - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), `place_documents`, la place des documents déposés, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).

**Après**

>   - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), `place_documents`, la place des documents déposés, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), `commissions_mois`, table de la société (`BelongsToSociete`, voir « Commission du paiement en ligne »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).

**Raison** : Point vt18. `commissions_mois` est une table de totaux de la société (option a de Claude, Q3), sous la marque existante.

#### Ligne 88

**Ce qui change**

- après « …interface, survenu_le), effacées par paquets » : + « ; la commission de PILIQI s'écrit dans la transaction de la notification du paiement, sans appel à Stripe, unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id) de `commissions_paiement_en_ligne`, avec sa ligne du mois de `commissions_mois`, verrouillée en dernier ; les commissions possibles d'un paiement illisible sur un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul de `commissions_paiement_en_ligne`, lu par la seule fonction de « Naissance » (voir « Administration de l'éditeur », « Lectures permises hors portée ») »

**Avant**

>     - une notification se reçoit à la seule adresse de la plateforme, se vérifie et se range sans attendre : son compte se trouve sur l'unicité de son identifiant Stripe, puis elle se traite en tâche de fond, depuis le contexte de sa société, filtrée par elle, puis par l'établissement du passage ou du paiement qu'elle nomme, après quoi l'écriture de son paiement ne dépend jamais d'un appel au prestataire ; les liens qui expirent sur un index partiel (expire_le) des seuls liens ouverts ; les notifications du journal des interfaces sur (societe_id, interface, survenu_le), effacées par paquets (décision de Claude, option recommandée).

**Après**

>     - une notification se reçoit à la seule adresse de la plateforme, se vérifie et se range sans attendre : son compte se trouve sur l'unicité de son identifiant Stripe, puis elle se traite en tâche de fond, depuis le contexte de sa société, filtrée par elle, puis par l'établissement du passage ou du paiement qu'elle nomme, après quoi l'écriture de son paiement ne dépend jamais d'un appel au prestataire ; les liens qui expirent sur un index partiel (expire_le) des seuls liens ouverts ; les notifications du journal des interfaces sur (societe_id, interface, survenu_le), effacées par paquets ; la commission de PILIQI s'écrit dans la transaction de la notification du paiement, sans appel à Stripe, unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id) de `commissions_paiement_en_ligne`, avec sa ligne du mois de `commissions_mois`, verrouillée en dernier ; les commissions possibles d'un paiement illisible sur un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul de `commissions_paiement_en_ligne`, lu par la seule fonction de « Naissance » (voir « Administration de l'éditeur », « Lectures permises hors portée ») (décision de Claude, option recommandée).

**Raison** : Point vt88. Écriture de la commission dans la transaction de la notification (option a de Claude, Q2), sous la marque existante. Tour 1 : la clé de la commission est le `payment_intent` que donne la notification de la session, une commission par passage ; aucun appel à Stripe ne précède son écriture. Tour 5 : la recherche des commissions possibles d'un paiement illisible (même compte connecté, `fee_` nul, date à un jour près) lit un index partiel (identifiant du compte connecté, date) des seules commissions au `fee_` nul, petit puisque seules y restent les commissions dont le paiement n'a pu se lire, le `fee_` des autres s'écrivant à la notification ou au rapprochement, au lieu de toutes les commissions du compte sur l'index (identifiant du compte connecté, `payment_intent`) ; il s'écrit ici, avec les autres lectures du paiement en ligne, le fichier de la commission n'en ayant pas la place. Sous la marque existante de la ligne. Tour 6 : la raison seule change, la règle non : l'index reste petit parce que seules y restent les commissions d'un paiement illisible, qui ne reçoivent jamais leur `fee_` (« Rapprochement de chaque nuit » : rien ne naît ni ne se complète), et non parce que chaque `fee_` finirait par s'écrire.

#### Ligne 89

**Ce qui change**

- après « …de totaux est une table » : − « ») et » ; + « »), »
- après « …`place_documents` (table de la société » : + « ») et `commissions_mois`, dont la tâche de la facture du mois lit les sociétés sur l'index (mois, societe_id), chaque facture des commissions lisant `commissions_paiement_en_ligne` sur (societe_id, mois, date, id) (décision de Claude, option recommandée ; voir « Commission du paiement en ligne »

**Avant**

>   - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;

**Après**

>   - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table »), `place_documents` (ci-dessous, « `place_documents` (table de la société ») et `commissions_mois`, dont la tâche de la facture du mois lit les sociétés sur l'index (mois, societe_id), chaque facture des commissions lisant `commissions_paiement_en_ligne` sur (societe_id, mois, date, id) (décision de Claude, option recommandée ; voir « Commission du paiement en ligne ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;

**Raison** : Point vt89. `commissions_mois`, exception aux tables de totaux des abonnements, et index de la facture des commissions (option a de Claude, Q3). La marque de tête « (décision de Claude ; voir … ) » est gardée ; la partie ajoutée porte la sienne. Le « ; » est gardé. Tour 1 : l'index porte aussi `id`, pour départager les commissions d'un même jour.

#### Ligne 96

**Ce qui change**

- après « …») : aucune table de » : − « totaux » ; + « totaux, hors `commissions_mois`, que lisent l'onglet « Commissions » et les statistiques sur l'index (mois, societe_id), la liste des commissions d'un mois se lisant par page sur l'index (mois, date, id) de `commissions_paiement_en_ligne`, celle d'une société sur (societe_id, mois, date, id) (décision de Claude, option recommandée) »

**Avant**

>   - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état, et les fonctions prises, par une fonction de la base, sur l'index (fonction, debut) de leurs périodes ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.

**Après**

>   - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux, hors `commissions_mois`, que lisent l'onglet « Commissions » et les statistiques sur l'index (mois, societe_id), la liste des commissions d'un mois se lisant par page sur l'index (mois, date, id) de `commissions_paiement_en_ligne`, celle d'une société sur (societe_id, mois, date, id) (décision de Claude, option recommandée) ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état, et les fonctions prises, par une fonction de la base, sur l'index (fonction, debut) de leurs périodes ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.

**Raison** : Point vt96. Lectures de l'onglet « Commissions » sur leurs index (option a de Claude, Q4). La marque de tête « (décision de Claude ; voir … ) » est gardée ; la partie ajoutée porte « (décision de Claude, option recommandée) ». Tour 1 : les index portent aussi `id`, la lecture par page avançant après la dernière ligne vue (tables-de-la-base.md l. 108).

#### Ligne 97

**Ce qui change**

- après « …premier refus), et rend toujours » : − « oui, sans noter de seuil, » ; + « oui »
- après « …seuil, pour un cabinet d'expertise » : − « comptable tant que son abonnement ne fixe pas sa place comprise (voir » ; + « comptable, sans limite ni seuil, et pour un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société, qu'elle ajoute même au-delà de la place comprise en notant chaque seuil qu'il franchit, 80 % ou place comprise atteinte, jamais un refus (envoi du cabinet lié jamais refusé : décision de l'éditeur ; voir »
- après « …« Place des documents déposés » : − « », « Cabinet d'expertise comptable »
- après « …le contexte de la société » : + « ; un envoi du cabinet lié se fait dans le contexte de la société cliente que pose son geste par `set_config(…, true)` (voir « Tables de la base »), après la relecture sous verrou du lien actif et du cabinet actif : la fonction verrouille la ligne de cette société, jamais celle du cabinet, et ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil »
- après « …ligne d'envoi d'un fichier déjà » : − « joint), » ; + « joint, hors celle d'une pièce jointe que la société met dans un échange du dossier de son cabinet, seule à la compter), »

**Avant**

>   - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus), et rend toujours oui, sans noter de seuil, pour un cabinet d'expertise comptable tant que son abonnement ne fixe pas sa place comprise (voir « Place des documents déposés », « Cabinet d'expertise comptable ») ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.

**Après**

>   - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus), et rend toujours oui pour un cabinet d'expertise comptable, sans limite ni seuil, et pour un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société, qu'elle ajoute même au-delà de la place comprise en notant chaque seuil qu'il franchit, 80 % ou place comprise atteinte, jamais un refus (envoi du cabinet lié jamais refusé : décision de l'éditeur ; voir « Place des documents déposés ») ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; un envoi du cabinet lié se fait dans le contexte de la société cliente que pose son geste par `set_config(…, true)` (voir « Tables de la base »), après la relecture sous verrou du lien actif et du cabinet actif : la fonction verrouille la ligne de cette société, jamais celle du cabinet, et ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint, hors celle d'une pièce jointe que la société met dans un échange du dossier de son cabinet, seule à la compter), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.

**Raison** : Point vt97. Décision de l'éditeur : le cabinet a une place sans limite ; ce que le cabinet lié dépose chez un client compte chez ce client et n'est jamais refusé (marque entre parenthèses à sa place) ; l'expert-comptable déclaré suit la même règle, précision de la décision de l'éditeur écrite « décision de Claude, option recommandée ». Contexte, verrou et ce qui est rendu : option a de Claude, sous la marque de tête. Écart au plan, voulu : pour un envoi du comptable, le seuil noté est « place comprise atteinte », jamais « premier refus », puisqu'il n'est jamais refusé (comme pd21 de G2). Tour 1 : la somme de la nuit compte la pièce jointe que la société met dans un échange de son cabinet par sa ligne d'envoi, ligne de la société, sans rien lire chez le cabinet (QW30-2, option a).

**Question** : QW30-2

## Les marques

Une marque qui ne dit que « (décision de l'éditeur) » porte une décision de l'éditeur. C'est le cas des huit questions d'argent, acceptées.

Les options de Claude sont marquées de deux façons :

- « (décision de Claude, option recommandée) » pour une question restée sans réponse ;
- « (décision de Claude) » pour un choix de Claude.

Sur une ligne qui mêle les deux, la marque se partage : « ([partie] : décision de l'éditeur ; le reste : décision de Claude…) ».

Les lignes du tableau de CLAUDE.md et les lignes qui ne disent que des renvois n'ont pas de marque.

Voici, ligne par ligne, chaque marque que la proposition ajoute ou change. Pour un fichier nouveau, elles y sont toutes.

| Fichier, ligne (ou règle d'un fichier nouveau) | Marque ajoutée ou changée |
|---|---|
| `feuille-de-route.md` : 26 | (décision de Claude) |
| `abonnements-formules.md` : 20 | (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur ; paiement par lien au forfait et sa commission : décision de l'éditeur) |
| `abonnements-formules.md` : 26 | (décision de l'éditeur, précisée par Claude, option recommandée ; texte de la bulle : décision de Claude, option recommandée) |
| `abonnements-formules.md` : 27 | (décision de l'éditeur ; ligne sans prix : décision de Claude, option recommandée) |
| `abonnements-formules.md` : 31 | (cabinet qui a gratuitement tout ce qui lui sert : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements-formules.md` : 47 | (commission comprise : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements-formules.md` : 55 | (chaque case dans une table de la base, garde commune, prix de la commission et cabinet sans prix : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements-formules.md` : 56 | (place sans limite, une seule pour toute la société, dépôts du cabinet lié jamais refusés : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 20 | (à l'année et cabinet qui ne paie que sa commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 25 | (commission annoncée de même : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 28 | (décision de Claude, option recommandée ; suspension et cabinet sans jour compté : décision de l'éditeur) |
| `abonnements.md` : 32 | (cabinet qui ne paie que sa commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 34 | (cabinet sans prix : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 37 | (décision de Claude, option recommandée) |
| `abonnements.md` : 38 | (gratuité : décision de l'éditeur ; sa page : décision de Claude, option recommandée) |
| `abonnements.md` : 43 | (décision de Claude ; forfait et facture des commissions à part : décision de l'éditeur) |
| `abonnements.md` : 45 | (plafond de 79 €, remise de 15 % et commission à part : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 49 | (facture des commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 50 | (décision de l'éditeur) |
| `abonnements.md` : 51 | (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 58 | (commission retenue par Stripe : décision de l'éditeur ; le reste : décision de Claude) |
| `abonnements.md` : 63 | (décision de Claude, option recommandée) |
| `abonnements.md` : 68 | (facture des commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 82 | (commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 85 | (virement du trop retenu : décision de Claude, option recommandée ; le reste : décision de Claude) |
| `abonnements.md` : 92 | (cabinet qui ne paie que ses commissions : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `abonnements.md` : 93 | (décision de Claude, option recommandée) |
| `abonnements.md` : 94 | (facture des commissions : décision de l'éditeur ; le reste : décision de Claude) |
| `abonnements.md` : 98 | (envoi du cabinet lié toujours ajouté : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 32 | (commission dans le forfait propre : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 46 | (chaque commission montrée : décision de l'éditeur ; colonnes, fonction et trop retenu : décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 69 | (décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 73 | (décision de l'éditeur ; voir « Commission du paiement en ligne ») |
| `administration-de-l-editeur.md` : 73 | (droits de la clé pour la commission : décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 91 | (voir « Commission du paiement en ligne », QW30-1, QW30-5 ; décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 91 | (décision de Claude, option recommandée) |
| `administration-de-l-editeur.md` : 97 | (chaque commission montrée : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `cabinets.md` : 97 | (décision de l'éditeur ; voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») |
| `charges-et-tva.md` : 12 | (décision de l'éditeur) |
| `commission-paiement-en-ligne.md` : « en-tête » | (décision de Claude) |
| `commission-paiement-en-ligne.md` : « Commission » | (paiement réussi, cabinet compris, frais de Stripe en plus, acompte et solde, plusieurs factures, litige gagné : décision de l'éditeur ; session payée, trop-perçu et passage en attente : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Naissance » | (décision de Claude, option recommandée ; date et mois au calendrier de Paris : décision de Claude) |
| `commission-paiement-en-ligne.md` : « Montant et retenue » | (prix de 0,20 € HT, cabinet compris, somme retenue par territoire, forfait propre, 0 € compris, et retenue par Stripe : décision de l'éditeur ; prix et taux figés au passage, arrondi au centime supérieur et passages expirés : décision de Claude, option recommandée, QW30-1 ; hausse légale du taux : décision de Claude, option recommandée, QW30-3) |
| `commission-paiement-en-ligne.md` : « Facture du mois » | (une facture par mois, à part de la facture d'abonnement, une ligne par paiement : décision de l'éditeur ; date, forme et facture complémentaire : décision de Claude, option recommandée ; remise d'une hausse légale du taux : décision de Claude, option recommandée, QW30-3) |
| `commission-paiement-en-ligne.md` : « Arrondi et trop retenu » | (décision de Claude, option recommandée, QW30-1) |
| `commission-paiement-en-ligne.md` : « TVA et territoire » | (territoire de l'établissement du paiement : décision de l'éditeur ; mention et exigibilité : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Remboursement et contestation » | (décision de l'éditeur) |
| `commission-paiement-en-ligne.md` : « Prix » | (décision de l'éditeur ; prix de 0 € qui prend fin : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Annonce » | (bulle de « Paiement par lien » qui dit la commission : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Tables de la commission » | (décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Tables du trop retenu » | (décision de Claude, option recommandée, QW30-1) |
| `commission-paiement-en-ligne.md` : « Base des tables de la commission » | (décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Lecture de l'éditeur » | (chaque commission montrée dans l'espace de l'éditeur : décision de l'éditeur ; colonnes, index et fonction : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Rapprochement de chaque nuit » | (décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Lectures hors portée » | (décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Comptes de la société » | (décision de Claude, option recommandée ; à vérifier par un expert-comptable : `lois-a-relire-suite.md`, W30-5) |
| `commission-paiement-en-ligne.md` : « Cabinet » | (commission due par le cabinet : décision de l'éditeur ; ligne sans prix : décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Tests » | (décision de Claude, option recommandée) |
| `commission-paiement-en-ligne.md` : « Écrans » | (décision de Claude, option recommandée) |
| `comptabilite-cloture-banque-et-tresorerie.md` : 40 | (décision de Claude, option recommandée) |
| `comptabilite-cloture-banque-et-tresorerie.md` : 40 | (décision de Claude, option recommandée) |
| `conservation-et-effacements.md` : 41 | (décision de Claude ; fichier jamais joint et ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée) |
| `donnees-personnelles.md` : 39 | (commission retenue par Stripe : décision de l'éditeur ; aucune donnée du payeur : décision de Claude, option recommandée) |
| `facture-electronique.md` : 50 | (type de la facture des commissions : décision de Claude, option recommandée ; le reste : décision de Claude) |
| `integrations-et-paiement-en-ligne.md` : 16 | (décision de Claude, option recommandée ; abonnements et commission de PILIQI : décision de l'éditeur) |
| `integrations-et-paiement-en-ligne.md` : 21 | (commission et trop retenu dans la clause : décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 24 | (commission retenue sur chaque paiement : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 39 | (commission au passage, jamais montrée, et passages expirés : décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 42 | (décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 42 | (décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 47 | (décision de l'éditeur) |
| `integrations-et-paiement-en-ligne.md` : 48 | (décision de Claude, option recommandée ; voir « Commission du paiement en ligne », « Comptes de la société ») |
| `integrations-et-paiement-en-ligne.md` : 49 | (décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 52 | (décision de Claude, option recommandée) |
| `integrations-et-paiement-en-ligne.md` : 64 | (tâches de la commission : décision de Claude, option recommandée ; le reste : décision de Claude) |
| `isolation-cabinets.md` : 33 | (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `isolation-et-lectures.md` : 42 | (commissions : décision de Claude, option recommandée ; le reste : décision de Claude) |
| `isolation-et-lectures.md` : 79 | (commissions : décision de Claude, option recommandée ; le reste : décision de Claude) |
| `isolation-et-lectures.md` : 81 | (chaque commission montrée : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `nouveau-piliqi.md` : 37 | (bulle qui dit la commission : décision de l'éditeur ; sur le site public : décision de Claude, option recommandée) |
| `outillage.md` : 28 | (décision de l'éditeur) |
| `paiements-et-avoirs.md` : 34 | (décision de l'éditeur ; voir « Commission du paiement en ligne ») |
| `paiements-et-avoirs.md` : 38 | (décision de l'éditeur) |
| `place-des-documents.md` : 13 | (dépôts du cabinet lié comptés et jamais refusés : décision de l'éditeur ; pièces jointes de la société dans les échanges de son cabinet : décision de Claude, option recommandée, QW30-2 ; le reste : décision de Claude, option recommandée) |
| `place-des-documents.md` : 16 | (refus de tout l'envoi, envoi de l'expert-comptable déclaré jamais refusé, limites de l'envoi du comptable : décision de Claude, option recommandée ; envoi du cabinet lié jamais refusé : décision de l'éditeur) |
| `place-des-documents.md` : 17 | (décision de Claude, option recommandée ; ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée, QW30-2) |
| `place-des-documents.md` : 21 | (dépôts du cabinet lié comptés dans les alertes : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `place-des-documents.md` : 23 | (envoi du cabinet lié jamais refusé : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `place-des-documents.md` : 25 | (place sans limite, aucune alerte, dépôts chez un client comptés chez lui sans refus : décision de l'éditeur ; pièces jointes de ses clients comptées chez eux : décision de Claude, option recommandée, QW30-2 ; le reste : décision de Claude, option recommandée) |
| `societe-et-etablissements.md` : 93 | (décision de l'éditeur) |
| `tables-de-la-base.md` : 147 | (alerte de la commission : décision de Claude, option recommandée) |
| `vitesse-et-tables-de-totaux.md` : 89 | (décision de Claude, option recommandée ; voir « Commission du paiement en ligne ») |
| `vitesse-et-tables-de-totaux.md` : 96 | (décision de Claude, option recommandée) |
| `vitesse-et-tables-de-totaux.md` : 97 | (envoi du cabinet lié jamais refusé : décision de l'éditeur ; voir « Place des documents déposés ») |

Au total, 94 marques ajoutées ou changées. Une marque partagée compte dans chaque catégorie qu'elle nomme : 58 parts « décision de l'éditeur » (dont 1 « précisée par Claude »), 83 parts « décision de Claude, option recommandée » et 12 parts « décision de Claude » seule.

## Les questions

Cinq questions restent ouvertes pour le lot 1 : P1 à P8 et les options a de Claude (Q1 à Q13, K8, C1 à C23, PO6 à PO15) sont déjà tranchés. Chaque question a son option a, recommandée, que les propositions appliquent en attendant la réponse, marquée « (décision de Claude, option recommandée) » ; de l'option a de QW30-5, question d'argent, elles n'appliquent que la part sans argent.

### QW30-1 · Les centimes retenus en trop par Stripe dans les départements d'outre-mer

**Le fait.** Stripe retient la commission au moment de chaque paiement, en centimes entiers. À 8,5 % (Guadeloupe, Martinique, La Réunion), 0,20 € HT font 0,217 € TTC : Stripe retient 0,22 € par paiement (P2). La facture du mois, elle, doit calculer la TVA une fois par taux, sur le total hors taxe : pour 100 paiements, 20,00 € HT + 1,70 € de TVA = 21,70 €, alors que Stripe a retenu 22,00 €. Il reste 0,30 € à la société.

**Ce que dit la loi.** La facture donne, « par taux d'imposition, le total hors taxe et la taxe correspondante » (CGI, annexe II, art. 242 nonies A, I, 11° ; BOI-TVA-DECLA-30-20-20-10, § 300 à 330). Ce texte seul n'interdit pas d'arrondir la TVA ligne par ligne. C'est la facture électronique qui l'interdit : sa règle BR-CO-17 (norme EN 16931, reprise dans l'annexe 7 « Règles de gestion » V2.0 du paquet v3.3 des spécifications externes publié sur impots.gouv.fr, flux des factures) veut que la TVA de chaque taux soit égale à la base de ce taux multipliée par le taux, arrondie au centime. Calculer la TVA ligne par ligne (0,02 € × 100 = 2,00 €) donnerait une facture refusée, et une TVA facturée en trop serait due à l'État (CGI, art. 283, 3, relu avec le code des impositions sur les biens et services au lot qui le code). La tolérance d'un centime de la même annexe (G1.53) ne vaut que pour l'e-reporting, pas pour une facture.

**Options.**

- **a) (recommandée)** Garder 0,24 / 0,22 / 0,20 € retenus à chaque paiement, toujours arrondis au centime supérieur, au prix HT et au taux du jour où la page de paiement s'ouvre, figés sur le passage. La facture du mois porte chaque ligne à ce prix HT et au taux du jour du paiement, et calcule la TVA par taux sur le total. Après son émission, PILIQI rend la différence à la société par un remboursement partiel de ses commissions chez Stripe : 0,30 € dans l'exemple, réparti sur deux commissions, car chacune ne se rembourse que jusqu'à son propre montant. La facture dit ce qui a été retenu, le trop retenu à rendre et qu'elle est payée ; elle ne dit jamais « rendu », le remboursement se faisant après elle. Avant chaque essai, PILIQI relit chez Stripe ce qui est déjà rendu et ne rembourse que le reste, sous une clé d'idempotence neuve à chaque essai : Stripe rejoue sous une même clé sa première réponse et l'oublie au bout d'au moins vingt-quatre heures, de sorte qu'une même clé reprise plus tard rembourserait deux fois. Si le remboursement échoue, PILIQI réessaie chaque nuit tant que le compte Stripe de la société reste connecté. Au bout de trente jours d'échec, ou dès que la société a déconnecté son compte Stripe, l'éditeur le voit dans « À traiter » et rend le reste par un virement fait hors de PILIQI, sur les coordonnées que le propriétaire lui donne hors de PILIQI : PILIQI ne garde jamais de coordonnées bancaires. Deux opérateurs notent ce virement (montant, date, référence). Chaque remboursement de PILIQI porte, dans ses métadonnées chez Stripe, la référence de son trop retenu, et chaque essai rembourse au plus le plus petit du reste à rendre et de ce que Stripe peut encore rendre sur les commissions de la facture. Un remboursement de commission fait hors de PILIQI, sans cette référence, ne se note jamais comme un remboursement de PILIQI : il entre dans « À traiter » et arrête les essais de sa facture ; deux opérateurs notent ensuite la part qu'il a déjà rendue, ou un virement. Dans chacun de ces cas, le reste n'entre dans « À traiter » qu'une fois la tentative en cours finie ou vieille d'une heure, puis une relecture faite chez Stripe, qui note chaque remboursement de PILIQI déjà fait, même quand la tentative a reçu une erreur, de sorte que deux opérateurs ne notent pas un virement avant un remboursement de PILIQI déjà fait ; un remboursement que Stripe ne crée qu'après cette relecture est l'objet de QW30-5. D'ici là, la page « Abonnement » du propriétaire dit : « [x] € de commissions retenues en trop vous seront rendus par l'éditeur. » Arrondir au centime supérieur sert aussi au forfait propre d'une société (P7). Par exemple, à 0,15 € HT et 8,5 %, l'arrondi au plus près retiendrait 0,16 €, moins que les 0,16275 € dus.
- **b)** Une facture par paiement : 0,20 + 0,02 = 0,22 €, juste à chaque fois, sans rien à rendre. Cela contredit P5 (une facture par mois) et ferait des centaines de factures électroniques par mois pour une société qui encaisse beaucoup en ligne.
- **c)** Garder le trop retenu en crédit sur la facture suivante. Ce crédit ne se solde jamais, car chaque mois en refait un, et un cabinet n'a pas d'autre facture où l'imputer.
- **d)** Retenir tantôt 0,22 €, tantôt 0,21 €, pour que le total du mois tombe juste. Cela ne marche pas : le montant se fixe à l'ouverture de la page de paiement, avant de savoir quelles pages seront payées, et une page abandonnée ou deux paiements en même temps faussent le compte.

Métropole, Corse et territoires sans TVA : 0,24 € et 0,20 € tombent juste et rien n'est à rendre.

### QW30-2 · Les pièces jointes que la société met dans les échanges avec son cabinet

**Le fait.** Une société peut joindre des fichiers à un message, à une réponse, à une demande ou à une question du dossier de son cabinet. Ces pièces jointes se rangent dans les tables du cabinet. Les règles ne les comptaient pas dans la place de la société, mais dans celle du cabinet, qui n'a plus de limite. Place pleine, la société pourrait donc continuer à déposer sans limite par ces échanges, alors que ses propres dépôts se refusent quand sa place est pleine. Aucune règle ni décision ne tranche ce cas : la décision sur les dépôts du cabinet ne vise que ce que le cabinet dépose.

**Options.**

- **a) (recommandée)** La pièce jointe d'un compte de la société dans un échange du dossier de son cabinet, « Paie » compris, compte dans la place de la société et se refuse place pleine, comme tout dépôt de la société, même rangée chez le cabinet. Sa taille s'ajoute à la place de la société, dans son contexte, par la même fonction que tout envoi, et la société garde chez elle la ligne d'envoi du fichier, qui seule le compte : la place se recompte chaque nuit sans rien lire chez le cabinet. Cette ligne se garde dix ans après son écriture, puis s'efface par la fonction unique des effacements, dans le contexte de la société, sa place rendue. Le cabinet ne la compte jamais. La pièce jointe d'un échange « Paie » compte aussi : ce qui compte se fixe à la réception, d'après le geste, et un échange peut passer en « Paie » après l'envoi ; « Concerne la paie » n'ouvre donc pas un dépôt sans limite. Conséquence à la fin du lien : les pièces jointes de la société restent chez le cabinet, et la copie que la société reçoit à la fin du lien ne prend que celles du cabinet ; la société paie donc, jusqu'à dix ans après chaque envoi, la place de fichiers qu'elle ne lit plus. Cette copie se tranche au lot 2, avec la fin du lien.
- **b)** La laisser sans limite : la société peut joindre des fichiers à ses échanges avec son cabinet même place pleine. C'est plus simple, mais ces échanges deviennent un moyen de passer outre la place comprise, et la place de la société ne dit plus tout ce qu'elle dépose.

### QW30-3 · Une hausse légale du taux de TVA entre l'ouverture d'une page de paiement et son paiement

**Le fait.** La somme que Stripe retient se fixe quand la page de paiement s'ouvre, au prix HT et au taux de ce jour. Les pages encore ouvertes expirent à la date d'effet d'un nouveau taux, mais un paiement commencé juste avant peut se terminer après. La ligne se facture au taux du jour du paiement, que la loi impose. Si ce taux a monté, le TTC peut dépasser ce que Stripe a retenu : de 20 % à 21 %, par exemple, 100 paiements à 0,20 € HT retenus 0,24 € font 24,00 € retenus pour 20,00 + 4,20 = 24,20 € facturés. La facture se dit pourtant payée ; la TVA qu'elle mentionne est due du seul fait de sa mention (CGI, art. 283, 3), et, chez la société, le compte `4711` ne se solde plus.

**Options.**

- **a) (recommandée)** L'éditeur accorde une remise, taux par taux : chaque taux se compare à ce que Stripe a retenu sur ses seules lignes, jamais à toute la facture, le trop retenu d'un taux ne couvrant jamais le manque d'un autre. La facture porte, au niveau de la facture et sur le taux qui dépasse, la plus petite remise HT en centimes qui ramène le TTC de ce taux à ce que Stripe a retenu sur ses lignes ou en dessous ; la TVA de ce taux se calcule sur sa base remisée, comme le veut la facture électronique (BR-CO-17), et ce qui reste se rend comme tout trop retenu. Dans l'exemple : remise de 0,17 € HT, base de 19,83 €, TVA de 4,16 €, TTC de 23,99 €, et 0,01 € rendu. Avec, sur la même facture, 100 paiements à 8,5 % retenus 0,22 € (21,70 € facturés, 0,30 € de trop) : la même remise de 0,17 € HT sur le taux de 21 %, et 0,30 + 0,01 = 0,31 € rendus. L'éditeur perd au plus quelques centimes, dans un cas très rare.
- **b)** Réclamer le manque à la société par une facture complémentaire à payer. Un cabinet n'a aucun moyen de paiement et une société peut ne pas en avoir pour ces centimes : il faudrait une relance, et la facture du mois ne serait plus « déjà payée ».
- **c)** Facturer la ligne au taux du jour où la page s'est ouverte. C'est contraire à la loi : le taux est celui du jour de l'exigibilité, ici le jour du paiement.
- **d)** Comparer toute la facture au total retenu : le trop retenu d'un taux couvre alors le manque d'un autre. Dans l'exemple à deux taux, aucune remise et 0,10 € rendus : la facture dirait payée, sur le taux de 21 %, une TVA que Stripe n'a pas retenue sur ses lignes, compensée par des centimes qui revenaient à la société.

### QW30-4 · Un cabinet qui remplit la place de son client

**Le fait.** Ce que le cabinet lié ou l'expert-comptable déclaré dépose chez un client compte dans la place de ce client et ne se refuse jamais. Un cabinet qui dépose beaucoup peut donc remplir la place d'un client, dont les propres dépôts se refusent ensuite. Chaque envoi reste limité à 10 Mo par fichier et à dix fichiers ; aucune règle ne limite le nombre d'envois.

**Options.**

- **a) (recommandée)** Ne rien ajouter : les limites de chaque envoi (10 Mo par fichier, dix fichiers par envoi) valent pour le comptable comme pour la société, sans autre limite ; l'alerte de la place pleine née d'un envoi du comptable dit au client que ses propres dépôts seront refusés et que ceux de son comptable continuent, avec « Ajouter « Stockage » ». L'éditeur ne lit rien de la place d'une société hors de ses statistiques.
- **b)** Prévenir aussi l'éditeur, dans « À traiter », quand un envoi du comptable remplit la place d'un client. C'est une lecture nouvelle de l'activité d'une société par l'éditeur, hors d'une ouverture, à écrire dans `administration-de-l-editeur.md` et `isolation-et-lectures.md`.
- **c)** Fixer un plafond aux dépôts d'un cabinet chez un client, par mois ou au total. Cela contredit la règle qui ne refuse jamais ses dépôts, et le chiffre ne peut venir que de l'éditeur.

### QW30-5 · Un remboursement de PILIQI que Stripe fait quand le trop retenu est déjà rendu

**Le fait.** Pour rendre un trop retenu (QW30-1), PILIQI demande à Stripe de rembourser une partie de ses commissions. Stripe peut répondre à cette demande par une erreur de serveur (code 500). Sa documentation (« Advanced error handling ») dit alors trois choses : l'issue est inconnue, et le remboursement a pu se faire malgré l'erreur ; rejouée sous la même clé d'idempotence, la demande rend la même erreur ; à la reprise d'un incident, Stripe tente de régulariser les opérations en échec et envoie l'événement de chaque objet qu'il crée alors. Avant chaque tentative, et avant que le reste n'entre dans « À traiter », PILIQI relit chez Stripe ce qui est déjà rendu et note chaque remboursement de PILIQI qu'il y trouve. Un remboursement que Stripe ne crée qu'après cette relecture arrive pourtant quand le reste est peut-être déjà rendu :

- deux opérateurs ont noté le virement du reste ;
- une tentative suivante, sous une nouvelle clé, a rendu le reste ;
- ou il dépasse ce qui reste après une note partielle.

Il peut aussi arriver entre le virement fait et l'approbation de sa note : il se note alors et solde le reste, et la note du virement est refusée ; la société a reçu le reste deux fois, aucune entrée de « À traiter » ne naît, et le virement fait n'est noté nulle part.

La société reçoit alors ces centimes deux fois. Une contrainte de la base interdit que les sommes rendues dépassent le trop retenu : sans règle, ce remboursement serait refusé à chaque passage, sans que personne le voie. Le cas est rare (une erreur de serveur de Stripe sur un remboursement, puis sa création tardive) et porte, pour chaque tentative en erreur de serveur, au plus sur ce qui restait alors à rendre : 0,30 € pour 100 paiements à 8,5 %.

**En attendant la réponse.** Les propositions n'écrivent que la part sans argent de l'option a : ce remboursement n'est jamais noté, ne change aucune somme de PILIQI et entre une seule fois dans « À traiter », que l'éditeur ferme par « Marquer traitée » (`commission-paiement-en-ligne.md`, « Arrondi et trop retenu » ; `administration-de-l-editeur.md`, l. 91 ; `demandes-repetees.md`, l. 31 ; `tables-de-la-base.md`, l. 147). Elles ne disent pas ce que l'éditeur fait de ces centimes. Quand un reste demeure, après une note partielle, ce remboursement ne le diminue pas : ce reste est encore à rendre, par une tentative ou un virement, et la société peut le recevoir une fois de plus.

**Options.**

- **a) (recommandée)** Les laisser à la société. Le remboursement n'est jamais noté et ne change aucune somme de PILIQI ; il entre une seule fois dans « À traiter », et l'éditeur le marque traité sans rien reprendre. Reprendre quelques centimes coûterait plus qu'eux, et un cabinet n'a aucun moyen de paiement. Conséquences : les sommes rendues que montre PILIQI restent celles du trop retenu, quand Stripe montre un peu plus ; chez une société dont PILIQI tient la comptabilité, le versement de Stripe qui porte ces centimes diminue aussi `4711`, qui ne se solde plus d'autant (`commission-paiement-en-ligne.md`, « Comptes de la société »).
- **b)** Les noter au-delà du trop retenu, sans rien reprendre : la contrainte qui borne les sommes rendues au trop retenu se relâche, et les sommes de PILIQI suivent celles de Stripe. La note d'un virement fait avant ce remboursement passerait elle aussi au-delà du trop retenu. L'en-tête dit alors plus rendu que dû ; la page « Abonnement » et les comptes de la société doivent dire ce trop rendu : des règles et des écrans de plus pour quelques centimes.
- **c)** Les reprendre : les déduire du prochain trop retenu à rendre à la société, ou les lui réclamer. Il faut alors garder ce que la société doit, qui ne se solde jamais si elle n'a plus de trop retenu ; une réclamation coûte plus que la somme, et un cabinet n'a aucun moyen de paiement.
- **d)** Ne plus faire de nouvelle tentative après une erreur de serveur : le reste entre dans « À traiter », et l'éditeur établit chez Stripe l'issue de la demande avant toute note, comme la documentation de Stripe le conseille avant d'employer une nouvelle clé. Le cas de la tentative suivante disparaît, pas celui du virement : Stripe peut créer le remboursement après que le virement est noté. Chaque erreur de serveur demande aussi un geste de l'éditeur. Cette option peut s'ajouter à a, b ou c.

**QW30-1 est appliquée (option a) aux 16 entrées suivantes** : `feuille-de-route.md` : 27, `abonnements.md` : 85, `administration-de-l-editeur.md` : 30, `administration-de-l-editeur.md` : 46, `administration-de-l-editeur.md` : 91, `commission-paiement-en-ligne.md` : nouveau, `conservation-et-effacements.md` : 48, `demandes-repetees.md` : 31, `emails-audit-fichiers.md` : 49, `integrations-et-paiement-en-ligne.md` : 21, `integrations-et-paiement-en-ligne.md` : 39, `integrations-et-paiement-en-ligne.md` : 64, `isolation-et-lectures.md` : 79, `isolation-et-lectures.md` : 81, `nouveau-piliqi.md` : 31, `nouveau-piliqi.md` : fin.

**QW30-2 est appliquée (option a) aux 8 entrées suivantes** : `conservation-et-effacements.md` : 41, `isolation-cabinets.md` : 58, `place-des-documents.md` : 13, `place-des-documents.md` : 14, `place-des-documents.md` : 17, `place-des-documents.md` : 25, `place-des-documents.md` : 26, `vitesse-et-tables-de-totaux.md` : 97.

**QW30-3 est appliquée (option a) aux 2 entrées suivantes** : `commission-paiement-en-ligne.md` : nouveau, `integrations-et-paiement-en-ligne.md` : 39.

**QW30-4 est appliquée (option a) aux 2 entrées suivantes** : `place-des-documents.md` : 16, `place-des-documents.md` : 26.

**QW30-5 est appliquée (option a, sa seule part sans argent) aux 6 entrées suivantes** : `administration-de-l-editeur.md` : 46, `administration-de-l-editeur.md` : 91, `commission-paiement-en-ligne.md` : nouveau, `demandes-repetees.md` : 31, `nouveau-piliqi.md` : fin, `tables-de-la-base.md` : 147.

## Ce qui attend le lot 2

Le lot 2 écrira la suite des décisions de l'éditeur sur le cabinet :

- le cabinet ne travaille et ne facture qu'avec ses clients liés ;
- la fin du dossier non lié ;
- les honoraires aux seuls clients liés ;
- la naissance du dossier à l'acceptation de l'invitation ;
- la fin du lien et ce qu'elle laisse ;
- le foyer fiscal ;
- le départ du cabinet.

Ce sont les options Q8 à Q11 de Claude et les points K1 à K7. Le lot 1 n'y touche pas.

**Lignes qui mêlent les deux lots.** Le lot 1 n'en change que sa part, et la raison de son entrée le dit.

- `cabinets.md` l. 35 : seul le renvoi vers « Un cabinet d'expertise comptable » change. La fin du lien et le départ du cabinet restent.
- `tableau-de-bord.md` l. 59 : « plateforme agréée à désigner » après la résiliation n'est pas touchée.

**Ligne laissée intacte.** `abonnements-formules.md` l. 28 (« Votre comptable ») n'a aucune entrée : « le cabinet gardant son dossier, sans lien » est la fin du dossier non lié, et rien d'autre dans la ligne ne dépend du lot 1.

**Points vus par la fusion, à reprendre avec le lot 2**

- `isolation-cabinets.md` l. 78 : la copie, à la fin du lien, des pièces jointes du cabinet chez le client n'est pas nommée dans « Comptent, seuls » de `place-des-documents.md`. Elle ne compte donc pas dans la place.
- `place-des-documents.md` l. 24 : une société suspendue ne dépose plus rien. Le dépôt du cabinet chez un client suspendu suit la règle de suspension et de résiliation du client.
- Le départ du cabinet et la fin de ses liens, avec sa ligne d'abonnement sans prix.
- La copie de la fin du lien (`echanges-cabinet-client.md` l. 29) ne prend que les pièces jointes du cabinet : celles que la société a mises dans les échanges restent chez le cabinet, leur place comptée chez elle jusqu'à dix ans après chaque envoi (QW30-2).

**Lignes de règles laissées au lot 2.** Le numéro est la ligne au commit `84734c3d`.

- `.claude/rules/abonnements-formules.md` : l. 28 (relevé C33, relevé du cabinet A49) ; l. 46 (relevé du cabinet A50)
- `.claude/rules/cabinet-hors-des-etablissements.md` : l. 39 (relevé du cabinet A31) ; l. 40 (relevé du cabinet A32)
- `.claude/rules/cabinets.md` : l. 16 (critique-du-releve §2.1 oubliée, relevé du cabinet D1) ; l. 24 (relevé du cabinet B2) ; l. 26 (relevé du cabinet A1) ; l. 35 (relevé B28, relevé du cabinet A4) ; l. 39 (relevé du cabinet A5) ; l. 51 (relevé du cabinet A7) ; l. 69 (relevé du cabinet A9) ; l. 71 (relevé du cabinet A10)
- `.claude/rules/catalogue.md` : l. 76 (relevé du cabinet B13)
- `.claude/rules/conservation-et-effacements.md` : l. 34 (relevé du cabinet A51) ; l. 52 (relevé B23)
- `.claude/rules/declaration-de-tva.md` : l. 32 (relevé du cabinet A41)
- `.claude/rules/demandes-repetees.md` : l. 23 (relevé du cabinet A43) ; l. 26 (relevé du cabinet A44) ; l. 27 (relevé du cabinet A45)
- `.claude/rules/documents-de-vente.md` : l. 109 (relevé du cabinet B12)
- `.claude/rules/ecrans.md` : l. 100 (relevé C42, relevé du cabinet A48)
- `.claude/rules/emails-audit-fichiers.md` : l. 86 (relevé du cabinet A46) ; l. 91 (relevé du cabinet A47)
- `.claude/rules/equipe-du-cabinet.md` : l. 16 (relevé du cabinet A11) ; l. 24 (relevé du cabinet A12) ; l. 30 (relevé du cabinet A13) ; l. 59 (relevé du cabinet A14) ; l. 60 (relevé du cabinet A15) ; l. 61 (relevé du cabinet A16) ; l. 63 (relevé du cabinet A17) ; l. 65 (relevé du cabinet B5) ; l. 66 (relevé du cabinet A18) ; l. 67 (relevé du cabinet B6) ; l. 69 (relevé du cabinet A19) ; l. 72 (relevé du cabinet A20) ; l. 76 (relevé du cabinet A21)
- `.claude/rules/facture-electronique.md` : l. 28 (relevé du cabinet A40)
- `.claude/rules/inscription-et-verification.md` : l. 71 (relevé du cabinet B4)
- `.claude/rules/isolation-cabinets.md` : l. 39 (relevé du cabinet B10) ; l. 49 (relevé du cabinet A33) ; l. 54 (relevé du cabinet A34) ; l. 62 (relevé du cabinet A35) ; l. 77 (relevé du cabinet A36)
- `.claude/rules/isolation-et-lectures.md` : l. 36 (relevé du cabinet A37) ; l. 72 (relevé du cabinet A38) ; l. 83 (relevé du cabinet A39)
- `.claude/rules/methodes-du-cabinet.md` : l. 21 (relevé du cabinet A42)
- `.claude/rules/missions-du-cabinet.md` : l. 15 (relevé du cabinet A27) ; l. 18 (relevé du cabinet A28) ; l. 46 (relevé du cabinet A29) ; l. 47 (relevé du cabinet B9) ; l. 50 (relevé du cabinet A30)
- `.claude/rules/paiements-et-avoirs.md` : l. 48 (relevé du cabinet B11)
- `.claude/rules/production-comptable-du-cabinet.md` : l. 16 (relevé du cabinet A22) ; l. 22 (relevé du cabinet A23) ; l. 27 (relevé du cabinet A24) ; l. 28 (relevé du cabinet B7) ; l. 30 (relevé du cabinet B8) ; l. 31 (relevé du cabinet A25) ; l. 33 (relevé du cabinet A26)
- `.claude/rules/tableau-de-bord.md` : l. 50 (relevé du cabinet A52)
- `.claude/rules/vitesse-et-tables-de-totaux.md` : l. 40 (relevé du cabinet A53) ; l. 41 (relevé du cabinet A54) ; l. 70 (relevé du cabinet A55)
- `CLAUDE.md` : l. 96 (relevé du cabinet B1)

**Points d'étude laissés au lot 2**

- relevé du cabinet : N1, N2, N3, N4, N5, N6, PO1, PO2, PO7, PO8, PO9, PO10, PO13, PO14, PO15
- critique du relevé : B1
- critique du cabinet : K1, K2, K3, K4, K5 (sa part du lot 1, la ligne d'abonnement sans prix, est faite), K6, K7, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C14, C16, C18, C19, C23
- critique-du-releve §2.2 : dossier non lié à migrer
- critique-du-releve §2.3 : honoraires après la fin du lien
- critique-du-releve §2.4 : CMF L. 561-5 et L. 561-12
- critique-du-releve §2.5 : pages du dossier non lié, écrans du dossier
- critique-du-releve §2.6 : tables des dossiers du cabinet, garde des seuls clients sur PILIQI
- critique-du-releve §2.7 : encaissement pour un client
- critique-du-releve §2.8 : facturation des honoraires, lignes communes

## Écrans, tables et tests que ces règles demanderont

Rien n'est dessiné ici. Chaque écran nouveau ou changé attend son image acceptée par l'éditeur avant d'être codé (protocole n° 8 ; règle « Écrans » de `commission-paiement-en-ligne.md` et dernière ligne de `nouveau-piliqi.md`). Chaque geste a son test en navigateur (protocole n° 3).

### Écrans

**Ce que voient la société et ses comptes**

- La carte « Changer vos fonctions et vos options » et la page publique des abonnements : huit fonctions, « Paiement par lien » nommé dans le forfait avec sa bulle « i », qui dit la commission au prix lu au moment de l'affichage, ou « Aucune commission pour PILIQI » à 0 €.
- Les conditions générales : la commission, sa retenue par Stripe, sa facture du mois, et la gratuité du cabinet, sans jamais dire que l'Ordre l'a validée.
- La connexion du compte Stripe, page « Intégrations » : la case d'acceptation de la commission, sans laquelle le bouton reste grisé, absente à 0 €, et le texte de la bulle.
- La page « Paiement en ligne » de l'établissement, pour le propriétaire et le responsable. Elle a trois textes : avec TVA, sans TVA dans le territoire, et à 0 €. Aucune autre page d'un établissement ne montre la commission.
- La page « Abonnement » de la société :
  - la barre de la place, pleine au-delà de 100 %, avec « 0 Mo restant » ;
  - la phrase sur les dépôts du comptable ;
  - la phrase du trop retenu de commission ;
  - les factures des commissions et les factures complémentaires dans « Factures de PILIQI ».
- Les alertes de la place :
  - le texte propre de la place pleine quand elle naît d'un envoi du comptable ;
  - les messages qui disent « vos nouveaux dépôts ».
- « À attribuer » et « Importer en charge » : la facture des commissions arrive comme toute facture de PILIQI, avec le type « Frais bancaires » prérempli.
- Le PDF de la facture des commissions et celui de la facture complémentaire, au même calcul : une ligne par paiement, au prix HT figé au passage et au taux du jour du paiement, le récapitulatif par taux, la remise d'une hausse légale du taux, taux par taux, s'il y en a une, « Retenu par Stripe », « Trop retenu à rendre », « payée », jamais « rendu ».

**Ce que voit le cabinet**

- La page « Abonnement » du cabinet : sa ligne sans prix, ses factures des commissions, sa place utilisée, sans barre ni limite.
- La page de l'invitation d'un cabinet, vue par la société invitée : la phrase de la place.
- Les échanges du dossier, côté société, « Paie » compris : une pièce jointe refusée place pleine, avec son message, comme tout dépôt de la société.
- « À faire » du cabinet : aucune entrée du moyen de paiement, de la carte, du mandat, d'une facture en retard, d'une suspension pour impayé, des seuils des factures, du renouvellement de l'année, du compte de plus ni de la place. Seule reste « changement de prix annoncé », pour la commission.

**Ce que voit l'éditeur**

- L'onglet « Commissions » de « Factures de PILIQI », lu par tout opérateur, jamais par un compte limité à l'approbation :
  - les totaux de chaque mois, de toutes les sociétés et par société ;
  - la liste des commissions d'un mois, par page ;
  - la recherche d'une société par SIREN ou dénomination.
- Les statistiques : le total des commissions de chaque mois, toutes sociétés additionnées.
- « À traiter » :
  - le trop retenu dont le remboursement échoue depuis trente jours, que bloque un compte Stripe déconnecté ou qu'arrête un remboursement fait hors de PILIQI : société et numéro de la facture, jamais le reste à rendre, que montre la note de son virement ;
  - chaque remboursement de commission fait hors de PILIQI : société, référence PILIQI du paiement, date et montant ; celui d'une commission que le rapprochement ne trouve pas n'a pas d'entrée à lui, l'entrée de son `fee_` valant pour lui ;
  - chaque remboursement de PILIQI qui dépasse le reste de son en-tête, jamais noté : société, référence PILIQI du paiement, date et montant ;
  - chaque commission sans passage (« Aucun passage ») ou dont le paiement ne se lit plus (« Paiement illisible, compte déconnecté ») : `fee_` de la commission de Stripe, seul identifiant de Stripe d'une entrée, date du paiement, somme retenue et société, ou « compte inconnu » ; l'entrée d'un paiement illisible donne aussi la référence PILIQI et la société de chaque commission possible de ce paiement, déjà née chez PILIQI (même compte connecté, `fee_` nul, date à un jour près, quelle que soit la somme retenue, lues sur un index partiel (compte connecté, date) des seules commissions au `fee_` nul), avec « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. », ou dit « Aucune commission possible de ce paiement chez PILIQI. » ;
  - l'écart du rapprochement de chaque nuit : société et référence PILIQI de sa commission, `fee_` de sa commission, date du paiement et sommes retenues par PILIQI et par Stripe ;
  - « Marquer traitée », par un seul opérateur, sur chaque entrée hors celle d'un trop retenu, qui se ferme dans la transaction qui fait passer son en-tête à « rendu » et sur laquelle ce geste se refuse.
- Le geste à deux opérateurs qui note le virement du trop retenu, ou la part qu'un remboursement fait hors de PILIQI en a déjà rendue : montant, date, référence ; il montre le reste à rendre, lu dans le contexte de la société.
- Le forfait propre d'une société, qui peut changer pour elle le prix de la commission, 0 € compris.

**Démonstration publique (la maquette)**

- La bulle de « Paiement par lien » au prix de ses données fixes, et le plafond avec les huit fonctions.

### Tables et base

- **`commissions_paiement_en_ligne`** : table de l'établissement (`BelongsToEtablissement`, avec `societe_id`), une ligne par commission, née de la notification de la session payée ou du rapprochement, jamais d'un formulaire.
  - Champs : uuid ; identifiant du compte connecté ; `payment_intent` ; `ch_` et `fee_`, nuls à la naissance ; référence PILIQI du paiement ; nom et code de l'établissement, figés ; prix HT figé au passage, taux du jour du paiement, somme retenue et somme rendue en centimes ; territoire, date, mois (calendrier de Paris) ; état (« retenue », « facturée », « rendue en partie », « rendue »).
  - Clés composées :
    - vers `paiements_en_ligne` (le passage), par (etablissement_id, paiement_en_ligne_id) ;
    - vers l'établissement, par (societe_id, etablissement_id) ;
    - vers `factures_editeur`, par (societe_id, facture_editeur_id).
  - Unicités : (etablissement_id, id) ; (etablissement_id, uuid) ; (societe_id, id) ; (societe_id, payment_intent) ; (etablissement_id, paiement_en_ligne_id) ; (societe_id, `fee_`) quand il est connu.
  - Index : (societe_id, etablissement_id) ; (societe_id, facture_editeur_id) ; (societe_id, mois, date, id) ; (mois, date, id) ; (compte connecté, payment_intent), et, partiels, (compte connecté, `fee_`) et (compte connecté, date) des seules commissions au `fee_` nul, ce dernier écrit dans `vitesse-et-tables-de-totaux.md` (l. 88), tous trois lus par la seule fonction de « Naissance ».
  - Contraintes de contrôle : aucun montant négatif ; somme rendue au plus la somme retenue ; mois celui de la date ; facture non nulle dès l'état « facturée ».
  - Déclencheurs : prix HT, taux, somme retenue, références, date, mois, territoire, établissement, société et passage figés ; `ch_`, `fee_` et facture écrits une seule fois ; somme rendue qui ne fait que croître ; état qui ne fait qu'avancer.
  - Sécurité au niveau des lignes ; le rôle de PILIQI lit, ajoute et met à jour, jamais ne supprime.
  - Gardée dix ans, sans purge.
- **`paiements_en_ligne`** (le passage) : il garde aussi, figés, le prix HT et le taux de la commission, sa session et l'identifiant du compte connecté, avec l'index (compte connecté, session) que lit la seule fonction du rapprochement.
- **`commissions_mois`** : table de la société (`BelongsToSociete`), une ligne par société et par mois.
  - Contenu : nombre, total HT, somme retenue, somme rendue chez Stripe.
  - Unicités (societe_id, id) et (societe_id, mois) ; index (mois, societe_id).
  - Tenue dans la transaction de chaque commission et de chaque remboursement de PILIQI noté, jamais par un virement ni par une part rendue hors de PILIQI, verrouillée en dernier.
  - Recomptée chaque nuit contre les seules commissions de son mois, chaque écart corrigé et écrit aux journaux du système.
  - Aucune lecture d'un établissement ne la lit.
- **`trop_retenus_commissions`** : table de la société, une ligne par facture des commissions qui a un trop retenu.
  - Champs : uuid ; trop retenu, rendu chez Stripe, rendu par l'éditeur (virement ou part rendue hors de PILIQI), reste (colonne calculée) ; date du premier échec ; rang de la dernière tentative et instant de la tentative en cours ; état (« à rendre », « en échec », « à traiter », « rendu ») ; uuid de l'entrée de « À traiter ».
  - Clé composée (societe_id, facture_editeur_id) vers `factures_editeur` ; unicités (societe_id, id), (societe_id, uuid), (societe_id, facture_editeur_id).
  - Contraintes : aucun montant négatif ; sommes rendues au plus le trop retenu ; « rendu » si et seulement si le reste est nul ; « à traiter » avec son entrée et sans tentative en cours.
  - Index partiel de la file (état, date du premier échec), lu par la fonction qui liste les sociétés qu'une tâche doit traiter.
  - Déclencheurs : trop retenu, facture et société figés ; sommes rendues qui ne font que croître ; date du premier échec et entrée de « À traiter » écrites une seule fois.
- **`trop_retenus_mouvements`** : table de la société, en ajout seul, verrouillée sur son en-tête : une ligne par remboursement de PILIQI noté, tentative en échec, virement noté ou part rendue hors de PILIQI notée.
  - Champs : sorte, montant, rang et clé d'idempotence, `fr_`, code de l'erreur, référence du virement ou de la part rendue, deux opérateurs.
  - Un remboursement noté change l'en-tête, la commission et `commissions_mois` ; un échec, un virement ou une part rendue hors de PILIQI, l'en-tête seul, hors la fin de son entrée de « À traiter » à « rendu », écrite juste après l'en-tête, `commissions_mois` restant verrouillée en dernier.
  - Clés composées vers l'en-tête et vers `commissions_paiement_en_ligne` (nulle pour un virement et une part rendue hors de PILIQI) ; une contrainte par sorte ; unicités (societe_id, id) et (societe_id, `fr_`) ; index de chaque clé.
  - Le rôle de PILIQI lit et ajoute, jamais ne change ni ne supprime.
- **`tarifs_abonnement` et `tarifs_propres`** : une ligne datée pour le prix HT de la commission. Dans le forfait propre, 0 € est permis.
- **`fonctions_societe`** : le paiement par lien, au forfait, n'y a jamais de période.
- **`factures_editeur`** :
  - elle reçoit les factures des commissions et les factures complémentaires ;
  - son unicité (societe_id, id) est la cible de la clé composée des commissions.
- **Ligne d'abonnement de chaque société** (table de l'abonnement) : celle d'un cabinet n'a ni prix ni moyen de paiement, ce que la base garantit (`tables-de-la-base.md`, l. 226).
- **`place_documents`** et sa fonction qui ajoute un envoi :
  - un envoi du cabinet lié ou de l'expert-comptable déclaré est toujours accepté, même au-delà de la place comprise ;
  - la fonction note les seuils de 80 % et de la place pleine ;
  - elle verrouille la ligne de la société cliente, jamais celle du cabinet ;
  - elle ne rend au cabinet que l'acceptation de l'envoi ;
  - la politique de lecture refuse le contexte posé par le geste d'un compte d'un cabinet.
- **Fonctions de la base** (`SECURITY DEFINER`, propriété du rôle des migrations, `search_path` fixé, exécutées par le seul rôle de PILIQI) :
  - celle de « Naissance », qui trouve la société et la commission par le compte connecté et `fee_` ou `payment_intent`, et ne rend que deux uuid ; pour un paiement illisible, elle trouve sur l'index partiel (compte connecté, date) des seules commissions au `fee_` nul les commissions possibles de ce paiement (même compte connecté, date à un jour près, quelle que soit la somme retenue), dont elle ne rend que ces deux uuid, la référence se lisant dans le contexte de chaque société ;
  - celle du rapprochement, qui trouve le passage par le compte connecté et la session, et ne rend que trois uuid ;
  - celle du compte connecté, qui, sur l'unicité de l'identifiant d'un compte encore connecté, ne rend que l'uuid de sa société, et seulement si ce compte n'est pas « à confirmer » et que sa dernière confirmation, que seule une reconnexion confirmée renouvelle, précède le paiement, jamais d'après la date de création de sa ligne, pour l'entrée de « À traiter » d'une commission sans passage ou d'un paiement illisible ;
  - celle qui écrit une alerte de l'éditeur, qui, pour une alerte de la commission, rend l'uuid de l'alerte de même nature et de même référence qui existe déjà, ouverte ou fermée, et ferme l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu », seulement si sa référence est l'uuid d'un en-tête de la société du contexte, qu'elle lit sous son verrou à l'état « rendu », et refuse sinon, cette fermeture ne se demandant que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, et écrit une seule fois l'alerte d'un `fr_` de PILIQI qui dépasse le reste de son en-tête, jamais noté ;
  - celles qui listent les sociétés de la facture du mois et de la file du trop retenu ;
  - celle de l'onglet « Commissions », qui vérifie elle-même le contexte de l'espace de l'éditeur, refuse un compte limité à l'approbation, ne rend que les colonnes nommées et inscrit chaque lecture au journal de l'éditeur ;
  - chacune avec, sur chaque table qu'elle lit, sa politique `FOR SELECT` du rôle des migrations, sans laquelle elle ne rendrait aucune ligne.
- **Note du virement d'un trop retenu**, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue : procédure de l'éditeur à deux opérateurs, dans le contexte de la seule société visée, qui n'écrit que les deux tables du trop retenu, hors la fin de son entrée de « À traiter » par la fonction qui écrit une alerte de l'éditeur, jamais `commissions_mois` ; elle seule montre le reste à rendre.
- **Journaux et jetons** :
  - Journal d'audit de la société : l'acceptation de la commission, chaque facture des commissions émise avec son trop retenu à rendre, chaque somme rendue et chaque envoi du comptable.
  - Notifications `application_fee.*` : reçues à l'adresse des seuls événements du compte de la plateforme, avec son propre secret, et gardées, réduites, dans le journal de la société de la commission qu'elles visent ; sans commission trouvée, gardées dans aucun journal de société, sans nouvel essai, le rapprochement de la nuit reprenant le paiement.
  - Jeton unique : l'acceptation de la commission ; « Marquer traitée » de l'éditeur, inscrit au journal de l'éditeur.
  - Clé d'idempotence de Stripe : une par tentative de remboursement d'un trop retenu (facture, commission, rang), après la relecture chez Stripe de chaque commission de la facture ; chaque remboursement porte aussi, dans ses métadonnées chez Stripe, l'uuid de l'en-tête du trop retenu, qui le distingue d'un remboursement fait hors de PILIQI.
- **Table des alertes de l'éditeur** : pour chaque entrée de « À traiter » de la commission, sa nature et sa référence (uuid de l'en-tête du trop retenu, `fr_` ou `fee_`) dans deux colonnes, jamais montrées, hors le `fee_` d'une commission sans passage, d'un paiement illisible ou d'un écart, uniques ensemble sur toutes ses lignes, fermées comprises.
- **`app:verifier-isolation`** : il contrôle les clés et la société de chaque ligne des quatre tables nouvelles.
- **Place des documents** : la pièce jointe que la société met dans un échange de son cabinet garde chez elle sa ligne d'envoi, « Paie » compris, comptée dans sa place et dans la somme de la nuit, et gardée dix ans après son écriture, sans l'effacement des 30 jours, puis effacée par la fonction unique des effacements, dans le contexte de la société, sa place rendue ; le fichier rangé chez le cabinet ne compte pas.

### Tests

Ils sont tirés des règles « Tests » de `commission-paiement-en-ligne.md` et de `place-des-documents.md`, de la ligne des tests de `integrations-et-paiement-en-ligne.md`, des tests de la file « À traiter » de `administration-de-l-editeur.md` (l. 91) et de ceux de la fonction qui écrit une alerte de l'éditeur (`tables-de-la-base.md`, l. 147).

- **Montant et annonce**
  - Somme retenue par territoire, au prix HT et au taux du jour de la session, figés sur le passage.
  - À 0 € : ni commission, ni case, et la bulle de 0 €.
  - Au prix d'un forfait propre : bulle, case et page « Paiement en ligne » à ce prix.
  - Jamais la commission sur la page du lien, sa fenêtre ni son e-mail.
- **Naissance**
  - Une seule commission par passage : notification rejouée, deux événements, session puis rapprochement, `application_fee.created` avant la session, sans nouvel essai, la commission complétée par le rapprochement.
  - Rapprochement : commission née sur son passage retrouvé ; sans passage, ou paiement illisible d'un compte déconnecté, « À traiter » une seule fois, même après « Marquer traitée », et rien de créé ni de complété, chaque entrée avec le texte de son cas, avec la société quand la dernière confirmation de son compte précède le paiement, sinon « compte inconnu » (compte « à confirmer », reconnecté depuis à une autre société, ou compte connecté par une société, débranché, connecté par une autre qui reçoit le paiement, débranché, puis reconnecté par la première sur sa ligne).
  - Remboursements de commission lus par le rapprochement dans les événements `application_fee.refunded` de la plateforme, créés depuis son dernier passage, avec sa marge, quelle que soit la date de leur commission.
  - Entrées de « À traiter » : le texte de chaque entrée ; le `fee_` montré dans celles d'une commission sans passage, d'un paiement illisible et d'un écart, chacune le sien, et dans aucune autre ; « Marquer traitée » : l'entrée close, restée ouverte sans ce geste, et refusé sur l'entrée d'un trop retenu ; celle-ci fermée dans la même transaction que le passage de son en-tête à « rendu », par une note et par un remboursement de PILIQI noté, jamais sans lui, encore ouverte après une note refusée ou partielle, la note suivante montrant le reste juste ; sa fermeture refusée par la fonction pour l'en-tête d'une autre société et pour un en-tête qui n'est pas « rendu » ; un en-tête sans entrée passé à « rendu » sans elle ni refus ; une seconde entrée de même nature et de même référence refusée.
  - Paiement illisible : une commission possible, plusieurs, dont deux de sociétés différentes, ou aucune ; une commission au `fee_` connu ou datée à plus d'un jour d'écart jamais proposée ; une commission d'une autre somme retenue proposée quand même ; la recherche lue sur l'index partiel, où une commission au `fee_` connu n'est jamais.
  - Remboursement fait hors de PILIQI d'une commission sans passage, puis d'un paiement illisible, vu par le rapprochement à travers l'événement : sans seconde entrée ni texte vide.
  - Écart : l'entrée nomme la société et la référence de sa commission, même pour un compte connecté depuis à une autre société, et montre le `fee_` de sa commission et les sommes retenues par PILIQI et par Stripe.
  - Acompte puis solde.
  - Trop-perçu, plusieurs factures payées ensemble.
  - Refus, abandon, expiration, litige gagné.
  - Paiement non enregistré (établissement fermé).
  - Date et mois au calendrier de Paris : un paiement à 22 h, heure de la Guadeloupe, le dernier jour du mois, facturé le mois suivant.
- **Changement de prix ou de taux** : passage ouvert expiré à la date d'effet ; passage payé juste avant, facturé au prix HT figé et au taux du jour du paiement ; taux plus bas, trop retenu rendu ; taux plus haut, la plus petite remise qui garde le TTC de ce taux au plus ce que Stripe a retenu sur ses lignes ; facture à deux taux (100 paiements à 8,5 % retenus 0,22 € et 100 à 21 % retenus 0,24 €) : remise de 0,17 € HT sur le seul taux de 21 % et 0,31 € rendus, jamais une compensation entre taux ; prix de 0 € qui prend fin.
- **Facture du mois**
  - TVA calculée par taux, avec et sans trop retenu ; « Trop retenu à rendre », jamais « rendu ».
  - Statut « Encaissée » par jour de retenue, ses montants par taux faisant le TTC de la facture.
  - Remboursement partiel réparti : une commission rendue en entier, puis une autre en partie.
  - Commission relue chez Stripe avant chaque tentative ; réponse perdue puis nouvelle tentative, sans second remboursement ; erreur 500 rejouée puis tentative de rang suivant ; tentative en cours reprise au bout d'une heure ; même `fr_` noté une seule fois.
  - Remboursement fait hors de PILIQI (sans l'uuid de l'en-tête dans ses métadonnées), avant la facture, après elle et sur une commission sans trop retenu, vu par la relecture, la notification et le rapprochement, celui-ci par l'événement, notification perdue, d'une commission plus ancienne que sa marge : jamais noté, entré une seule fois dans « À traiter », l'en-tête passé à « à traiter » sans plus aucune tentative, puis sa part rendue notée par deux opérateurs ; tentative limitée au plus petit du reste et de ce que Stripe peut encore rendre.
  - Remboursement fait hors de PILIQI pendant une tentative à réponse perdue ou en erreur 500 : l'en-tête passé à « à traiter » seulement après la relecture, le `fr_` de PILIQI noté, puis le virement du seul reste noté ; la note refusée sur un en-tête qui n'est pas « à traiter ».
  - Remboursement de PILIQI d'une tentative en erreur 500, vu après le virement du reste, après une tentative qui l'a soldé ou, d'un centime au-delà du reste, après une note partielle, par la notification puis par le rapprochement : jamais noté, une seule entrée dans « À traiter », aucune somme changée.
  - Échec puis nouvel essai ; trente jours après le premier échec ; compte déconnecté ; plus aucune tentative après « À traiter » ; virement noté par deux opérateurs, dans le contexte de la seule société visée, puis vérification de la nuit sans écart de `commissions_mois`.
  - Contraintes et déclencheurs des quatre tables.
  - Commission trouvée après la facture de son mois, envoyée sur une facture complémentaire.
  - Société suspendue, résiliée, à l'année, et cabinet.
- **Comptes de la société**
  - `4711` soldé.
  - Avec et sans « Charges », avec et sans TVA déductible, territoire sans TVA.
  - Type « Frais bancaires » prérempli.
- **Isolation**
  - Aucune commission d'un autre établissement ou d'une autre société n'est lue ni changée.
  - Une notification `application_fee.*` d'un compte inconnu ou d'une autre société est ignorée.
  - La fonction de l'éditeur ne rend que ses colonnes, sur chaque liste et chaque total, inscrit chaque lecture au journal et se refuse hors du contexte de l'espace de l'éditeur et à un compte limité à l'approbation.
  - Un envoi du cabinet ne lit jamais la place ; un envoi sans lien ou d'un cabinet inactif se refuse sans rien écrire.
- **Place des documents**
  - Côté société : un envoi permis et un refusé, par un compte de la société, de chaque sorte qui compte, pièce jointe d'un échange de son cabinet comprise ; les natures qui ne comptent jamais, même déposées par le cabinet lié.
  - Côté comptable : un envoi du cabinet lié et un de l'expert-comptable déclaré, acceptés à place pleine, puis un dépôt de la société refusé.
  - Pièce jointe d'un échange « Paie » comptée et refusée place pleine ; échange passé en « Paie » après l'envoi, sa place inchangée ; pièce jointe du cabinet dans un échange « Paie », jamais comptée chez le client.
  - Ligne d'envoi d'une pièce jointe d'un échange du cabinet gardée au-delà des 30 jours, puis effacée dix ans après son écriture, sa place rendue, sans rien lire chez le cabinet.
  - Limites de chaque envoi, pour le comptable comme pour la société : un fichier de 10 Mo accepté et un d'un octet de plus refusé, dix fichiers acceptés et onze refusés.
  - Barre et seuils : place au-delà de 100 % ; seuils notés par un envoi du comptable ; alerte partie dans le contexte de la société, jamais au cabinet.
  - Après le retrait de « Stockage » : l'envoi du comptable accepté, le dépôt de la société refusé.
  - Ligne de la société cliente verrouillée et changée, jamais celle du cabinet.
- **Concurrence** (groupe `concurrence`)
  - Deux notifications du même paiement.
  - Une notification et le rapprochement de la nuit.
  - `application_fee.created` et la notification de la session en même temps.
  - Deux tentatives de remboursement du même trop retenu, une seule partant ; `application_fee.refunded` pendant une tentative ; deux « Marquer traitée » de la même entrée, un seul inscrit.
  - Deux notes du même en-tête du trop retenu approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste : son entrée de « À traiter » fermée une seule fois, sans interblocage.
  - Un envoi du cabinet et un dépôt de la société en même temps : l'envoi du cabinet toujours accepté, le dépôt de la société selon l'ordre des verrous, sans interblocage.
- **Navigateur** (`tests/Browser`) : un test pour chaque geste des écrans ci-dessus.
  - Côté société : la bulle, la case de la connexion, la page « Paiement en ligne », l'import de la facture des commissions, les pages « Abonnement » de la société et du cabinet, la page de l'invitation.
  - Côté éditeur : l'onglet « Commissions » et sa liste, les entrées de « À traiter » (trop retenu, remboursement fait hors de PILIQI, remboursement de PILIQI qui dépasse le reste, commission sans passage, paiement illisible, écart) et leur « Marquer traitée », et la note du virement ou de la part rendue hors de PILIQI par deux opérateurs.
