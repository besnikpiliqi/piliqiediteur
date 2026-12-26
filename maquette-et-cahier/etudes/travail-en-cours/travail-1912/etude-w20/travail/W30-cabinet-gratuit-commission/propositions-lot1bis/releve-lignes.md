# W30 · lot 1 bis · relevé des lignes des règles que touche la décision

**État au tour 2.** Ce relevé a été fait sous la première forme de la décision (0,22 € TTC aux seuls établissements à 8,5 %, 0,20 € HT ailleurs, soit 0,24 € TTC en métropole et en Corse, question nouvelle numérotée QW30-14). Ses verdicts ligne par ligne restent pour la couverture, mais l'en-tête ci-dessous, le complément « 0,22 € TTC partout » de la fin et `releve-complement.tsv` disent l'état actuel ; le texte nouveau de chaque ligne est dans `proposition.json`. Les questions sont QW30-6 bis et QW30-7 bis (`questions-lot1bis.md`), jamais QW30-14.

Copie lue : `/tmp/claude-0/s/776445562285/scratchpad/regles-w30` (commit 348f0bf0, règles W30 lot 1 appliquées), numéros de ligne de cette copie. Rien n'y est écrit. Le tableau complet, une ligne par ligne des règles, est dans `releve-lignes.tsv` ; ses débuts de ligne sont lus dans la copie, jamais retapés.

## La décision et ce que Claude en tire

- Décision de l'éditeur : la commission est de 0,22 € TTC par paiement réussi par un lien, partout (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon), cabinet compris, TVA comprise ; rien n'est jamais rendu ; Stripe retient 0,22 € partout ; le HT se tire des 0,22 € au taux du territoire de l'établissement du paiement ; « 0,20 € HT » disparaît des règles, hors les factures en plus d'`abonnements-formules.md` l. 33 ; le montant ne s'écrit que dans `commission-paiement-en-ligne.md`. (Au relevé : 0,22 € TTC aux seuls établissements à 8,5 %, 0,20 € HT ailleurs, soit 0,24 € TTC : remplacé.)
- Décision de Claude, option recommandée : 1. le prix est une somme TTC datée de `tarifs_abonnement` ou du forfait propre, figée au passage ; 2. la facture du mois se tire, taux par taux, de ce que Stripe a retenu : HT = le plus haut B tel que B + arrondi(B × taux) ne dépasse pas la somme retenue, TVA = somme − HT, le HT exact quand il existe ; 3. sans HT exact, la société paie exactement ce que Stripe a retenu, et le centime de TVA de plus est toujours à la charge de l'éditeur, pris sur son HT (option a de QW30-6 bis depuis le tour 4 ; la TVA contenue arrondie au plus près est l'option e), jamais un remboursement ni un montant de l'arrondi (la piste du BT-114 de −0,01 € est écartée par la recherche) ; 4. une hausse légale du taux se calcule de même ; 5. tout le mécanisme du trop retenu disparaît, P4 et la détection d'un remboursement fait à la main chez Stripe restent, son avoir posé en QW30-7 bis ; 6. annonce « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » ; 7. lignes conformes à l'article 242 nonies A de l'annexe II du CGI et aux règles de calcul de la facture électronique, l'écart d'une ligne à quantité × prix unitaire et la TVA des avoirs soumis au contrôle d'avant le code (W30-3, QW30-6 bis, QW30-7 bis) ; 8. écritures de la société selon ce calcul, la commission remboursée attendant son avoir en `4711` (tour 2).

## Méthode

- Recherche par script (`outils/chercher.py`) de 61 termes dans les 59 fichiers de règles, `CLAUDE.md` et la feuille de route : 788 lignes trouvées.
- Filtre fort (commission, trop retenu, `application_fee`, `fr_`, QW30, montants, retenue par Stripe…) : 155 lignes, chacune lue à l'endroit du mot trouvé, en entier quand elle touche la commission, et jugée.
- Seconde passe (`outils/seconde-passe.py` : hors taxes, forfait propre, `tarifs_propres`, « Encaissée », avoir et factures de PILIQI, prix unitaire, `tarifs_abonnement`, `factures_editeur`, « À traiter ») et lecture ci-dessous : 22 lignes de plus jugées.
- Contrôle du script `outils/produire.py` : chaque ligne du filtre fort a exactement un verdict, chaque ligne citée existe dans la copie ; manquantes : 0.
- Les 625 autres lignes de la recherche large (arrondi, remise, rendu, virement, deux opérateurs, trente jours, métadonnées, « À traiter », TTC…) sont dans des règles de ventes, d'achats, de caisse, de TVA, de banque, de fichiers reçus ou du cabinet, sans lien avec la commission : un contrôle de ces termes dans les fichiers cibles n'en a trouvé aucune qui la touche.
- Lecture en entier, par `outils/sans-verdict.py`, de chaque ligne sans verdict des onze fichiers demandés en entier (administration de l'éditeur, vitesse, demandes répétées, paiement en ligne, abonnements, formules, comptabilité, e-mails et journal, lectures hors portée, conservation, nouveau PILIQI), pour ce qu'aucun mot ne trouve (listes de gestes à deux, de jetons, de tâches de la nuit, d'alertes, verrous, droits des clés de Stripe, prix hors taxes) ; quelques lignes très longues y sont lues jusqu'à 600 à 1 200 caractères, leur fin contrôlée par script pour ces sujets ; `commission-paiement-en-ligne.md` lu en entier ; `tables-de-la-base.md` et `cabinets.md` pour leur partie commission. Cette lecture a ajouté des verdicts à `comptabilite.md` l. 18, 49 et 68, `comptabilite-cloture-banque-et-tresorerie.md` l. 47 et 59, `tableau-de-bord.md` l. 47 et `conservation-et-effacements.md` l. 47 et 52 (lignes de `4711` et de Stripe) ; rien d'autre n'y touche la commission.
- Vérification des totaux (`outils/atteignables.py`, `outils/verifier-chiffres.py`, retenue arrondie au centime supérieur comme aujourd'hui) : à 8,5 % et 0,22 €, 7,85 % des totaux de 1 à 2 000 paiements n'ont aucun B exact (9, 20, 27, 38, 56, 67, 85, 103…), le total un centime au-dessus et celui un centime au-dessous étant toujours atteignables ; à 20 % et 0,24 €, et à 0 %, tous ont leur B.

## Nombres

| Verdict | Lignes |
|---|---|
| à changer | 42 |
| dépend | 7 |
| reste juste | 112 |
| hors sujet | 16 |
| total jugé | 177 |

« dépend » : la ligne reste juste ou change selon la recherche (points 3 et 7) ou la question nouvelle alors numérotée QW30-14 (point 5), devenue QW30-7 bis.

## Tailles des fichiers touchés (`LC_ALL=C.UTF-8 wc -m`, limite 40 000)

Tailles avant la proposition, dans la copie lue. Les tailles après sont à la fin du complément « 0,22 € TTC partout ».

| Fichier | Caractères | Marge | Lignes à changer | Lignes qui dépendent |
|---|---|---|---|---|
| `.claude/feuille-de-route.md` | 23949 | 16051 | 1 | 0 |
| `.claude/rules/abonnements-formules.md` | 37173 | 2827 | 2 | 0 |
| `.claude/rules/abonnements.md` | 38202 | 1798 | 1 | 2 |
| `.claude/rules/activites-et-limites.md` | 12201 | 27799 | 1 | 0 |
| `.claude/rules/administration-de-l-editeur.md` | 39989 | 11 | 5 | 0 |
| `.claude/rules/charges-et-tva.md` | 27794 | 12206 | 0 | 2 |
| `.claude/rules/commission-paiement-en-ligne.md` | 39981 | 19 | 14 | 0 |
| `.claude/rules/comptabilite.md` | 28345 | 11655 | 0 | 1 |
| `.claude/rules/conservation-et-effacements.md` | 13849 | 26151 | 1 | 0 |
| `.claude/rules/demandes-repetees.md` | 21417 | 18583 | 1 | 0 |
| `.claude/rules/emails-audit-fichiers.md` | 34115 | 5885 | 1 | 0 |
| `.claude/rules/facture-electronique.md` | 36126 | 3874 | 0 | 1 |
| `.claude/rules/integrations-et-paiement-en-ligne.md` | 38875 | 1125 | 5 | 0 |
| `.claude/rules/isolation-et-lectures.md` | 30006 | 9994 | 2 | 0 |
| `.claude/rules/lois-a-relire-suite.md` | 5559 | 34441 | 2 | 1 |
| `.claude/rules/nouveau-piliqi.md` | 17477 | 22523 | 2 | 0 |
| `.claude/rules/paiements-et-avoirs.md` | 23639 | 16361 | 1 | 0 |
| `.claude/rules/tables-de-la-base.md` | 39991 | 9 | 2 | 0 |
| `CLAUDE.md` | 23362 | 16638 | 1 | 0 |

Marges très courtes : `tables-de-la-base.md` (9), `administration-de-l-editeur.md` (11), `commission-paiement-en-ligne.md` (19) ; le retrait du trop retenu y libère de la place, à prendre avant tout ajout.

## Marques à changer

- QW30-1 (7 lignes) : abonnements.md l. 85, administration-de-l-editeur.md l. 30, administration-de-l-editeur.md l. 91, commission-paiement-en-ligne.md l. 22, commission-paiement-en-ligne.md l. 24, commission-paiement-en-ligne.md l. 30, demandes-repetees.md l. 31.
- QW30-3 (2 lignes) : commission-paiement-en-ligne.md l. 22, commission-paiement-en-ligne.md l. 23.
- QW30-5 (4 lignes) : administration-de-l-editeur.md l. 91, commission-paiement-en-ligne.md l. 24, demandes-repetees.md l. 31, tables-de-la-base.md l. 147.
- QW30-1 est tranchée par l'éditeur (0,22 € TTC, rien à rendre) ; QW30-3 et QW30-5 n'ont plus d'objet. « une ligne par paiement » garde sa marque « décision de l'éditeur » (P2) tant que l'éditeur ne dit pas autre chose. La question nouvelle prend QW30-14 (le lot 2 a pris QW30-6 à QW30-13).

## Lignes à changer (42)

### `.claude/feuille-de-route.md`

- **l. 27** · « 12. [ ] Abonnements SaaS souscrits par chaque société pour ses établissements : forfait, f… » · point 5
  - Nécessité absolue : l'étape 12 nomme « le remboursement de son trop retenu », travail à coder qui disparaît ; remplacer par « sa facture du mois, tirée de ce que Stripe retient ».

### `.claude/rules/abonnements-formules.md`

- **l. 20** · « - Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : ven… » · point 6 ; marques : décision de l'éditeur
  - « (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; voir « Commission du paiement en ligne ») » écrit le montant sans l'exception : ajouter « 0,22 € TTC en Guadeloupe, en Martinique et à La Réunion », et à la marque « 0,22 € TTC : décision de l'éditeur ».
- **l. 53** · « - Les conditions générales, acceptées avant la validation et avant tout paiement, disent d… » · point 6 ; marques : décision de l'éditeur
  - Les conditions générales disent « son prix HT » : elles doivent dire aussi 0,22 € TTC, tout compris, en Guadeloupe, en Martinique et à La Réunion ; « tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels » contredit ce prix TTC : une exception à écrire (écart).

### `.claude/rules/abonnements.md`

- **l. 85** · « - Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, la suspension par l'éditeur, l… » · point 5 ; marques : QW30-1
  - S'enlèvent « et la note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1) » et la marque « virement du trop retenu : décision de Claude, option recommandée » ; un avoir de PILIQI pour un remboursement fait hors de PILIQI, si QW30-14 le retient, est déjà un geste à deux (« l'avoir de PILIQI »).

### `.claude/rules/activites-et-limites.md`

- **l. 42** · « - charges avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; pai… » · point 6 ; marques : décision de l'éditeur
  - « (0,20 € HT par paiement en ligne réussi, sauf forfait propre ; …) » : ajouter « 0,22 € TTC en Guadeloupe, en Martinique et à La Réunion ».

### `.claude/rules/administration-de-l-editeur.md`

- **l. 30** · « - Gestes à deux personnes (décision de Claude) : révocation d'une société, correction d'un… » · point 5 ; marques : QW30-1
  - S'enlève de la liste des gestes à deux : « note du virement, fait hors de PILIQI, qui rend à une société un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue (voir « Commission du paiement en ligne », QW30-1) ».
- **l. 31** · « - Un seul opérateur suffit pour noter un virement reçu, pour faire partir un courrier aprè… » · point 5
  - « hors celle d'un trop retenu, qui se ferme avec le passage de son en-tête à « rendu » » s'enlève : toute entrée de la commission se ferme par « Marquer traitée ».
- **l. 46** · « - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et a… » · points 2, 5
  - S'enlèvent « le reste à rendre d'un trop retenu de ses factures des commissions, que dit la seule note de son virement ou de sa part rendue hors de PILIQI » et « trop retenu » de la marque ; colonnes « prix HT » et « somme rendue » : comme commission l. 32 (QW30-14).
- **l. 73** · « - Sa politique de contenu est celle de « Écrans », sans aucune source de plus ; `'unsafe-e… » · point 5
  - Droits de la seconde clé : « remboursements des commissions de PILIQI en écriture » s'enlève, PILIQI ne remboursant plus ; la lecture des commissions et de leurs remboursements reste (détection, rapprochement) ; le tableau de bord qui lit « les commissions de PILIQI (`application_fee`) et leurs remboursements » reste. Dire si l'éditeur peut rembourser une commission à la main dans ce tableau de bord, cas que la détection suppose : lié à QW30-14.
- **l. 91** · « - La file « À traiter », le tableau de bord et les alertes de l'éditeur, comme ses e-mails… » · point 5 ; marques : QW30-1, QW30-5
  - S'enlèvent : les alertes « remboursement d'un trop retenu de commission en échec depuis trente jours, bloqué par un compte Stripe déconnecté ou arrêté par un remboursement fait hors de PILIQI » et « un remboursement de PILIQI qui dépasse le reste », les renvois QW30-1 et QW30-5, le texte de l'entrée d'un trop retenu, « ou de PILIQI qui dépasse le reste », la référence « uuid de l'en-tête du trop retenu », la fermeture de cette entrée au passage de l'en-tête à « rendu », « Marquer traitée » refusé sur elle, et leurs tests (fermeture par une note ou un remboursement noté, note refusée ou partielle, remboursement de PILIQI déjà noté revu sans entrée). Restent : les entrées d'un remboursement fait hors de PILIQI (référence `fr_`), d'un écart, d'une commission sans passage et d'un paiement illisible, toutes closes par « Marquer traitée ». « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. » reste (remboursement à la main) ou suit QW30-14.

### `.claude/rules/commission-paiement-en-ligne.md`

- **l. 22** · « - Montant et retenue (prix de 0,20 € HT, cabinet compris, somme retenue par territoire, fo… » · points 1, 4, 6 ; marques : QW30-1, QW30-3, décision de l'éditeur
  - Garder la règle de la retenue : prix HT daté, taux du jour de l'ouverture de la page, centime supérieur, figés sur le passage ; 0,24 / 0,22 / 0,20 € (point 1). Marque : ajouter « 0,22 € TTC en Guadeloupe, en Martinique et à La Réunion : décision de l'éditeur » ; ôter « QW30-1 » de la marque de l'arrondi au centime supérieur et des passages expirés (reste décision de Claude, option recommandée) ; ôter « hausse légale du taux : décision de Claude, option recommandée, QW30-3 ». Fin de ligne : « un taux plus bas laisse un trop retenu, rendu comme le dit « Arrondi et trop retenu » ; un taux plus haut ne se réclame jamais à la société, la facture portant, sur ce seul taux, la remise que dit « Facture du mois » » se remplace par : la ligne se facture au taux du jour du paiement, son HT tiré de ce que Stripe a retenu (point 4), rien n'étant rendu ni réclamé, l'éditeur perdant ou gardant quelques centimes.
- **l. 23** · « - Facture du mois (une facture par mois, à part de la facture d'abonnement, une ligne par… » · points 2, 3, 4, 7 ; marques : QW30-3, décision de l'éditeur (une ligne par paiement)
  - « quantité 1, prix unitaire HT figé au passage » ne vaut plus : le HT et la TVA de chaque taux se tirent de ce que Stripe a retenu sur les lignes de ce taux, B en centimes tel que B + arrondi(B × taux) = total retenu de ce taux, le prix HT figé ne servant qu'à la retenue (point 2) ; un total sans B exact suit la règle de l'arrondi (point 3) ; « chaque taux se compare à ce que Stripe a retenu sur ses seules lignes… », la remise d'une hausse légale du taux et « ce qui reste se rend comme tout trop retenu » s'enlèvent, avec la marque « remise d'une hausse légale du taux : …, QW30-3 » (point 4). Forme des lignes (quantité, prix unitaire, décimales, somme des lignes) : recherche du point 7. « une ligne par paiement » porte la marque « décision de l'éditeur » (P2 acceptée) : passer à une ligne par taux demande une question à l'éditeur, pas un choix de Claude. La facture complémentaire « au même calcul » et la date d'émission restent.
- **l. 24** · « - Arrondi et trop retenu (décision de Claude, option recommandée, QW30-1) : la TVA de la f… » · points 2, 3, 5 ; marques : QW30-1, QW30-5
  - Toute la section perd son objet : trop retenu, « Retenu par Stripe / Trop retenu à rendre », remboursement partiel (`/v1/application_fees/{id}/refunds`), métadonnées (`metadata`), relecture avant chaque tentative (`GET /v1/application_fees/{id}`), clé d'idempotence par tentative, rang et verrou de l'en-tête, tentative reprise au bout d'une heure, `fr_` de PILIQI noté ou qui dépasse le reste (QW30-5), nouvel essai chaque nuit, trente jours, compte déconnecté, virement noté par deux opérateurs, coordonnées jamais gardées, phrase « [x] € de commissions retenues en trop vous seront rendus par l'éditeur. ». La ligne se remplace en place par la règle nouvelle, marque « 0,22 € TTC tout compris : décision de l'éditeur ; calcul : décision de Claude, option recommandée » : TVA de chaque taux = arrondi(B × taux), B tiré du total retenu de ce taux (point 2), sources gardées (ann. II, art. 242 nonies A, I, 11° ; BOI-TVA-DECLA-30-20-20-10 ; BR-CO-17) ; total sans B exact : facturer le total un centime au-dessus avec un montant de l'arrondi (BT-114) de −0,01 €, le montant à payer (BR-CO-16) égal au total retenu, l'éditeur perdant ce centime, ou l'autre voie juste que la recherche trouve, jamais un remboursement (point 3) ; la facture dit « Retenu par Stripe : [x] € » et qu'elle est payée. La détection d'un remboursement de commission fait hors de PILIQI (tout `fr_`, plus besoin de lire les métadonnées) reste, ici ou à « Rapprochement » : jamais noté comme un rendu, une seule entrée dans « À traiter » ; sa suite (avoir de PILIQI ou rien) : question QW30-14.
- **l. 25** · « - TVA et territoire (territoire de l'établissement du paiement : décision de l'éditeur ; m… » · points 2, 3
  - Dernière phrase : « ces montants font ensemble le TTC de la facture, jamais la somme retenue » devient fausse : le TTC de chaque taux est ce que Stripe a retenu sur ses lignes, et le montant encaissé de chaque jour, par taux, se lit sur les retenues de ce jour, sans prorata du HT (point 2). Cas du centime d'arrondi (point 3) : TTC = retenu + 0,01 €, encaissé = retenu ; ce que porte alors le statut « Encaissée » se tranche par la recherche. Le reste (territoire, taux, mention « TVA non applicable, art. L. 211-92 du CIBS », exigibilité à l'encaissement) reste juste.
- **l. 28** · « - Annonce (bulle de « Paiement par lien » qui dit la commission : décision de l'éditeur ;… » · point 6 ; marques : décision de l'éditeur
  - Bulle « i » : à 8,5 %, « Chaque paiement réussi par un lien : [somme retenue] TTC pour PILIQI, en plus des frais de Stripe. » (0,22 € ; prix d'un forfait propre : ce que Stripe retient TTC) ; ailleurs « [prix HT] HT » ; marque « 0,22 € TTC dans la bulle : décision de l'éditeur ». La bulle s'affiche sur la page publique et à « Changer vos fonctions et vos options », et son texte sert à « Intégrations » : écrans sans établissement, d'où un texte à trancher pour le public et pour une société qui a des établissements à 8,5 % et ailleurs (écart). Case de la connexion : « [prix HT] HT, plus la TVA du territoire de chaque établissement » ne dit pas les 0,22 € TTC tout compris. Page « Paiement en ligne » : à 8,5 %, « ([prix HT] HT et TVA) » devient faux, le HT facturé n'étant plus le prix HT : « Chaque paiement réussi : [somme retenue] TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe. ». « jamais écrits dans le code », « jamais « transaction » » et le reste restent.
- **l. 29** · « - Tables de la commission (décision de Claude, option recommandée) : `commissions_paiement… » · points 2, 5
  - `commissions_paiement_en_ligne` : la somme rendue, les états « rendue en partie » et « rendue », la contrainte « la somme rendue au plus la somme retenue », le déclencheur « la somme rendue que croître » et l'unicité (societe_id, id) « cible des mouvements du trop retenu » perdent leur objet (point 5), sauf si QW30-14 garde la trace d'un remboursement fait hors de PILIQI ; le prix HT figé reste, nommé prix de la retenue, jamais HT facturé. `commissions_mois` : « somme rendue chez Stripe » et sa tenue « de chaque remboursement de PILIQI noté, jamais par un virement ni par une part rendue hors de PILIQI » s'enlèvent ; « total HT », somme des prix HT figés, n'est plus le HT facturé à 8,5 % ni à un taux qui a monté : l'ôter ou dire ce qu'il compte (point 2).
- **l. 30** · « - Tables du trop retenu (décision de Claude, option recommandée, QW30-1) : `trop_retenus_c… » · point 5 ; marques : QW30-1
  - Les tables `trop_retenus_commissions` et `trop_retenus_mouvements` disparaissent : colonnes (trop retenu, rendu chez Stripe, rendu par l'éditeur, reste calculé, date du premier échec, rang, tentative en cours, état, uuid de l'entrée), contraintes, unicités, index partiel (état, date du premier échec), déclencheurs, sortes de mouvement, clés d'idempotence, `fr_`, références de virement et uuid des deux opérateurs. La ligne ne s'enlève pas : elle se remplace en place par une règle qui la rend juste (par exemple la suite de la règle nouvelle de la l. 24, ou la détection d'un remboursement fait hors de PILIQI).
- **l. 31** · « - Base des tables de la commission (décision de Claude, option recommandée) : les quatre t… » · point 5
  - « les quatre tables » devient les deux ; les droits du rôle de PILIQI sur `trop_retenus_commissions` (lecture, ajout, mise à jour) et `trop_retenus_mouvements` (lecture, ajout) et la fonction qui liste « la file du trop retenu » s'enlèvent. Le reste (RLS forcée, `SECURITY DEFINER`, `search_path`, dix ans, `app:verifier-isolation`) reste.
- **l. 32** · « - Lecture de l'éditeur (chaque commission montrée dans l'espace de l'éditeur : décision de… » · points 2, 5
  - Colonnes montrées à l'éditeur : « somme rendue » s'enlève, sauf si QW30-14 la garde pour un remboursement fait hors de PILIQI ; « prix HT » est le prix figé de la retenue, pas le HT facturé à 8,5 % : le nommer ainsi ou l'ôter. Le reste (onglet « Commissions », index, fonction, journal) reste juste.
- **l. 33** · « - Rapprochement de chaque nuit (décision de Claude, option recommandée) : chaque nuit, et… » · point 5
  - « note ou traite, comme le dit « Arrondi et trop retenu », les remboursements de PILIQI qu'elle ne connaît pas encore et ceux faits hors de PILIQI » : il n'y a plus de remboursement de PILIQI ; le rapprochement ne traite que les remboursements faits hors de PILIQI (lecture des événements `application_fee.refunded` gardée, entrée dans « À traiter »), avec le renvoi au nouveau nom de la section de la l. 24. Le reste (commission introuvable, passage, compte connecté, unicités) reste juste.
- **l. 34** · « - Lectures hors portée (décision de Claude, option recommandée) : chacune fait partie de c… » · point 5
  - S'enlèvent : « le remboursement d'un trop retenu, qui lit les sociétés sur l'index de la file de `trop_retenus_commissions` par la même fonction, puis travaille une société à la fois » et « la note du virement d'un trop retenu, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur dans le contexte de la seule société visée ». Le reste reste juste.
- **l. 35** · « - Comptes de la société (décision de Claude, option recommandée ; à vérifier par un expert… » · points 2, 3, 5
  - « le trop retenu, une fois rendu, la diminuant » s'enlève : la facture du mois a pour montant à payer ce que Stripe a retenu, et son paiement solde `4711` exactement (point 2). Cas du centime d'arrondi (point 3) : la charge importée porte HT + TVA = retenu + 0,01 € et un arrondi de −0,01 € ; dire où va ce centime chez la société (charge diminuée, `758`…), à ajouter à W30-5 pour l'expert-comptable. Remboursement de commission fait hors de PILIQI : selon QW30-14.
- **l. 37** · « - Tests (décision de Claude, option recommandée) : un test par cas : somme retenue par ter… » · points 2, 3, 4, 5, 6
  - S'enlèvent : « un taux plus bas laissant un trop retenu rendu, un taux plus haut une remise… », l'exemple à deux taux (remise de 0,17 € HT, 0,31 € à rendre, « jamais une remise nulle et 0,10 € »), « avec et sans trop retenu, « Trop retenu à rendre » écrit, jamais « rendu » », tous les tests du remboursement partiel, de la relecture, des tentatives, de l'erreur 500 rejouée, des clés, de la tentative reprise au bout d'une heure, des trente jours, du compte déconnecté, du virement et de la part rendue notés par deux opérateurs, de la note refusée, des contraintes des tables du trop retenu, « quatre tables », la concurrence « deux tentatives de remboursement du même trop retenu » et « `application_fee.refunded` pendant une tentative », les gestes « note du virement ou de la part rendue hors de PILIQI ». S'ajoutent : HT et TVA tirés du total retenu par taux (100 paiements à 8,5 % : 20,28 € HT + 1,72 € = 22,00 €), totaux sans HT exact (9, 20, 27, 38, 56 paiements à 0,22 € ; forfait propre à 20 %, par exemple 0,12 € HT retenus 0,15 €), centime d'arrondi (point 3), hausse légale du taux sans remise (point 4), bulle, case et page « Paiement en ligne » à 8,5 % et forfait propre à 8,5 % (point 6), remboursement fait hors de PILIQI vu par la notification et le rapprochement (plus de « relecture »), et sa suite selon QW30-14.
- **l. 38** · « - Écrans (décision de Claude, option recommandée) : la bulle, la case de la connexion, la… » · points 3, 5, 6
  - PDF de la facture des commissions : « trop retenu à rendre » et « remise d'une hausse du taux » s'enlèvent, le centime d'arrondi s'y ajoute (point 3) ; « la phrase du trop retenu de la page « Abonnement » » et « la note du virement ou de la part rendue hors de PILIQI par deux opérateurs » s'enlèvent ; la bulle, la case et la page « Paiement en ligne », dont le texte change à 8,5 % (point 6), gardent leur attente d'image.

### `.claude/rules/conservation-et-effacements.md`

- **l. 48** · « - les factures et avoirs de PILIQI, factures des commissions comprises, leurs paiements, l… » · point 5
  - S'enlève « le trop retenu de chaque facture des commissions et ses mouvements (`trop_retenus_commissions`, `trop_retenus_mouvements`) ».

### `.claude/rules/demandes-repetees.md`

- **l. 31** · « - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun le… » · point 5 ; marques : QW30-1, QW30-5
  - S'enlève la phrase des tentatives de remboursement d'un trop retenu : relecture chez Stripe, clé d'idempotence (facture, commission, rang), métadonnées, remboursement de PILIQI noté une seule fois, celui qui dépasse le reste, part rendue notée par deux opérateurs (QW30-1, QW30-5). Peut rester : un remboursement de commission fait hors de PILIQI, vu par la notification ou le rapprochement, entre une seule fois dans « À traiter », unique par son `fr_` (déjà dit à administration l. 91).

### `.claude/rules/emails-audit-fichiers.md`

- **l. 49** · « - S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen… » · point 5
  - « chaque facture des commissions émise, avec son trop retenu à rendre, et chaque somme rendue, chez Stripe, par virement ou hors de PILIQI » devient « chaque facture des commissions émise » ; un remboursement fait hors de PILIQI au journal de la société : selon QW30-14.

### `.claude/rules/integrations-et-paiement-en-ligne.md`

- **l. 20** · « - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise, le no… » · point 5
  - « ou trop retenu de commission rendu qu'il porte » s'enlève ; un remboursement de commission fait hors de PILIQI arrive aussi sur le compte de la société et peut figurer dans un versement : à dire selon QW30-14 ; « l'identifiant de la commission de PILIQI retenue sur ce paiement et ses remboursements » reste (détection).
- **l. 21** · « - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des d… » · point 5
  - Clause des conditions générales : « rembourser le trop retenu de cette commission » s'enlève, et « et trop retenu » de la marque.
- **l. 24** · « - Connexion (Stripe Connect ; un seul bouton, PILIQI ne créant aucun compte) : le propriét… » · point 6
  - La case dit « au prix HT lu au moment de l'affichage, plus la TVA du territoire de chaque établissement » : à 8,5 %, c'est 0,22 € TTC tout compris ; un compte de la société peut servir des établissements de plusieurs territoires : le texte suit « Annonce » (commission l. 28).
- **l. 48** · « - Le versement du prestataire à la banque se garde avec ce qu'il porte (référence, net, pa… » · point 5
  - « et trop retenus rendus » et « le trop retenu, une fois rendu, la diminuant » s'enlèvent ; un remboursement de commission fait hors de PILIQI dans un versement : selon QW30-14.
- **l. 64** · « - Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer… » · point 5
  - « et chaque tentative de remboursement d'un trop retenu, première comprise, qui relit chez Stripe chaque commission de la facture » s'enlève ; le rapprochement qui lit les événements `application_fee.refunded` reste.

### `.claude/rules/isolation-et-lectures.md`

- **l. 79** · « - Abonnements (tâche de facturation du mois, facture des commissions du mois et remboursem… » · point 5
  - « et remboursement de leur trop retenu » s'enlève.
- **l. 81** · « - Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, o… » · points 2, 5
  - Colonnes « prix HT » et « somme rendue » : comme commission l. 32 ; s'enlève « la note du virement qui rend un trop retenu de commission, ou de la part qu'un remboursement fait hors de PILIQI en a déjà rendue, procédure de l'éditeur … jamais `commissions_mois` » ; le renvoi « « Arrondi et trop retenu » » suit le nouveau nom de la section. Le reste reste juste.

### `.claude/rules/lois-a-relire-suite.md`

- **l. 16** · « - **W30-1** · Conditions de Stripe Connect et documentation de Stripe : frais de la platef… » · point 5
  - W30-1 : s'enlèvent « remboursement d'une commission et ses métadonnées, clés d'idempotence (réponse rejouée, durée de garde) » ; restent la lecture d'une commission et de ses remboursements et les événements `application_fee` (détection) ; « « Arrondi et trop retenu » » suit le nouveau nom de la section. À changer en place : le lot 2 ajoute en fin de fichier sa propre section (W30-9 à W30-12).
- **l. 18** · « - **W30-3** · CGI, ann. II, art. 242 nonies A, I, 8° et 11°, BOI-TVA-DECLA-30-20-20-10, §… » · points 2, 3, 4, 7
  - W30-3 : « et remise au niveau de la facture sur un taux, qui en baisse la base » s'enlève (point 4) ; s'ajoutent, à relire : HT et TVA tirés d'un TTC (BR-CO-17 et sa tolérance), montant de l'arrondi (BT-114) et montant à payer (BR-CO-16) dans la norme EN 16931 et les spécifications externes françaises, somme des lignes (BR-CO-10), décimales du prix unitaire (BT-146) et du montant net de ligne (BT-131), mention du prix unitaire hors taxes (CGI, ann. II, art. 242 nonies A) (points 3 et 7). À changer en place plutôt qu'en fin de fichier.

### `.claude/rules/nouveau-piliqi.md`

- **l. 31** · « - Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan… » · point 5
  - Dans L83 : « remboursement du trop retenu » s'enlève (ou devient « facture tirée de la retenue »).
- **l. 42** · « - Écrans de la commission et du cabinet gratuit en attente d'image : l'onglet « Commission… » · points 5, 6
  - S'enlèvent : « la phrase du trop retenu de commission sur la page « Abonnement » », « les entrées du trop retenu, … d'un remboursement de PILIQI qui dépasse le reste » et « la note du virement ou de la part rendue hors de PILIQI par deux opérateurs ». Restent les entrées d'un remboursement fait hors de PILIQI, d'une commission sans passage, d'un paiement illisible et d'un écart, avec « Marquer traitée ». La bulle, la case et la page « Paiement en ligne » y sont déjà ; leur texte à 8,5 % change l'image attendue.

### `.claude/rules/paiements-et-avoirs.md`

- **l. 38** · « - La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire… » · point 6 ; marques : décision de l'éditeur
  - « que sa commission (0,20 € HT, sauf forfait propre ; …), plus la TVA du territoire de l'établissement, que Stripe retient (décision de l'éditeur) » : ajouter 0,22 € TTC, tout compris, en Guadeloupe, en Martinique et à La Réunion (décision de l'éditeur).

### `.claude/rules/tables-de-la-base.md`

- **l. 147** · « - une ligne d'une table de l'éditeur née hors de son espace (demande de récupération ou de… » · point 5 ; marques : QW30-5
  - Reste : la fonction qui écrit une alerte rend, pour une alerte de la commission, celle de même nature et de même référence. S'enlèvent : la fermeture de l'alerte d'un trop retenu dans la transaction de son en-tête « rendu », ses refus et ses tests, la concurrence des deux notes et du remboursement de PILIQI noté, le `fr_` de PILIQI qui dépasse le reste (QW30-5) et ses tests.
- **l. 226** · « - Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de… » · point 5
  - S'enlèvent « `trop_retenus_commissions` et `trop_retenus_mouvements` (tables de la société) » et « « Tables du trop retenu » » ; le prix HT de la commission en ligne datée de `tarifs_abonnement` ou de `tarifs_propres` reste.

### `CLAUDE.md`

- **l. 85** · « | Commission du paiement en ligne : 0,20 € HT par paiement réussi par un lien, sauf forfai… » · points 5, 6
  - Nécessité absolue : le sommaire nomme « trop retenu à rendre », règle qui disparaît, et dit « 0,20 € HT par paiement réussi par un lien » sans les 0,22 € TTC des départements à 8,5 %. Remplacer par « montant et TVA selon le territoire de l'établissement (0,22 € TTC en Guadeloupe, en Martinique et à La Réunion), facture du mois tirée de la retenue, déjà payée ».

## Lignes qui dépendent de la recherche ou de la question QW30-14 (7)

### `.claude/rules/abonnements.md`

- **l. 38** · « - le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur clie… » · point 7
  - Reste juste si la facture des commissions garde une ligne par paiement, qui nomme l'établissement (décision de l'éditeur, P2) ; sinon la raison « qui nomment chaque établissement compté » ne vaut plus pour elle.
- **l. 50** · « - Une facture émise ne change jamais ; une erreur se corrige par un avoir de PILIQI, émis… » · point 5 ; marques : QW30-14
  - Reste juste tant que QW30-14 n'est pas tranchée (P4 : aucune commission gardée n'a d'avoir). Si un remboursement de commission fait hors de PILIQI après la facture se constate par un avoir de PILIQI, « sur une facture payée, il laisse un crédit imputé sur la facture suivante, ou remboursé par l'éditeur » rendrait la somme une seconde fois : à exclure pour cet avoir.

### `.claude/rules/charges-et-tva.md`

- **l. 21** · « - La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté… » · point 7
  - « pour la facture des commissions, l'établissement de chaque paiement en ligne » : reste juste si une ligne par paiement reste (décision de l'éditeur, P2).
- **l. 37** · « - Une ligne par taux, pris dans la liste datée des taux en vigueur à la date de la pièce (… » · point 3
  - Une charge se calcule par taux depuis le HT ; une facture des commissions avec un montant d'arrondi de −0,01 € a un montant payé d'un centime sous HT + TVA : la place de ce centime à l'import se pose dans « Comptes de la société » (commission l. 35) ; reste juste sans arrondi (lue en seconde passe).

### `.claude/rules/comptabilite.md`

- **l. 49** · « - charge validée : le compte de son type (table datée des types de charge), la TVA déducti… » · point 3
  - Écriture d'une charge validée (`627` pour la commission, `44566`, `401` au crédit) : reste juste sans centime d'arrondi ; avec lui, la charge vaut HT + TVA, soit le retenu + 0,01 €, et `401` garde un centime que la retenue ne solde pas : sa place se tranche à commission l. 35 (écart du centime).

### `.claude/rules/facture-electronique.md`

- **l. 50** · « - Une facture reçue de frais adressée au seul SIREN de la société s'importe aussi, depuis… » · point 7
  - « chaque facture de PILIQI, …, ses lignes nommant chacun d'eux » : reste juste pour la facture des commissions si une ligne par paiement reste (P2).

### `.claude/rules/lois-a-relire-suite.md`

- **l. 20** · « - **W30-5** · Plan comptable général, comptes `627`, `6278`, `6511`, `44566`, `4711`, `401… » · points 3, 5 ; marques : QW30-14
  - W30-5 : reste juste sans centime d'arrondi ; avec lui, ajouter l'écriture de ce centime chez la société, à vérifier par un expert-comptable ; et la suite d'un remboursement fait hors de PILIQI (QW30-14).

## Lignes qui restent justes (112)

### `.claude/feuille-de-route.md`

- **l. 26** · « 11. [ ] Paiement d'une facture émise par un lien Stripe, sur le compte Stripe de la sociét… » : Étape 11 : sessions sans commission jusqu'à l'étape 12.

### `.claude/rules/abonnements-formules.md`

- **l. 15** · « Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les opt… » : Présentation et renvoi au fichier de la commission.
- **l. 26** · « - L'API n'est ni dans le forfait ni dans une fonction, l'éditeur ne la retenant pas ; le p… » : « au prix lu au moment de l'affichage », texte de la bulle renvoyé à « Annonce » (commission l. 28, à changer).
- **l. 27** · « - Un cabinet d'expertise comptable a PILIQI gratuit, sans condition ni limite de membres n… » : Cabinet gratuit, hors sa commission.
- **l. 30** · « - Menus : le menu de l'espace de la société et celui d'un établissement ne montrent que le… » : « Changer vos fonctions et vos options » montre la bulle « au prix lu au moment de l'affichage », texte à « Annonce » ; écran sans établissement : voir l'écart de la bulle.
- **l. 31** · « - Chaque route, chaque action et chaque tâche d'une fonction lit les fonctions de la socié… » : Garde des fonctions ; cabinet hors sa commission.
- **l. 35** · « - L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements… » : La commission hors de l'abonnement du mois, sans remise.
- **l. 47** · « - Pendant les douze mois qui suivent sa validation, la société garde, pour le forfait, cha… » : Prix de la commission gardé douze mois : prix HT daté, inchangé.
- **l. 48** · « - Paiement chaque mois ou à l'année : à l'année, 15 % de moins sur tout, hors la commissio… » : Commission hors de la remise de 15 %.
- **l. 55** · « - Fonctions prises et garde commune (chaque case dans une table de la base, garde commune,… » : `tarifs_abonnement` et `tarifs_propres` tiennent le prix HT de la commission ; la retenue en découle (point 1).

### `.claude/rules/abonnements.md`

- **l. 15** · « Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce t… » : Renvoi général au fichier de la commission.
- **l. 20** · « - Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque… » : Cabinet qui ne paie que sa commission : inchangé.
- **l. 23** · « - Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliat… » : Ligne d'abonnement du cabinet qui porte ses factures des commissions : inchangé.
- **l. 24** · « - Prix (les prix et ce que comprend le forfait : décision de l'éditeur ; leurs lignes daté… » : La commission garde « son prix HT par paiement », ligne datée (point 1).
- **l. 25** · « - Un nouveau prix du forfait, d'une fonction, du plafond, d'une option ou de la commission… » : Nouveau prix de la commission, ligne datée et annoncée : inchangé.
- **l. 32** · « - Chaque société paie son propre abonnement : un cabinet ne paie rien, hors la commission… » : Chaque société paie son abonnement, le cabinet sa commission : inchangé.
- **l. 37** · « - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre… » : La page « Paiement en ligne » montre la commission ; son texte se lit à « Annonce » (commission l. 28, à changer).
- **l. 42** · « - L'éditeur émet les factures de PILIQI en son nom (décision de Claude, option recommandée… » : Ligne d'en-tête « L'éditeur émet les factures de PILIQI » (lue en seconde passe).
- **l. 43** · « - payée chaque mois, une société reçoit une facture par mois civil, le 1er du mois suivant… » : Facture des commissions à part, chaque mois : inchangé.
- **l. 44** · « - payée à l'année, la facture de l'année part le premier jour de l'année payée, à 7 h, heu… » : À l'année, la facture des commissions part chaque mois : inchangé.
- **l. 45** · « - Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jo… » : Règle de la facture d'abonnement, où la commission n'est jamais.
- **l. 46** · « - Une fonction ajoutée ou retirée dans le mois a sa ligne, avec ses jours (prix × jours ÷… » : Lignes de la facture d'abonnement (lue en seconde passe).
- **l. 47** · « - Numéro : une série par société, son code de seize caractères tiré au hasard à la premièr… » : Numéro des factures de PILIQI (lue en seconde passe).
- **l. 48** · « - Mentions : celles de l'article 242 nonies A de l'annexe II au CGI (dont le SIREN des deu… » : Mentions de l'article 242 nonies A ; la recherche du point 7 relira la mention du prix unitaire HT pour la facture des commissions (W30-3), sans changer cette ligne (lue en seconde passe).
- **l. 49** · « - Échéance de toute facture de PILIQI, hors la facture des commissions, déjà payée par la… » : Facture des commissions déjà payée par la retenue : toujours vrai, le montant à payer étant ce que Stripe a retenu, même avec le centime d'arrondi.
- **l. 51** · « - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement,… » : Territoire de l'établissement du paiement : inchangé.
- **l. 52** · « - Exigibilité : l'éditeur ne prend pas l'option pour les débits ; sa TVA est exigible à l'… » : Dit seulement « le montant encaissé par taux » ; le calcul de ce montant, qui change, est à la l. 25 de la commission.
- **l. 53** · « - Transmission : chaque facture et chaque avoir de PILIQI se déposent sur la plateforme ag… » : Transmission de chaque facture et avoir de PILIQI (lue en seconde passe).
- **l. 54** · « - Réception par la société : sa facture de PILIQI arrive dans « À attribuer », où seuls le… » : Réception de la facture des commissions, type « Frais bancaires » : inchangé.
- **l. 55** · « - Conservation : les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abon… » : Conservation des factures de PILIQI (lue en seconde passe).
- **l. 58** · « - L'éditeur encaisse ses propres factures, comme créancier, chez Stripe, son prestataire d… » : Commission retenue par Stripe, l'éditeur ne touchant pas l'argent : inchangé.
- **l. 68** · « - Une facture non payée à son échéance est en retard : relance le lendemain, puis sept jou… » : Facture des commissions jamais en retard : vrai, montant à payer = retenu.
- **l. 82** · « - Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond, optio… » : Changement de prix de la commission : inchangé.
- **l. 91** · « - La tâche de facturation du mois lit les abonnements en cours (société, état) ; puis, une… » : La tâche lit la date, l'établissement, le territoire et les montants des commissions : de quoi tirer le HT de la retenue.
- **l. 92** · « - La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures… » : Le cabinet : seulement ses commissions.
- **l. 93** · « - La réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur,… » : `application_fee.refunded` reste reçu, pour la détection d'un remboursement fait hors de PILIQI.
- **l. 94** · « - La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues pa… » : La facture des commissions n'entre jamais dans les relances.
- **l. 95** · « - La page publique des abonnements ne lit que les prix publics du forfait, des fonctions,… » : La page publique lit le prix public de la commission ; le texte à 8,5 % : « Annonce » (commission l. 28) et écart de la bulle.
- **l. 96** · « - La page « Abonnement » et « Factures de PILIQI » d'une société, et le PDF d'une facture,… » : Isolation des pages et PDF, facture des commissions comprise.
- **l. 97** · « - Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, l… » : Renvois.

### `.claude/rules/administration-de-l-editeur.md`

- **l. 32** · « - Un forfait propre à une société (voir « Abonnements · forfait et fonctions ») porte l'id… » : Le forfait propre fixe le prix HT de la commission (point 1) ; à 8,5 %, la bulle dit ce que Stripe retient TTC (commission l. 28) ; un prix propre peut donner, à tout taux, un total sans HT exact (écart).
- **l. 69** · « - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jour… » : Total des commissions de chaque mois dans les statistiques : inchangé.
- **l. 97** · « - De l'abonnement d'une société, la fiche montre son forfait, ses fonctions prises avec le… » : Factures de PILIQI et onglet « Commissions », seules données lues hors d'une ouverture.
- **l. 98** · « - Dans la procédure d'une violation qui touche une clé de la plateforme Stripe ou le secre… » : Liste des comptes connectés pour une violation (lue en seconde passe).

### `.claude/rules/cabinets.md`

- **l. 97** · « - Un cabinet a PILIQI gratuit, sans condition ni limite, hors la commission de ses paiemen… » : Cabinet gratuit hors la commission, sans montant écrit.
- **l. 100** · « - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de… » : Moyens fixes d'un établissement du cabinet, « paiement en ligne, avec sa commission » : inchangé.

### `.claude/rules/charges-et-tva.md`

- **l. 32** · « - La liste de PILIQI compte « Matières premières et fournitures » (`601`) et « Autres appr… » : Type « Frais bancaires » (`627`) proposé à l'import, TVA en `44566` si déductible : inchangé.

### `.claude/rules/commission-paiement-en-ligne.md`

- **l. 11** · « - "**/*{Commission,FraisDePlateforme}*" » : Chemin du fichier (`Commission`), sans règle.
- **l. 12** · « - "**/*{Commission,FraisDePlateforme}*/**" » : Chemin du fichier (`Commission`), sans règle.
- **l. 14** · « # Commission du paiement en ligne » : Titre du fichier.
- **l. 16** · « Décisions de l'éditeur sur la commission que PILIQI prend sur chaque paiement d'une factur… » : Présentation du thème et renvois ; rien sur le trop retenu.
- **l. 20** · « - Commission (paiement réussi, cabinet compris, frais de Stripe en plus, acompte et solde,… » : Ce qui fait une commission (paiement réussi, acompte et solde, litige gagné) ne change pas.
- **l. 21** · « - Naissance (décision de Claude, option recommandée ; date et mois au calendrier de Paris… » : La commission garde le prix HT et le taux figés au passage, qui ne servent qu'à la somme retenue (point 1), le taux du jour du paiement et la somme retenue, d'où la facture tire le HT (point 2) ; la précision « le prix HT figé ne sert qu'à la retenue » s'écrit à la l. 23 ; `application_fee.created`, `fee_` et `ch_` ne changent pas.
- **l. 26** · « - Remboursement et contestation (décision de l'éditeur) : la commission reste due quand la… » : P4 gardé : commission due sur un paiement remboursé ou contesté, sans avoir ; litige gagné sans commission.
- **l. 27** · « - Prix (décision de l'éditeur ; prix de 0 € qui prend fin : décision de Claude, option rec… » : Prix HT, pas de remise de 15 %, hors plafond, prix gardé douze mois, annonce de trois mois, prix de 0 € qui prend fin : inchangés ; la retenue à 8,5 % en découle (point 1).
- **l. 36** · « - Cabinet (commission due par le cabinet : décision de l'éditeur ; ligne sans prix : décis… » : Le cabinet paie la commission de ses paiements en ligne ; ligne sans prix : inchangé.

### `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md`

- **l. 37** · « - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propos… » : La commission attend sa facture en `4711`, que solde le paiement de cette facture : plus exact encore, la facture valant ce qui a été retenu. **Tour 2 : à changer** : une commission que l'éditeur rembourse revient dans un versement et attend son avoir de PILIQI en `4711` (motif « Commission de PILIQI remboursée, avoir attendu »), que solde cet avoir.
- **l. 40** · « - Compte d'attente : une opération bancaire ne va en `4711` que par « Mettre en attente »,… » : `4711` et commission du dernier mois de l'exercice : inchangés. **Tour 2 : à changer** : la ligne ne laissait entrer en `4711`, hors « Mettre en attente », que les parts qui attendent leur facture et en sortent par son paiement ; la commission remboursée y entre à l'affectation du versement et en sort par son avoir, et, tant qu'elle y attend, compte dans le refus de la clôture (option c de QW30-7 bis : classée à la main).
- **l. 47** · « - Contrôles de la comptabilité de la société (décision de Claude, option recommandée) : la… » : Contrôle de `4711` à la clôture : règle générale ; la commission du dernier mois est à la l. 40.
- **l. 59** · « - Pour chaque compte de PILIQI, qui tient la comptabilité peut désigner une de ses subdivi… » : Subdivisions de `4711` : règle générale.

### `.claude/rules/comptabilite.md`

- **l. 18** · « - « Tenue hors de PILIQI par mon expert-comptable » : PILIQI ne produit aucun FEC de cet e… » : « À faire » de `4711` dans un exercice tenu hors de PILIQI : règle générale, sans rien du trop retenu.
- **l. 68** · « - Tiers : `4216` notes de frais ; `4471` taxe de séjour ; `4671` débours ; `4672` produits… » : Définit `4711` « opérations bancaires à classer », où la retenue attend sa facture (comptabilite-cloture l. 37) : inchangé.

### `.claude/rules/conservation-et-effacements.md`

- **l. 47** · « - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur ré… » : Notifications de Stripe sans paiement effacées après un an : vaut pour `application_fee.*`, détection d'un remboursement fait hors de PILIQI comprise.
- **l. 52** · « - après la livraison de l'export complet d'une société ou d'un cabinet qui part, ses donné… » : PILIQI garde ses propres pièces (factures et avoirs de PILIQI) au départ d'une société : inchangé.

### `.claude/rules/demonstration.md`

- **l. 40** · « - La démonstration montre la carte : une société au forfait seul, une société avec le forf… » : La bulle de la démonstration dit la commission « au prix de ses données fixes » ; son texte suit « Annonce » (commission l. 28, à changer) ; le fichier ne dit pas le territoire de la société de démonstration.

### `.claude/rules/donnees-personnelles.md`

- **l. 39** · « - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agré… » : Stripe destinataire ; commission reçue sans donnée du payeur.

### `.claude/rules/ecrans.md`

- **l. 96** · « - « Paiement en ligne » du panneau d'un établissement se montre au propriétaire et au resp… » : « Paiement en ligne » dit la commission « au prix lu au moment de l'affichage », texte à « Annonce » (commission l. 28, à changer).

### `.claude/rules/emails-audit-fichiers.md`

- **l. 46** · « - Une notification de Stripe s'y garde réduite (type, références, montant, état, dates), j… » : Notifications `application_fee.*` gardées réduites : `application_fee.refunded` reste, pour la détection.

### `.claude/rules/facture-electronique.md`

- **l. 45** · « - « Importer en charge », sur une facture reçue de frais ou de matières premières (matière… » : Type « Frais bancaires » prérempli à l'import de la facture des commissions.
- **l. 54** · « - c'est le statut 212 « Encaissée » (CGI, ann. IV, art. 41 septies O, III) : il porte la d… » : Statut « Encaissée » de toute facture ; le cas de la commission est à sa l. 25 (lue en seconde passe).

### `.claude/rules/integrations-et-paiement-en-ligne.md`

- **l. 12** · « Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce t… » : Renvois.
- **l. 16** · « - Prestataire accepté : Stripe, pour le seul paiement d'une facture émise par un lien envo… » : Stripe retient la commission et la verse au compte de plateforme.
- **l. 18** · « - Hors des services de paiement (décision de Claude) : l'argent va du client au compte Str… » : Hors des services de paiement : inchangé.
- **l. 31** · « - Connexion, acceptation de la commission de PILIQI qui la précède, confirmation, abandon,… » : Tests du compte Stripe, renvoi aux tests de la commission.
- **l. 39** · « - Au passage, PILIQI relit la facture dans son établissement, fixe le montant au restant d… » : Somme retenue au prix HT et au taux du jour, figés au passage ; passages expirés à un nouveau prix ou taux : gardés (points 1 et 4).
- **l. 42** · « - Une notification se reçoit à la seule adresse de la plateforme (`/stripe/notifications`)… » : Notifications ; `application_fee.*` à l'adresse de la plateforme.
- **l. 45** · « - Une contestation s'enregistre à toute date par la contre-passation que fait PILIQI, sans… » : P4 : commission due sur un paiement contesté.
- **l. 47** · « - Un remboursement signalé par le prestataire n'enregistre rien : il prépare, sur la factu… » : P4 : commission due sur un paiement remboursé.
- **l. 49** · « - Le lien ne propose jamais que le restant dû : ni frais de paiement, ni pénalité, ni inde… » : La commission ne s'ajoute jamais au lien.
- **l. 52** · « - Dans un établissement fermé, et après les clôtures finales d'une société résiliée ou rév… » : Commission née même dans un établissement fermé.

### `.claude/rules/isolation-et-lectures.md`

- **l. 42** · « - son abonnement, ses fonctions prises, datées, ses réglages de l'abonnement (paiement, fa… » : La société lit `commissions_mois` et ses factures des commissions.
- **l. 78** · « - Paiement en ligne (page publique d'un lien, notifications d'un prestataire, connexion d'… » : Renvoi « Paiement en ligne », commission et rapprochement.

### `.claude/rules/lois-a-relire-suite.md`

- **l. 14** · « ### Commission du paiement en ligne et cabinet gratuit (lot L83) » : Titre de la section.
- **l. 17** · « - **W30-2** · CGI, art. 289, I, 3, troisième alinéa, relu avec le CIBS au lot qui le code,… » : W30-2 : facture récapitulative du mois.
- **l. 19** · « - **W30-4** · CGI, art. 259, 1°, 269, 2, c, 283, 3, 294 et 296, relus avec le CIBS au lot… » : W30-4 : territoire, taux, exigibilité ; 8,5 % reste le taux dû sur le HT tiré de la retenue.
- **l. 21** · « - **W30-6** · Code de la consommation, L. 121-4, 19°, et L. 121-5 : le mot « gratuit » dit… » : W30-6 : « gratuit » dit avec la commission.
- **l. 22** · « - **W30-7** · Code monétaire et financier, L. 314-1 et L. 521-2, et directive (UE) 2015/23… » : W30-7 : hors des services de paiement.
- **l. 23** · « - **W30-8** · Ordonnance n° 45-2138, art. 22 et 24 (honoraires exclusifs de toute rémunéra… » : W30-8 : déontologie du cabinet.

### `.claude/rules/lois-a-relire.md`

- **l. 182** · « - **S159** · CGI, ann. II, art. 242 nonies A, ou l'article qui le reprend au 01/01/2027, e… » : S159, mentions des factures de PILIQI ; la relecture de la facture des commissions va dans W30-3 (lois-a-relire-suite.md), jamais ici (lue en seconde passe).

### `.claude/rules/nouveau-piliqi.md`

- **l. 37** · « - Site public : il n'a ni droits ni rôles à montrer, seulement des textes, le forfait, les… » : Site public avec la bulle « i » ; son texte : « Annonce » et écart de la bulle.

### `.claude/rules/outillage.md`

- **l. 28** · « - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du c… » : Stripe accepté, commission par `application_fee_amount`.

### `.claude/rules/paiements-et-avoirs.md`

- **l. 34** · « - À distance, ou sur place en scannant le QR code du lien avec son téléphone, le client pa… » : Stripe ne retient que la commission.
- **l. 40** · « - Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passa… » : Renvois.

### `.claude/rules/societe-et-etablissements.md`

- **l. 54** · « - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; un c… » : Cabinet qui ne paie que sa commission.
- **l. 93** · « - Territoire du siège : il se lit au répertoire Sirene, au code de la commune de l'établis… » : Ligne de la facture des commissions au territoire de l'établissement du paiement.

### `.claude/rules/tableau-de-bord.md`

- **l. 47** · « - Comptabilité de la société, dans l'« À faire » de son espace, jamais dans un établisseme… » : « À faire » des opérations restées en `4711` : la retenue en sort à l'import de sa facture, le 1er du mois suivant ; inchangé.
- **l. 59** · « - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement,… » : « changement de prix annoncé » pour la commission du cabinet ; rien sur le trop retenu.

### `.claude/rules/tables-de-la-base.md`

- **l. 146** · « - les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa… » : Lectures de l'éditeur, onglet « Commissions ».

### `.claude/rules/vitesse-et-tables-de-totaux.md`

- **l. 18** · « - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés com… » : `commissions_mois`, table de la société.
- **l. 84** · « - `comptes_paiement_en_ligne` est une table de la société (`BelongsToSociete`) : un compte… » : Comptes Stripe sans rien du trop retenu (lue en entier).
- **l. 85** · « - `paiements_en_ligne_a_verser` (établissement, compte visé par (societe_id, compte_id)) e… » : Paiements à verser sans rien du trop retenu (lue en entier).
- **l. 86** · « - la section « Paiement en ligne » d'une facture lit son lien sur (etablissement_id, factu… » : Liens et passages sans rien du trop retenu (lue en entier).
- **l. 87** · « - les versements à affecter sur un index partiel (societe_id, verse_le) de `versements_pre… » : Index du paiement en ligne sans rien du trop retenu (lue en entier).
- **l. 88** · « - une notification se reçoit à la seule adresse de la plateforme, se vérifie et se range s… » : Naissance de la commission et `commissions_mois` verrouillée en dernier ; aucun index du trop retenu ici.
- **l. 89** · « - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors l… » : La facture des commissions lit `commissions_mois` et `commissions_paiement_en_ligne`.
- **l. 96** · « - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune… » : Index de l'onglet « Commissions ».

### `CLAUDE.md`

- **l. 37** · « | Vitesse et tables de totaux, suite de « Développement » : lectures de chaque écran, tabl… » : Ligne du tableau « Vitesse ».
- **l. 48** · « | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans conditi… » : Ligne du tableau « Cabinets » (changée par le lot 2 pour autre chose).
- **l. 67** · « | Abonnements : forfait et fonctions de la société, jours et établissements comptés, factu… » : Ligne du tableau « Abonnements ».
- **l. 68** · « | Abonnements, suite : le forfait (paiement par lien compris) et les huit fonctions, leurs… » : Ligne du tableau « Abonnements, suite ».
- **l. 89** · « | Administration de l'éditeur : opérateurs, journal de l'éditeur, accès aux données d'une… » : Ligne du tableau « Administration ».
- **l. 92** · « | Lois à relire, suite : commission du paiement en ligne, cabinet gratuit hors cette commi… » : Ligne du tableau « Lois à relire, suite ».

## Lignes hors sujet (16)

### `.claude/feuille-de-route.md`

- **l. 17** · « 2. [ ] Intégration SUPER PDP : connexion de chaque société par son propriétaire, adresse d… » : `fr_siren` de SUPER PDP.

### `.claude/rules/catalogue.md`

- **l. 48** · « - Sur la fiche d'un objet d'occasion, « Copie privée » reste vide par défaut, jamais propo… » : Commission de la copie privée.

### `.claude/rules/conservation-et-effacements.md`

- **l. 41** · « - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son co… » : Pièces jointes des échanges du cabinet (QW30-2).

### `.claude/rules/guichet-unique-oss.md`

- **l. 34** · « - Ils sont un référentiel du site (voir « Outillage », « Référentiels du site ») : par pay… » : Commission européenne (taux des pays).
- **l. 103** · « - **S294** · TEDB : la Commission la donne-t-elle pour source officielle des taux du guich… » : Commission européenne (TEDB).

### `.claude/rules/isolation-cabinets.md`

- **l. 58** · « - le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif, ses messa… » : Échanges du cabinet (QW30-2).

### `.claude/rules/livre-de-police-et-occasion.md`

- **l. 69** · « - le prix d'achat d'un objet, base de sa marge, est sa part du prix payé (ou son prix à l'… » : Commissions de l'achat d'un objet, hors du prix d'achat de la marge.

### `.claude/rules/lois-a-relire.md`

- **l. 47** · « - **S028** · Code de la propriété intellectuelle, L. 311-4, R. 311-9 et R. 311-10, et déci… » : Commission de la copie privée.
- **l. 203** · « - **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, d… » : W28-1, ordonnance de 1945.

### `.claude/rules/outillage.md`

- **l. 55** · « - L'éditeur seul les tient, en ajout seul, chaque ligne datée (dates d'effet, source, date… » : Référentiels, Commission européenne.

### `.claude/rules/place-des-documents.md`

- **l. 13** · « - Comptent, seuls, les fichiers que déposent les comptes de la société, son cabinet lié et… » : Place des documents (QW30-2).
- **l. 16** · « - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de s… » : Place des documents (QW30-4).
- **l. 17** · « - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses… » : Place des documents (QW30-2).
- **l. 25** · « - Cabinet d'expertise comptable (place sans limite, aucune alerte, dépôts chez un client c… » : Place du cabinet (QW30-2).

### `.claude/rules/tva-sur-la-marge.md`

- **l. 22** · « - Le prix d'achat est celui que facture le vendeur ou qu'inscrit le livre de police (pour… » : Commissions de l'achat, hors du prix d'achat de la marge.
- **l. 35** · « - Dépôt-vente : un objet déposé se vend seulement au nom de l'établissement, sur la marge,… » : Vente « à la commission » refusée pour un dépôt-vente.

## Chevauchement avec le lot 2

- Même ligne que le lot 2 : .claude/rules/conservation-et-effacements.md l. 52, CLAUDE.md l. 48 ; ces lignes restent justes ici.
- Proposition du lot 2 lue dans son état du 24/12/2026 à 11:04 UTC (fichier encore en mouvement) : aucune ligne à changer ou qui dépend ici n'y est changée.
- Le lot 2 ajoute en fin de fichier : `.claude/rules/donnees-personnelles.md`, `.claude/rules/lois-a-relire-suite.md`, `.claude/rules/nouveau-piliqi.md`, `.claude/rules/production-comptable-du-cabinet.md` ; les entrées W30-1, W30-3 et W30-5 de `lois-a-relire-suite.md` se changent donc en place, et une relecture nouvelle de la commission (BR-CO-16, BT-114) se met dans W30-3 : ajoutée en fin de fichier, sous le numéro W30-13, elle tomberait sous le titre du cabinet que le lot 2 ajoute.

## Écarts à porter à la suite (proposition et questions)

1. **Exactitude hors du prix public.** « À 20 % et à 0 %, c'est toujours exact » ne vaut qu'au prix public de 0,20 € HT. Calcul fait avec la retenue d'aujourd'hui, arrondie au centime supérieur (point 1), sur 1 à 2 000 paiements :
   - à 20 %, un forfait propre de 0,02, 0,07, 0,12, 0,17, 0,22 ou 0,27 € HT (retenus 0,03, 0,09, 0,15, 0,21, 0,27, 0,33 €) laisse la moitié des totaux sans HT exact ; un forfait de 0,04, 0,09, 0,14, 0,19, 0,24 ou 0,29 € HT en laisse un sur six ;
   - à 8,5 %, chaque prix de 0,01 à 0,30 € HT en laisse de 6,45 % à 7,9 %, sauf 0,28 € HT (0,31 € retenu), où tous les totaux ont un HT exact ;
   - une hausse légale du taux (point 4) en crée aussi : à 21 %, la retenue de 0,20 € HT passe à 0,25 € et 17,3 % des totaux n'ont pas de HT exact (16 paiements, 4,00 € : 3,30 € HT donne 3,99 €, 3,31 € HT donne 4,01 €).
   La règle du centime d'arrondi (point 3) doit donc valoir pour tout taux et tout prix, pas seulement à 8,5 % (`outils/atteignables.py`, `outils/verifier-chiffres.py`).
2. **« Une ligne par paiement » est une décision de l'éditeur.** P2, acceptée par « oui tu prends », la porte, et la marque de commission l. 23 le dit. Si la recherche du point 7 ne trouve pas de forme juste qui garde une ligne par paiement (par exemple les centimes de B répartis sur les lignes, à 0,20 € ou 0,21 € HT), passer à une ligne par taux est une question à l'éditeur, pas un choix de Claude. Trois lignes en dépendent : abonnements l. 38, charges-et-tva l. 21, facture-electronique l. 50.
3. **Texte de la bulle « i » sans établissement.** La bulle se montre sur la page publique et à « Changer vos fonctions et vos options », dans l'espace de la société, et son texte sert à la page « Intégrations » (commission l. 28, abonnements-formules l. 26 et 30, nouveau-piliqi l. 37). Le point 6 parle de la bulle « d'un établissement à 8,5 % ». Reste à trancher : ce que la bulle dit au public (les deux prix ?) et à une société qui a des établissements à 8,5 % et ailleurs. Même question pour la case d'acceptation de la connexion, faite pour un compte Stripe qui peut servir plusieurs établissements (integrations l. 24).
4. **Conditions générales hors taxes.** abonnements-formules l. 53 dit « tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels ». Le prix de 0,22 € TTC le contredit : il faut y écrire une exception.
5. **Remboursement de commission fait à la main chez Stripe : question QW30-14.** La détection reste (`application_fee.refunded`, rapprochement de chaque nuit, une entrée dans « À traiter »). Il faut décider de sa suite :
   - fait avant la facture du mois, la facture part-elle de la retenue brute ou nette ?
   - fait après, un avoir de PILIQI suivrait abonnements l. 50 (crédit imputé ou remboursé) et rendrait l'argent une seconde fois.
   Selon la réponse, d'autres règles gardent ou perdent une trace de ce remboursement : « somme rendue » (commission l. 29 et 32, administration l. 46, isolation-et-lectures l. 81), le versement (integrations l. 20 et 48), le journal (emails l. 49), les comptes de la société (commission l. 35) et la clé de Stripe (administration l. 73).
6. **Le centime d'arrondi chez la société et dans « Encaissée ».** La charge importée vaut HT + TVA, soit le retenu + 0,01 €, et elle est payée par la retenue : il faut dire où va ce centime (commission l. 35, charges-et-tva l. 37, comptabilite l. 49, W30-5 à faire vérifier par un expert-comptable). Il faut aussi dire ce que porte le statut « Encaissée » quand le TTC vaut le retenu + 0,01 € et l'encaissé le retenu (commission l. 25).
7. **Numéros.** La question nouvelle prend QW30-14 (le lot 2 a pris QW30-6 à QW30-13). W30-1, W30-3 et W30-5 se changent en place, et la relecture nouvelle de la commission (BR-CO-16, BT-114) se met dans W30-3 : le lot 2 ajoute W30-9 à W30-12 en fin de `lois-a-relire-suite.md`, sous son propre titre « Cabinet : … », et une entrée W30-13 ajoutée après eux tomberait sous ce titre.
8. **Place dans les fichiers.** tables-de-la-base.md (marge de 9 caractères), administration-de-l-editeur.md (11) et commission-paiement-en-ligne.md (19) touchent la limite. Il faut y retirer d'abord le trop retenu, puis ajouter ; aucune ligne ne s'ajoute au milieu. Les marges se recalculent une fois le lot 2 appliqué : il change aussi `abonnements.md`, `abonnements-formules.md`, `CLAUDE.md`, `lois-a-relire-suite.md`, `nouveau-piliqi.md` et d'autres fichiers de ce relevé.
9. **Lignes qui perdent tout leur objet.** Commission l. 24 (« Arrondi et trop retenu ») et l. 30 (« Tables du trop retenu ») ne s'enlèvent pas : chacune se remplace en place par une règle qui la rend juste, par exemple la règle nouvelle de la facture tirée de la retenue et de l'arrondi, et la détection d'un remboursement fait hors de PILIQI.
10. **CLAUDE.md et feuille de route.** Seules CLAUDE.md l. 85 et feuille-de-route l. 27 changent, par nécessité absolue : elles nomment « trop retenu à rendre » et « le remboursement de son trop retenu », qui disparaissent. Aucune autre ligne de ces deux fichiers ne change.
11. **Portée de la décision.** Ce relevé suit le texte de la tâche : 0,22 € TTC aux seuls établissements à 8,5 % (Guadeloupe, Martinique, La Réunion), 0,20 € HT ailleurs. Le libellé de cette tâche dans la liste des tâches de la session dit « 0,22 € TTC partout ». Si la décision vaut partout, il faut refaire les verdicts du point 6 (annonce, conditions générales, montants écrits) et ceux de Guyane et de Mayotte, sans TVA. Retenue fixe de 0,22 € à 20 %, tous les totaux de 1 à 2 000 paiements ont un HT exact, mais le HT d'un paiement (0,1833 €) n'est plus un nombre de centimes.

## Complément : 0,22 € TTC partout

L'éditeur a décidé que la commission vaut 0,22 € TTC par paiement partout, et non plus seulement à 8,5 %. Le relevé ci-dessus a donc été repris ligne par ligne. Le détail est dans `releve-complement.tsv`, et le texte nouveau de chaque ligne dans `proposition.json`.

**Couverture.** Chaque ligne de CLAUDE.md, de la feuille de route et de `.claude/rules/` qui dit « commission », `application_fee`, « Stripe retient », « retenue par Stripe », « trop retenu » ou `tarifs_propres` est dans le relevé : aucune ligne n'y manque. Recherches faites en plus :

- « 0,217 », « P2 » (pour la commission) : aucune ligne ;
- « centime supérieur » : seule la ligne 22 de `commission-paiement-en-ligne.md` le dit pour la commission ; les autres lignes parlent d'autres arrondis et restent ;
- « somme retenue par territoire » : lignes 22 et 37 de `commission-paiement-en-ligne.md` ;
- « 0,20 € HT » : 6 lignes, dont 5 changent (CLAUDE.md l. 85, `abonnements-formules.md` l. 20, `activites-et-limites.md` l. 42, `commission-paiement-en-ligne.md` l. 22, `paiements-et-avoirs.md` l. 38) ; la sixième, les factures en plus de `abonnements-formules.md` (l. 33), reste ;
- « 0,24 € » : lignes 22 et 37 de `commission-paiement-en-ligne.md`.

**Lignes à changer : 51 au lieu de 42** (49 au premier complément, plus `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et l. 40 au tour 2).

| Ligne | Avant | Après | Pourquoi |
|---|---|---|---|
| `commission-paiement-en-ligne.md` l. 21 | reste juste | à changer | Le passage ne fige plus de prix HT ni de taux. |
| `abonnements-formules.md` l. 55 | reste juste | à changer | `tarifs_abonnement` tient le prix TTC de la commission. |
| `abonnements.md` l. 24 | reste juste | à changer | Idem. |
| `administration-de-l-editeur.md` l. 32 | reste juste | à changer | Le forfait propre fixe un prix TTC. |
| `integrations-et-paiement-en-ligne.md` l. 39 | reste juste | à changer | Prix TTC figé, et plus d'expiration à un nouveau taux. |
| `abonnements.md` l. 50 | dépend | à changer | L'avoir d'une commission remboursée chez Stripe est déjà remboursé, sans crédit (QW30-7 bis). |
| `lois-a-relire-suite.md` l. 20, W30-5 | dépend | à changer | L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue et la commission remboursée. |
| `comptabilite-cloture-banque-et-tresorerie.md` l. 37 | reste juste | à changer | Tour 2 : la part d'un versement qui rend une commission attend son avoir de PILIQI en `4711`, que solde cet avoir. |
| `comptabilite-cloture-banque-et-tresorerie.md` l. 40 | reste juste | à changer | Tour 2 : la commission remboursée entre en `4711` à l'affectation et en sort par son avoir ; tant qu'elle y attend, elle compte dans le refus de la clôture. |

**Lignes qui dépendaient et restent justes : 5.**

- `abonnements.md` l. 38 ;
- `charges-et-tva.md` l. 21 et l. 37 (une TVA à un centime de HT × taux se recopie de la pièce sans question) ;
- `facture-electronique.md` l. 50 ;
- `comptabilite.md` l. 49.

**Le point 11 du relevé ne vaut plus.** Il disait « 0,22 € TTC aux seuls établissements à 8,5 %, 0,20 € HT ailleurs » ; c'est maintenant 0,22 € TTC partout.

**Le point 7 du relevé est remplacé.** Les questions nouvelles prennent les numéros QW30-6 bis et QW30-7 bis, et non QW30-14.

**Place dans les fichiers après la proposition** (`LC_ALL=C.UTF-8 wc -m`) :

Tailles mesurées au tour 4 sur la copie `sortie/` (proposition seule, 52 entrées, 17 fichiers) et sur `sortie-avec-lot2/` (avec `../propositions-lot2/proposition.json` dans son état du 24/12 à 14 h 06 UTC, copié dans `travail/tour3/proposition-lot2-1412.json`, 89 entrées sur 31 fichiers, qui change encore), après `outils/appliquer.py` :

| Fichier | Avant | Après | Après, avec le lot 2 |
|---|---|---|---|
| `.claude/feuille-de-route.md` | 23 949 | 23 944 | 23 944 |
| `.claude/rules/abonnements-formules.md` | 37 173 | 37 391 | 37 737 |
| `.claude/rules/abonnements.md` | 38 202 | 38 383 | 38 593 |
| `.claude/rules/activites-et-limites.md` | 12 201 | 12 139 | 12 139 |
| `.claude/rules/administration-de-l-editeur.md` | 39 989 | 38 790 | 38 790 |
| `.claude/rules/commission-paiement-en-ligne.md` | 39 981 | 39 923 | 39 923 |
| `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md` | 24 995 | 25 359 | 25 359 |
| `.claude/rules/conservation-et-effacements.md` | 13 849 | 13 799 | 14 051 |
| `.claude/rules/demandes-repetees.md` | 21 417 | 21 070 | 21 767 |
| `.claude/rules/emails-audit-fichiers.md` | 34 115 | 34 071 | 34 095 |
| `.claude/rules/integrations-et-paiement-en-ligne.md` | 38 875 | 38 764 | 38 764 |
| `.claude/rules/isolation-et-lectures.md` | 30 006 | 30 099 | 30 384 |
| `.claude/rules/lois-a-relire-suite.md` | 5 559 | 9 815 | 12 439 |
| `.claude/rules/nouveau-piliqi.md` | 17 477 | 17 342 | 18 799 |
| `.claude/rules/paiements-et-avoirs.md` | 23 639 | 23 574 | 23 726 |
| `.claude/rules/tables-de-la-base.md` | 39 991 | 38 816 | 38 816 |
| `CLAUDE.md` | 23 362 | 23 409 | 24 298 |

Chaque fichier garde son nombre de lignes avec la proposition seule ; le lot 2 ajoute ses lignes en fin de fichier. Avec le lot 2, le plus grand fichier est `cabinets.md`, du lot 2, à 39 989 caractères, puis `vitesse-et-tables-de-totaux.md`, que seul le lot 2 touche, à 39 907 ; aucun fichier n'atteint 40 000. Au tour 3, seule `lois-a-relire-suite.md` avait changé (W30-3, défauts 2 et 3). Au tour 4 (défauts 1 et 5), `commission-paiement-en-ligne.md` passe de 39 727 à 39 923 caractères (l. 24, 30 et 37) et `lois-a-relire-suite.md` de 8 817 à 9 815 (W30-3) ; avec la proposition du lot 2 bis du 24/12 à 14 h 46 UTC (`travail/tour4/proposition-lot2bis-1446.json`, 89 entrées sur 31 fichiers, appliquée dans `travail/tour4/sortie-avec-lot2bis/`), les plus grands fichiers restent `cabinets.md` (39 989) et `commission-paiement-en-ligne.md` (39 923), sous 40 000.
