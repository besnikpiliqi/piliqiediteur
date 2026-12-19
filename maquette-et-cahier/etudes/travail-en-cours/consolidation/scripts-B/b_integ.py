import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "integrations-et-paiement-en-ligne.md"
A = lire(NOM)
L = lambda n: A[n - 1]

ops = {}

# En-tête : le paiement par un lien se fait avec Stripe (S251)
ops[12] = ("repl", [add_mention(
    "Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, "
    "sans la discussion qui l'a amenée. Ce que d'autres thèmes tiennent ne se répète pas ici : le paiement lui-même (« Paiements et "
    "avoirs, demandes répétées », « Paiement en ligne »), jetons des demandes répétées (même fichier), double authentification et "
    "alertes (« Connexion et sécurité des comptes »), rôles (« Comptes et équipe »), lecture seule d'une société suspendue (« Société "
    "et établissements »), caisse sécurisée et liste fermée des effacements (« Caisse et clôtures »), banque, `5118` et `4711` "
    "(« Comptabilité de la société »), journal d'audit et journal des interfaces (« E-mails, journal d'audit, téléchargements, "
    "fichiers reçus »). Le paiement d'une facture émise par un lien se fait avec Stripe (décision de l'éditeur du 15/12/2026) ; "
    "partout où ce fichier dit « le prestataire », c'est Stripe. Les connecteurs d'outils comptables, la lecture automatique des "
    "pièces et l'API ne se font pas (`outillage.md`, `nouveau-piliqi.md`).",
    mention(["S251"]))], ["S251"],
    "« Tout ce fichier ne vaut que si l'éditeur accepte le prestataire de paiement en ligne (Q23.1, ouverte) », l'attente de son accord et le dessin des écrans dans la seule maquette")

ops[16] = ("drop", ["S251"], None,
           "l'accord écrit attendu de l'éditeur sur le prestataire : Stripe est accepté le 15/12/2026 (ligne « Prestataire accepté »)")

# Ancien bloc du compte de la société (l. 19 à 22) : il rejoint le bloc unique « Le compte Stripe », à la place de la l. 29
ops[19] = ("drop", ["S252"], None,
           "« aux conditions du compte d'un établissement » : les conditions sont écrites dans le bloc « Le compte Stripe »")
ops[20] = ("drop", ["S252"], None, "")
ops[21] = ("drop", ["S252"], None, "")
ops[22] = ("drop", ["S252"], 73, "rien : la ligne « Dans l'espace de la société, à « Banque », un versement du compte de la société » le dit")

# Hors des services de paiement : le compte Stripe de la société (S252)
ops[23] = ("repl", [add_mention(sub(L(23), [(
    "l'argent va du client au compte de l'établissement chez son prestataire, ouvert au nom de sa société, jamais à un compte de l'éditeur",
    "l'argent va du client au compte Stripe qui sert à l'établissement de la facture, toujours au nom de la société, jamais à un compte de l'éditeur",
)]), mention(["S252"]))], ["S252"], "« au compte de l'établissement chez son prestataire »")

# Ce que PILIQI reçoit de Stripe, la carte seule (S248) ; la l. 26 s'y fond
ops[25] = ("repl", [(add_mention(sub(L(25), [(
    "et n'en reçoit que l'état du paiement, son montant, ses dates, ses références et la famille du moyen (carte, banque, PayPal).",
    "et n'en reçoit que l'état du paiement, son montant, ses dates, ses références et la famille du moyen (toujours « carte », "
    "Apple Pay et Google Pay compris ; QP2, décision de Claude, option recommandée, 15/12/2026) ; les remboursements et les "
    "contestations de ce paiement ; et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, "
    "remboursement ou contestation qu'il porte, sa référence, son montant et les frais retenus.",
)]), mention(["S248"])), [25], [26])], ["S248"], "les familles « banque » et « PayPal »")
ops[26] = ("drop", ["S248"], None, "rien : « toujours « carte », Apple Pay et Google Pay compris » est dans la ligne qui précède")

# Le compte Stripe : un seul bloc, à la place de « Le compte chez le prestataire » (l. 29), qui reprend les l. 19 à 21 et 30 à 35 (S252, S257, S258)
M252 = mention(["S252"])
bloc = [
    (add_mention(
        "- Le compte Stripe (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026) : la société a "
        "un compte Stripe, à son nom et sous son contrat, que le propriétaire seul branche, coupe et reconnecte dans « Intégrations » de "
        "l'espace de la société, jamais depuis un poste reconnu, la double authentification redemandée, la société validée et son régime "
        "de TVA choisi ; ni un administrateur, ni un responsable, ni le cabinet lié, ni l'expert-comptable déclaré : « Le compte de "
        "paiement en ligne ne se branche pas depuis un poste reconnu. » (décision de Claude, option recommandée, 13/12/2026). Chaque "
        "établissement s'en sert, sauf celui pour lequel le propriétaire branche un autre compte Stripe au nom de la société, qui est "
        "alors le compte de cet établissement ; un même compte Stripe ne se branche qu'une fois dans la société.",
        M252), [19], [29], ["S252"]),
    (add_mention(
        "  - Branchement : par une clé restreinte que le propriétaire crée dans le tableau de bord Stripe de la société, avec les seuls "
        "droits nécessaires : sessions de paiement en écriture ; paiements, remboursements, contestations, soldes et versements en "
        "lecture ; compte en lecture. PILIQI n'est pas une plateforme Connect et n'a aucun compte Stripe pour les sociétés. Chaque compte "
        "branché reçoit son adresse propre (`/stripe/notifications/<uuid du compte>`), que le propriétaire déclare chez Stripe avec les "
        "événements `checkout.session.completed`, `checkout.session.expired`, `charge.refunded`, `charge.dispute.created`, "
        "`charge.dispute.funds_withdrawn`, `charge.dispute.funds_reinstated`, `charge.dispute.closed`, `payout.paid` et `payout.failed`, "
        "et dont il colle le secret dans PILIQI. Chaque paiement est une session de paiement créée par la clé du compte qui sert à "
        "l'établissement de la facture, sur ce compte, sans `application_fee`, `transfer_data` ni `on_behalf_of`.",
        mention(["S257"], editeur=True)), [30], [], ["S257", "S252"]),
    (add_mention(
        "  - Au branchement, PILIQI lit chez Stripe le nom légal du titulaire (`company.name`, à défaut celui de son profil) et le montre "
        "au propriétaire : « Ce compte Stripe est au nom de [nom lu chez Stripe]. » ; le propriétaire confirme par la case « Ce compte "
        "Stripe est celui de [dénomination], SIREN [SIREN] », gardée avec le branchement, le nom lu et l'instant, et inscrite au journal "
        "d'audit ; un nom lu qui ne contient pas la dénomination de la société, comparée sans casse, accents, ponctuation ni forme "
        "juridique, avertit en rouge sans bloquer : « Le nom de ce compte Stripe ne ressemble pas à celui de [dénomination] : vérifiez "
        "que c'est bien le compte de votre entreprise. » ; aucune recherche dans les autres sociétés ; l'identifiant du compte Stripe "
        "n'est unique que dans la société.",
        mention(["S258"])), [31], [], ["S258", "S252"]),
    (add_mention(sub(L(32), [(
        "  - Le jeton d'accès, la clé et le secret des notifications se gardent chiffrés",
        "  - La clé restreinte et le secret des notifications se gardent chiffrés",
    )]), mention(["S257"], editeur=True)), [32], [], ["S257", "S252"]),
    (L(33), [33], []),
    (add_mention(
        "  - « Couper le compte » (propriétaire, double authentification) ferme ses liens ouverts (« Fermé ») et n'ouvre plus aucun "
        "passage : couper le compte de la société ferme les liens ouverts des établissements qui s'en servent, couper le compte d'un "
        "établissement ses seuls liens. La fermeture ou la cession d'un établissement, à sa date, ferme ses liens et coupe le compte "
        "propre à cet établissement, jamais celui de la société ; la société qui reprend l'établissement branche son propre compte. Les "
        "notifications des paiements passés d'un compte coupé se lisent encore quinze mois, puis ses secrets s'effacent (voir « Caisse "
        "et clôtures », « Seules s'effacent ») (code monétaire et financier, L. 133-24 ; CNIL, délibération n° 2018-303, art. 4.2).",
        M252), [34], [20], ["S252"]),
    (add_mention(
        "  - Le paiement s'enregistre dans l'établissement de la facture ; PILIQI n'envoie à Stripe que le nom de cet établissement, "
        "jamais celui d'un autre, et aucun écran d'un établissement ne dit que le compte sert à d'autres ; un écran d'un établissement ne "
        "lit que ses propres paiements pas encore versés et l'état du compte (branché ou non), jamais l'identifiant Stripe ni les autres "
        "établissements (tables : voir « Développement », « Paiement en ligne »).",
        M252), [21], [], ["S252"]),
    (add_mention(
        "  - Une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe "
        "(`compte_paiement_en_ligne`, `evenement`) (voir « Paiements et avoirs, demandes répétées »).",
        M252), [], [], ["S252"]),
    (L(35), [35], []),
]
ops[29] = ("repl", bloc, ["S252", "S257", "S258"], "« Le compte chez le prestataire » comme titre du bloc")
ops[30] = ("drop", ["S257"], None,
           "« Un par établissement » et « par le parcours d'autorisation du prestataire ou une clé aux droits restreints »")
ops[31] = ("drop", ["S258"], None,
           "le contrôle du SIREN du titulaire chez Stripe et le refus « Ce compte n'est pas au nom de [dénomination] : branchez le compte de votre entreprise. » (Stripe ne rend pas le SIREN)")
ops[32] = ("drop", ["S257"], None, "« le jeton d'accès » (parcours d'autorisation de Stripe, non retenu)")
ops[33] = ("drop", ["S252"], None, "")
ops[34] = ("drop", ["S252"], None,
           "« il est coupé d'office à la fermeture et à la cession de l'établissement » pour le compte de la société : seul le compte propre de l'établissement l'est")
ops[35] = ("drop", ["S252"], None, "")
ops[19] = ("drop", ["S252"], None,
           "« aux conditions du compte d'un établissement » : les conditions sont écrites dans la ligne elle-même")
ops[20] = ("drop", ["S252"], None, "rien : la ligne « Couper le compte » du bloc le dit")
ops[21] = ("drop", ["S252"], None, "")

# Lien de paiement et intervention urgente (S247, cible de la synthèse corrigée : cette ligne, pas paiements-et-avoirs.md)
ops[37] = ("repl", [add_mention(sub(L(37), [(
    "pas avant le huitième jour qui suit un devis signé hors de l'établissement : ",
    "pas avant le huitième jour qui suit un devis signé hors de l'établissement, sauf quand le devis porte la case « Intervention "
    "urgente demandée par le client » (code de la consommation, L. 221-10, 4°), qui ouvre le lien dès l'émission de la facture : ",
)]), mention(["S247"]))], ["S247"], "")

# Moyens de la page de Stripe : la carte seule (S248)
ops[44] = ("repl", [add_mention(
    "  - La page de Stripe ne propose que la carte bancaire (Apple Pay et Google Pay compris), jamais le prélèvement SEPA, le "
    "paiement depuis la banque ni PayPal (décision de Claude, option recommandée, 13/12/2026 ; QP2, décision de Claude, option "
    "recommandée, 15/12/2026).",
    mention(["S248"]))], ["S248"], "le renvoi à la liste des moyens de « Paiements et avoirs, demandes répétées », « Paiement en ligne »")

# Paiement enregistré : le compte Stripe, pas un compte de l'établissement (S252)
ops[45] = ("repl", [add_mention(sub(L(45), [(
    "que la somme est à la disposition de l'établissement sur son compte chez lui (code de commerce, L. 441-9, I)",
    "que la somme est à la disposition de la société sur son compte Stripe (code de commerce, L. 441-9, I)",
)]), mention(["S252"]))], ["S252"], "« à la disposition de l'établissement sur son compte chez lui »")

# Suspension : plus de jeton de l'API (S250)
ops[57] = ("repl", [add_mention(sub(L(57), [(
    ", comme révoquer un jeton de l'API (voir « API et webhooks »)", "",
)]), mention(["S250"]))], ["S250"], "« comme révoquer un jeton de l'API (voir « API et webhooks ») »")

# Services extérieurs (S255)
ops[59] = ("repl", [add_mention(
    "- Les connecteurs d'outils comptables, la lecture automatique des pièces et l'API publique ne se font pas (décision de "
    "l'éditeur du 15/12/2026) ; les autres services extérieurs de « Outillage » (agrégateur bancaire, signature électronique, "
    "réception d'e-mails, authentification unique, autres plateformes agréées) restent hors de PILIQI tant que l'éditeur ne les a pas "
    "acceptés, un par un, simulés seulement dans la maquette (voir « Outillage ») ; aucun écran de PILIQI ne les annonce, ni "
    "« bientôt », ni bouton grisé (décision de Claude du 13/12/2026).",
    mention(["S255"]))], ["S255"],
    "« lecture des pièces » et « connecteurs d'outils comptables » parmi les services en attente d'accord : ils sont refusés")

# Lectures permises : réception des notifications d'un compte Stripe (l. 66 et l. 72 fondues) (S252)
ops[66] = ("repl", [(add_mention(
    "- La réception des notifications d'un compte Stripe, à son adresse propre : la ligne de ce compte (société, établissement pour "
    "le compte propre d'un établissement, secrets, état), la signature vérifiée par son seul secret avant toute autre lecture, puis le "
    "seul passage ou paiement que nomme la notification, par sa référence, dans cette société, et, pour le compte propre d'un "
    "établissement, dans cet établissement, et le travail depuis le contexte de son établissement ; un objet qui n'est pas de cette "
    "société, ou pas de cet établissement pour le compte propre d'un établissement, est ignoré, sans réponse qui le dise (décision de "
    "Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026).",
    M252), [66], [72])], ["S252"], "« à l'adresse propre de chaque compte » d'un établissement")
ops[71] = ("repl", [add_mention(
    "- À la page « Intégrations » de l'espace de la société, pour le propriétaire et l'administrateur qui a accès à tous les "
    "établissements : l'état du compte Stripe de la société et de chaque compte propre d'un établissement, et les paiements pas encore "
    "versés de chaque établissement (nombre, total), jamais leurs secrets (décision de Claude du 13/12/2026).",
    M252)], ["S252"], "« l'état du compte de chaque établissement »")
ops[72] = ("drop", ["S252"], None, "rien : la ligne « La réception des notifications d'un compte Stripe » la reprend")

construire(NOM, ops)
