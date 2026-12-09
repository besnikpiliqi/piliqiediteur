# Entrées à ajouter à « À faire vérifier par un professionnel » (cahier/4)

Préparé le 09/12/2026. Fichier visé : `maquette-et-cahier/cahier/4-a-faire-verifier-par-un-professionnel.md` (copie lue : branche `claude/sauvegarde-maquette-cahier`, commit `9151436b` du 09/12/2026 à 17 h 06 UTC). Les entrées existantes vont jusqu'à R9 ; les nouvelles suivent R9, avant « Tableau récapitulatif » (ligne 2027), au format de R1 et R2.

Elles reprennent les six entrées de la section 4 du rapport (G1, G4, G6, G9, G10, Q191), mises à jour par la relecture des sources du 09/12/2026, et en ajoutent trois : le circuit international (G7), le paiement en ligne (G2 et réponses du 09/12) et le visa noté pendant une suspension (réponses du 09/12). Les textes des règles sont dans `textes.md`.

---

## R10 · Ticket transformé en facture

**Question.** Un client demande une facture pour un ticket déjà payé. Comment PILIQI la fait-il, à quelle date, et pour quels clients ?

**Décision de Claude : un avoir d'annulation interne et une facture identique, émise le jour du geste et payée par cet avoir, la date du ticket devenant la date de l'opération ; aussi pour un client professionnel.**

**Pourquoi**

- Un ticket signé ne change jamais : seule une facture nouvelle peut le remplacer, et l'avoir d'annulation garde la trace du ticket.
- La date d'une facture est celle de sa délivrance ; la date de l'opération s'imprime quand elle en diffère. Dater la facture du jour du ticket l'antidaterait.
- Un assujetti doit une facture à un client assujetti ou à une personne morale : réserver le geste aux particuliers serait contraire à la loi.
- La même vente ne doit compter qu'une fois pour la TVA, le stock, la caisse et l'e-reporting.

**Ce que PILIQI fait**

1. Un ticket entièrement payé, retrouvé par son numéro, se transforme d'un seul geste : on ne saisit que le client. Dans la même transaction signée, un avoir d'annulation total du ticket, jamais remis au client, puis une facture aux mêmes lignes, prix, taux et totaux, payée par le crédit de l'avoir (« Payée par l'avoir n° … (annulation du ticket n° …) »).
2. La facture est émise le jour du geste et porte la date du ticket comme date de la livraison ou de la prestation.
3. L'avoir et la facture comptent pour la TVA dans la même période, où ils s'annulent : les biens à la date du ticket, la part de services le jour du geste, par la répartition des encaissements.
4. L'avoir d'annulation n'est pas un bon d'avoir : son crédit ne s'impute que sur cette facture, et le client comptoir n'en garde jamais de solde. Ni l'avoir ni la facture ne font de mouvement de stock. Dans la caisse, l'imputation compte en crédit d'avoir utilisé, jamais en encaissement.
5. Refus : ticket qui reste dû, déjà transformé, repris par un avoir, ou qui porte un bordereau de détaxe.
6. Pour un client professionnel, la facture suit son circuit : facture électronique s'il est assujetti et établi en France, e-reporting international sinon (R13).
7. Règles : `documents-de-vente.md` (« Transformer un ticket en facture »), `paiements-et-avoirs.md` (ordre d'imputation, bon d'avoir, demandes répétées), `achats-et-stock.md` (grand livre du stock), `caisse-et-clotures.md` (contenu d'une clôture).

**Ce sur quoi repose la décision (à confirmer)**

- Obligation de facturer : CGI art. 289, I-1-a jusqu'au 31/12/2026 (BOI-TVA-DECLA-30-20-10-10 § 10, lu le 09/12/2026 ; texte de l'article non relu) ; CIBS L. 216-30, 1° et L. 216-31 dès le 01/01/2027 (lus le 09/12/2026).
- Date de la facture et date de l'opération : CGI, annexe II, art. 242 nonies A, I-6° et I-10° (BOI-TVA-DECLA-30-20-20-10 § 140 et § 160, lus le 08/12/2026).
- L'annulation dans la même période et l'absence d'encaissement nouveau sont des décisions de Claude : aucun texte relu ne décrit ce geste.

**Questions au professionnel**

- Faut-il, sur la facture, une mention de plus qui la rattache au ticket annulé ?
- Pour un client professionnel et une prestation déjà payée au ticket, le statut « encaissée » de la facture électronique doit-il porter la date du geste (ce que fait PILIQI) ou celle du paiement du ticket ?
- Faut-il un délai au-delà duquel un ticket ne se transforme plus ?

**État.** Décision prise le 09/12/2026 (règles G1). Maquette à mettre à jour (« Transformer en facture » sur la fiche d'un ticket et à la caisse). Réponse d'un professionnel : en attente.

## R11 · Preuve d'une livraison intracommunautaire

**Question.** Quand une livraison à un client professionnel d'un autre État membre est-elle prouvée, et que peut vérifier PILIQI ?

**Décision de Claude : deux éléments non contradictoires de deux parties indépendantes l'une de l'autre, de la société et du client, avec la déclaration écrite du client quand il transporte ; PILIQI contrôle ce qui se voit, et une preuve incomplète est rappelée sans bloquer la vente.**

**Pourquoi**

- Le règlement européen présume le transport par deux éléments délivrés par deux parties indépendantes du vendeur et de l'acquéreur ; « deux parties différentes » ne suffit pas.
- Ce n'est qu'une présomption : la société peut prouver autrement. Bloquer la vente serait plus dur que la loi.
- PILIQI ne peut pas vérifier l'indépendance réelle de deux entreprises : seulement que les deux émetteurs diffèrent et ne sont ni la société ni le client.

**Ce que PILIQI fait**

1. Chaque preuve porte « Établie par », obligatoire.
2. Une preuve notée par erreur s'annule par une annulation tracée, en ajout seul (auteur, instant, motif), par qui note les preuves.
3. Deux documents de transport, ou un document de transport et un autre élément (assurance ou paiement du transport, document officiel, récépissé d'entreposage), et la déclaration écrite du client quand c'est lui qui transporte ou fait transporter.
4. Sinon, la preuve est incomplète et rappelée dans l'« À faire », sans jamais bloquer la vente.
5. Règles : `territoires-et-ventes-hors-de-france.md` (« Preuves d'export et de livraison »).

**Ce sur quoi repose la décision (à confirmer)**

- Règlement d'exécution (UE) n° 282/2011, art. 45 bis (lu le 08/12/2026 ; EUR-Lex illisible le 09/12/2026).
- BOI-TVA-CHAMP-30-20-10 (version du 01/07/2026) § 40, § 50, § 90 et § 150, lus le 09/12/2026.
- CIBS L. 213-12, 1°, L. 213-13 et L. 216-8, lus le 09/12/2026 ; CGI art. 262 ter, I-1° jusqu'au 31/12/2026, non relu mot pour mot.

**Questions au professionnel**

- Le délai de la déclaration écrite du client (le dixième jour du mois qui suit la livraison, de mémoire) est-il le bon, et PILIQI doit-il le rappeler ?
- Un transporteur et son assureur peuvent-ils compter comme deux parties indépendantes ?

**État.** Décision prise le 09/12/2026 (règles G4). Maquette à mettre à jour (« Établie par » obligatoire ; geste `preuve.annuler`). Réponse d'un professionnel : en attente.

## R12 · Achats hors de France : acquisition, importation, frais d'approche, change

**Question.** Comment PILIQI enregistre-t-il un achat de marchandises à un fournisseur d'un autre État membre, une importation, leurs frais et une facture en monnaie étrangère ?

**Décision de Claude : TVA de l'acquisition calculée et autoliquidée à son exigibilité ; TVA de l'importation recopiée de la déclaration en douane ; frais d'approche dans le coût du stock ; taux de change à source fermée.**

**Pourquoi**

- La TVA d'une acquisition est due par l'acheteur et déductible sur la même déclaration : elle ne change pas le coût du stock.
- La douane calcule la TVA à l'importation : la recalculer créerait des écarts.
- Le coût d'un stock comprend le transport, les droits de douane et les frais directement attribuables.
- La loi fixe la source du taux de change : un relevé bancaire ou un taux libre est écarté pour la TVA.

**Ce que PILIQI fait**

1. Acquisition : saisie hors taxe, avec la date de la livraison ; TVA française par taux (total HT × taux, arrondi une fois), due et déductible, exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison.
2. Importation : TVA et droits recopiés de la déclaration en douane ; TVA autoliquidée au mois de la déclaration ; droits dans le coût ; validation possible avant la déclaration, avec un coût provisoire et la liste « Dédouanement à compléter ».
3. Frais d'approche : répartis entre les lignes de l'achat selon leur valeur, par cumul, au centime ; la facture d'un transporteur rattachée à l'achat est un achat, jamais aussi une charge.
4. Monnaie : taux à huit décimales et sa source ; jusqu'au 31/12/2026, le dernier taux de la BCE au jour de l'exigibilité ; dès le 01/01/2027, le taux public de l'arrêté prévu par l'art. L. 213-77 du CIBS ; pour une importation, le taux de la déclaration en douane ; le même taux sert au coût du stock.
5. Franchise en base : achat dans l'Union et importation refusés. Forfait agricole et activité exonérée : TVA ni calculée ni déclarée, phrase grise, comme pour une charge.
6. Règles : `achats-et-stock.md` (« Achats hors de France », grand livre du stock), `prix-et-tva.md` (« Achats »), `tva-exigible-et-regimes.md` (« TVA d'une période », « Réelle », « Rythme de la CA3 »).

**Ce sur quoi repose la décision (à confirmer)**

- Exigibilité de l'acquisition : CGI art. 269, 2-d (BOI-TVA-BASE-20-30 § 20 à § 40, lu le 09/12/2026) ; CIBS L. 214-3, 2°, lu le 09/12/2026.
- Importation : CGI art. 1695, II et art. 292 (lus le 08/12/2026) ; CIBS L. 218-2, L. 215-15, L. 213-64, L. 213-67, L. 213-69 et L. 216-3, lus le 09/12/2026.
- Change : CGI art. 266, 1 bis (BOI-TVA-DECLA-30-20-20-10 § 390, lu le 08/12/2026) ; CIBS L. 213-77, lu le 09/12/2026 ; l'arrêté de L. 213-77 : non trouvé ; code des douanes de l'Union, art. 53 (lu le 08/12/2026).
- Frais d'approche : BOI-BIC-PDSTK-20-20-10-10 § 30, lu le 09/12/2026 ; plan comptable général, art. 213-31 (le BOFiP cite l'ancien art. 321-20) : non relu.

**Questions au professionnel**

- Quel taux de change l'arrêté pris pour l'art. L. 213-77 du CIBS fixe-t-il à partir du 01/01/2027 ?
- Quel article du CIBS fixe le moment où la TVA d'une importation devient exigible à partir du 01/01/2027 ?
- Un seul taux pour la TVA et pour le coût du stock convient-il, ou le coût doit-il prendre le cours du jour de l'opération ?
- La répartition des frais d'approche selon la valeur des lignes convient-elle, ou faut-il pouvoir les répartir selon le poids ou la quantité ?

**État.** Décision prise le 09/12/2026 (règles G6). Maquette à mettre à jour (facture d'achat : nature de l'achat, monnaie, dédouanement, frais d'approche ; lignes de la CA3 tirées des achats). Réponse d'un professionnel : en attente.

## R13 · Circuit international : facture électronique ou e-reporting

**Question.** Quelles factures passent en facture électronique, et lesquelles dans l'e-reporting des opérations internationales entre professionnels ?

**Décision de Claude : la facture électronique pour un client assujetti établi en France ; l'e-reporting international pour un client professionnel non établi en France (sens « out ») et, dans le sens « in », seulement pour une acquisition intracommunautaire et un service acheté à un fournisseur non établi, jamais pour une importation.**

**Pourquoi**

- La facture électronique vise les opérations entre assujettis établis en France ; les opérations avec l'étranger passent par l'e-reporting.
- Le BOFiP exclut expressément les importations, déclarées en douane.

**Ce que PILIQI fait**

1. Il envoie la facture en données à SUPER PDP, la fait convertir en Factur-X, envoie ce fichier et lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF.
2. Un client professionnel non établi en France reçoit sa facture en PDF ; ses données entrent, facture par facture, dans le sens « out ».
3. Sens « in » : acquisition intracommunautaire et service autoliquidé d'un fournisseur non établi, en facture d'achat ou en charge ; jamais une importation ; Monaco garde sa règle.
4. Règles : `facture-electronique.md` (« Émission », « E-reporting des opérations internationales entre professionnels »).

**Ce sur quoi repose la décision (à confirmer)**

- BOI-TVA-DECLA-20-30-50-10 (publié le 30/09/2026) § 50 et § 60, lus le 09/12/2026.
- CGI art. 290 (version du 21/02/2026, lue par l'éditeur) ; CIBS L. 216-47, 1°, a, L. 216-48 et L. 216-36, lus le 09/12/2026 ; le décret des catégories d'opérations de L. 216-47 : non relu.

**Questions au professionnel**

- Une livraison de biens déjà en France par un fournisseur non établi, autoliquidée, entre-t-elle dans le sens « in » ?
- Le décret de L. 216-47 change-t-il la liste des opérations à partir du 01/01/2027 ?

**État.** Décision prise le 09/12/2026 (règles G7). Maquette à mettre à jour (module 9 de `PLAN-BASE` et L39, L41 de `cahier/5`). Réponse d'un professionnel : en attente.

## R14 · Avoir d'un fournisseur sur une charge

**Question.** Un fournisseur envoie une note d'avoir sur une charge déjà validée. Comment PILIQI réduit-il la TVA déductible, et quand ?

**Décision de Claude : l'avoir se rattache à la charge sans la modifier, garde les montants de sa note, et réduit la déduction au mois de la date de la note, ou au mois en cours quand ce mois est déjà déclaré.**

**Pourquoi**

- Le client qui a déduit la TVA de la facture doit réduire sa déduction de la taxe portée sur la note d'avoir.
- Une note « nette de taxe », quand le fournisseur renonce à régulariser sa TVA, n'oblige à rien réduire.
- À partir de 2027, la minoration du droit à déduction devient exigible quand le client détient le document qui la constate.

**Ce que PILIQI fait**

1. L'avoir se dépose et se valide comme une charge, rattaché à elle ; la charge validée ne change jamais.
2. PILIQI propose la TVA de chaque taux par différence de cumul des avoirs de la charge ; la note prime, avec les tolérances des charges.
3. Sa TVA déductible se réduit dans la proportion de celle de la charge (nature, prorata) ; il ne rend jamais plus que ce qui reste de la charge.
4. Règles : `charges-et-tva.md` (« Circuit d'une charge »), `tva-exigible-et-regimes.md` (« Réelle »).

**Ce sur quoi repose la décision (à confirmer)**

- BOI-TVA-DECLA-30-20-20-20 § 260 et § 270 (lus le 08/12/2026).
- Directive 2006/112/CE, art. 185, 1 (lu le 09/12/2026, version consolidée du 14/04/2025).
- CIBS L. 224-7, 1°, L. 224-2 et L. 224-3, lus le 09/12/2026.

**Questions au professionnel**

- Pour une charge de services, dont la TVA s'est déduite au paiement, la réduction attend-elle le remboursement par le fournisseur, ou se fait-elle dès la note ?
- Le mois de la date de la note convient-il, ou faut-il le mois de sa réception ?

**État.** Décision prise le 09/12/2026 (règles G9). Maquette à mettre à jour (module 10 : avoir rattaché à une charge). Réponse d'un professionnel : en attente.

## R15 · Détaxe : avoir sur un ticket qui porte un bordereau

**Question.** Un voyageur rend un article d'un ticket dont le bordereau de détaxe est noté. Que deviennent le bordereau et la TVA ?

**Décision de Claude : le bordereau ne se modifie pas : il s'annule dans PABLO, puis un nouveau se fait s'il reste des articles ; après le visa noté, l'avoir rend le prix sans TVA et retire sa base des exportations.**

**Pourquoi**

- PABLO permet d'annuler un bordereau, jamais d'en modifier les montants.
- Après le visa, la régularisation de R2 a déjà retiré la TVA du ticket : un avoir qui la rendrait encore la déduirait deux fois.
- Le visa manuel de la douane sur le formulaire papier fait foi, même quand PABLO montre le bordereau annulé par la douane.

**Ce que PILIQI fait**

1. L'émission de l'avoir avertit d'annuler le bordereau dans PABLO, puis d'en émettre un nouveau s'il reste des articles ; le ticket l'indique jusqu'à ce que l'annulation soit notée (date, auteur, n° du nouveau bordereau), en ajout seul.
2. Un bordereau annulé par l'établissement ne reçoit plus de visa.
3. Après le visa noté, l'avoir rend le prix sans TVA et retire sa base de la ligne des exportations.
4. Un ticket qui porte un bordereau ne se transforme pas en facture (R10).
5. Règles : `territoires-et-ventes-hors-de-france.md` (« Détaxe »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-12, 2° et L. 213-15, lus le 09/12/2026 ; CGI art. 262, I-2° jusqu'au 31/12/2026, non relu mot pour mot.
- FAQ PABLO-I de la douane (décembre 2021), lue le 08/12/2026 ; la « circulaire détaxe du 24 avril 2026 » de la douane : non lue (site en maintenance le 09/12/2026).

**Questions au professionnel**

- La circulaire du 24 avril 2026 change-t-elle l'annulation ou le visa des bordereaux ?
- Après le visa, si le remboursement au voyageur n'a pas encore eu lieu, l'avoir doit-il rendre le prix toutes taxes comprises, le remboursement ne portant plus sur l'article rendu ?

**État.** Décision prise le 09/12/2026 (règles G10), qui complète R2. Maquette à mettre à jour (module 7 : geste `detaxe.annulation` ; module 6 : avertissement à l'émission de l'avoir). Réponse d'un professionnel : en attente.

## R16 · TVA d'un autre État membre facturée à tort

**Question.** Un fournisseur d'un autre État membre facture la TVA de son pays sur une livraison qui est une acquisition intracommunautaire. Que fait PILIQI ?

**Décision de Claude : la facture se valide ; la TVA étrangère n'est ni déductible ni dans le coût du stock et se réclame au fournisseur ; la TVA française de l'acquisition est due et déductible.**

**Pourquoi**

- Seule la taxe exigible sur l'opération d'amont se déduit sur une déclaration française ; une TVA étrangère facturée à tort se réclame au fournisseur.
- La TVA française de l'acquisition est due quoi qu'ait fait le fournisseur ; autoliquidée, elle ne coûte rien à la société.

**Ce que PILIQI fait**

1. La TVA étrangère est recopiée de la facture, à part.
2. La facture entre dans la liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée (facture rectificative, remboursement obtenu, ou autre avec un motif).
3. La TVA française de l'acquisition se calcule comme pour toute acquisition (R12).
4. Règles : `prix-et-tva.md` (« Achats »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 221-2, 1°, L. 221-11 et L. 212-9, lus le 09/12/2026.
- BOI-TVA-DECLA-30-20-20-30 § 370 (lu le 08/12/2026).
- CJCE, 15/03/2007, Reemtsma, C-35/05 : non relu.

**Questions au professionnel**

- Une TVA étrangère jamais récupérée (régularisation « autre ») est-elle une charge de l'exercice, hors du coût du stock, comme le fait PILIQI ?
- La société peut-elle la demander par la procédure de remboursement de la TVA étrangère plutôt qu'au fournisseur ?

**État.** Décision prise le 09/12/2026 (règle Q191, décision de l'éditeur du 12/10/2026, accordée au droit). Maquette à mettre à jour (facture d'achat ; liste « TVA étrangère à régulariser »). Réponse d'un professionnel : en attente.

## R17 · Paiement en ligne

**Question.** Comment PILIQI enregistre-t-il un paiement reçu en ligne par le prestataire de paiement de l'établissement, à quelle date, et pour quel montant ?

**Décision de Claude : à la date où le prestataire confirme le paiement, pour la somme entière payée par le client, les frais du prestataire étant une charge de la société ; l'argent va directement à l'établissement.**

**Pourquoi**

- Encaisser des fonds pour le compte d'un tiers est en principe un service de paiement réservé aux prestataires agréés : l'argent ne passe jamais par l'éditeur.
- Le paiement règle la facture pour ce que le client a payé ; les frais du prestataire sont un service rendu à l'établissement, pas une réduction du prix.
- La date de l'encaissement rend exigible la TVA des services.

**Ce que PILIQI fait**

1. Il enregistre seul le paiement, au nom de l'établissement, sans vendeur, en mode « Paiement en ligne » (décision de l'éditeur du 09/12/2026).
2. Date de réception : le jour, au calendrier de l'établissement, où le prestataire confirme ; jeton : l'identifiant de l'événement du prestataire.
3. La contestation par la banque du client est une contre-passation ; rien n'est remboursé.
4. Règles : `paiements-et-avoirs.md` (« Paiement en ligne »), `caisse-et-clotures.md`.

**Ce sur quoi repose la décision (à confirmer)**

- Code monétaire et financier, art. L. 314-1 et L. 521-1 : non relus ; documents de l'ACPR lus le 09/12/2026.
- Moment de l'encaissement d'un paiement par carte pour la TVA : non relu.

**Questions au professionnel**

- Pour la TVA des services, l'encaissement d'un paiement par carte en ligne a-t-il lieu à la confirmation du prestataire, ou quand la somme arrive sur le compte bancaire de l'établissement ?
- Le prestataire choisi agit-il bien comme prestataire de l'établissement, sans que l'éditeur ait besoin d'un agrément ou d'un statut d'agent ?

**État.** Décision prise le 09/12/2026 (règles G2 et réponses de l'éditeur du 09/12/2026). Maquette à mettre à jour (module 19, L82 : lien de paiement, mode « Paiement en ligne »). Réponse d'un professionnel : en attente.

## R18 · Visa de détaxe noté pendant une suspension

**Question.** Une société suspendue ou résiliée note le visa d'un bordereau de détaxe. PILIQI ne prépare plus sa déclaration de TVA : où va la régularisation ?

**Décision de Claude : le visa se note encore ; la régularisation compte dans la TVA du mois où il est noté, et PILIQI dit de la reporter sur la déclaration que la société dépose hors de PILIQI.**

**Pourquoi**

- L'exonération est acquise au visa, quelle que soit la situation de la société dans PILIQI.
- Depuis la décision de l'éditeur du 09/12/2026, la société suspendue ou résiliée déclare sa TVA elle-même : elle doit savoir quoi reporter.

**Ce que PILIQI fait**

1. Le visa se note par qui note les bordereaux, comme avant la suspension.
2. La régularisation compte dans `TvaDeLaPeriode` au mois du visa ; la fiche du ticket et la page TVA, en lecture seule, disent de la reporter sur la déclaration déposée hors de PILIQI.
3. Règles : `territoires-et-ventes-hors-de-france.md` (« Détaxe »), `societe-et-etablissements.md`, `charges-et-tva.md` (« Déclaration de TVA (CA3) »).

**Ce sur quoi repose la décision (à confirmer)**

- CIBS L. 213-12, 2° et L. 213-15, lus le 09/12/2026.

**Questions au professionnel**

- La régularisation va-t-elle bien sur la déclaration de la période du visa quand la société déclare elle-même ?

**État.** Décision prise le 09/12/2026 (réponses de l'éditeur du 09/12/2026). Maquette à mettre à jour (page TVA d'une société suspendue). Réponse d'un professionnel : en attente.

---

## R2 · Ajout à son « État »

Remplacer la ligne d'état de R2 (`cahier/4`, ligne 1821, « **État.** Décision prise le 08/12/2026 (relecture de la TVA). Maquette à mettre à jour (date du visa, régularisation sur la page TVA). Réponse d'un professionnel : en attente. ») par :

> **État.** Décision prise le 08/12/2026 (relecture de la TVA), complétée le 09/12/2026 par R15 (avoir sur un ticket qui porte un bordereau, annulation du bordereau, avoir sans TVA après le visa) et R18 (visa noté pendant une suspension). Maquette à mettre à jour (date du visa, régularisation sur la page TVA, annulation du bordereau). Réponse d'un professionnel : en attente.

## Lignes du « Tableau récapitulatif »

Ligne de R2 à remplacer (ligne 2084) :

| R2 | Détaxe : régularisation au visa | Au visa noté, la vente devient une exportation exonérée, régularisée sur la déclaration de la période du visa ; complétée par R15 et R18 | `territoires-et-ventes-hors-de-france.md`, `tva-exigible-et-regimes.md` | Décision prise le 08/12/2026, complétée le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |

Lignes à ajouter après celle de R9 (ligne 2091), sans l'en-tête, répété ici pour la lecture :

| Code | Sujet | Décision | Règles | État |
|---|---|---|---|---|
| R10 | Ticket transformé en facture | Avoir d'annulation interne et facture identique, émise le jour du geste, datée du ticket pour l'opération, payée par l'avoir ; aussi pour un professionnel ; ni stock ni encaissement | `documents-de-vente.md`, `paiements-et-avoirs.md`, `achats-et-stock.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R11 | Preuve d'une livraison intracommunautaire | Deux éléments de deux parties indépendantes, de la société et du client ; « Établie par » obligatoire ; annulation tracée ; rappel sans blocage | `territoires-et-ventes-hors-de-france.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R12 | Achats hors de France | TVA de l'acquisition autoliquidée à son exigibilité ; TVA d'importation recopiée de la douane ; frais d'approche dans le coût ; taux de change à source fermée | `achats-et-stock.md`, `prix-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R13 | Circuit international | Facture électronique entre assujettis établis en France ; e-reporting international « out » et « in », jamais pour une importation | `facture-electronique.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R14 | Avoir d'un fournisseur sur une charge | Rattaché à la charge, montants de la note, déduction réduite au mois de la note ; note « nette de taxe » sans TVA | `charges-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R15 | Détaxe : avoir sur un ticket qui porte un bordereau | Annuler puis refaire le bordereau dans PABLO ; après le visa, avoir sans TVA, base retirée des exportations | `territoires-et-ventes-hors-de-france.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R16 | TVA d'un autre État membre facturée à tort | Ni déductible ni dans le coût ; liste « TVA étrangère à régulariser » ; TVA française de l'acquisition due et déductible | `prix-et-tva.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R17 | Paiement en ligne | Enregistré par PILIQI à la confirmation du prestataire, pour la somme entière, frais en charge ; argent directement à l'établissement | `paiements-et-avoirs.md`, `caisse-et-clotures.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R18 | Visa de détaxe pendant une suspension | Visa noté, régularisation au mois du visa, à reporter sur la déclaration faite hors de PILIQI | `territoires-et-ventes-hors-de-france.md`, `charges-et-tva.md` | Décision prise le 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R19 | TVA et clôture après la levée d'une suspension | CA3 déposées hors de PILIQI notées, la dernière ancrant le crédit ; d'ici là, estimation sans crédit reporté et pas de clôture de l'exercice | `charges-et-tva.md` | Décision de Claude du 09/12/2026 ; maquette à mettre à jour ; réponse en attente |
| R20 | CA3 du cabinet lié copiée dans la société | Copiée à l'accusé par PILIQI ; écriture de liquidation dans la société ; la copie lui reste à la fin du lien | `charges-et-tva.md`, `cabinets.md`, `isolation-et-lectures.md` | Décision de Claude du 09/12/2026 ; maquette à mettre à jour ; réponse en attente |

## R19 · TVA et clôture après la levée d'une suspension (décision de Claude, 09/12/2026)

**Question.** Après la levée d'une suspension, d'où repart la chaîne du crédit de TVA, et comment se clôture l'exercice qui couvre la suspension, alors que les CA3 de cette période ont été déposées hors de PILIQI ?

**Réponse écrite dans les règles** (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close ») : PILIQI reprend au mois en cours ; la société note, comme une CA3 notée et même avec un cabinet lié, chaque CA3 qu'elle a déposée hors de PILIQI pour une période finie avant la levée et qui n'a dans PILIQI ni CA3 télétransmise ni copie, la dernière ancrant la chaîne du crédit ; tant qu'elles ne sont pas notées, la TVA de la reprise est une estimation sans crédit reporté, et l'exercice qui couvre la suspension ne se clôture pas dans PILIQI. Une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI.

**À faire confirmer.** Que les CA3 notées (période, ligne 27, TVA nette due, date de dépôt, accusé) suffisent à passer les écritures de liquidation de la période de suspension et à ancrer la suite, sans autre pièce.

## R20 · CA3 déposée par le cabinet lié, copiée dans la société (décision de Claude, 09/12/2026)

**Réponse écrite dans les règles** (`charges-et-tva.md`, « Déclaration de TVA (CA3) » ; `cabinets.md`, fin d'un lien) : à l'accusé de la DGFiP, PILIQI copie dans la société la CA3 que le cabinet lié a télétransmise pour elle ; la comptabilité de la société en tire l'écriture de liquidation, et la copie lui reste à la fin du lien.

**À faire confirmer.** Que la CA3 déposée au titre du mandat est bien une pièce de la société, qu'elle garde après la fin de la mission.

## Q2 · Catégorie E ou O d'une prestation à un professionnel établi hors de l'Union (en attente de l'éditeur)

- Règle actuelle : O (`facture-electronique.md`, écrite le 13/11/2026), contre le choix E de l'éditeur du 12/11/2026 (Q427).
- O dit « hors du champ de la TVA française » (lieu de la prestation hors de France), ce qu'est cette prestation ; E dit « exonérée ».
- Point relevé le 09/12/2026 : la règle de la norme EN 16931 BR-O-02 interdit le n° de TVA du vendeur (BT-31) dans une facture qui porte une ligne O (docs.peppol.eu, BR-O-02, règle bloquante). Cette facture ne part jamais en facture électronique (PDF et e-reporting « out ») : la règle ne gênerait que si l'e-reporting international l'applique. À relire dans les spécifications externes et au bac à sable de SUPER PDP avant le lot qui le code.

## Textes que personne n'a pu relire mot pour mot le 09/12/2026 (Légifrance refusait la lecture automatique)

- CGI, art. 289, 262, 262 ter, 256 ter, 266, 269, 271, 286, 1695 et 292 : lus à travers le BOFiP ou le rapport du 08/12/2026.
- Code monétaire et financier, art. L. 314-1 et L. 521-1 (paiement en ligne).
- L'arrêté prévu par l'art. L. 213-77 du CIBS (taux de change dès le 01/01/2027) ; l'article du CIBS qui fixe l'exigibilité à l'importation ; le décret des catégories de L. 216-47.
- PCG, art. 213-31 (le BOFiP cite 321-20) ; CJCE Reemtsma (C-35/05) et Fini H (C-32/03).
- La circulaire détaxe de la douane du 24/04/2026 ; le délai de la déclaration écrite du client (règlement d'exécution 282/2011, art. 45 bis) ; la version en vigueur du BOI sur les bons (art. 256 ter) ; le moment de l'encaissement d'un paiement par carte en ligne.
