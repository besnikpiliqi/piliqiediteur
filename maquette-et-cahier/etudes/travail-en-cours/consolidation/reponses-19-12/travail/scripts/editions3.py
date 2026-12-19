# Étape 3 : S257 (Stripe Connect, décision de l'éditeur du 19/12/2026) et S258, d'après stripe-connect-note.md, partie b,
# relue contre l'état des règles le 19/12/2026. Aucune ligne insérée : chaque ligne nouvelle de la note est fondue dans une
# ligne voisine, hors les lectures permises ajoutées à la fin des fichiers dont la dernière section est « Lectures permises hors portée ».
# caisse-et-clotures.md n'est pas touché (consigne : rien n'y ajouter) : ses deux lignes vont au compte rendu.
AV = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/reponses-19-12/travail/avant3/nouveau/'
Q = "question posée à l'éditeur"
D = "décision de Claude, option recommandée, 19/12/2026"
DE = "décision de l'éditeur du 19/12/2026"


def M(*q):
    return "(" + D + ", " + ", ".join(q) + ", " + Q + ")"


E = []
_lignes = {}


def ligne(f, n, debut):
    if f not in _lignes:
        _lignes[f] = open(AV + f, encoding='utf-8').read().split('\n')
    t = _lignes[f][n - 1]
    if not t.startswith(debut):
        raise SystemExit('ligne inattendue ' + f + ' ' + str(n) + ' : ' + t[:90])
    return t


def ed(f, n, debut, new, S, sorte='S', disparait=''):
    E.append({'f': f, 'old': ligne(f, n, debut), 'new': new, 'S': S, 'sorte': sorte, 'disparait': disparait})


def sub(f, n, debut, a, b, S, sorte='S', disparait=''):
    t = ligne(f, n, debut)
    if t.count(a) != 1:
        raise SystemExit('morceau absent ou répété ' + f + ' ' + str(n) + ' : ' + a[:80])
    E.append({'f': f, 'old': a, 'new': b, 'S': S, 'sorte': sorte, 'disparait': disparait})


I = 'integrations-et-paiement-en-ligne.md'

# ---------- integrations-et-paiement-en-ligne.md ----------
# b.1.22 : le vocabulaire, dans l'introduction
sub(I, 12, "Décisions de l'éditeur : elles s'appliquent",
    "c'est Stripe. Les connecteurs d'outils comptables",
    "c'est Stripe ; les écrans disent « connecter » le compte Stripe, et « brancher », dans les autres règles, veut dire « connecter » "
    + M('S257') + ". Les connecteurs d'outils comptables",
    ['S257'])

# b.1.1 : le passage à Connect, dans la ligne de la décision du 15/12/2026
sub(I, 16, "- Prestataire accepté (décision de l'éditeur du 15/12/2026)",
    "partout où ce fichier dit « le prestataire », c'est Stripe.",
    "partout où ce fichier dit « le prestataire », c'est Stripe. Stripe Connect (" + DE + ", S257) : chaque société a son compte chez Stripe, "
    "un compte Standard, et le connecte à PILIQI pour faire les paiements, des paiements directs sur son compte ; l'éditeur a pour cela "
    "un compte Stripe de plateforme (voir « Administration de l'éditeur », « Compte Stripe de la plateforme »). Ce compte de plateforme, "
    "au nom de l'éditeur, ne reçoit aucun paiement d'une société, et un paiement ne porte ni frais de plateforme ni transfert " + M('S257') + ".",
    ['S257'])

# b.1.2 : aucun script de Stripe (S257-Q2)
ed(I, 19, "  - Aucune page de PILIQI ne charge un script",
   "  - Aucune page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire : le client va à sa page par un simple lien, "
   "sans formulaire, et `form-action` ne s'élargit pas (voir « Écrans ») ; le lot du paiement en ligne ne commence qu'avec la réponse écrite "
   "de Stripe, demandée par l'éditeur avant d'accepter les conditions de Stripe Connect et gardée par lui, que sa page de paiement hébergée "
   "suffit à leur clause « France » 9.1 (stripe.js) ; si Stripe répond non, la question revient à l'éditeur " + M('S257-Q2') + ".",
   ['S257'])

# b.1.3 : ce que PILIQI envoie et reçoit
ed(I, 20, "  - PILIQI n'envoie au prestataire que le numéro de la facture",
   "  - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise et le nom de l'établissement, et, pour connecter "
   "un compte, que l'identifiant de la plateforme, l'adresse de retour et le `state`, jamais une donnée de la société ni du propriétaire ; "
   "il n'en reçoit que l'identifiant du compte connecté, son mode, son nom légal et son état (`details_submitted`, `charges_enabled`, "
   "`payouts_enabled`) ; l'état du paiement, son montant, ses dates, ses références et la famille du moyen (toujours « carte », Apple Pay "
   "et Google Pay compris ; QP2, décision de Claude, option recommandée, 15/12/2026) ; les remboursements et les contestations de ce paiement ; "
   "et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement ou contestation qu'il porte, "
   "sa référence, son montant et les frais retenus (décision de Claude, option recommandée, 19/12/2026, S248) " + M('S257-Q1') + ".",
   ['S257'])

# b.1.4 : destinataire, et la clause des conditions générales (S257-Q6)
ed(I, 21, "  - Le prestataire, choisi par la société sous son propre contrat",
   "  - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des données, responsable de ses traitements, "
   "jamais un sous-traitant de PILIQI ; la politique de confidentialité le dit (RGPD, art. 4, 7° à 9°, et 28) (voir « Données personnelles »). "
   "Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société "
   "(créer les sessions de paiement ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y "
   "autorisent (conditions de Stripe Connect, Infrastructure, art. 3.4) ; Claude écrit cette clause, l'éditeur la valide " + M('S257-Q6') + ".",
   ['S257'])

# b.1.5 et b.1.9 : qui connecte, un compte pour une seule société, le refus
ed(I, 23, "- Le compte Stripe (décision de Claude du 13/12/2026",
   "- Le compte Stripe (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026) : la société a un compte "
   "Stripe, à son nom et sous son contrat, que le propriétaire seul connecte, coupe et reconnecte dans « Intégrations » de l'espace de la société, "
   "jamais depuis un poste reconnu, la double authentification redemandée, la société validée et son régime de TVA choisi ; ni un "
   "administrateur, ni un responsable, ni le cabinet lié, ni l'expert-comptable déclaré : « Le compte de paiement en ligne ne se connecte pas "
   "depuis un poste reconnu. » (décision de Claude, option recommandée, 13/12/2026). Chaque établissement s'en sert, sauf celui pour lequel "
   "le propriétaire connecte un autre compte Stripe au nom de la société, qui est alors le compte de cet établissement (décision de Claude, "
   "option recommandée, 19/12/2026, S252) ; un même compte Stripe ne sert qu'une fois, dans une seule société, tant qu'il est connecté à "
   "PILIQI ; la reconnexion du même compte dans la même société reprend sa ligne, un autre compte fait une ligne nouvelle ; un compte déjà "
   "connecté à PILIQI pour une autre société, ou que Stripe refuse parce qu'une autre plateforme le contrôle, se refuse par un seul message, "
   "« Ce compte Stripe ne peut pas être connecté à votre société. Choisissez ou créez un autre compte chez Stripe. », qui ne dit jamais pourquoi ; "
   "PILIQI ne garde rien de ce refus et ne débranche jamais chez Stripe un compte connecté pour une autre société " + M('S257-Q4') + ".",
   ['S257'])

# b.1.6 et b.1.7 : la connexion par Stripe (S257-Q1) et le retour de Stripe, avec sa table
ed(I, 24, "  - Branchement : par une clé restreinte",
   "  - Connexion (Stripe Connect : " + DE + ", S257 ; détail : " + D + ", S257-Q1, " + Q + ") : par le bouton « Connecter votre compte "
   "Stripe », le propriétaire, après sa double authentification, va sur la page d'autorisation de Stripe (Stripe Connect, OAuth des comptes "
   "Standard), y choisit le compte de la société ou en crée un, puis revient dans PILIQI ; PILIQI ne crée aucun compte chez Stripe, n'y "
   "préremplit rien et ne voit jamais le mot de passe Stripe. Le compte reste celui de la société, avec son tableau de bord Stripe complet : "
   "elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien. Chaque paiement est une session de paiement que PILIQI crée "
   "sur ce compte (en-tête `Stripe-Account`), sans `application_fee_amount`, `transfer_data` ni `on_behalf_of`. Le retour de Stripe : le "
   "`state` envoyé à Stripe porte l'uuid public d'une connexion en cours et un secret de 32 octets tirés au hasard, dont seule l'empreinte "
   "se garde, comparée en temps constant ; il est lié à la société, au compte visé (celui de la société ou celui d'un établissement), au "
   "propriétaire et à sa session ; il vaut dix minutes et sert une fois ; il se marque utilisé dans la transaction qui le lit, avant "
   "l'échange du code. Le code ne s'échange qu'une fois, sans jamais de nouvel essai, car Stripe coupe la connexion d'un code échangé deux "
   "fois. Un `state` faux, expiré, déjà servi ou d'une autre session, un refus chez Stripe (`access_denied`) ou un échange en échec rendent "
   "« La connexion à Stripe n'a pas abouti. Recommencez depuis « Intégrations ». », sans rien enregistrer. Le retour, qui porte le code, "
   "renvoie aussitôt (303) à la page de confirmation, sans le code ni le `state` dans l'adresse ; son adresse complète ne s'écrit dans aucun "
   "journal, ni dans celui du serveur web. La connexion en cours est une ligne de `connexions_stripe_en_cours`, table de la société "
   "(`BelongsToSociete`), son compte visé par (societe_id, etablissement_id), avec son uuid public, l'empreinte de son secret, le "
   "propriétaire, l'empreinte de sa session, l'instant d'expiration et l'instant d'usage, sans aucune unicité sur le secret ni sur son "
   "empreinte, contrôlée par `app:verifier-isolation` ; elle s'efface un jour après son expiration ou son usage " + M('S257') + ".",
   ['S257'])

# b.1.10 : le nom lu et la confirmation (S258), la recherche limitée gardée
ed(I, 25, "  - Au branchement, PILIQI lit chez Stripe le nom légal",
   "  - À la connexion, PILIQI lit chez Stripe le nom légal du titulaire (`company.name`, à défaut le nom public du profil, "
   "`business_profile.name`) et le montre au propriétaire : « Ce compte Stripe est au nom de [nom lu chez Stripe]. » ; Stripe ne donne pas "
   "le SIREN, et aucun écran ne dit que PILIQI l'a lu. Le propriétaire confirme par la case « Ce compte Stripe est celui de [dénomination], "
   "SIREN [SIREN] », gardée avec la connexion, le nom lu et l'instant, et inscrite au journal d'audit ; le compte attend cette confirmation "
   "dans l'état « à confirmer ». Un nom lu qui ne contient pas la dénomination de la société, comparée sans casse, accents, ponctuation ni "
   "forme juridique, ou l'absence de nom, avertit en rouge sans bloquer : « Le nom de ce compte Stripe ne ressemble pas à celui de "
   "[dénomination] : vérifiez que c'est bien le compte de votre entreprise. » ; le nom ne se compare qu'à la dénomination de la société, "
   "sans aucune recherche dans les autres sociétés. Sans confirmation dans les trente minutes, ou sur « Ce n'est pas le bon compte », un "
   "compte nouveau passe « abandonné » et PILIQI le débranche chez Stripe ; une reconnexion abandonnée rend au compte son état d'avant, et "
   "PILIQI le débranche chez Stripe, sauf si cet état est « coupé », qui garde sa date de coupure ; le contrôle de l'unicité ne lit que "
   "l'identifiant du compte (voir « Lectures permises hors portée ») (décision de Claude, option recommandée, 19/12/2026, S258) "
   + M('S257-Q1', 'S257-Q4') + ".",
   ['S257', 'S258'])

# b.1.11 et b.1.8 : plus aucun secret d'une société ; le mode réel seul en production
ed(I, 26, "  - La clé restreinte et le secret des notifications",
   "  - PILIQI ne garde d'un compte connecté que son identifiant chez Stripe (`acct_…`), son état, le nom lu, la confirmation et leurs dates, "
   "jamais une clé, un jeton ni un secret propre à la société ; la réponse de Stripe à l'échange du code, avec ses jetons dépréciés "
   "(`access_token`, `refresh_token`, clé publiable), ne s'écrit ni en base, ni dans un journal, ni dans le journal des interfaces. Les clés de "
   "la plateforme, son identifiant OAuth (`client_id`) et le secret de signature des notifications sont des secrets de l'éditeur, dans la "
   "configuration de production, jamais en base, dans le dépôt ni dans un journal (voir « Administration de l'éditeur », « Compte Stripe de "
   "la plateforme ») ; aucun écran d'une société n'a de geste sur un secret. En production, seul le mode réel de Stripe sert : un compte "
   "connecté, un appel ou une notification en mode test (`livemode` faux) y est refusé ou ignoré ; le mode test ne sert qu'hors de la "
   "production, avec ses propres réglages " + M('S257') + ".",
   ['S257'])

# b.1.12 et b.1.14 (première partie) : les états, et le compte débranché chez Stripe
ed(I, 27, "  - États : en attente de vérification",
   "  - États, chacun lu chez Stripe : « à confirmer », au retour de Stripe, en attente de la case ; « à compléter chez Stripe », "
   "`details_submitted` ou `charges_enabled` faux, lu à la connexion puis par `account.updated` ; « connecté », `charges_enabled` vrai ; "
   "« à reconnecter », par `account.application.deauthorized`, quand la société retire l'accès chez Stripe ou que son compte se ferme ; "
   "« en erreur », quand Stripe refuse les appels sur ce compte, constaté à l'appel et par une tâche quotidienne ; « coupé » et « débranché », "
   "ci-dessous ; « abandonné », ci-dessus. Seul un compte connecté ouvre un lien ou un passage. « À compléter », « à reconnecter » et « en "
   "erreur » vont à l'« À faire » du propriétaire, « à reconnecter » aussi par e-mail. Un compte que la société débranche chez Stripe, ou que "
   "Stripe ferme, ne reçoit plus rien : il passe « à reconnecter », ou « débranché » s'il était coupé, et l'« À faire » du propriétaire dit : "
   "« Votre compte Stripe n'est plus connecté à PILIQI : les contestations et les remboursements de ses paiements n'arriveront plus. "
   "Reconnectez-le, ou notez-les vous-même. » ; la contre-passation à la main de ses paiements suit « Après le paiement ». Une panne du point "
   "d'arrivée des notifications est un incident de l'éditeur, qui en alerte ses administrateurs, jamais un état du compte d'une société "
   + M('S257') + ".",
   ['S257'])

# b.1.13 : couper le compte (S257-Q3) ; « se lisent encore quinze mois » gardé (ancre de lois-a-relire.md, S284)
ed(I, 28, "  - « Couper le compte » (propriétaire, double authentification)",
   "  - « Couper le compte » (propriétaire, double authentification) ferme ses liens ouverts (« Fermé ») et n'ouvre plus aucun passage : "
   "couper le compte de la société ferme les liens ouverts des établissements qui s'en servent, couper le compte d'un établissement ses seuls "
   "liens. La fermeture ou la cession d'un établissement, à sa date, ferme ses liens et coupe le compte propre à cet établissement, jamais "
   "celui de la société ; la société qui reprend l'établissement connecte son propre compte. Un compte coupé reste connecté chez Stripe, et "
   "les contestations, les remboursements et les versements de ses paiements passés se lisent encore quinze mois (code monétaire et "
   "financier, L. 133-24 ; CNIL, délibération n° 2018-303, art. 4.2) ; à leur terme, PILIQI le débranche chez Stripe (`/oauth/deauthorize`), "
   "il passe « débranché » et sa ligne reste (décision de Claude, option recommandée, 19/12/2026, S252) " + M('S257-Q3') + ".",
   ['S257'])

# b.1.15 : les doublons de notifications
ed(I, 30, "  - Une notification est protégée par l'identifiant de son événement",
   "  - Une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe (`compte_paiement_en_ligne`, "
   "`evenement`) ; chaque écriture qu'elle fait est en plus unique, dans l'établissement, par l'objet de Stripe qu'elle traite et le type de "
   "l'événement, car Stripe peut envoyer deux événements pour un même objet (voir « Paiements et avoirs, demandes répétées ») (décision de "
   "Claude, option recommandée, 19/12/2026, S252) " + M('S257') + ".",
   ['S257'])

# b.1.16 et b.1.23 : le journal d'audit ; les tests du compte Stripe
ed(I, 31, "  - Branchement, coupure, changement de secret",
   "  - Connexion, confirmation, abandon, coupure, débranchement chez Stripe (par la société, par Stripe ou par PILIQI au terme des quinze "
   "mois), reconnexion, création et retrait d'un lien s'inscrivent au journal d'audit de la société ; la connexion, la coupure et le "
   "débranchement envoient une alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes ») " + M('S257') + ". Tests du "
   "compte Stripe " + M('S257') + " : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test : connexion acceptée "
   "ou refusée chez Stripe, `state` faux, expiré, déjà servi, d'une autre session, d'une autre société ou d'un autre établissement, code "
   "refusé ou échangé deux fois ; compte refusé, déjà connecté pour une autre société (même message, rien sur elle, aucun débranchement), "
   "contrôlé par une autre plateforme ou en mode test ; nom lu différent ou absent ; confirmation faite, abandonnée, délai de trente minutes "
   "passé ; droits : propriétaire seul, double authentification, poste reconnu refusé ; notification à la signature fausse ou trop ancienne, "
   "d'un autre mode, d'un compte inconnu, débranché ou coupé, en double, en désordre, deux événements pour un même objet ; débranchement "
   "chez Stripe et reconnexion ; coupure, puis débranchement au terme ; isolation de chaque lecture et de chaque écriture (sociétés, "
   "établissements, compte de la société et compte d'un établissement) ; concurrence (groupe `concurrence`) : deux retours du même `state`, "
   "deux sociétés qui connectent le même compte, deux notifications du même événement ; chaque geste de chaque écran en navigateur, sous "
   "Chromium, dont l'aller vers Stripe et le retour, simulés.",
   ['S257'])

# b.1.19 : la carte seule, techniquement
ed(I, 40, "  - La page de Stripe ne propose que la carte bancaire",
   "  - La page de Stripe ne propose que la carte bancaire (Apple Pay et Google Pay compris), jamais le prélèvement SEPA, le paiement depuis "
   "la banque ni PayPal : la session de paiement n'autorise que `card` (`allowed_payment_method_types`) et cache Link "
   "(`wallet_options.link.display` à `never`) (décision de Claude, option recommandée, 13/12/2026 ; QP2, décision de Claude, option "
   "recommandée, 15/12/2026) (décision de Claude, option recommandée, 19/12/2026, S248) " + M('S257') + ".",
   ['S257'])

# b.1.20 et b.1.17 : la réception d'une notification, et les événements reçus
ed(I, 42, "  - Une notification se reçoit à l'adresse propre du compte",
   "  - Une notification se reçoit à la seule adresse de la plateforme (`/stripe/notifications`), qui reçoit des comptes connectés les "
   "événements `checkout.session.completed`, `checkout.session.expired`, `charge.refunded`, `refund.failed`, `charge.dispute.created`, "
   "`charge.dispute.funds_withdrawn`, `charge.dispute.funds_reinstated`, `charge.dispute.closed`, `payout.paid`, `payout.failed`, "
   "`account.updated` et `account.application.deauthorized` ; à son arrivée, sa signature est d'abord vérifiée par le secret de la "
   "plateforme, sur le corps brut, avant toute autre lecture, puis son mode (`livemode`) est comparé à celui du site, puis son compte "
   "(`account`) est cherché parmi les comptes encore connectés chez Stripe, sur l'unicité de leur identifiant : « à confirmer », « à "
   "compléter », connecté, « en erreur », et coupé pendant ses quinze mois (voir « Développement », « Paiement en ligne »). Une notification "
   "d'un compte hors de cet ensemble (inconnu, « à reconnecter », « abandonné » ou « débranché »), ou d'un autre mode, reçoit une réponse "
   "2xx et ne se garde pas. Les autres se rangent dans la société de leur compte et se traitent en tâche de fond. Rejouée, une notification "
   "ne fait rien de plus. Elle se garde réduite (type, références, montant, état, dates), jamais son corps : dix ans quand elle a fait ou "
   "changé un paiement, un an sinon (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») " + M('S257-Q3', 'S257-Q4') + ".",
   ['S257'])

# b.1.18 et b.1.14 (seconde partie) : « Contre-passer » à la main pour un compte débranché
ed(I, 46, "  - Sur une ligne « Paiement en ligne », « Contre-passer » ne se montre pas",
   "  - Sur une ligne « Paiement en ligne », « Contre-passer » ne se montre pas : sa contre-passation n'est faite que par PILIQI, sauf pour "
   "un paiement d'un compte débranché chez Stripe (ci-dessus, « Le compte Stripe ») : « Contre-passer » se montre alors au propriétaire et "
   "au responsable, motif « Paiement en ligne contesté », et cette contre-passation à la main reste sans vendeur, hors de toute caisse "
   "personnelle, en mode « Paiement en ligne », son auteur inscrit au journal d'audit. À la reconnexion du même compte, PILIQI relit chez "
   "Stripe les événements manqués que Stripe garde encore ; un paiement en ligne n'a qu'une contre-passation, faite à la main ou par PILIQI : "
   "un événement d'un paiement déjà contre-passé n'écrit rien de plus et se signale dans l'« À faire » " + M('S257') + ".",
   ['S257'])

# b.1.17 (fin) : le remboursement en échec
sub(I, 47, "  - Un remboursement signalé par le prestataire n'enregistre rien",
    "(voir « Paiements et avoirs, demandes répétées », « Retours et remboursements »).",
    "(voir « Paiements et avoirs, demandes répétées », « Retours et remboursements »). Un remboursement en échec chez Stripe "
    "(`refund.failed`) retire la note préparée qui n'est pas encore faite ; si la note est déjà faite, l'« À faire » de qui peut noter un "
    "remboursement le dit " + M('S257') + ".",
    ['S257'])

# b.1.21 : pendant la suspension
ed(I, 53, "  - Pendant la suspension, « Couper le compte »",
   "  - Pendant la suspension, « Couper le compte » reste permis (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, "
   "19/12/2026, S250) " + M('S257') + ".",
   ['S257'])

# b.1.24 : lecture hors portée, la réception des notifications
ed(I, 62, "- La réception des notifications d'un compte Stripe",
   "- La réception des notifications de Stripe, à la seule adresse de la plateforme : la signature vérifiée par le secret de la plateforme "
   "avant toute autre lecture ; puis, dans tout le logiciel, la seule ligne du compte connecté que nomme `account`, lue sur l'unicité de son "
   "identifiant (société, établissement pour le compte propre d'un établissement, état) ; puis le seul passage ou paiement que nomme la "
   "notification, par sa référence, dans cette société et, pour le compte propre d'un établissement, dans cet établissement ; le travail se "
   "fait depuis le contexte de son établissement ; un objet qui n'est pas de cette société, ou pas de cet établissement pour le compte propre "
   "d'un établissement, est ignoré, sans réponse qui le dise (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, "
   "15/12/2026) (décision de Claude, option recommandée, 19/12/2026, S252) " + M('S257-Q4') + ".",
   ['S257'])

# b.1.26 : les tâches planifiées
ed(I, 64, "- Les tâches planifiées (liens qui expirent",
   "- Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes, débranchement chez "
   "Stripe d'un compte coupé au terme de ses quinze mois, effacements), qui lisent dans tout le logiciel l'identifiant, la société et "
   "l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle et par l'établissement "
   "(décision de Claude du 13/12/2026) " + M('S257-Q3') + ".",
   ['S257'])

# b.1.27 : la violation de données
ed(I, 65, "- Pour l'éditeur, dans sa procédure d'une violation de données",
   "- Pour l'éditeur, dans sa procédure d'une violation de données qui touche une clé de la plateforme Stripe ou le secret de ses "
   "notifications : la liste des sociétés qui ont un compte connecté (uuid, SIREN), pour envoyer l'avis à chacune, une société à la fois, "
   "sans aucune autre donnée de leurs comptes " + M('S257') + ".",
   ['S257'])

# ---------- developpement.md ----------
Dv = 'developpement.md'
sub(Dv, 105, "    - les paiements en ligne et leurs contre-passations entrent dans",
    "écrits par l'action de paiement et celle de la contre-passation (décision de Claude, option recommandée, 19/12/2026, S252) ;",
    "écrits par l'action de paiement et celle de la contre-passation, une seule par paiement en ligne, unicité partielle (etablissement_id, "
    "paiement_id) (décision de Claude, option recommandée, 19/12/2026, S252 ; S257, " + Q + ") ;",
    ['S257'])
sub(Dv, 106, "    - `comptes_paiement_en_ligne` est une table de la société",
    "visé par (societe_id, etablissement_id) ; unicité (societe_id, identifiant Stripe) et unicité partielle (societe_id) du seul compte de la "
    "société non coupé (décision de Claude, option recommandée, 19/12/2026, S252) ;",
    "visé par (societe_id, etablissement_id) ; l'identifiant Stripe unique dans tout le logiciel parmi les comptes encore connectés chez "
    "Stripe, unicité voulue (`isolation-et-lectures.md`, « identifiant d'un compte Stripe encore connecté ») ; unicités partielles "
    "(societe_id) du compte de la société et (societe_id, etablissement_id) de celui d'un établissement, ni coupé, ni débranché, ni "
    "abandonné (décision de Claude, option recommandée, 19/12/2026, S252 ; S257-Q3, S257-Q4, " + Q + ") ;",
    ['S257'])
sub(Dv, 109, "    - les versements à affecter sur un index partiel",
    "les comptes à reconnecter ou en erreur sur un index partiel (societe_id) de `comptes_paiement_en_ligne` ;",
    "les comptes de l'« À faire » sur un index partiel (societe_id) de `comptes_paiement_en_ligne`, et les comptes et les "
    "`connexions_stripe_en_cours` qu'une tâche traite à échéance sur des index partiels de cette échéance " + M('S257') + " ;",
    ['S257'])
# l. 110 laissée telle quelle : sa réception à la seule adresse et son compte trouvé sur l'unicité de son identifiant sont dans
# integrations-et-paiement-en-ligne.md, « Une notification se reçoit à la seule adresse » (place comptée dans developpement.md).
ed(Dv, 139, "  - Elle passe aussi « à reconnecter » les comptes de paiement en ligne",
   "  - Quand elle touche une clé de la plateforme Stripe ou le secret de ses notifications, l'éditeur suit « Administration de l'éditeur », "
   "« Compte Stripe de la plateforme » (" + D + ", S251, S257, " + Q + ").",
   ['S257'])

# l. 40 : mention de l'étape 1 resserrée, sans rien retirer de la règle (place comptée dans developpement.md)
sub(Dv, 40, "  - Chaque table de totaux est une table d'établissement",
    "S191 ; `lignes_a_lettrer` : décision de Claude, option recommandée, 19/12/2026, S191, question posée à l'éditeur, B-Q2).",
    "S191 ; `lignes_a_lettrer` : question posée à l'éditeur, B-Q2).",
    ['S191'])

# ---------- isolation-et-lectures.md ----------
Il = 'isolation-et-lectures.md'
sub(Il, 78, "  - Paiement en ligne (page publique d'un lien, notifications d'un prestataire",
    "notifications d'un prestataire, passage à sa page,",
    "notifications d'un prestataire, connexion d'un compte au retour de Stripe, passage à sa page,",
    ['S257'], sorte='T')
sub(Il, 78, "  - Paiement en ligne (page publique d'un lien",
    "`integrations-et-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci (décision de Claude du 13/12/2026).",
    "`integrations-et-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci (décision de Claude du 13/12/2026) " + M('S257') + ".",
    ['S257'])
sub(Il, 91, "- Les unicités voulues dans tout le logiciel (SIREN",
    "adresse e-mail de connexion d'un propriétaire) ne se révèlent à un tiers par aucun écran ni aucun message, hors les quatre exceptions suivantes :",
    "adresse e-mail de connexion d'un propriétaire, identifiant d'un compte Stripe encore connecté à PILIQI) ne se révèlent à un tiers par "
    "aucun écran ni aucun message, hors les quatre exceptions suivantes (identifiant d'un compte Stripe : " + D + ", S257-Q4, " + Q + ") :",
    ['S257'])
sub(Il, 96, "- Le contrôle d'une de ces unicités lit tout le logiciel",
    "le même pour tous ses cas (décision de Claude).",
    "le même pour tous ses cas (décision de Claude) ; ainsi, à la connexion d'un compte Stripe, un compte déjà connecté pour une autre "
    "société, refusé par le message unique de « Intégrations et paiement en ligne », le même que pour tout compte que Stripe refuse, qui ne "
    "dit rien d'autre " + M('S257-Q4') + ".",
    ['S257'])

# ---------- ecrans.md ----------
sub('ecrans.md', 56, "  - Aucun formulaire ne part vers un autre site",
    "Stripe n'y est pas : son compte se branche par une clé collée dans PILIQI, sans formulaire vers son site (voir « Intégrations et paiement en ligne »).",
    "Stripe n'y est pas : pour connecter un compte, la double authentification et le jeton partent à PILIQI (`'self'`), puis le navigateur va "
    "à la page d'autorisation de Stripe par une simple navigation (lien, ou redirection de Livewire, un GET), jamais par un formulaire ni par "
    "la réponse d'un formulaire, et le retour de Stripe est un GET vers PILIQI (voir « Intégrations et paiement en ligne »).",
    ['S257'], sorte='T')
sub('ecrans.md', 56, "  - Aucun formulaire ne part vers un autre site",
    "(décision de Claude, option recommandée, 19/12/2026, S243, S257, question posée à l'éditeur).",
    "(décision de Claude, option recommandée, 19/12/2026, S243, S257, S257-Q1, question posée à l'éditeur).",
    ['S257'])

# ---------- connexion-et-securite.md ----------
Cx = 'connexion-et-securite.md'
sub(Cx, 31, "  - Durée d'une session : sur un poste reconnu",
    "jamais un mot de passe ni un code (décision de Claude du 10/12/2026).",
    "jamais un mot de passe ni un code (décision de Claude du 10/12/2026). Le témoin de session est `SameSite=Lax`, pour que le retour de "
    "Stripe, qui vient d'un autre site, trouve le propriétaire connecté ; ce retour n'écrit rien sans son `state` lié à la session "
    + M('S257') + ".",
    ['S257'])
ed(Cx, 43, "    - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour brancher",
   "    - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour connecter, reconnecter ou couper le compte Stripe de la "
   "société et celui d'un établissement, jamais depuis un poste reconnu (voir « Intégrations et paiement en ligne ») (décision de Claude du "
   "13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S252) " + M('S257') + ".",
   ['S257'])
ed(Cx, 51, "    - L'alerte part aussi au propriétaire quand le compte Stripe",
   "    - L'alerte part aussi au propriétaire quand le compte Stripe de la société ou celui d'un établissement est connecté, coupé ou débranché "
   "chez Stripe, avec le nom lu chez Stripe (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de "
   "Claude, option recommandée, 19/12/2026, S251, S252) " + M('S257') + ".",
   ['S257'])

# ---------- comptes-et-equipe.md ----------
ed('comptes-et-equipe.md', 99, "    - Lui sont aussi réservés, avec la double authentification, le branchement",
   "    - Lui sont aussi réservés, avec la double authentification, la connexion, la reconnexion et la coupure du compte Stripe de la société "
   "et de celui d'un établissement, dans « Intégrations » de l'espace de la société : ni un administrateur ni un responsable ne les font ; "
   "les liens de paiement se créent et se retirent par les comptes autorisés à encaisser dans l'établissement (voir « Intégrations et "
   "paiement en ligne ») (décision de Claude, option recommandée, 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, "
   "S252) " + M('S257') + ".",
   ['S257'])

# ---------- demandes-repetees.md ----------
ed('demandes-repetees.md', 31, "  - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi",
   "  - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun leur jeton unique, lié au contenu de la demande, "
   "et s'inscrivent au journal d'audit de la société : connecter, confirmer, reconnecter et couper le compte Stripe de la société ou celui "
   "d'un établissement, créer un lien, « Nouveau lien » et retirer un lien, contre-passer à la main un paiement en ligne d'un compte débranché "
   "chez Stripe ; le retour de Stripe est protégé par son `state`, à usage unique ; un lien créé avec l'envoi d'une facture ou d'une relance "
   "l'est sous le jeton de cet envoi ; la note d'un remboursement signalé par le prestataire porte le jeton du remboursement, et l'affectation "
   "d'un versement du prestataire celui de l'affectation d'une opération de banque ; une notification est protégée par l'identifiant de son "
   "événement, unique pour son compte Stripe, chaque écriture qu'elle fait par l'objet de Stripe et le type de l'événement, et un passage par "
   "l'unicité d'un passage ouvert ou en attente par facture (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, "
   "19/12/2026, S251, S252) " + M('S257') + ".",
   ['S257'])

# ---------- donnees-personnelles.md ----------
ed('donnees-personnelles.md', 39, "  - Stripe, prestataire du paiement d'une facture par un lien",
   "  - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous "
   "son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; le compte Stripe de plateforme "
   "de l'éditeur ne sert qu'à connecter le compte de la société et à y agir pour elle ; la politique de confidentialité le dit (voir "
   "« Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28). Avant la mise en production, l'éditeur relit l'avenant de "
   "protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de "
   "Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251) " + M('S257') + ".",
   ['S257'])
ed('donnees-personnelles.md', 42, "  - L'avis dit aussi les comptes Stripe de la société passés",
   "  - L'avis part aussi à chaque société qui a un compte Stripe connecté quand la violation touche une clé de la plateforme Stripe ou le "
   "secret de ses notifications ; il dit que l'éditeur les a changés et que la société n'a rien à faire (voir « Intégrations et paiement en "
   "ligne ») (" + D + ", S251, S257, " + Q + ").",
   ['S257'])

# ---------- emails-audit-fichiers.md ----------
sub('emails-audit-fichiers.md', 46, "    - Une notification de Stripe s'y garde réduite",
    "qui peut nommer le payeur ou montrer une partie de sa carte (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) "
    "(décision de Claude, option recommandée, 19/12/2026, S251).",
    "qui peut nommer le payeur ou montrer une partie de sa carte ; l'échange du code de connexion de Stripe ne s'y garde que réduit (date, "
    "compte visé, identifiant Stripe obtenu, résultat), jamais sa réponse ni ses jetons ; une notification d'un compte inconnu ne s'y garde "
    "pas (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, "
    "S251) " + M('S257') + ".",
    ['S257'])

# ---------- tableau-de-bord.md ----------
sub('tableau-de-bord.md', 58, "  - L'« À faire » reçoit aussi les entrées du paiement",
    "contestation, trop-perçu, remboursement à noter, compte à reconnecter ou en erreur, versements à affecter,",
    "contestation, trop-perçu, remboursement à noter ou en échec, compte à compléter chez Stripe, à reconnecter, en erreur ou débranché, "
    "versements à affecter,",
    ['S257'], sorte='T')
sub('tableau-de-bord.md', 58, "  - L'« À faire » reçoit aussi les entrées du paiement",
    "(décision de Claude, option recommandée, 19/12/2026, S251).",
    "(décision de Claude, option recommandée, 19/12/2026, S251) " + M('S257') + ".",
    ['S257'])

# ---------- outillage.md ----------
sub('outillage.md', 28, "    - chaque service extérieur du cahier se soumet",
    "Stripe (paiement d'une facture par un lien, voir « Intégrations et paiement en ligne ») ; refusés, l'API publique, ses webhooks et OAuth 2.0, les",
    "Stripe (paiement d'une facture par un lien, par Stripe Connect, " + DE + ", S257, voir « Intégrations et paiement en ligne ») ; refusés, "
    "l'API publique, ses webhooks et OAuth 2.0 (PILIQI n'offre aucun OAuth ; il n'est que client de celui de Stripe pour connecter le compte "
    "d'une société : " + D + ", S257-Q1, " + Q + "), les",
    ['S257'], sorte='T')
sub('outillage.md', 28, "    - chaque service extérieur du cahier se soumet",
    "(`ecrans.md`) (décision de Claude, option recommandée, 19/12/2026, S250, S255).",
    "(`ecrans.md`) (décision de Claude, option recommandée, 19/12/2026, S250, S255) ; Stripe : la version d'API est fixée dans la "
    "configuration, `2026-09-30.endive` au moins, et relue sur docs.stripe.com au lot qui code le paiement en ligne ; Stripe est simulé dans "
    "la CI, qui ne l'appelle jamais " + M('S257', 'S257-Q1') + ".",
    ['S257'])

# ---------- api-et-webhooks.md ----------
sub('api-et-webhooks.md', 16, "- L'API publique, ses webhooks et OAuth 2.0 ne se font pas",
    "du livre de police ou d'une tâche de PILIQI. Si l'éditeur revient sur sa décision, ce fichier se réécrit depuis l'étude de la partie 22 "
    "(décision de Claude, option recommandée, 19/12/2026, S250).",
    "du livre de police ou d'une tâche de PILIQI. Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont ni une API "
    "ni un webhook de PILIQI : PILIQI y est client de Stripe (voir « Intégrations et paiement en ligne »). Si l'éditeur revient sur sa "
    "décision, ce fichier se réécrit depuis l'étude de la partie 22 (décision de Claude, option recommandée, 19/12/2026, S250) "
    + M('S257-Q1') + ".",
    ['S257'])

# ---------- administration-de-l-editeur.md ----------
sub('administration-de-l-editeur.md', 73, "  - Sa politique de contenu est celle de « Écrans »",
    "`'unsafe-eval'` n'y reste que tant que Livewire l'exige (décision de Claude du 13/12/2026).",
    "`'unsafe-eval'` n'y reste que tant que Livewire l'exige (décision de Claude du 13/12/2026). Compte Stripe de la plateforme (compte de "
    "plateforme : " + DE + ", S257 ; détail : " + D + ", S257-Q5, " + Q + ") : l'éditeur a un compte Stripe de plateforme, à son nom, qui "
    "ne reçoit aucun paiement d'une société et ne sert qu'à connecter leurs comptes et à y agir pour elles ; seuls les administrateurs de "
    "l'éditeur y entrent, chacun avec son propre compte chez Stripe et sa double authentification par clé de sécurité, jamais un compte "
    "partagé, et chaque changement de ses réglages s'inscrit au journal de l'éditeur ; son tableau de bord ne sert qu'aux réglages de la "
    "plateforme (OAuth et adresse de retour, point d'arrivée des notifications, clés, profil de la plateforme), jamais à ouvrir un compte "
    "connecté ni à lire ses paiements : l'éditeur ne lit les données d'une société que par une ouverture, dans PILIQI ; une clé restreinte "
    "par usage, limitée aux adresses IP des serveurs de production, changée chaque année et à tout soupçon : la première pour l'échange des "
    "codes (« Connect OAuth » en écriture) et le débranchement, avec les droits que la documentation de Stripe exige pour lui, relevés au "
    "lot ; la seconde pour les paiements sur les comptes connectés (sessions de paiement en écriture ; paiements, remboursements, "
    "contestations, soldes, versements, comptes et événements en lecture) ; la clé secrète entière ne sert pas dans PILIQI ; le secret de "
    "signature des notifications se change chaque année et à tout soupçon, PILIQI acceptant l'ancien au plus vingt-quatre heures, délai "
    "réglé aussi chez Stripe ; une violation qui touche une de ces clés ou ce secret : l'éditeur les change aussitôt chez Stripe et dans "
    "la configuration, l'inscrit à son registre des violations et envoie l'avis à chaque société qui a un compte connecté, une société à la "
    "fois, la société n'ayant rien à changer (voir « Développement », « Violation de données »).",
    ['S257'])

# ---------- paiements-et-avoirs.md ----------
sub('paiements-et-avoirs.md', 35, "    - La contestation d'un paiement en ligne par la banque du client",
    "faite par PILIQI quand le prestataire retire la somme, et la facture redevient due ;",
    "faite par PILIQI quand le prestataire retire la somme, ou, pour un compte débranché chez Stripe, par le propriétaire ou le responsable "
    "(voir « Intégrations et paiement en ligne »), et la facture redevient due ;",
    ['S257'], sorte='T')
sub('paiements-et-avoirs.md', 35, "    - La contestation d'un paiement en ligne par la banque du client",
    "l'établissement le fait chez lui, puis le note (décision de l'éditeur du 12/12/2026).",
    "l'établissement le fait chez lui, puis le note (décision de l'éditeur du 12/12/2026) (compte débranché : " + D + ", S257, " + Q + ").",
    ['S257'])
sub('paiements-et-avoirs.md', 55, "    - Une contre-passation saisie par un compte porte un motif",
    "Celle d'un paiement en ligne, faite par PILIQI, garde sa règle (voir « Paiement en ligne ») (décision de Claude du 10/12/2026).",
    "Celle d'un paiement en ligne, faite par PILIQI, ou à la main pour un compte débranché chez Stripe, avec le seul motif « Paiement en ligne "
    "contesté », garde sa règle (voir « Paiement en ligne ») (décision de Claude du 10/12/2026) " + M('S257') + ".",
    ['S257'])

# ---------- lignes ajoutées à la fin (section « Lectures permises hors portée », dernière de ces fichiers) ----------
AJOUTS = [
    (I, [(
        "- La connexion d'un compte Stripe, au retour de Stripe : d'abord la connexion en cours que désigne l'uuid public du `state`, dans la "
        "société active, son secret comparé à l'empreinte ; puis, dans tout le logiciel, sur la seule colonne de l'identifiant Stripe des comptes "
        "encore connectés, le fait que ce compte sert déjà ; PILIQI n'en tire que le refus de « Le compte Stripe », jamais la société ni "
        "l'établissement de l'autre ligne " + M('S257-Q4') + ".", ['S257'], True)]),
    ('administration-de-l-editeur.md', [(
        "- Dans la procédure d'une violation qui touche une clé de la plateforme Stripe ou le secret de ses notifications, la liste des sociétés "
        "qui ont un compte Stripe connecté (uuid, SIREN), pour l'avis, une société à la fois (voir « Intégrations et paiement en ligne ») "
        + M('S257') + ".", ['S257'], True)]),
]

# ---------- lois-a-relire.md : les conditions de Stripe Connect (contrat), sous L82 ----------
LOIS = [
    ("- **S284** · Code monétaire et financier, L. 133-24",
     "- **S257** · Conditions de Stripe Connect, un contrat et non une loi, dont la seule source est Stripe (stripe.com, conditions « Stripe "
     "Connect » de la plateforme) : clause « France » 9.1 (stripe.js sur les pages où le client paie) et conditions « Infrastructure », art. "
     "3.3 (la plateforme répond de ce qui se fait avec ses clés), 3.4 (les conditions de PILIQI disent ce qu'il lit et fait sur le compte "
     "connecté et l'y autorisent) et 4.2 (la société peut retirer l'accès à tout moment) ; l'éditeur les relit avant la mise en production "
     "et, avant de les accepter, obtient de Stripe une réponse écrite que sa page de paiement hébergée suffit à la clause 9.1 (S257-Q2, "
     "question posée à l'éditeur). Règles : `integrations-et-paiement-en-ligne.md`, « le lot du paiement en ligne ne commence » ; "
     "`integrations-et-paiement-en-ligne.md`, « Les conditions générales de PILIQI disent ». Aussi L84."),
]
