# Éditions de la passe finale : (fichier, ancien, nouveau, S, sorte)
# sorte : 'S' (mention écrite dans le texte, éléments au journal) ou 'citation' (renvoi seul).

Q = "question posée à l'éditeur"
D = "décision de Claude, option recommandée, 19/12/2026"

E = []


def ed(f, old, new, S, sorte='S', disparait=''):
    E.append({'f': f, 'old': old, 'new': new, 'S': S, 'sorte': sorte, 'disparait': disparait})


# ---------- Point 6 : motifs d'exonération des DOM (S016, S018) ----------
ed('prix-et-tva.md',
   "      - La liste ne s'ouvre qu'aux motifs que la société a déclarés dans ses paramètres fiscaux : une société qui n'en déclare aucun ne voit jamais la case.",
   "      - La liste ne s'ouvre qu'aux motifs que la société a déclarés dans ses paramètres fiscaux : une société qui n'en déclare aucun ne voit jamais la case. "
   "Motifs d'office des départements d'outre-mer : le pain et le riz, et les produits de première nécessité (ci-dessous, « Premiers motifs »), "
   "sont exonérés d'office dans un établissement de Guadeloupe, de Martinique ou de La Réunion, sans déclaration de la société ni case sur la ligne, "
   "sur toute ligne de livraison de biens d'un produit ou d'un article dont la fiche porte leur case, jamais sur une ligne « Sur place » d'un établissement "
   "« Restauration », prestation de services (BOI-TVA-GEO-20-20, § 70) ; n'étant pas déclarés, ils n'ouvrent pas le régime « activité exonérée de TVA » "
   "et ne rendent pas la société mixte (voir « Charges et TVA », « Est mixte une société ») (" + D + ", S016, S018, " + Q + ").",
   ['S016', 'S018'])

ed('prix-et-tva.md',
   "location d'un logement, hors hébergement (L. 231-21). Les autres (formation professionnelle continue, organismes sans but lucratif, assurance, opérations bancaires) s'ajoutent, chacun relu dans le CIBS.",
   "location d'un logement, hors hébergement (L. 231-21) ; en Guadeloupe, en Martinique et à La Réunion, appliqués d'office (ci-dessus, « Motifs d'office des départements d'outre-mer »), "
   "le pain et le riz, case « Pain ou riz » de la fiche, que l'établissement coche (BOI-TVA-GEO-20-20, § 65), et les produits de première nécessité, du 01/03/2025 au 31/12/2027 "
   "(ci-dessus, « au 31/12/2027, les produits de la liste » ; BOI-TVA-GEO-20-20, § 67), chacun avec son article du CIBS, relu avant le code, "
   "et ouvrant droit à déduction (BOI-TVA-GEO-20-20, § 3). Les autres (formation professionnelle continue, organismes sans but lucratif, assurance, opérations bancaires) "
   "s'ajoutent, chacun relu dans le CIBS (" + D + ", S016, S018, " + Q + ").",
   ['S016', 'S018'])

ed('prix-et-tva.md',
   "le pain et le riz à emporter exonérés, avec leur motif imprimé (BOFiP, BOI-TVA-GEO-20-20, § 65 ; article du CIBS relu avant le code), 8,5 % pour l'alcool (L. 213-151, L. 213-165) ;",
   "le pain et le riz à emporter exonérés d'office, avec leur motif imprimé (BOFiP, BOI-TVA-GEO-20-20, § 65 ; article du CIBS relu avant le code ; "
   "ci-dessous, « Motifs d'office des départements d'outre-mer »), 8,5 % pour l'alcool (L. 213-151, L. 213-165) (" + D + ", S016, " + Q + ") ;",
   ['S016'])

ed('prix-et-tva.md',
   "prend alors ce motif d'exonération daté, sans TVA, jusqu'au 31/12/2027 inclus, puis le taux de sa fiche ; la liste se relit à chaque arrêté qui la change (" + D + ", S018).",
   "prend alors d'office ce motif d'exonération daté (ci-dessous, « Motifs d'office des départements d'outre-mer »), sans TVA, jusqu'au 31/12/2027 inclus, "
   "puis le taux de sa fiche ; la liste se relit à chaque arrêté qui la change (" + D + ", S018 ; d'office : S018, " + Q + ").",
   ['S018'])

# ---------- Point 18 : prorata et société mixte (S016, S018) ----------
ed('charges-et-tva.md',
   "celles qui ne portent pas un motif d'exonération sans droit à déduction, ce que dit le motif (export et livraison intracommunautaire comprises), sur toutes ;",
   "celles qui ne portent pas un motif d'exonération sans droit à déduction, ce que dit le motif (export, livraison intracommunautaire et ventes exonérées d'office "
   "en Guadeloupe, en Martinique et à La Réunion, pain et riz et produits de première nécessité, qui ouvrent droit à déduction, BOI-TVA-GEO-20-20, § 3, comprises), sur toutes ;",
   ['S016', 'S018'])
ed('charges-et-tva.md',
   "(un service facturé le 15/12/2027 et payé le 10/01/2028 compte en 2028).",
   "(un service facturé le 15/12/2027 et payé le 10/01/2028 compte en 2028) (" + D + ", S016, S018, " + Q + ").",
   ['S016', 'S018'])
ed('charges-et-tva.md',
   "qui a déclaré au moins un motif d'exonération (voir « Prix et TVA des ventes ») ; aucune autre n'a de prorata.",
   "qui a déclaré au moins un motif d'exonération sans droit à déduction (voir « Prix et TVA des ventes ») ; aucune autre n'a de prorata (" + D + ", S016, S018, " + Q + ").",
   ['S016', 'S018'])

# ---------- Point 8 : « À émettre » (H2) ----------
ed('documents-de-vente.md',
   "la liste « À émettre » de l'établissement émet d'un geste un ou plusieurs brouillons choisis, chacun avec son jeton,",
   "la liste « À émettre » de l'établissement réunit tout brouillon de facture de l'établissement que le compte lit, préparé par un modèle, par un contrat de location "
   "ou saisi à la main, et en émet d'un geste un ou plusieurs choisis, chacun avec son jeton,",
   ['H2'])
ed('documents-de-vente.md',
   "l'envoi au client se fait comme pour toute facture, jamais de lui-même (décision de Claude, option recommandée, 14/12/2026, QL1).",
   "l'envoi au client se fait comme pour toute facture, jamais de lui-même (décision de Claude, option recommandée, 14/12/2026, QL1) (" + D + ", H2, " + Q + ").",
   ['H2'])

# ---------- Point 9 : liquidation d'une CA3 notée ou copiée (S054) ----------
ed('comptabilite.md',
   "l'écart (arrondi à l'euro et taxe portée à la base × le taux, voir « Déclaration de TVA », « Arrondi ») va en `658` quand la TVA déclarée est la plus haute, "
   "un crédit comptant en négatif, en `758` sinon, tant qu'il ne dépasse pas 1 € par ligne de taux de la déclaration ; au-delà, l'écriture n'est pas générée : "
   "elle naît au brouillard, préremplie, sa pièce la CA3, et entre à l'« À faire » de qui tient la comptabilité, qui la complète des ventes faites hors de PILIQI "
   "(" + D + ", S042, S054) ;",
   "PILIQI calcule lui-même la CA3 de la période depuis `TvaDeLaPeriode`, avec les règles d'« Arrondi » (arrondi à l'euro et taxe portée à la base × le taux, "
   "voir « Déclaration de TVA », « Arrondi ») : l'écart entre ce calcul et les montants enregistrés va toujours en `658` quand la TVA calculée est la plus haute, "
   "un crédit comptant en négatif, en `758` sinon ; l'écart qui reste entre ce calcul et les lignes 26, 27 et 28 déclarées va de même en `658` quand la TVA déclarée "
   "est la plus haute, en `758` sinon, tant qu'il ne dépasse pas 1 € par ligne de taux de la déclaration ; au-delà, l'écriture n'est pas générée : "
   "elle naît au brouillard, préremplie, sa pièce la CA3, et entre à l'« À faire » de qui tient la comptabilité, qui la complète des ventes faites hors de PILIQI "
   "(" + D + ", S042 ; S054, " + Q + ") ;",
   ['S054'])

# ---------- Point 10 : espèces après la clôture manuelle du jour (S045, S057) ----------
ed('caisse-et-clotures.md',
   "    - Après la clôture manuelle du jour, jusqu'à son minuit, sont refusés les tickets, les factures, les avoirs, les acomptes, les dépôts de garantie reçus ou rendus "
   "et les remboursements, à la caisse comme hors d'elle : « La journée est clôturée : ce geste se fera après minuit. » ; seuls se notent encore les paiements reçus "
   "hors de la caisse et les paiements en ligne, qui comptent dans la clôture suivante (ci-dessous, « les encaissements par mode de paiement ») (" + D + ", S057).",
   "    - Après la clôture manuelle du jour, jusqu'à son minuit, aucune caisse ne s'ouvre et sont refusés les tickets, les factures, les avoirs, les acomptes, "
   "les dépôts de garantie reçus ou rendus, les remboursements et les paiements en espèces, à la caisse comme hors d'elle : « La journée est clôturée : ce geste se fera "
   "après minuit. » ; seuls se notent encore les paiements reçus hors de la caisse en un autre mode et les paiements en ligne, qui comptent dans la clôture suivante "
   "(ci-dessous, « les encaissements par mode de paiement ») (" + D + ", S057 ; espèces et caisses : S045, S057, " + Q + ").",
   ['S045', 'S057'])

# ---------- Point 11 : « Tenue hors de PILIQI » (S065, G2-58) ----------
ed('comptabilite.md',
   "rien ne se fige ni ne se clôture, et les « À faire » de la comptabilité (mois à figer, `4711`) n'existent pas ; ceux de la banque vont à qui voit la banque de la société "
   "(" + D + ", S065).",
   "rien ne se fige ni ne se clôture, et les « À faire » de la comptabilité n'existent pas (ci-dessous, « Tenue hors de PILIQI par mon expert-comptable ») "
   "(" + D + ", S065).",
   ['S065'])
ed('comptabilite.md',
   "il exporte ses écritures de gestion au format du FEC, sans le nom légal d'un FEC, pour cet expert-comptable.",
   "il exporte ses écritures de gestion au format du FEC, sans le nom légal d'un FEC, pour cet expert-comptable. Dans tout exercice « Tenue hors de PILIQI », "
   "dans la Complète comme dans les autres formules, personne ne tient la comptabilité dans PILIQI : les gestes et les « À faire » de « qui tient la comptabilité » "
   "(ci-dessous, « Tiennent la comptabilité d'un exercice ») n'existent pas, dont ceux des mois à figer et de `4711`, hors ceux de la banque, qui vont à qui voit "
   "la banque de la société (" + D + ", S065, " + Q + ").",
   ['S065'])

# ---------- Points 12 et 24 : qui valide les charges (S064, S205, G4-11) ----------
ed('charges-et-tva.md',
   "    - Le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société (ni lien actif avec un cabinet vérifié, ni déclaration d'expert-comptable "
   "avec un compte actif, qui ont « Charges : voir, ajouter, saisir et valider ») ; sa validation est « validée par le propriétaire ». Un cabinet lié sans signataire valable "
   "ne compte pas comme comptable qui valide : tant qu'il n'en a pas, le propriétaire valide, et son « À faire » le dit (« Votre cabinet n'a plus de signataire : "
   "vous validez vos charges jusqu'à son retour. ») (" + D + ", S064).",
   "    - Le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société (ni lien actif avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni fermé) "
   "dont le dossier a un signataire valable, ni déclaration d'expert-comptable avec un compte actif, qui ont « Charges : voir, ajouter, saisir et valider ») ; "
   "sa validation est « validée par le propriétaire ». Un cabinet lié qui n'est pas actif (voir « Cabinets d'expertise comptable », « Un lien est actif »), "
   "ou sans signataire valable, ne compte pas comme comptable qui valide : dans ces deux cas, le propriétaire valide, et son « À faire » le dit, sans signataire valable "
   "par « Votre cabinet n'a plus de signataire : vous validez vos charges jusqu'à son retour. », pour un cabinet qui n'est pas actif par « Votre cabinet ne peut pas "
   "valider vos charges pour le moment : vous les validez vous-même. », sans en dire la raison (" + D + ", S064 ; cabinet actif : S064, S205, " + Q + ").",
   ['S064', 'S205'])
ed('charges-et-tva.md',
   "sauf un cabinet lié sans signataire valable, qui ne compte pas comme comptable qui valide (décision de l'éditeur du 16/12/2026) (" + D + ", S047, S064).",
   "sauf un cabinet lié qui n'est pas actif ou sans signataire valable, qui ne compte pas comme comptable qui valide (décision de l'éditeur du 16/12/2026) "
   "(" + D + ", S047, S064 ; cabinet actif : S205, " + Q + ").",
   ['S205'])
ed('isolation-cabinets.md',
   "jamais une qualité déclarée et non vérifiée, un autre dossier ni le reste de l'équipe du cabinet ;",
   "jamais une qualité déclarée et non vérifiée, un autre dossier ni le reste de l'équipe du cabinet ; pour décider qui valide ses charges (voir « Charges et TVA », "
   "« Le propriétaire ne valide que quand »), le seul fait que le cabinet lié est actif, lu par le lien actif, jamais le motif de sa suspension ou de sa résiliation "
   "(" + D + ", S064, S205, " + Q + ") ;",
   ['S064', 'S205'])

# ---------- Point 13 : fiche d'immobilisation (S068, S093) ----------
ed('comptabilite-cloture-banque-et-tresorerie.md',
   "- Immobilisations et inventaire : une ligne de charge cochée « Immobilisation » validée crée une fiche d'immobilisation (compte, libellé, base HT et TVA non déductible "
   "comprise, date de mise en service saisie, durée saisie), donnée de la société ;",
   "- Immobilisations et inventaire : une ligne de charge cochée « Immobilisation » validée crée, dans un exercice « Tenue dans PILIQI » seulement, une fiche "
   "d'immobilisation (compte, libellé, base HT et TVA non déductible comprise, date de mise en service saisie, durée saisie), donnée de la société ; dans tout autre "
   "exercice, aucune fiche ne naît, et la case garde ses autres effets (ligne 19 de la CA3 ; voir « Charges et TVA », « met sa TVA déductible en ligne 19 » "
   "et « Chaque immobilisation d'une société mixte ») ;",
   ['S068'])
ed('comptabilite-cloture-banque-et-tresorerie.md',
   "PILIQI n'en calculant aucun (" + D + ", S068).",
   "PILIQI n'en calculant aucun (" + D + ", S068 ; « Tenue dans PILIQI » seulement : S068, " + Q + ").",
   ['S068'])
ed('charges-et-tva.md',
   "sa validation crée la fiche d'immobilisation de la comptabilité (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Immobilisations et inventaire ») "
   "(décision de Claude, option recommandée, 13/12/2026) (" + D + ", S093).",
   "sa validation crée, dans un exercice « Tenue dans PILIQI » seulement, la fiche d'immobilisation de la comptabilité (voir "
   "`comptabilite-cloture-banque-et-tresorerie.md`, « Immobilisations et inventaire ») (décision de Claude, option recommandée, 13/12/2026) "
   "(" + D + ", S093 ; « Tenue dans PILIQI » seulement : S093, " + Q + ").",
   ['S093'])

# ---------- Point 14 : renvois vers la suite de la comptabilité (citation) ----------
ed('achats-et-stock.md',
   "(voir « Comptabilité de la société », « Travaux d'inventaire »)",
   "(voir `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire »)", ['citation'], 'citation')
ed('emails-audit-fichiers.md',
   "(voir « Comptabilité de la société », « Banque »)",
   "(voir `comptabilite-cloture-banque-et-tresorerie.md`, « Banque »)", ['citation'], 'citation')
ed('prix-et-tva-des-achats.md',
   "(voir « Comptabilité de la société », « Banque »)",
   "(voir `comptabilite-cloture-banque-et-tresorerie.md`, « Banque »)", ['citation'], 'citation')
ed('tableau-de-bord.md',
   "(voir « Comptabilité de la société », « Comptes annuels »)",
   "(voir `comptabilite-cloture-banque-et-tresorerie.md`, « Comptes annuels »)", ['citation'], 'citation')

# ---------- Point 15 : régime qui suit le régime simplifié gardé (S050) ----------
ed('societe-et-etablissements.md',
   "    - Tant que le régime de TVA de la société n'est pas choisi, PILIQI refuse de même",
   "    - Tant que le régime de TVA de la société n'est pas choisi, et, pour une société au « Régime simplifié jusqu'à la clôture de l'exercice ouvert en 2026 », "
   "tant que le régime qui le suit n'est pas choisi (voir « TVA exigible et régimes de TVA », « Exercice ouvert en 2026 et clos »), PILIQI refuse de même",
   ['S050'])
ed('societe-et-etablissements.md',
   "« Le régime de TVA de la société n'est pas encore choisi : demandez-le au propriétaire. » pour les autres.",
   "« Le régime de TVA de la société n'est pas encore choisi : demandez-le au propriétaire. » pour les autres (" + D + ", S050).",
   ['S050'])

# ---------- Point 19 : établissement suspendu par l'éditeur sans faute (S136, S096, S103) ----------
ed('abonnements-formules.md',
   "c'est le siège s'il a été dans une période d'activité ce jour-là et n'était pas suspendu par l'éditeur, sinon l'établissement ouvert et non suspendu le plus ancien "
   "par sa date de création dans PILIQI ; un établissement en plus ne se paie que les jours où il n'est pas l'établissement compris "
   "(décision de Claude, option recommandée, 19/12/2026, QM159, QM158 ; " + D + ", S136).",
   "c'est le siège s'il a été dans une période d'activité ce jour-là et n'était pas suspendu par l'éditeur sans faute, sinon l'établissement ouvert et non suspendu "
   "par l'éditeur sans faute le plus ancien par sa date de création dans PILIQI ; un établissement suspendu par l'éditeur pour faute garde sa place, compris ou en plus, "
   "et un établissement suspendu sans faute n'est ce jour-là ni compris ni en plus (voir « Abonnements », « Jour compté ») ; un établissement en plus ne se paie que "
   "les jours où il n'est pas l'établissement compris (décision de Claude, option recommandée, 19/12/2026, QM159, QM158 ; " + D + ", S136 ; suspension sans faute : "
   "S136, " + Q + ").",
   ['S136'])
ed('abonnements.md',
   "et qu'au moins un de ses établissements a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ;",
   "et qu'au moins un de ses établissements, non suspendu par l'éditeur sans faute, a été dans une période d'activité à un moment de ce jour, au calendrier de son territoire ;",
   ['S096'])
ed('abonnements.md',
   "hors ce cas, un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement ;",
   "hors ce cas, un jour sans établissement ouvert ne coûte rien chaque mois, et à l'année l'année payée reste payée, sans remboursement, hors un jour où ses seuls "
   "établissements ouverts sont suspendus par l'éditeur sans faute, dont la part de la formule se rembourse (ci-dessous, « les jours entiers payés et non servis ») "
   "(" + D + ", S096, S136, " + Q + ") ;",
   ['S096', 'S136'])
ed('abonnements.md',
   "(ligne de cet établissement en plus, ou part de la formule s'il était l'établissement compris)",
   "(ligne d'un établissement en plus, ou part de la formule un jour où il ne reste aucun établissement ouvert non suspendu sans faute)",
   ['S103', 'S136'])
ed('abonnements.md',
   "remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; " + D + ", S103, " + Q + ").",
   "remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; " + D + ", S103, S136, " + Q + ").",
   ['S103', 'S136'])

# ---------- Point 20 : champs lus par la tâche de facturation (S135, S136) ----------
ed('abonnements.md',
   "les périodes d'activité de ses seuls établissements, leur nom, leur code et leur territoire, et ses suspensions, jamais un document ; elle écrit la facture dans le "
   "contexte de cette société (décision de Claude du 13/12/2026).",
   "les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire "
   "du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude du 13/12/2026) "
   "(" + D + ", S135, S136, " + Q + ").",
   ['S135', 'S136'])

# ---------- Point 21 : administration-de-l-editeur.md (S103, S136, S182) ----------
ed('administration-de-l-editeur.md',
   "ni une réouverture ni un paiement ne la lèvent. Le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste non : "
   "chaque mois, un jour de suspension par l'éditeur pour faute compte dans l'abonnement de la société ou de l'établissement suspendu, un jour pour un autre motif n'y compte "
   "pas ; à l'année, l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, pour la société ou pour le seul "
   "établissement suspendu (ligne de cet établissement en plus, ou part de la formule s'il est l'établissement compris) (voir « Abonnements » et « Abonnements · formules » ; "
   "remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026)",
   "ni une réouverture ni un paiement ne la lèvent. Le motif qui fait d'une suspension une faute de la société, ce que coûte chaque mois un jour de suspension pour faute "
   "ou sans faute et le remboursement à l'année d'une suspension sans faute : voir « Abonnements », « suspension par l'éditeur, de la société », et « Abonnements · formules », "
   "« Établissements du forfait » (remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026)",
   ['citation'], 'citation',
   disparait="la règle de S103 (faute, jours comptés, remboursement à l'année) n'est plus écrite ici : elle reste entière dans abonnements.md, « suspension par l'éditeur, de la société », et formules, « Établissements du forfait » ; « s'il est l'établissement compris » disparaît avec elle")
ed('administration-de-l-editeur.md',
   "  - La suspension pour impayé se distingue : motif l'impayé, levée d'elle-même au paiement du reste dû, au niveau de la société seulement (voir « Abonnements ») ; "
   "les deux peuvent courir ensemble, avec les mêmes effets.",
   "  - La suspension pour impayé se distingue : motif l'impayé, levée d'elle-même au paiement du reste dû des factures échues, au niveau de la société seulement "
   "(voir « Abonnements ») ; les deux peuvent courir ensemble, avec les mêmes effets (" + D + ", S182).",
   ['S182'])

# ---------- Point 22 : entrées de l'« À faire » de l'abonnement (citation) ----------
ed('tableau-de-bord.md',
   "changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; chaque entrée s'arrête",
   "changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, "
   "les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures choisi » ; renouvellement de l'année : « Passer à l'année prend effet » ; "
   "compte de plus : « Les comptes de membre d'un établissement cédé ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son "
   "invitation » ; demande de rattachement hors de la Complète : « Une demande de rattachement reçue ») ; chaque entrée s'arrête",
   ['citation'], 'citation')

# ---------- Point 23 : renvois vers « Abonnements · formules » (citation) ----------
for f, old in [
    ('charges-et-tva.md', "- Charges et TVA : dans toute société de l'Étendue ou de la Complète (voir « Abonnements »)"),
    ('charges-et-tva.md', "« Importer en charge » sont dans l'Étendue et la Complète (voir « Abonnements »)"),
    ('achats-et-stock.md', "dans les formules qui l'ont (voir « Abonnements »), « Proposer depuis le stock bas »"),
    ('catalogue.md', "  - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements »)"),
    ('comptabilite.md', "- Dans la Complète (voir « Abonnements »), PILIQI tient toute la comptabilité générale"),
    ('comptabilite-cloture-banque-et-tresorerie.md', "  - Son onglet « Semaines à venir », dans les formules qui l'ont (voir « Abonnements »)"),
    ('devis.md', "sont dans l'Essentielle et au-dessus (voir « Abonnements »)"),
    ('facture-electronique.md', "- « Importer en charge » est dans l'Étendue et la Complète (voir « Abonnements »)"),
]:
    ed(f, old, old.replace("(voir « Abonnements »)", "(voir « Abonnements · formules »)"), ['citation'], 'citation')

# ---------- Point 25 : invitation d'un cabinet (S211) ----------
ed('comptes-et-equipe.md',
   "    - Une société invitée par un cabinet d'expertise comptable s'inscrit par le lien de son invitation, valable 7 jours, et naît validée, sans courrier "
   "(voir « Cabinets d'expertise comptable »).",
   "    - Une société invitée par un cabinet d'expertise comptable s'inscrit par le lien de son invitation, valable 7 × 24 heures, et naît validée, sans courrier "
   "(voir « Cabinets d'expertise comptable ») (" + D + ", S211).",
   ['S211'])

# ---------- Point 26 : établissements que le lien ou la déclaration ouvre (S236) ----------
ed('emails-audit-fichiers.md',
   "case « Documents » et établissements ouverts) ;",
   "case « Documents » et établissements que le lien ou la déclaration ouvre) ;",
   ['S236'])
ed('emails-audit-fichiers.md',
   "(RGPD, art. 5, 1, c et e, et art. 28, 3, a et g).",
   "(RGPD, art. 5, 1, c et e, et art. 28, 3, a et g) (" + D + ", S236).",
   ['S236'])
ed('emails-audit-fichiers.md',
   "par une requête filtrée par le lien ou la déclaration, la case et les établissements ouverts, lue par lots,",
   "par une requête filtrée par le lien ou la déclaration, la case et les établissements que le lien ou la déclaration ouvre, lue par lots,",
   ['S236'])
ed('emails-audit-fichiers.md',
   "le filtre « Exports de mon expert-comptable » la retrouve (décision de Claude du 13/12/2026).",
   "le filtre « Exports de mon expert-comptable » la retrouve (décision de Claude du 13/12/2026) (" + D + ", S236).",
   ['S236'])

# ---------- Point 27 : dépôt qui répond à une demande du cabinet (S192, S198) ----------
ed('isolation-et-lectures.md',
   "La base exige exactement un auteur, et `app:verifier-isolation` contrôle chaque table qui porte deux sociétés (" + D + ", S198).",
   "La base exige exactement un auteur, et `app:verifier-isolation` contrôle chaque table qui porte deux sociétés. Un dépôt de la société qui répond à une demande de "
   "documents du cabinet, ligne de la société sur le lien, vise sa demande par (cabinet_id, lien_id, demande_id), vers l'unicité (societe_id, lien_id, id) des demandes "
   "du dossier ; le cabinet le lit comme le dit `isolation-cabinets.md`, « selon les partages que le client accorde » (" + D + ", S198 ; dépôt qui répond à une demande : "
   "S192, S198, " + Q + ").",
   ['S192', 'S198'])
ed('isolation-cabinets.md',
   "    - selon les partages que le client accorde au lien : sa banque en lecture seule, ses justificatifs déposés et ses factures électroniques reçues,",
   "    - selon les partages que le client accorde au lien : sa banque en lecture seule, ses justificatifs déposés hors d'une demande et ses factures électroniques reçues,",
   ['S192', 'S198'])
ed('isolation-cabinets.md',
   "le propriétaire les lit, hors les données personnelles des salariés (" + D + ", S190) ;",
   "le propriétaire les lit, hors les données personnelles des salariés ; un dépôt de la société qui répond à une demande de documents du dossier (son fichier, son nom, "
   "sa date, son auteur et la demande visée), sans le partage des justificatifs déposés, par qui lit cette demande dans le cabinet (voir `isolation-et-lectures.md`, "
   "« Dans un cabinet, chaque dossier est isolé »), pour une demande « Paie » le gestionnaire de paie et le signataire seuls, lu par le lien actif, filtré par la demande "
   "et, s'il vise un établissement, par les établissements que le lien ouvre, un dépôt retiré quittant leurs listes (voir « Échanges entre le comptable et la société », "
   "« Un dépôt se retire ») ; sa clé vers la demande : `isolation-et-lectures.md`, « Une ligne qui cite deux sociétés » (" + D + ", S190 ; dépôt qui répond à une demande : "
   "S192, S198, " + Q + ") ;",
   ['S192', 'S198'])

# ---------- Point 28 : ce que la société lit d'une invitation ou d'une demande (S202, S095) ----------
ed('isolation-cabinets.md',
   "    - du cabinet qui demande le lien, son identité, son état de vérification et son n° d'inscription à l'Ordre ;",
   "    - du cabinet qui demande le lien, son identité, son état de vérification et son n° d'inscription à l'Ordre ; de la demande de rattachement ou de l'invitation "
   "« En attente » qui lui est adressée, les cases et les partages que le cabinet propose et, pour l'invitation « En attente », les établissements qu'elle ouvre, lus par "
   "la requête filtrée par `client_societe_id` (ci-dessous, « Les invitations et demandes de lien ») (" + D + ", S202, S095, " + Q + ") ;",
   ['S202', 'S095'])

# ---------- Point 29 : cabinet actif (S205) ----------
ed('cabinets.md',
   "un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué ;",
   "un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni fermé (jamais le seul fait qu'aucun de ses établissements n'est ouvert : "
   "voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit ») ;",
   ['S205'])
ed('cabinets.md',
   "(ci-dessus, « Un cabinet validé crée et travaille ») (" + D + ", S205).",
   "(ci-dessus, « Un cabinet validé crée et travaille ») (" + D + ", S205 ; cabinet fermé : S205, " + Q + ").",
   ['S205'])
ed('isolation-cabinets.md',
   "    - même quand son cabinet n'est plus vérifié, la liste de ses liens actifs (dénomination, SIREN, date du lien), pour y mettre fin.",
   "    - même quand son cabinet n'est plus vérifié ou n'est plus actif, la liste de ses liens actifs (dénomination, SIREN, date du lien), pour y mettre fin "
   "(" + D + ", S205, " + Q + ").",
   ['S205'])

# ---------- Point 1 : lois-a-relire.md (S161), entrée ajoutée à la main sous L28 ----------
LOIS_APRES = "- **S286** · BOI-CF-COM-10-10-30, § 260"
LOIS_ENTREE = (
    "- **S161** (source non officielle) · Code de commerce, L. 123-28 et D. 123-205-1, que citent les règles, quand la page de service-public.gouv.fr (F23266) cite "
    "le CGI, art. 286, et le code de commerce, R. 123-203 à D. 123-208-01 : références du livre des recettes et du registre des achats du micro-entrepreneur ; "
    "aussi, d'après la même page : regroupement par jour des ventes de moins de 76 € seulement pour les ventes au détail et les services rendus à des particuliers, "
    "registre des achats dû en franchise en base. Règles : `emails-audit-fichiers.md`, « Pour un micro-entrepreneur, PILIQI produit », « Le livre des recettes distingue » "
    "et « Le livre des recettes porte »."
)
