# Étape 1 : réponses de l'éditeur du 19/12/2026 (S094, S100, S103, S138, S097) et suite de la passe finale.
# ed(fichier, ancien, nouveau, S, sorte) ; sorte 'S' : chaque S doit paraître dans la ligne écrite ;
# 'citation' : renvoi seul.

Q = "question posée à l'éditeur"
D = "décision de Claude, option recommandée, 19/12/2026"
DE = "décision de l'éditeur du 19/12/2026"

E = []


def ed(f, old, new, S, sorte='S', disparait=''):
    E.append({'f': f, 'old': old, 'new': new, 'S': S, 'sorte': sorte, 'disparait': disparait})


# ---------- S094 : société effacée réinscrite (option a confirmée) ----------
ed('abonnements.md',
   D + ", S094, " + Q + " ; reste dû des factures échues",
   DE + ", S094 ; reste dû des factures échues",
   ['S094'])
ed('inscription-et-verification.md',
   "« Clôture de l'inscription ») (" + D + ", S094, " + Q + ").",
   "« Clôture de l'inscription ») (" + DE + ", S094).",
   ['S094'])
ed('inscription-et-verification.md',
   "pour qu'aucun numéro de document ne soit redonné (" + D + ", S094, " + Q + ").",
   "pour qu'aucun numéro de document ne soit redonné (" + DE + ", S094).",
   ['S094'])
ed('isolation-et-lectures.md',
   "(pour ne jamais redonner un numéro déjà émis sous ce SIREN) (" + D + ", S094, " + Q + ").",
   "(pour ne jamais redonner un numéro déjà émis sous ce SIREN) (" + DE + ", S094).",
   ['S094'])
ed('societe-et-etablissements.md',
   "jamais qu'une autre société l'a réservé (" + D + ", S094, " + Q + ").",
   "jamais qu'une autre société l'a réservé (" + DE + ", S094).",
   ['S094'])

# ---------- S100 : résiliation avant la fin de l'année payée (option a confirmée) ----------
ed('abonnements.md',
   "QM179 ; " + D + ", S100, " + Q + ").",
   "QM179 ; " + DE + ", S100).",
   ['S100'])
ed('abonnements-formules.md',
   "résiliation plus tôt : " + D + ", S100, " + Q + ").",
   "résiliation plus tôt : " + DE + ", S100).",
   ['S100'])

# ---------- S103 et point 19 revu : « une fois suspendu alors tout s'arrête » ----------
ed('abonnements.md',
   "et que ni la société ni lui ne sont suspendus ce jour-là, hors une suspension par l'éditeur pour faute ;",
   "et que ni la société ni lui ne sont suspendus ce jour-là, quel que soit le motif (" + DE + ", S103) ;",
   ['S103'],
   disparait="« hors une suspension par l'éditeur pour faute » : aucun jour de suspension ne compte, quel que soit le motif (S103, décision de l'éditeur)")
ed('abonnements.md',
   "un jour compte quand la société est validée, ni résiliée ni suspendue, hors une suspension par l'éditeur pour faute, "
   "et qu'au moins un de ses établissements, non suspendu par l'éditeur sans faute, a été dans une période d'activité",
   "un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, "
   "et qu'au moins un de ses établissements, non suspendu par l'éditeur, a été dans une période d'activité",
   ['S103'],
   disparait="« hors une suspension par l'éditeur pour faute » et « sans faute » du compte des jours (S103, décision de l'éditeur) ; le remboursement à l'année reste réservé à la suspension sans faute")
ed('abonnements.md',
   "(décision de Claude, option recommandée, 19/12/2026, S096, S136, " + Q + ") ;",
   "(décision de Claude, option recommandée, 19/12/2026, S096, S136, " + Q + " ; suspension : " + DE + ", S103) ;",
   ['S103'])
ed('abonnements.md',
   "    - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : "
   "le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste "
   "(sécurité, décision d'une autorité ou de justice, demande du représentant légal) ne le sont pas ; "
   "chaque mois, un jour de suspension par l'éditeur pour faute compte, et un jour de suspension pour un autre motif ne compte pas, "
   "pour la société ou pour le seul établissement suspendu, les autres établissements de la société restant comptés ; "
   "à l'année, l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, "
   "pour la société ou pour le seul établissement suspendu (ligne d'un établissement en plus, ou part de la formule un jour où il ne reste "
   "aucun établissement ouvert non suspendu sans faute) (décision de Claude du 13/12/2026 ; remboursement à l'année d'une suspension sans faute : "
   "décision de l'éditeur du 17/12/2026 ; " + D + ", S103, S136, " + Q + ").",
   "    - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : "
   "aucun jour de suspension par l'éditeur ne compte, quel que soit le motif, pour la société ou pour le seul établissement suspendu, "
   "les autres établissements de la société restant comptés (" + DE + ", S103) ; le motif ne sert plus qu'à l'année : "
   "le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste "
   "(sécurité, décision d'une autorité ou de justice, demande du représentant légal) ne le sont pas ; "
   "l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, "
   "pour la société ou pour le seul établissement suspendu (ligne d'un établissement en plus, ou part de la formule un jour où ses seuls "
   "établissements ouverts sont suspendus par l'éditeur sans faute) ; une suspension pour faute, comme une suspension pour impayé, "
   "ne se rembourse pas (décision de Claude du 13/12/2026 ; remboursement à l'année d'une suspension sans faute : "
   "décision de l'éditeur du 17/12/2026 ; " + D + ", S103, S136, " + Q + ").",
   ['S103'],
   disparait="« un jour de suspension par l'éditeur pour faute compte » (S103, décision de l'éditeur : aucun jour de suspension ne compte)")
ed('abonnements-formules.md',
   "c'est le siège s'il a été dans une période d'activité ce jour-là et n'était pas suspendu par l'éditeur sans faute, "
   "sinon l'établissement ouvert et non suspendu par l'éditeur sans faute le plus ancien par sa date de création dans PILIQI ; "
   "un établissement suspendu par l'éditeur pour faute garde sa place, compris ou en plus, et un établissement suspendu sans faute "
   "n'est ce jour-là ni compris ni en plus (voir « Abonnements », « Jour compté ») ;",
   "c'est le siège s'il a été dans une période d'activité ce jour-là et n'était pas suspendu par l'éditeur, "
   "sinon l'établissement ouvert et non suspendu par l'éditeur le plus ancien par sa date de création dans PILIQI ; "
   "un établissement suspendu par l'éditeur, quel que soit le motif, n'est ce jour-là ni compris ni en plus "
   "(voir « Abonnements », « Jour compté ») ;",
   ['S103'],
   disparait="« un établissement suspendu par l'éditeur pour faute garde sa place, compris ou en plus » (S103, décision de l'éditeur : aucun jour de suspension ne compte)")
ed('abonnements-formules.md',
   D + ", S136 ; suspension sans faute : S136, " + Q + ").",
   D + ", S136 ; suspension : " + DE + ", S103).",
   ['S103'])
ed('abonnements-formules.md',
   "retire un compte ou est suspendue pour impayé ;",
   "retire un compte ou est suspendue pour impayé ou pour faute ;",
   ['S103'])
ed('administration-de-l-editeur.md',
   "Le motif qui fait d'une suspension une faute de la société, ce que coûte chaque mois un jour de suspension pour faute ou sans faute "
   "et le remboursement à l'année d'une suspension sans faute : voir",
   "Un jour où elle court ne compte pas dans l'abonnement de la société ou de l'établissement suspendu, quel que soit le motif ; "
   "le motif qui fait d'une suspension une faute de la société et le remboursement à l'année d'une suspension sans faute : voir",
   ['S103'])
ed('administration-de-l-editeur.md',
   "(remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026) (" + D + ", S103, " + Q + ").",
   "(remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; jour de suspension : " + DE + ", S103) "
   "(" + D + ", S103, " + Q + ").",
   ['S103'])

# ---------- S138 : comptes du forfait ----------
ed('abonnements-formules.md',
   "chacune avec 1 établissement et 20 factures par mois compris : Simple, 13 €, 1 compte compris ;",
   "chacune avec 1 établissement et 20 factures par mois compris, et ses comptes compris en plus de celui du propriétaire : Simple, 13 €, 1 compte compris ;",
   ['S138'])
ed('abonnements-formules.md',
   "comptes de l'Essentielle : décision de l'éditeur du 17/12/2026 ;",
   "comptes de l'Essentielle : décision de l'éditeur du 17/12/2026 ; comptes en plus de celui du propriétaire : " + DE + ", S138 ;",
   ['S138'])
ed('abonnements-formules.md',
   "- Comptes du forfait : le propriétaire et chaque compte de la société non retiré, actif ou suspendu (administrateur, responsable, vendeur, "
   "observateur, et membre du cabinet pour un cabinet), avec ou sans e-mail ; chaque compte compte une fois pour toute la société,",
   "- Comptes du forfait : chaque compte de la société, hors celui du propriétaire, qui ne compte jamais (administrateur, responsable, vendeur, "
   "observateur, et membre du cabinet pour un cabinet), avec ou sans e-mail, un jour où il est actif à un moment de ce jour ; "
   "chaque compte compte une fois pour toute la société,",
   ['S138'],
   disparait="« le propriétaire » et « actif ou suspendu » (décision de l'éditeur du 19/12/2026, S138 : le propriétaire ne compte pas, seul ce qui est actif compte ; elle remplace sur ces deux points la décision de l'éditeur du 16/12/2026)")
ed('abonnements-formules.md',
   "(décision de l'éditeur du 16/12/2026 ; " + D + ", QM160 ; " + D + ", S138, " + Q + ").",
   "(décision de l'éditeur du 16/12/2026 ; propriétaire, tout autre compte, seuls les comptes actifs : " + DE + ", S138 ; " + D + ", QM160).",
   ['S138'])
ed('abonnements-formules.md',
   "- Les comptes de membre d'un établissement cédé ou fermé pour cessation ne comptent plus dès le lendemain de sa fermeture ; "
   "ceux d'un établissement fermé temporairement comptent ; la création d'un compte",
   "- Un compte suspendu tout le jour n'est pas actif ce jour-là ; un compte d'administrateur, de responsable, de vendeur ou d'observateur "
   "ne compte pas un jour où aucun de ses établissements n'a été dans une période d'activité, tous fermés, temporairement ou pour cessation, "
   "ou cédés, et un membre du cabinet compte chaque jour où il est actif ; la création d'un compte",
   ['S138'],
   disparait="« ceux d'un établissement fermé temporairement comptent » (décision de l'éditeur du 19/12/2026, S138 : un établissement fermé ou cédé ne compte pas)")
ed('abonnements-formules.md',
   "dont [m] en plus de ceux compris. » (" + D + ", S138, " + Q + ").",
   "dont [m] en plus de ceux compris. » (établissement fermé ou cédé : " + DE + ", S138 ; compte suspendu, compte de plusieurs "
   "établissements, membre du cabinet et alerte : " + D + ", S138, " + Q + ").",
   ['S138'])

# ---------- S097 : factures en plus (mécanisme confirmé) ; à l'année : piste de l'éditeur, question ouverte ----------
ed('abonnements-formules.md',
   "(décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; nombre choisi : " + D + ", S097, " + Q + " ; " + D + ", S108).",
   "(décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; 20 factures comprises, factures ajoutées au forfait à 0,20 € HT "
   "chacune et, au-delà des factures du forfait, 0,30 € HT : " + DE + ", S097 ; 30 à 490, les 20 comprises dedans : " + D + ", S097, " + Q
   + " ; " + D + ", S108).",
   ['S097'])
ed('abonnements-formules.md',
   "les factures au-delà restent à 0,30 € HT, comptées et payées chaque mois, sans remise (décision de l'éditeur du 17/12/2026 ;",
   "les factures au-delà restent à 0,30 € HT, comptées et payées chaque mois, sans remise ; question ouverte (piste de l'éditeur du 19/12/2026) : "
   "à l'année, compter les factures sur l'année payée, douze fois le nombre choisi du mois (240 sans l'option), chaque facture comptée s'en déduisant "
   "quel que soit son mois, chaque facture au-delà du nombre de l'année à 0,30 € HT, sans remise, comptée à la fin de son mois et facturée le 1er "
   "du mois suivant, un nombre monté en cours d'année ajoutant (nouveau nombre du mois − ancien) × 12 × jours qui restent ÷ jours de l'année, "
   "arrondi à la facture du dessus, et les alertes lisant le nombre de l'année et ce qui en reste ; tant que l'éditeur n'a pas répondu, la règle "
   "de cette ligne vaut (`organisation-du-travail.md`, « Une recommandation ne remplace jamais ») (" + Q + ", 19/12/2026, S097) "
   "(décision de l'éditeur du 17/12/2026 ;",
   ['S097'])

# ---------- Suite de la passe finale : dépôts nouveaux et demandes du dossier (S192, S198) ----------
ed('developpement.md',
   "    - demandes de documents et questions du dossier ouvertes, sur (societe_id, dossier_id, statut, echeance), les retards lus sur la date attendue ;",
   "    - demandes de documents et questions du dossier ouvertes, sur (societe_id, dossier_id, statut, echeance), les retards lus sur la date attendue, "
   "chaque demande du dossier portant son lien (`lien_id`) et l'unicité (societe_id, lien_id, id) que vise un dépôt "
   "(" + D + ", S192, S198, " + Q + ") ;",
   ['S192', 'S198'])
ed('developpement.md',
   "    - dépôts nouveaux, sur (societe_id, lien_id, created_at), pour les seuls dépôts ni utilisés ni retirés ;",
   "    - dépôts nouveaux, sur (societe_id, lien_id, created_at), pour les seuls dépôts ni utilisés ni retirés, chaque compte du cabinet ne comptant "
   "que ceux qu'il lit : ceux qui répondent à une demande qu'il lit (une demande « Paie » pour le gestionnaire de paie et le signataire seuls), "
   "et, sous le partage « justificatifs déposés », ceux faits hors d'une demande (voir `isolation-cabinets.md`, « selon les partages que le client "
   "accorde ») ; un dépôt vise sa demande par (cabinet_id, lien_id, demande_id) (" + D + ", S192, S198, " + Q + ") ;",
   ['S192', 'S198'])

# ---------- B-Q2 : `lignes_a_lettrer`, table de la société ou du cabinet ----------
ed('developpement.md',
   "sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet ») ;",
   "sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), "
   "et `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société ») ;",
   ['S191'])
ed('developpement.md',
   "la vue de la société n'additionne que les établissements où la personne voit tous les documents (" + D + ", S191).",
   "la vue de la société n'additionne que les établissements où la personne voit tous les documents (" + D + ", S191 ; "
   "`lignes_a_lettrer` : " + D + ", S191, " + Q + ", B-Q2).",
   ['S191'])
ed('developpement.md',
   "    - `lignes_a_lettrer` (société ou dossier, compte, compte auxiliaire, ligne, date, montant restant) :",
   "    - `lignes_a_lettrer` (table de la société, ou du cabinet pour un dossier, `BelongsToSociete`, sans établissement, le dossier visé par "
   "(societe_id, dossier_id), contrôlée par `app:verifier-isolation` ; compte, compte auxiliaire, ligne, date, montant restant) :",
   ['S191'])
ed('developpement.md',
   "elle donne les comptes à lettrer et la balance âgée, l'historique restant dans les lettrages ;",
   "elle donne les comptes à lettrer et la balance âgée, l'historique restant dans les lettrages (" + D + ", S191, " + Q + ", B-Q2) ;",
   ['S191'],
   disparait="rien : la table est nommée table de la société ou du cabinet (B-Q2, issue de la réécriture de S191)")

# ---------- Risque 3 : DOM en franchise en base (S016) ----------
ed('prix-et-tva.md',
   "et ne rendent pas la société mixte (voir « Charges et TVA », « Est mixte une société ») (" + D + ", S016, S018, " + Q + ").",
   "et ne rendent pas la société mixte (voir « Charges et TVA », « Est mixte une société ») ; dans un établissement en franchise en base, "
   "la franchise prime : ils ne s'appliquent pas, et ses ventes portent la seule mention de la franchise (ci-dessous, « Un établissement en "
   "franchise en base vend à 0 % ») (" + D + ", S016, S018, " + Q + " ; franchise en base : S016, " + Q + ").",
   ['S016'])

# ---------- Risque 5 : CA3 notée dans un exercice « Tenue hors de PILIQI » (S054, S065) ----------
ed('comptabilite.md',
   "et entre à l'« À faire » de qui tient la comptabilité, qui la complète des ventes faites hors de PILIQI (" + D + ", S042 ; S054, " + Q + ") ;",
   "et entre à l'« À faire » de qui tient la comptabilité, qui la complète des ventes faites hors de PILIQI ; dans un exercice « Tenue hors de PILIQI », "
   "où personne ne tient la comptabilité (ci-dessus, « Tenue hors de PILIQI par mon expert-comptable »), cette écriture au brouillard ne naît pas : "
   "l'écart au-delà de 1 € s'affiche seulement sur la déclaration notée, ligne de taux par ligne de taux, l'écriture de liquidation jusqu'à 1 € "
   "se générant comme ci-dessus (" + D + ", S042 ; S054, " + Q + " ; Tenue hors de PILIQI : S054, S065, " + Q + ") ;",
   ['S054', 'S065'])

# ---------- Risque 6 : « fermé » pour un cabinet (S205) ----------
ed('cabinets.md',
   "un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni fermé (jamais le seul fait qu'aucun de ses établissements n'est ouvert : "
   "voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit ») ;",
   "un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert "
   "ne le rendant jamais inactif (voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit ») ;",
   ['S205'],
   disparait="« fermé », mot qu'aucune règle ne définit pour une société : remplacé par les états que les règles définissent (clos, effacé)")
ed('cabinets.md',
   "(" + D + ", S205 ; cabinet fermé : S205, " + Q + ").",
   "(" + D + ", S205 ; états d'un cabinet actif : S205, " + Q + ").",
   ['S205'])
ed('charges-et-tva.md',
   "avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni fermé) dont le dossier a un signataire valable,",
   "avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé) dont le dossier a un signataire valable,",
   ['S205'])
