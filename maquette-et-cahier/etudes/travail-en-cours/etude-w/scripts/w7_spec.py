"""Lots W7 et W8 du plan W (19/12/2026) : Stripe Connect (S257, S258) et régime micro (S067), décisions de l'éditeur du 19/12/2026.
Données du plan, lues par faire_plan_w7.py. Chaque règle se cite par son fichier et le début de sa ligne (w7_citations.py), jamais par
un numéro de ligne. Textes d'écran : apostrophe courbe (’) comme les pages ; débuts de règles : apostrophe droite comme les règles.
"""

# ---------------------------------------------------------------- règles citées
INT = 'integrations-et-paiement-en-ligne.md'
R_COMPTE = INT + ', « Le compte Stripe (décision »'
R_CONNEXION = INT + ', « Connexion (Stripe Connect »'
R_NOM = INT + ', « À la connexion, PILIQI lit chez Stripe le nom légal »'
R_GARDE = INT + ", « PILIQI ne garde d'un compte connecté »"
R_ETATS = INT + ', « États, chacun lu chez Stripe »'
R_COUPER = INT + ', « “Couper le compte” (propriétaire »'
R_ETAB = INT + ", « Le paiement s'enregistre dans l'établissement de la facture »"
R_JOURNAL = INT + ', « Connexion, confirmation, abandon, coupure »'
R_CONTRE = INT + ', « Sur une ligne “Paiement en ligne”, “Contre-passer” ne se montre pas »'
R_RETOUR = INT + ", « La connexion d'un compte Stripe, au retour de Stripe »"
R_INTEG = INT + ", « À la page “Intégrations” de l'espace de la société »"
R_SUSP = INT + ', « Pendant la suspension, “Couper le compte” reste permis »'
R_2FA = 'connexion-et-securite.md, « Elle est aussi exigée, code redemandé »'
R_ALERTE = "connexion-et-securite.md, « L'alerte part aussi au propriétaire quand le compte Stripe »"
R_ECRAN = "ecrans.md, « “Paiement en ligne” du panneau d'un établissement »"
R_PROPRIO = 'comptes-et-equipe.md, « Lui sont aussi réservés, avec la double authentification, la connexion »'
R_CONTESTATION = "paiements-et-avoirs.md, « La contestation d'un paiement en ligne »"
R_MOTIF = 'paiements-et-avoirs.md, « Une contre-passation saisie par un compte porte un motif »'
R_ZERO = 'nouveau-piliqi.md, « Zéro erreur »'
R_DF_STRIPE = 'donnees-fixes-des-images.md, « Paiement en ligne avec Stripe »'
R_DF_LEMOINE = 'donnees-fixes-des-images.md, « | R. Lemoine | EI Atelier Lemoine »'
R_LIVRES = 'emails-audit-fichiers.md, « Pour une entreprise individuelle au régime micro »'
R_LIVRE_DISTINGUE = 'emails-audit-fichiers.md, « Le livre des recettes distingue »'
R_LIVRE_REMB = 'emails-audit-fichiers.md, « Le livre des recettes porte chaque remboursement »'
R_MICRO = "comptabilite.md, « Régime micro et régime réel d'une entreprise individuelle »"
R_MICRO_EXERCICE = 'comptabilite.md, « Régime micro, exercice »'
R_MICRO_CUMULS = 'comptabilite.md, « Régime micro, cumuls du plafond »'
R_MICRO_PLAFONDS = 'comptabilite.md, « Régime micro, plafonds »'
R_MICRO_ALERTES = 'comptabilite.md, « Régime micro, alertes »'
R_MICRO_ALERTE2 = "comptabilite.md, « au premier dépassement d'une année, l'année d'avant l'ayant dépassé »"
R_MICRO_AIDE = "comptabilite.md, « l'aide dit que PILIQI ne voit pas »"
R_REEL_DATE = "comptabilite.md, « Régime réel, date d'effet »"
R_REEL_AVANT = "comptabilite.md, « Régime réel, avant la date d'effet »"
R_REEL_DES = 'comptabilite.md, « Régime réel, ce qui se tient dès cette date »'
R_REEL_HORS = 'comptabilite.md, « dans les autres formules, chaque exercice est “Tenue hors de PILIQI” »'
R_REEL_LIVRES = "comptabilite.md, « les livres du micro-entrepreneur s'arrêtent la veille »"
R_REEL_COMPLETE = 'comptabilite.md, « dans la Complète, la comptabilité générale de la société »'
R_BNC = 'comptabilite.md, « Régime réel, déclaration contrôlée (BNC) »'
R_TENUE_HORS = 'comptabilite.md, « Dans les autres formules, chaque exercice est “Tenue hors de PILIQI” »'
R_REGIME_IMPOSITION = "societe-et-etablissements.md, « Régime d'imposition des bénéfices »"
R_BILAN = "comptabilite-cloture-banque-et-tresorerie.md, « Bilan d'ouverture (décision de Claude du 12/12/2026) »"
R_BILAN_MICRO = 'comptabilite-cloture-banque-et-tresorerie.md, « une société dont le premier exercice depuis sa création »'
R_FORMULES = 'abonnements-formules.md, « Dans chaque formule »'
R_COMPLETE = 'abonnements-formules.md, « La Complète ajoute »'


def r(*xs):
    return ' ; '.join(xs)


# ---------------------------------------------------------------- comptes
SH_MTR = 'S. Haddad · Propriétaire · Montreuil · Croix-de-Chavaux (SAS Mobile Express)'
SH_PAR = 'S. Haddad · Propriétaire · Paris 11e · Oberkampf (SAS Mobile Express)'
SH_SOC = 'S. Haddad · Propriétaire · espace de la société (SAS Mobile Express)'
AB_SOC = 'A. Bernard · Administrateur de tous les établissements · espace de la société (SAS Mobile Express)'
HP_MTR = 'H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)'
SH_MAIL = 'S. Haddad · Propriétaire (SAS Mobile Express) · e-mail reçu'
RL_SOC = 'R. Lemoine · Propriétaire · espace de la société (EI Atelier Lemoine, formule Essentielle)'
RL_SOC_COMPLETE = 'R. Lemoine · Propriétaire · espace de la société (EI Atelier Lemoine ; état illustratif dans la Complète, QM217)'
AM_SOC = 'A. Marchal · Propriétaire · espace de la société (EI Studio Marchal, formule Complète)'

# ---------------------------------------------------------------- textes d'écran (tels qu'au commit 150ac2d5)
ONGLETS = ('Retiré · les onglets « Compte », « Notifications » et « Versements » au-dessus de la carte « Compte chez Stripe » : un écran '
           'd’un établissement ne lit que l’état du compte et ses propres paiements pas encore versés ; les notifications et les '
           'versements se lisent dans l’espace de la société (N23.8, « Banque ») (QM211)')
R_ONGLETS = r(R_ETAB, R_ECRAN, R_INTEG)
PH_P = 'Ce compte se connecte, se coupe et se reconnecte dans Intégrations, dans l’espace de la société.'
PH_R = 'Seul le propriétaire connecte, coupe et reconnecte ce compte.'
LIEN = 'Ouvrir Intégrations'
R_GESTES = r(R_COMPTE, R_PROPRIO, R_ECRAN, R_GARDE)
LUS_COUPE = ('Les contestations, les remboursements et les versements de vos paiements passés se lisent encore jusqu’au %s ; PILIQI '
             'débranche ensuite le compte chez Stripe.')
DEBRANCHE_A_FAIRE = ('Votre compte Stripe n’est plus connecté à PILIQI : les contestations et les remboursements de ses paiements '
                     'n’arriveront plus. Reconnectez-le, ou notez-les vous-même.')


def gestes(avant, proprio=True):
    if proprio:
        return ('Changé · « %s » → « %s » ; à côté, le lien « %s » vers la page « Intégrations » de l’espace de la société (QM210)'
                % (avant, PH_P, LIEN), R_GESTES)
    return ('Changé · « %s » → « %s » (QM210)' % (avant, PH_R), R_GESTES)


def branche_le(d):
    return ('Changé · « Branché le %s par S. Haddad » → « Connecté le %s par S. Haddad » : les écrans disent « connecter » le compte '
            'Stripe' % (d, d), r(R_CONNEXION, R_ETATS))


ETAT_CONNECTE = ('Changé · pastille d’état « Branché » → « Connecté » (même couleur, QM213)', r(R_ETATS, R_CONNEXION))
RETIRE_ID = ('Retiré · « Identifiant chez Stripe acct_…7Q2F » : un écran d’un établissement ne montre jamais l’identifiant Stripe',
             r(R_ETAB, R_ECRAN))
RETIRE_ID_TIT = ('Retiré · « Identifiant chez Stripe acct_…7Q2F », « Titulaire lu chez Stripe SAS Mobile Express · SIREN 005 569 900 » '
                 'et « Dernière notification reçue 03/12/2027 à 08:47 » : un écran d’un établissement ne lit que l’état du compte, '
                 'jamais l’identifiant Stripe ; Stripe ne donne pas le SIREN', r(R_ETAB, R_NOM, R_ECRAN))

# ---------------------------------------------------------------- lot W7 : écrans existants du paiement en ligne
W7 = []


def page(lot, pg, compte, facon, changements, origine=None, source=None):
    x = {'page': pg, 'compte': compte, 'facon': facon, 'changements': [{'texte': t, 'regles': rg} for t, rg in changements],
         'lot': lot}
    if origine:
        x['origine'] = origine
    if source:
        x['source'] = source
    return x


M23 = 'images-module-23/'
D23 = 'images-module-1d/images-module-23-'

W7.append(page('W7', M23 + 'N23.1-compte-branche.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ETAT_CONNECTE,
    branche_le('15/11/2027 à 09:02'),
    RETIRE_ID_TIT,
    gestes('Changer le secret des notifications Couper le compte'),
]))
W7.append(page('W7', M23 + 'N23.1-compte-non-branche.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ('Changé · « Non branché » → « Non connecté »', r(R_ETATS, R_CONNEXION)),
    ('Changé · « Aucun compte n’est branché. » → « Aucun compte n’est connecté. »', R_CONNEXION),
    gestes('Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux'),
]))
W7.append(page('W7', M23 + 'N23.1-compte-coupe.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ('Changé · « Les notifications de vos paiements passés sont lues jusqu’au 20/02/2029. » → « %s » : un compte coupé reste connecté '
     'chez Stripe quinze mois, puis PILIQI le débranche (QM210)' % (LUS_COUPE % '20/02/2029'), R_COUPER),
    gestes('Brancher un compte'),
]))
W7.append(page('W7', M23 + 'N23.1-compte-coupe-d-office.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ('Changé · pastille d’état « Coupé d’office » → « Coupé » : « coupé d’office » n’est pas un état du compte ; la phrase « Compte coupé '
     'd’office depuis le 30/11/2027, à la fermeture de l’établissement. » reste', r(R_ETATS, R_COUPER)),
    ('Changé · « Les notifications de vos paiements passés sont lues jusqu’au 28/02/2029. » → « %s »' % (LUS_COUPE % '28/02/2029'),
     R_COUPER),
]))
W7.append(page('W7', M23 + 'N23.1-compte-en-erreur.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ('Changé · « Les notifications de Stripe n’arrivent plus depuis le 01/12/2027 à 18:05. » → « Stripe refuse les appels de PILIQI sur '
     'ce compte depuis le 01/12/2027 à 18:05 : les liens ne s’ouvrent plus. » : « en erreur » veut dire que Stripe refuse les appels ; '
     'une panne des notifications est un incident de l’éditeur, jamais un état du compte', R_ETATS),
    ('Retiré · « Identifiant chez Stripe acct_…7Q2F » et « Dernière notification reçue 01/12/2027 à 18:05 »', r(R_ETAB, R_ECRAN)),
    gestes('Réessayer Changer le secret des notifications'),
]))
W7.append(page('W7', M23 + 'N23.1-compte-a-reconnecter.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    RETIRE_ID,
    branche_le('15/11/2027 à 09:02'),
    ('Changé · bouton « Reconnecter » → « %s » ; à côté, le lien « %s » (QM210)' % (PH_P, LIEN), R_GESTES),
]))
W7.append(page('W7', M23 + 'N23.1-compte-en-attente-de-verification.html', SH_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ('Changé · pastille d’état « En attente de vérification » → « À compléter chez Stripe » (orange, comme « À reconnecter » : l’état va à l’« À faire » du propriétaire ; QM213)', R_ETATS),
    ('Changé · « Stripe vérifie votre compte. Les liens de paiement s’ouvriront dès qu’il l’aura validé. » → « Stripe attend encore des '
     'informations sur ce compte, à compléter sur le site de Stripe. Les liens de paiement s’ouvriront dès que Stripe aura activé ses '
     'paiements. »', R_ETATS),
    RETIRE_ID,
    branche_le('02/12/2027 à 10:14'),
    ('Ajout · sous la carte, la phrase « %s » et le lien « %s » (QM210)' % (PH_P, LIEN), R_GESTES),
]))
W7.append(page('W7', M23 + 'N23.1-compte-vue-du-responsable.html', HP_MTR, 'claude', [
    (ONGLETS, R_ONGLETS),
    ETAT_CONNECTE,
    branche_le('15/11/2027 à 09:02'),
    RETIRE_ID_TIT,
    ('Ajout · sous la carte, la phrase « %s » (QM210)' % PH_R, R_GESTES),
]))
W7.append(page('W7', M23 + 'N23.9-paiement-en-ligne-compte-de-la-societe.html', SH_PAR, 'claude', [
    ('Changé · « Compte de la société SAS Mobile Express, branché dans Intégrations de l’espace de la société » → « Compte de la société '
     'SAS Mobile Express, connecté dans Intégrations de l’espace de la société »', R_CONNEXION),
    ETAT_CONNECTE,
    ('Retiré · « Identifiant chez Stripe acct_…4K9D » et « Titulaire lu chez Stripe SAS Mobile Express · SIREN 005 569 900 » : un écran '
     'd’un établissement ne montre jamais l’identifiant Stripe ; Stripe ne donne pas le SIREN', r(R_ETAB, R_NOM, R_ECRAN)),
    branche_le('22/11/2027 à 10:05'),
    ('Changé · « Brancher un autre compte pour cet établissement » → « Un autre compte Stripe pour cet établissement se connecte dans '
     'Intégrations, dans l’espace de la société. » ; à côté, le lien « %s » (QM210)' % LIEN, R_GESTES),
]))
INTEG_ETATS = [
    ('Changé · pastilles d’état « Branché » → « Connecté » (compte de la société et Montreuil · Croix-de-Chavaux ; même couleur, QM213)',
     r(R_ETATS, R_CONNEXION)),
    ('Changé · « Coupé d’office » → « Coupé » sur la ligne de Mobile Express · Créteil · Soleil : « coupé d’office » n’est pas un état du '
     'compte', r(R_ETATS, R_COUPER)),
]
W7.append(page('W7', M23 + 'N23.5-integrations-proprietaire.html', SH_SOC, 'claude', INTEG_ETATS + [
    ('Ajout · bouton « Ouvrir » sur les lignes de Mobile Express · Montreuil · Croix-de-Chavaux, Mobile Express · Vincennes et Mobile '
     'Express · Créteil · Soleil, vers la page du compte propre de l’établissement (N23.12, lot W8) : le propriétaire y coupe et y '
     'reconnecte ce compte (QM210)', r(R_COMPTE, R_PROPRIO, R_INTEG)),
]))
W7.append(page('W7', M23 + 'N23.5-integrations-administrateur.html', AB_SOC, 'claude', INTEG_ETATS))
SOC_BRANCHE = [
    ('Changé · pastille d’état « Branché » → « Connecté » (même couleur, QM213)', r(R_ETATS, R_CONNEXION)),
    ('Changé · « Titulaire lu chez Stripe SAS Mobile Express · SIREN 005 569 900 » → « Nom lu chez Stripe SAS Mobile Express » : Stripe '
     'ne donne pas le SIREN', R_NOM),
    branche_le('22/11/2027 à 10:05'),
    ('Changé · « Changer le secret des notifications Couper le compte » → « Couper le compte » : aucun écran d’une société n’a de geste '
     'sur un secret', R_GARDE),
    ('Changé · « Son propre compte · Coupé d’office » → « Son propre compte · Coupé »', r(R_ETATS, R_COUPER)),
    ('Ajout · dans la liste « Établissements », le bouton « Connecter un autre compte » sur les lignes de Paris 11e · Oberkampf et de '
     'Rennes · Rénovation, et « Ouvrir » sur les lignes qui ont leur propre compte (QM210)', r(R_COMPTE, R_PROPRIO)),
]
SOC_NON_BRANCHE = [
    ('Changé · « Non branché » → « Non connecté »', r(R_ETATS, R_CONNEXION)),
    ('Changé · « Aucun compte n’est branché. » → « Aucun compte n’est connecté. »', R_CONNEXION),
    ('Changé · « Brancher le compte de la société » → « Connecter votre compte Stripe »', R_CONNEXION),
    ('Changé · « Son propre compte · Coupé d’office » → « Son propre compte · Coupé »', r(R_ETATS, R_COUPER)),
]
W7.append(page('W7', M23 + 'N23.8-compte-de-la-societe-branche.html', SH_SOC, 'claude', SOC_BRANCHE))
W7.append(page('W7', M23 + 'N23.8-compte-de-la-societe-non-branche.html', SH_SOC, 'claude', SOC_NON_BRANCHE))
W7.append(page('W7', M23 + 'N23.8-fenetre-brancher-le-compte-de-la-societe.html', SH_SOC, 'claude', SOC_NON_BRANCHE + [
    ('Changé · titre de la fenêtre « Brancher le compte Stripe de SAS Mobile Express » → « Connecter votre compte Stripe »', R_CONNEXION),
    ('Changé · « Vous allez sur le site de Stripe pour autoriser PILIQI à créer des pages de paiement sur le compte de SAS Mobile '
     'Express. » → « Vous allez sur le site de Stripe : choisissez le compte de SAS Mobile Express, ou créez-le, puis autorisez PILIQI à y '
     'créer des pages de paiement. »', R_CONNEXION),
    ('Changé · « Au retour, PILIQI lit le titulaire et le SIREN du compte et vérifie qu’il est au nom de votre société. » → « Au retour, '
     'PILIQI lit chez Stripe le nom légal du compte et vous demande de confirmer que c’est celui de votre société. » : Stripe ne donne '
     'pas le SIREN, et le nom ne bloque pas', R_NOM),
]))
W7.append(page('W7', M23 + 'N23.8-fenetre-couper-le-compte-de-la-societe.html', SH_SOC, 'claude', SOC_BRANCHE + [
    ('Changé · « Les contestations et remboursements de vos paiements passés seront encore lus jusqu’au 03/03/2029. » → « Les '
     'contestations, les remboursements et les versements de vos paiements passés se liront encore jusqu’au 03/03/2029 ; PILIQI '
     'débranchera ensuite le compte chez Stripe. »', R_COUPER),
    ('Changé · « Vous pourrez brancher un compte plus tard. » → « Vous pourrez connecter un compte plus tard. »', R_CONNEXION),
]))
W7.append(page('W7', M23 + 'EM23.3-email-alerte-de-securite-branche.html', SH_MAIL, 'claude', [
    ('Changé · « E-mail envoyé au propriétaire après le branchement d’un compte de paiement en ligne (alerte de sécurité) » → « E-mail '
     'envoyé au propriétaire après la connexion d’un compte Stripe (alerte de sécurité) » (légende de la page)', r(R_ALERTE, R_CONNEXION)),
    ('Changé · « Un compte de paiement en ligne a été branché pour Mobile Express · Montreuil · Croix-de-Chavaux » → « Un compte Stripe a '
     'été connecté pour Mobile Express · Montreuil · Croix-de-Chavaux » (objet)', r(R_ALERTE, R_CONNEXION)),
    ('Changé · « Le compte chez Stripe a été branché le 15/11/2027 à 09:02 par S. Haddad » → « Le compte Stripe a été connecté le '
     '15/11/2027 à 09:02 par S. Haddad »', r(R_ALERTE, R_CONNEXION)),
    ('Changé · « Titulaire lu chez Stripe : SAS Mobile Express, SIREN 005 569 900. » → « Nom lu chez Stripe : SAS Mobile Express. » : '
     'l’alerte porte le nom lu chez Stripe, qui ne donne pas le SIREN', r(R_ALERTE, R_NOM)),
    ('Changé · « il part à chaque branchement d’un compte de paiement en ligne » → « il part à chaque connexion d’un compte Stripe »',
     R_ALERTE),
    ('Changé · le bouton Ouvrir “Paiement en ligne” devient Ouvrir “Intégrations” : le compte se coupe dans Intégrations (QM210)',
     r(R_COMPTE, R_PROPRIO)),
]))
W7.append(page('W7', M23 + 'EM23.3-email-alerte-de-securite-coupe.html', SH_MAIL, 'claude', [
    ('Changé · « E-mail envoyé au propriétaire après le la coupure d’un compte de paiement en ligne (alerte de sécurité) » → « E-mail '
     'envoyé au propriétaire après la coupure d’un compte Stripe (alerte de sécurité) » (légende de la page ; « le la » était une '
     'faute visible)', r(R_ALERTE, R_ZERO)),
    ('Changé · « Un compte de paiement en ligne a été coupé pour » → « Un compte Stripe a été coupé pour » (objet)', R_ALERTE),
    ('Changé · « Le compte chez Stripe a été coupé le 20/11/2027 à 16:12 par S. Haddad » → « Le compte Stripe a été coupé le 20/11/2027 '
     'à 16:12 par S. Haddad »', R_ALERTE),
    ('Changé · « Titulaire lu chez Stripe : SAS Mobile Express, SIREN 005 569 900. » → « Nom lu chez Stripe : SAS Mobile Express. »',
     r(R_ALERTE, R_NOM)),
    ('Changé · « il part à chaque coupure d’un compte de paiement en ligne » → « il part à chaque coupure d’un compte Stripe »', R_ALERTE),
    ('Changé · le bouton Ouvrir “Paiement en ligne” devient Ouvrir “Intégrations” (QM210)', r(R_COMPTE, R_PROPRIO)),
]))
# copies identiques (scripts/copies_w.py W7)
COPIES_W7 = [
    (D23 + 'N23.1-compte-branche.html', M23 + 'N23.1-compte-branche.html', SH_MTR),
    (D23 + 'N23.1-compte-non-branche.html', M23 + 'N23.1-compte-non-branche.html', SH_MTR),
    (D23 + 'N23.1-compte-coupe.html', M23 + 'N23.1-compte-coupe.html', SH_MTR),
    (D23 + 'N23.1-compte-coupe-d-office.html', M23 + 'N23.1-compte-coupe-d-office.html', SH_MTR),
    (D23 + 'N23.1-compte-en-erreur.html', M23 + 'N23.1-compte-en-erreur.html', SH_MTR),
    (D23 + 'N23.1-compte-a-reconnecter.html', M23 + 'N23.1-compte-a-reconnecter.html', SH_MTR),
    (D23 + 'N23.1-compte-en-attente-de-verification.html', M23 + 'N23.1-compte-en-attente-de-verification.html', SH_MTR),
    ('images-module-1c/images-module-23-N23.5-integrations-administrateur.html', M23 + 'N23.5-integrations-administrateur.html', AB_SOC),
]
# pages à part de images-module-1d/
W7.append(page('W7', D23 + 'E23.1-lien-de-paiement-refus-compte-non-branche.html', HP_MTR, 'part', [
    ('Changé · « Branchez d’abord le compte de paiement en ligne de l’établissement. » → « Le compte Stripe de l’établissement n’est pas '
     'connecté : seul le propriétaire le connecte. » : un responsable ne connecte pas le compte', r(R_COMPTE, R_PROPRIO, R_ETATS)),
], origine=M23 + 'E23.1-lien-de-paiement-refus-compte-non-branche.html'))
W7.append(page('W7', D23 + 'E23.9-a-faire-societe.html', SH_SOC, 'part', [
    ('Changé · « Compte de paiement en ligne de Mobile Express · Vincennes : les notifications n’arrivent plus depuis le 01/12. » → '
     '« Compte Stripe de Mobile Express · Vincennes en erreur : Stripe refuse les appels de PILIQI depuis le 01/12. »', R_ETATS),
    ('Ajout · après l’entrée de Vincennes, l’entrée « À faire » « Paiement en ligne · Compte Stripe de Mobile Express · Montreuil · '
     'Croix-de-Chavaux », de texte « %s », avec « Ouvrir » vers « Intégrations »' % DEBRANCHE_A_FAIRE, R_ETATS),
], origine=M23 + 'E23.9-a-faire-societe.html'))
ABANDON = ('Changé · « Secret des notifications changé · compte de Montreuil · Croix-de-Chavaux Montreuil · Croix-de-Chavaux » → '
           '« Connexion d’un compte Stripe abandonnée, pas le bon compte · compte de la société La société (hors établissement) » : '
           'aucun écran d’une société n’a de geste sur un secret ; l’entrée, à la même date et à la même place, garde le nombre '
           'd’entrées et la pagination (QM215)', r(R_GARDE, R_JOURNAL, R_NOM))
CONNEXION_JOURNAL = ('Changé · « Compte de paiement en ligne branché · Stripe » → « Compte Stripe connecté et confirmé, nom lu SAS Mobile '
                     'Express · compte de Montreuil · Croix-de-Chavaux » (QM215)', r(R_JOURNAL, R_NOM))
W7.append(page('W7', D23 + 'E23.11-journal-d-audit-paiement-en-ligne.html', SH_SOC, 'part', [ABANDON, CONNEXION_JOURNAL],
               origine=M23 + 'E23.11-journal-d-audit-paiement-en-ligne.html'))
W7.append(page('W7', 'images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html', SH_SOC, 'part', [ABANDON],
               origine='images-module-24/E24.11-journal-d-audit-abonnement.html'))
W7.append(page('W7', 'images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html', SH_SOC, 'part',
               [ABANDON, CONNEXION_JOURNAL], origine='images-module-26/E26.6-journal-d-audit-heure-repetee.html'))

# ---------------------------------------------------------------- pages retirées (ni dessinées, ni supprimées)
RETIREES_23 = ['N23.1-compte-poste-reconnu.html', 'N23.1-compte-societe-suspendue.html', 'N23.1-versements.html',
               'N23.2-notifications.html', 'N23.2-notifications-vide.html', 'N23.6-fenetre-brancher-le-compte.html',
               'N23.6-fenetre-brancher-titulaire-refuse.html', 'N23.6-fenetre-changer-le-secret.html',
               'N23.6-fenetre-couper-le-compte.html', 'N23.6-fenetre-double-authentification.html']
PAGES_RETIREES = [M23 + p for p in RETIREES_23] + [D23 + p for p in RETIREES_23]
LIGNE_RETIREES = ('- Pages retirées (integrations-et-paiement-en-ligne.md, « Le compte Stripe (décision » et « Le paiement s\'enregistre '
                  'dans l\'établissement de la facture » ; ecrans.md, « “Paiement en ligne” du panneau d\'un établissement » ; lot W7, '
                  'QM210 à QM212, QM216) : %s : le compte propre d’un établissement se connecte, se coupe et se reconnecte dans '
                  '« Intégrations » de l’espace de la société, et la page « Paiement en ligne » d’un établissement ne lit que l’état du '
                  'compte ; ces pages restent dans le dossier, ne se suivent plus et ne se redessinent pas ; leurs écrans de remplacement '
                  'sont N23.8-fenetre-double-authentification, N23.8-compte-de-la-societe-poste-reconnu, N23.11 et N23.12 (lot W8).')
LIGNES_LISEZMOI = [
    {'fichier': 'images-module-23/LISEZMOI.md', 'ligne': LIGNE_RETIREES % ', '.join('`%s`' % p for p in RETIREES_23)},
    {'fichier': 'images-module-1d/LISEZMOI-ECH-W7.md',
     'ligne': LIGNE_RETIREES % ', '.join('`images-module-23-%s`' % p for p in RETIREES_23)},
]

# ---------------------------------------------------------------- lot W8 : écrans nouveaux du paiement en ligne, puis le régime micro
W8 = []
NOUVEAUX = []


def nouveau(lot, pg, depart, compte, ce_qui, etat, changements, textes, donnees, telephone='une colonne', regles=None):
    """Écran nouveau : première ligne de bande « Nouvel écran · <ce_qui> ; état “<etat>” », puis une ligne par changement, dont la
    dernière « Ajout · textes de cet état »."""
    chs = list(changements) + [('Ajout · textes de cet état : ' + ' ; '.join('« %s »' % t for t in textes),
                                regles or changements[0][1])]
    x = page(lot, pg, compte, 'nouveau', chs)
    x['depart'] = depart
    x['etat'] = etat
    x['ce_qui'] = ce_qui
    NOUVEAUX.append({'page': pg, 'depart': depart, 'ce_qui_se_montre': ce_qui, 'etat': etat, 'compte': compte, 'lot': lot,
                     'telephone': telephone, 'regles': regles or changements[0][1], 'donnees': donnees, 'textes': textes})
    return x


DF_W7 = 'donnees-fixes-w7.md (lignes proposées, à écrire à la fin de donnees-fixes-des-images.md)'
EN_TETE_SOC = ('Changé · rien dans l’en-tête : celui de la page de départ (S. Haddad, Propriétaire · SAS Mobile Express, « MOBILE '
               'EXPRESS SIREN 005 569 900 »)', R_DF_STRIPE)

W8.append(nouveau('W8', M23 + 'N23.1-compte-debranche.html', M23 + 'N23.1-compte-coupe.html', SH_MTR,
                  'page « Paiement en ligne » de Montreuil · Croix-de-Chavaux, compte coupé le 20/11/2027 puis débranché chez Stripe le '
                  '02/12/2027', 'débranché', [
    ('Ajout · nouvel écran : la page « Paiement en ligne » de Montreuil · Croix-de-Chavaux, lue par le propriétaire, son compte propre '
     'coupé le 20/11/2027 puis débranché chez Stripe par la société le 02/12/2027 ; à 390 px : une colonne', r(R_ETATS, R_COUPER)),
    ('Changé · pastille d’état « Coupé » → « Débranché » (orange, comme « À reconnecter » : l’état va à l’« À faire » du propriétaire, avec le même message ; QM213)', R_ETATS),
    ('Changé · « Coupé le 20/11/2027 par S. Haddad. » → « Coupé le 20/11/2027 par S. Haddad, puis débranché chez Stripe le 02/12/2027 à '
     '17:30. »', R_ETATS),
    ('Changé · « %s » → « %s »' % (LUS_COUPE % '20/02/2029', DEBRANCHE_A_FAIRE), R_ETATS),
], ['Débranché', 'puis débranché chez Stripe le 02/12/2027 à 17:30', 'Votre compte Stripe n’est plus connecté à PILIQI', PH_P],
    DF_W7 + ', « Stripe Connect »'))
CONFIRMER = [
    ('Retiré · la carte « Compte Stripe de la société » et la liste « Établissements » de la page de départ : la page ne montre que la '
     'confirmation', R_NOM),
    ('Ajout · titre « Confirmer votre compte Stripe », pastille d’état « À confirmer » (QM213), le nom lu, la case à cocher, les boutons '
     '« Confirmer » (fermé tant que la case n’est pas cochée) et « Ce n’est pas le bon compte », et le délai « Sans confirmation avant '
     '10:35, la connexion est abandonnée et PILIQI débranche ce compte chez Stripe. »', r(R_NOM, R_ETATS, R_CONNEXION)),
]
W8.append(nouveau('W8', M23 + 'N23.11-confirmer-le-compte-stripe.html', M23 + 'N23.8-compte-de-la-societe-non-branche.html', SH_SOC,
                  'page de confirmation au retour de Stripe, compte de la société, le 22/11/2027 à 10:05 ; nom lu qui contient la '
                  'dénomination', 'à confirmer', [
    ('Ajout · nouvel écran : la page de confirmation où revient le propriétaire après la page d’autorisation de Stripe (renvoi 303, sans '
     'code ni state dans l’adresse), dans « Intégrations » de l’espace de la société ; à 390 px : une colonne, la case et les boutons '
     'sur toute la largeur', r(R_NOM, R_CONNEXION, R_RETOUR)),
] + CONFIRMER, ['Confirmer votre compte Stripe', 'Ce compte Stripe est au nom de SAS Mobile Express.',
                'Ce compte Stripe est celui de SAS Mobile Express, SIREN 005 569 900', 'Ce n’est pas le bon compte', 'À confirmer',
                'Sans confirmation avant 10:35, la connexion est abandonnée et PILIQI débranche ce compte chez Stripe.'],
    DF_W7 + ', « Stripe Connect »'))
W8.append(nouveau('W8', M23 + 'N23.11-confirmer-le-compte-stripe-nom-different.html',
                  M23 + 'N23.8-compte-de-la-societe-non-branche.html', SH_SOC,
                  'page de confirmation au retour de Stripe, nom lu qui ne contient pas la dénomination : avertissement rouge qui ne '
                  'bloque pas', 'à confirmer, nom différent', [
    ('Ajout · nouvel écran : la page de confirmation au retour de Stripe quand le nom lu, « Atelier Réparation Express », ne contient pas '
     'la dénomination de la société ; l’avertissement rouge ne bloque pas (QM216) ; à 390 px : une colonne', r(R_NOM, R_RETOUR)),
] + CONFIRMER + [
    ('Ajout · au-dessus de la case, l’avertissement rouge « Le nom de ce compte Stripe ne ressemble pas à celui de SAS Mobile Express : '
     'vérifiez que c’est bien le compte de votre entreprise. »', R_NOM),
], ['Ce compte Stripe est au nom de Atelier Réparation Express.',
    'Le nom de ce compte Stripe ne ressemble pas à celui de SAS Mobile Express : vérifiez que c’est bien le compte de votre entreprise.',
    'Ce compte Stripe est celui de SAS Mobile Express, SIREN 005 569 900', 'Confirmer', 'Ce n’est pas le bon compte'],
    DF_W7 + ', « Stripe Connect »'))
W8.append(nouveau('W8', M23 + 'N23.11-compte-stripe-refuse.html', M23 + 'N23.8-compte-de-la-societe-non-branche.html', SH_SOC,
                  'retour de Stripe avec un compte refusé : déjà connecté pour une autre société, ou contrôlé par une autre plateforme',
                  'compte refusé', [
    ('Ajout · nouvel écran : la page « Compte Stripe de la société », compte non connecté, après un retour de Stripe dont le compte est '
     'refusé ; en haut, l’alerte rouge du message unique de la règle, qui ne dit jamais pourquoi ; rien n’est enregistré ; à 390 px : '
     'une colonne', r(R_COMPTE, R_RETOUR)),
], ['Ce compte Stripe ne peut pas être connecté à votre société. Choisissez ou créez un autre compte chez Stripe.', 'Non connecté',
    'Connecter votre compte Stripe'], DF_W7 + ', « Stripe Connect »'))
W8.append(nouveau('W8', M23 + 'N23.11-connexion-n-a-pas-abouti.html', M23 + 'N23.8-compte-de-la-societe-non-branche.html', SH_SOC,
                  'retour de Stripe en échec : state faux, expiré ou déjà servi, refus chez Stripe ou échange du code en échec',
                  'connexion en échec', [
    ('Ajout · nouvel écran : la page « Compte Stripe de la société », compte non connecté, après un retour de Stripe en échec ; en haut, '
     'l’alerte rouge du texte de la règle, La connexion à Stripe n’a pas abouti. Recommencez depuis “Intégrations”. (guillemets '
     'français à l’écran) ; rien n’est enregistré ; à 390 px : une colonne', R_CONNEXION),
], ['La connexion à Stripe n’a pas abouti.', 'Recommencez depuis', 'Non connecté', 'Connecter votre compte Stripe'],
    DF_W7 + ', « Stripe Connect »'))
W8.append(nouveau('W8', M23 + 'N23.12-compte-d-un-etablissement.html', M23 + 'N23.8-compte-de-la-societe-branche.html', SH_SOC,
                  'page « Compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux » de l’espace de la société : le compte propre '
                  'd’un établissement, connecté, que le propriétaire coupe ici', 'connecté', [
    ('Ajout · nouvel écran : la page du compte propre de Montreuil · Croix-de-Chavaux dans « Intégrations » de l’espace de la société, '
     'ouverte depuis sa ligne de N23.5 ; le propriétaire y coupe et y reconnecte ce compte (QM210) ; à 390 px : une colonne',
     r(R_COMPTE, R_PROPRIO, R_INTEG)),
    ('Changé · titre et carte : « Compte Stripe de la société » devient « Compte Stripe de Mobile Express · Montreuil · '
     'Croix-de-Chavaux » ; « Compte de SAS Mobile Express, pour chaque établissement qui n’a pas son propre compte » → « Compte propre '
     'de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express »', R_COMPTE),
    ('Changé · « Identifiant chez Stripe acct_…4K9D » → « Identifiant chez Stripe acct_…7Q2F » ; « Connecté le 22/11/2027 à 10:05 par '
     'S. Haddad » → « Connecté le 15/11/2027 à 09:02 par S. Haddad » ; « Dernière notification reçue 02/12/2027 à 16:41 » → « Dernière '
     'notification reçue 03/12/2027 à 08:47 »', r(R_INTEG, R_DF_STRIPE)),
    ('Retiré · la liste « Établissements » : un compte propre ne sert qu’à son établissement', R_COMPTE),
], ['Compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux', 'Identifiant chez Stripe acct_…7Q2F',
    'Connecté le 15/11/2027 à 09:02 par S. Haddad', 'Couper le compte'], DF_W7 + ', « Stripe Connect »'))
W8.append(nouveau('W8', M23 + 'N23.8-fenetre-double-authentification.html',
                  M23 + 'N23.8-fenetre-brancher-le-compte-de-la-societe.html', SH_SOC,
                  'fenêtre de double authentification redemandée avant d’aller chez Stripe', 'code demandé', [
    ('Ajout · nouvel écran : la fenêtre de la double authentification, redemandée même sur un appareil de confiance, avant d’aller sur '
     'la page d’autorisation de Stripe ; à 390 px : la fenêtre prend tout l’écran', r(R_2FA, R_CONNEXION)),
    ('Retiré · le contenu de la fenêtre « Connecter votre compte Stripe » de la page de départ (texte, « Annuler », « Continuer vers '
     'Stripe ») ; la page derrière la fenêtre ne change pas', R_2FA),
], ['Confirmez qu’il s’agit bien de vous',
    'Pour connecter votre compte Stripe, saisissez le code de votre application d’authentification, même si cet appareil est de '
    'confiance.', 'Code à 6 chiffres', 'Confirmer'], DF_W7 + ', « Stripe Connect »', telephone='la fenêtre prend tout l’écran'))
W8.append(nouveau('W8', M23 + 'N23.8-compte-de-la-societe-poste-reconnu.html', M23 + 'N23.8-compte-de-la-societe-non-branche.html',
                  SH_SOC, 'page « Compte Stripe de la société » ouverte depuis un poste reconnu : la connexion est refusée',
                  'poste reconnu', [
    ('Ajout · nouvel écran : la page « Compte Stripe de la société », compte non connecté, ouverte depuis un poste reconnu (QM212) ; à '
     '390 px : une colonne', r(R_COMPTE, R_2FA)),
    ('Changé · bouton « Connecter votre compte Stripe » → « Le compte de paiement en ligne ne se connecte pas depuis un poste reconnu. »',
     R_COMPTE),
], ['Le compte de paiement en ligne ne se connecte pas depuis un poste reconnu.', 'Non connecté'], DF_W7 + ', « Stripe Connect »'))
FICHE = 'images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html'
CP = [
    ('Ajout · le bouton « Contre-passer » dans la colonne « Actions » de la ligne « Paiement 02/12/2027 Paiement en ligne 177,06 € '
     'PS-7Q2F-0A91 REC-MTR-00671 », et sous le bloc « Paiement en ligne », la ligne « Le compte Stripe de l’établissement n’est plus '
     'connecté à PILIQI : une contestation de ce paiement se note ici. »', r(R_CONTRE, R_CONTESTATION)),
]
W8.append(nouveau('W8', M23 + 'N23.13-contre-passer-un-paiement-en-ligne.html', FICHE, HP_MTR,
                  'fiche de FAC-MTR-2027-000394 payée en ligne, le compte de l’établissement débranché chez Stripe : « Contre-passer » se '
                  'montre sur la ligne « Paiement en ligne »', 'compte débranché chez Stripe', [
    ('Ajout · nouvel écran : la fiche de la facture FAC-MTR-2027-000394 de Montreuil · Croix-de-Chavaux, lue par le responsable, le compte '
     'Stripe de l’établissement « à reconnecter » depuis le 02/12/2027 à 17:30 ; à 390 px : une colonne', r(R_CONTRE, R_ETATS)),
] + CP, ['Le compte Stripe de l’établissement n’est plus connecté à PILIQI : une contestation de ce paiement se note ici.',
         'Contre-passer', 'PS-7Q2F-0A91'], DF_W7 + ', « Contre-passation à la main »'))
W8.append(nouveau('W8', M23 + 'N23.13-contre-passer-un-paiement-en-ligne-fenetre.html', FICHE, HP_MTR,
                  'fenêtre « Contre-passer le paiement » d’un paiement en ligne d’un compte débranché : motif unique, sans vendeur ni '
                  'caisse', 'fenêtre ouverte', [
    ('Ajout · nouvel écran : la fenêtre « Contre-passer le paiement » ouverte sur la ligne « Paiement en ligne » de la fiche ; à 390 px : '
     'la fenêtre prend tout l’écran', r(R_CONTRE, R_MOTIF)),
] + CP + [
    ('Ajout · dans la fenêtre : « Paiement en ligne du 02/12/2027 · 177,06 € · PS-7Q2F-0A91 » ; motif « Paiement en ligne contesté », '
     'seul motif, sans liste ; « La facture FAC-MTR-2027-000394 redevient due de 177,06 €. » ; « Sans vendeur ni caisse : la '
     'contre-passation s’inscrit au journal d’audit à votre nom. » ; boutons « Annuler » et « Contre-passer »',
     r(R_CONTRE, R_MOTIF, R_CONTESTATION)),
], ['Contre-passer le paiement', 'Paiement en ligne contesté', 'La facture FAC-MTR-2027-000394 redevient due de 177,06 €.',
    'Sans vendeur ni caisse : la contre-passation s’inscrit au journal d’audit à votre nom.'], DF_W7 + ', « Contre-passation à la main »',
    telephone='la fenêtre prend tout l’écran'))
W8.append(nouveau('W8', M23 + 'EM23.3-email-alerte-de-securite-debranche.html', M23 + 'EM23.3-email-alerte-de-securite-coupe.html',
                  SH_MAIL, 'e-mail d’alerte de sécurité : compte Stripe de Montreuil · Croix-de-Chavaux débranché chez Stripe',
                  'débranché', [
    ('Ajout · nouvel écran : l’alerte de sécurité envoyée au propriétaire quand le compte Stripe est débranché chez Stripe, avec le nom lu ; '
     'à 390 px : une colonne', R_ALERTE),
    ('Changé · « E-mail envoyé au propriétaire après la coupure d’un compte Stripe (alerte de sécurité) » → « E-mail envoyé au '
     'propriétaire après le débranchement d’un compte Stripe chez Stripe (alerte de sécurité) » (légende de la page)', R_ALERTE),
    ('Changé · « Un compte Stripe a été coupé pour » → « Le compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux a été '
     'débranché chez Stripe » (objet ; le nom de l’établissement qui suivait passe dans la phrase)', R_ALERTE),
    ('Changé · « Le compte Stripe a été coupé le 20/11/2027 à 16:12 par S. Haddad » → « Le compte Stripe a été débranché chez Stripe '
     'le 02/12/2027 à 17:30 » ; retiré « depuis un appareil personnel (Chrome sur Mac, Paris) » : le débranchement se fait chez Stripe, '
     'pas dans PILIQI', r(R_ALERTE, R_ETATS)),
    ('Changé · « Les liens ouverts sont fermés. Ce n’est pas vous ? Coupez-le et changez votre mot de passe. » → « Les contestations et '
     'les remboursements de ses paiements n’arriveront plus. Reconnectez-le dans Intégrations, ou notez-les vous-même. »', R_ETATS),
    ('Changé · « il part à chaque coupure d’un compte Stripe » → « il part à chaque débranchement d’un compte Stripe »', R_ALERTE),
], ['Le compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux a été débranché chez Stripe',
    'Le compte Stripe a été débranché chez Stripe le 02/12/2027 à 17:30.', 'Nom lu chez Stripe : SAS Mobile Express.',
    'Reconnectez-le dans Intégrations, ou notez-les vous-même.'], DF_W7 + ', « Stripe Connect »'))

# galerie de la partie 23
G23 = {
    'page': M23 + 'index.html', 'compte': 'galerie de la partie 23', 'facon': 'galerie', 'lot': 'W8', 'changements': [
        ('Changé · « 76 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (304 images » → « 77 pages, chacune en mode clair '
         'et sombre, à 1 280 px et à 390 px (308 images » : dix pages retirées, onze écrans nouveaux', r(R_ZERO, R_COMPTE)),
        ('Changé · « 4 écrans modernisés et 44 écrans nouveaux » → « 4 écrans modernisés et 45 écrans nouveaux »', R_ZERO),
        ('Retiré · les cartes des dix pages retirées (N23.1-compte-poste-reconnu, N23.1-compte-societe-suspendue, N23.1-versements, '
         'N23.2-notifications, N23.2-notifications-vide et les cinq fenêtres N23.6) ; leurs pages restent dans le dossier',
         r(R_COMPTE, R_ETAB, R_GARDE)),
        ('Changé · « Paiement en ligne : compte branché » → « Paiement en ligne : compte connecté »', R_CONNEXION),
        ('Changé · « Paiement en ligne : compte non branché » → « Paiement en ligne : compte non connecté »', R_CONNEXION),
        ('Changé · « Paiement en ligne : compte coupé d’office » → « Paiement en ligne : compte coupé à la fermeture »', R_COUPER),
        ('Changé · « Paiement en ligne : en attente de vérification » → « Paiement en ligne : à compléter chez Stripe »', R_ETATS),
        ('Changé · « Compte Stripe de la société : non branché » → « Compte Stripe de la société : non connecté »', R_CONNEXION),
        ('Changé · « Compte Stripe de la société : branché » → « Compte Stripe de la société : connecté »', R_CONNEXION),
        ('Changé · « Brancher le compte : fenêtre » → « Connecter votre compte Stripe : fenêtre »', R_CONNEXION),
        ('Changé · « Brancher le compte de la société » → « Connecter votre compte Stripe » (titre de la section N23.8 et carte de '
         'N23.8-fenetre-brancher-le-compte-de-la-societe)', R_CONNEXION),
        ('Changé · « non branchée puis branchée, et ses fenêtres » → « non connectée puis connectée, refusée depuis un poste reconnu, '
         'et ses fenêtres » (titre de la section N23.8)', r(R_CONNEXION, R_COMPTE)),
        ('Changé · « Les états du compte, la vue du responsable, la société suspendue, un poste reconnu, les versements. » → « Les '
         'états du compte, lus sans geste, la vue du responsable, le compte débranché. » (titre de la section N23.1)',
         r(R_ETAB, R_ETATS)),
        ('Changé · « Compte branché, compte coupé. » → « Compte connecté, compte coupé, compte débranché. » (titre de la section '
         'EM23.3)', R_ALERTE),
        ('Retiré · les sections « N23.2 · Onglet “Notifications” » et « N23.6 · Fenêtres du compte », vides sans leurs cartes, et '
         'leurs deux liens du sommaire', r(R_ETAB, R_COMPTE)),
        ('Ajout · les sections « N23.11 · Retour de Stripe : confirmer le compte, compte refusé, connexion qui n’a pas abouti », '
         '« N23.12 · Compte Stripe d’un établissement : sa page dans “Intégrations” de l’espace de la société » et « N23.13 · '
         'Contre-passer un paiement en ligne : la fiche d’une facture payée en ligne dont le compte n’est plus connecté, et sa '
         'fenêtre », avec leurs liens du sommaire, après N23.10', r(R_RETOUR, R_COMPTE, R_CONTRE)),
        ('Changé · « E-mail : alerte de sécurité, compte branché » → « E-mail : alerte de sécurité, compte connecté »', R_ALERTE),
        ('Changé · « Alerte de sécurité : un compte de paiement en ligne est branché. » → « Alerte de sécurité : un compte Stripe est '
         'connecté. »', R_ALERTE),
        ('Changé · « où le compte n’est pas encore branché » → « où le compte n’est pas encore connecté »', R_CONNEXION),
        ('Changé · textes des cartes de N23.1-compte-branche, -non-branche, -en-attente-de-verification et des fenêtres N23.8 : “branché” '
         'devient “connecté”, “Brancher le compte de la société” devient “Connecter votre compte Stripe”', R_CONNEXION),
        ('Ajout · les cartes des onze écrans nouveaux du lot W8 (N23.1-compte-debranche, N23.8-fenetre-double-authentification, '
         'N23.8-compte-de-la-societe-poste-reconnu, N23.11 ×4, N23.12-compte-d-un-etablissement, N23.13 ×2, '
         'EM23.3-email-alerte-de-securite-debranche), étiquette « Nouvel écran », chacune avec ses quatre images, dans la section '
         'de son numéro (N23.1, N23.8, EM23.3 ou une section nouvelle)', R_ZERO),
    ]}
W8.append({'page': G23['page'], 'compte': G23['compte'], 'facon': 'galerie', 'lot': 'W8',
           'changements': [{'texte': t, 'regles': rg} for t, rg in G23['changements']]})

# ---------------------------------------------------------------- régime micro (S067)
E31 = 'images-module-1d/images-module-03-E3.1-parametres-fiscaux-micro-entrepreneur.html'
W8.append(page('W8', E31, RL_SOC, 'part', [
    ('Changé · en-tête : « N. Lebrun Propriétaire · SAS Lebrun Mobile » → « R. Lemoine Propriétaire · EI Atelier Lemoine » et « LEBRUN '
     'MOBILE SIREN 004 459 954 » → « ATELIER LEMOINE SIREN 008 123 465 » ; avatars « RL » et « AT » ; menu de l’espace de la société de '
     'C11.6 (« Comptabilité », « Livre des recettes », « Registre des achats ») : le régime d’imposition des bénéfices ne se règle que '
     'pour une entreprise individuelle, jamais pour une SAS (QM218)', r(R_REGIME_IMPOSITION, R_DF_LEMOINE)),
    ('Changé · « Micro-entrepreneur Ouvre le livre des recettes et le registre des achats. Case datée, proposée à une entreprise '
     'individuelle. » → « Régime d’imposition des bénéfices » : la case devient un réglage daté, en ajout seul', R_REGIME_IMPOSITION),
    ('Ajout · dans le bloc « Régime d’imposition des bénéfices », l’historique daté : « Micro-BIC · depuis le 01/01/2025 · enregistré par '
     'R. Lemoine le 06/01/2025 » ; « Réel simplifié (BIC) · Plafond du micro dépassé · à partir du 01/01/2028 · enregistré par R. Lemoine '
     'le 03/12/2027 », pastille « À venir » ; le bouton « Ajouter un régime » (fenêtre N3.12) ; l’aide « Le régime micro ouvre le livre '
     'des recettes et le registre des achats. Un régime réel prend effet un 1er janvier. »',
     r(R_REGIME_IMPOSITION, R_REEL_DATE, R_REEL_AVANT)),
    ('Changé · « Janvier Février Mars Avril Mai Juin Juillet Août Septembre Octobre Novembre Décembre » → « Décembre » : le mois de fin '
     'd’exercice se montre sans choix', R_MICRO_EXERCICE),
    ('Changé · « Verrouillé depuis la première vente de l’un de vos établissements. » → « L’exercice d’une entreprise individuelle au '
     'régime micro est l’année civile. »', R_MICRO_EXERCICE),
], origine='images-module-03/E3.1-parametres-fiscaux-micro-entrepreneur.html'))
W8.append(nouveau('W8', 'images-module-03/N3.12-fenetre-regime-d-imposition-des-benefices.html', E31, RL_SOC,
                  'fenêtre « Ajouter un régime d’imposition des bénéfices » des paramètres fiscaux d’une entreprise individuelle',
                  'réel simplifié choisi', [
    ('Ajout · nouvel écran : la fenêtre ouverte par « Ajouter un régime » sur les paramètres fiscaux d’EI Atelier Lemoine (page à part '
     'E3.1, prise après son changement du lot W8) : les cinq régimes, la raison d’un régime réel, la date d’effet ; seuls le '
     'propriétaire et l’administrateur qui peut modifier les réglages fiscaux l’ouvrent ; à 390 px : la fenêtre prend tout l’écran',
     r(R_REGIME_IMPOSITION, R_REEL_DATE)),
    ('Ajout · choix « Réel simplifié (BIC) » coché ; raison « Plafond du micro dépassé » cochée, « Option pour le régime réel » ; « Prend '
     'effet le » 01/01/2028 ; l’aide « Un régime réel prend effet un 1er janvier, ou le jour du début d’activité ; il s’enregistre même '
     'passé, au 1er janvier de l’année en cours ou de la précédente. » ; boutons « Annuler » et « Enregistrer »',
     r(R_REGIME_IMPOSITION, R_REEL_DATE)),
], ['Ajouter un régime d’imposition des bénéfices', 'Micro-BIC', 'Micro-BNC', 'Réel simplifié (BIC)', 'Réel normal (BIC)',
    'Déclaration contrôlée (BNC)', 'Plafond du micro dépassé', 'Option pour le régime réel', 'Prend effet le', 'Enregistrer'],
    DF_W7 + ', « EI Atelier Lemoine »', telephone='la fenêtre prend tout l’écran'))
W8.append(nouveau('W8', 'images-module-11/N11.15-a-faire-plafond-du-micro.html', D23 + 'E23.9-a-faire-societe.html', RL_SOC,
                  '« À faire » de l’espace de la société d’EI Atelier Lemoine : alerte du plafond du régime micro, sans montant',
                  'deux années au-delà du plafond', [
    ('Ajout · nouvel écran : l’« À faire » de l’espace de la société d’EI Atelier Lemoine, lu par son propriétaire, le 03/12/2027 ; '
     'l’alerte ne dit aucun montant ; aucune entrée dans la cloche (QM219) ; à 390 px : une colonne', r(R_MICRO_ALERTES, R_MICRO_ALERTE2)),
    ('Changé · en-tête : S. Haddad, SAS Mobile Express → R. Lemoine, « Propriétaire · EI Atelier Lemoine », « ATELIER LEMOINE SIREN '
     '008 123 465 », menu de C11.6 ; dans le menu du compte, « Bonjour S. Haddad » → « Bonjour R. Lemoine » et « Propriétaire de '
     'MOBILE EXPRESS » → « Propriétaire de ATELIER LEMOINE », avec l’avatar « RL »', R_DF_LEMOINE),
    ('Retiré · les entrées de SAS Mobile Express de la page de départ (achats, comptes bancaires, données personnelles, violation, '
     'exercice 2016, sous-traitant, équipe, banque, paiement en ligne)', R_ZERO),
    ('Ajout · l’entrée « À faire » « Régime micro » de texte « 2026 et 2027 dépassent le plafond du régime micro : si l’année finit '
     'au-delà, le régime réel s’appliquera au 01/01/2028. », avec « Voir les réglages fiscaux », et dessous l’aide « PILIQI ne voit pas '
     'les ventes faites hors de PILIQI. L’année de début d’activité se ramène à l’année, sauf pour une entreprise saisonnière. La '
     'franchise en base de TVA a ses propres plafonds. »', r(R_MICRO_ALERTE2, R_MICRO_AIDE, R_MICRO_PLAFONDS)),
], ['2026 et 2027 dépassent le plafond du régime micro : si l’année finit au-delà, le régime réel s’appliquera au 01/01/2028.',
    'Voir les réglages fiscaux', 'PILIQI ne voit pas les ventes faites hors de PILIQI.', 'ATELIER LEMOINE'],
    DF_W7 + ', « EI Atelier Lemoine »'))
SPLIT = [
    ('Ajout · colonne « Vente ou service » après « Nature » : « Service » pour les réparations, le diagnostic et l’avoir de Mme Aubry, '
     '« Vente » pour les deux lignes « Ventes de moins de 76 € » (accessoires) ; sous la ligne du total de la période, « Dont ventes '
     '358,30 € » et « Dont services 677,00 € » : l’entreprise fait les deux', r(R_LIVRE_DISTINGUE, R_DF_LEMOINE)),
]
W8.append(page('W8', 'images-module-11/N11.13-livre-des-recettes.html', RL_SOC, 'claude', SPLIT + [
    ('Changé · « Le livre suit les recettes perçues et distingue les espèces ; un remboursement noté entre en négatif, à sa date. » → '
     '« Le livre suit les recettes perçues, distingue les espèces, les ventes et les services, et se totalise à la fin de chaque '
     'trimestre et de l’année ; un remboursement noté entre en négatif, à sa date. » (QM220)', r(R_LIVRE_DISTINGUE, R_LIVRE_REMB)),
]))
W8.append(page('W8', 'images-module-11/C11.6-micro-entrepreneur-livres-seulement.html', RL_SOC, 'claude', SPLIT + [
    ('Changé · « Clôture, comptes annuels et FEC Clôture, comptes annuels et FEC : attendent la décision de l’éditeur. » → « Ce que la loi '
     'ne demande pas au régime micro Au régime micro, la loi dispense votre entreprise de clôture, d’inventaire, de comptes annuels, de '
     'liasse et de FEC : PILIQI tient votre livre des recettes et votre registre des achats. » : la proposition a de cette page est la '
     'décision de l’éditeur du 19/12/2026 (S067)', r(R_MICRO, R_LIVRES)),
]))
W8.append(nouveau('W8', 'images-module-11/N11.1-tenue-sortie-du-micro.html', 'images-module-11/N11.1-tenue-hors-de-piliqi.html', RL_SOC,
                  'page de la comptabilité d’EI Atelier Lemoine, hors de la Complète, régime réel enregistré pour le 01/01/2028',
                  'réel à venir, hors de la Complète', [
    ('Ajout · nouvel écran : la tenue de l’exercice d’EI Atelier Lemoine, dans l’Essentielle, après l’enregistrement du réel simplifié '
     'au 01/01/2028 : le message de la règle et « Changer votre formule et vos options » ; chaque exercice est « Tenue hors de PILIQI », '
     'sans choix ; à 390 px : une colonne', r(R_REEL_AVANT, R_REEL_HORS, R_TENUE_HORS)),
    ('Changé · en-tête : S. Haddad, SAS Mobile Express → R. Lemoine, « Propriétaire · EI Atelier Lemoine », « ATELIER LEMOINE SIREN '
     '008 123 465 », menu de C11.6', R_DF_LEMOINE),
    ('Retiré · le bloc « Exercice 2027 » (tenue dans PILIQI), les deux boutons « Changer la tenue », « Depuis le 02/12/2027 Choisie par '
     'S. Haddad » et le bloc « Mois de l’exercice 2027 » : hors de la Complète, la tenue ne se choisit pas et rien ne se fige',
     r(R_TENUE_HORS, R_REEL_HORS)),
    ('Ajout · en haut, le bandeau « Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient '
     'dans la Complète. » avec le bouton « Changer votre formule et vos options » ; dans le bloc « Exercice 2028 », « Réel simplifié '
     '(BIC) à partir du 01/01/2028 » et la pastille « À venir » ; dessous, « Livre des recettes et registre des achats jusqu’au '
     '31/12/2027 » avec le lien « Livre des recettes »', r(R_REEL_HORS, R_REEL_AVANT, R_REEL_LIVRES)),
], ['Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient dans la Complète.',
    'Changer votre formule et vos options', 'Tenue hors de PILIQI', 'Réel simplifié (BIC) à partir du 01/01/2028', 'À venir',
    'Livre des recettes et registre des achats jusqu’au 31/12/2027'], DF_W7 + ', « EI Atelier Lemoine »'))
W8.append(nouveau('W8', 'images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html',
                  'images-module-11/N11.14-bilan-d-ouverture-apercu.html', RL_SOC_COMPLETE,
                  'bilan d’ouverture du premier exercice au réel d’EI Atelier Lemoine (01/01/2028), en brouillon proposé par PILIQI',
                  'brouillon avant la date d’effet', [
    ('Ajout · nouvel écran : le bilan d’ouverture qu’une entreprise individuelle qui quitte le régime micro a toujours, proposé par PILIQI '
     'en brouillon dès l’enregistrement du réel, qui ne se valide qu’à partir du 01/01/2028 ; état illustratif dans la Complète (QM217) ; '
     'à 390 px : le tableau défile dans son cadre', r(R_REEL_AVANT, R_BILAN, R_BILAN_MICRO)),
    ('Changé · en-tête : S. Haddad, SAS Mobile Express → R. Lemoine, « Propriétaire · EI Atelier Lemoine », « ATELIER LEMOINE SIREN '
     '008 123 465 »', R_DF_LEMOINE),
    ('Retiré · le fichier FEC importé, l’aperçu de ses vingt-quatre lignes et le résultat de l’exercice précédent en 120 : rien ne '
     's’importe, PILIQI propose ce qu’il sait', R_BILAN_MICRO),
    ('Ajout · titre « Bilan d’ouverture du 01/01/2028 », pastille « Brouillon », « Proposé par PILIQI au 03/12/2027, mis à jour jusqu’au '
     'soir du 31/12/2027 » ; lignes : 411 Boulangerie Fournier 252,00 € au débit ; 37 Stock de marchandises 1 240,00 € ; 530 Caisse '
     '312,40 € ; 512 Banque 8 415,20 € ; 2183 Matériel informatique 1 200,00 € (mis en service le 01/01/2026, 5 ans) ; 28183 '
     'Amortissements reconstitués 480,00 € au crédit ; 401 Grossiste Accessoires Pro 386,50 € au crédit ; 44551 TVA à décaisser '
     '524,10 € au crédit (saisie) ; 108 Compte de l’exploitant 10 029,00 € au crédit (écart) ; totaux 11 419,60 € et 11 419,60 € ; '
     '« Valider le bilan d’ouverture » fermé, avec « Se valide à partir du 01/01/2028 »', r(R_BILAN_MICRO, R_REEL_AVANT)),
], ['Bilan d’ouverture du 01/01/2028', 'Brouillon', 'Proposé par PILIQI au 03/12/2027, mis à jour jusqu’au soir du 31/12/2027',
    'Se valide à partir du 01/01/2028', 'Compte de l’exploitant', '10 029,00 €', '11 419,60 €'], DF_W7 + ', « EI Atelier Lemoine »',
    telephone='le tableau défile dans son cadre'))
W8.append(nouveau('W8', 'images-module-11/N11.16-livre-journal-des-recettes-et-des-depenses.html', 'images-module-11/N11.4-grand-livre.html',
                  AM_SOC, 'livre-journal des recettes et des dépenses de novembre 2027 d’un BNC à la déclaration contrôlée, édité depuis '
                  'les écritures validées', 'rempli', [
    ('Ajout · nouvel écran : le livre-journal des recettes et des dépenses d’EI Studio Marchal (déclaration contrôlée depuis le '
     '01/01/2027, exercice tenu dans PILIQI), du 01/11/2027 au 30/11/2027 ; une édition, jamais une écriture ; à 390 px : le tableau '
     'défile dans son cadre', R_BNC),
    ('Changé · en-tête : S. Haddad, SAS Mobile Express → A. Marchal, « Propriétaire · EI Studio Marchal », « STUDIO MARCHAL SIREN 009 245 '
     '630 »', R_ZERO),
    ('Retiré · le grand livre du compte 411 de la page de départ (solde d’ouverture, lignes, lettres)', R_BNC),
    ('Ajout · colonnes Date, Client ou fournisseur, Nature, Forme du versement, Recettes, Dépenses ; lignes : 03/11/2027 Éditions du '
     'Phare, maquette d’une couverture, virement, 1 200,00 € ; 08/11/2027 Imprimerie Lenoir, épreuves couleur, carte, 86,40 € en '
     'dépense ; 15/11/2027 Mme Caradec, création d’un logo, chèque, 450,00 € ; 20/11/2027 « Recettes en espèces de moins de 76 € du '
     'jour », 3 recettes, espèces, 120,00 € ; 28/11/2027 Adobe Systems, abonnement au logiciel, prélèvement, 71,99 € en dépense ; totaux '
     '1 770,00 € et 158,39 € ; « Télécharger (PDF) », « Télécharger (tableur) »', R_BNC),
], ['Livre-journal des recettes et des dépenses', 'Éditions du Phare', 'Recettes en espèces de moins de 76 € du jour', '1 770,00 €',
    '158,39 €', 'Édition tirée des écritures validées : ce n’est pas une écriture.'], DF_W7 + ', « EI Studio Marchal »',
    telephone='le tableau défile dans son cadre'))
W8.append(nouveau('W8', 'images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements.html',
                  'images-module-11/N11.8-immobilisations.html', AM_SOC,
                  'registre des immobilisations et des amortissements 2027 d’un BNC à la déclaration contrôlée, tiré des fiches',
                  'rempli', [
    ('Ajout · nouvel écran : le registre des immobilisations et des amortissements d’EI Studio Marchal pour 2027, tiré des fiches '
     'd’immobilisation ; une édition, jamais une écriture ; à 390 px : le tableau défile dans son cadre', R_BNC),
    ('Changé · en-tête : S. Haddad, SAS Mobile Express → A. Marchal, « Propriétaire · EI Studio Marchal », « STUDIO MARCHAL SIREN 009 245 '
     '630 »', R_ZERO),
    ('Retiré · la liste des immobilisations de SAS Mobile Express de la page de départ et ses boutons d’ajout', R_BNC),
    ('Ajout · lignes : Ordinateur iMac 24 pouces, mis en service le 01/01/2027, 1 899,00 €, linéaire sur 3 ans, dotation 2027 633,00 €, '
     'cumul 633,00 €, valeur nette 1 266,00 € ; Tablette graphique, mise en service le 01/07/2026, 600,00 €, linéaire sur 3 ans, '
     'dotation 2027 200,00 €, cumul 300,00 € dont 100,00 € reconstitués avant le 01/01/2027, valeur nette 300,00 € ; totaux 2 499,00 €, '
     '833,00 €, 933,00 € et 1 566,00 € ; « Télécharger (PDF) », « Télécharger (tableur) »', r(R_BNC, R_BILAN_MICRO)),
], ['Registre des immobilisations et des amortissements', 'Ordinateur iMac 24 pouces', 'Tablette graphique', '2 499,00 €',
    '833,00 €', '1 566,00 €'], DF_W7 + ', « EI Studio Marchal »', telephone='le tableau défile dans son cadre'))
W8.append({'page': 'images-module-03/index.html', 'compte': 'galerie de la partie 03', 'facon': 'galerie', 'lot': 'W8',
           'changements': [{'texte': t, 'regles': rg} for t, rg in [
               ('Changé · « 99 écrans, chacun en mode clair et sombre, à 1 280 px et à 390 px (396 images » → « 100 écrans, chacun en '
                'mode clair et sombre, à 1 280 px et à 390 px (400 images »', R_ZERO),
               ('Changé · « 51 écrans nouveaux, 32 ajouts » → « 52 écrans nouveaux, 32 ajouts »', R_ZERO),
               ('Changé · « N3.1 à N3.11 » → « N3.1 à N3.12 » (chapeau des écrans nouveaux)', R_ZERO),
               ('Ajout · la section « N3.12 · Régime d’imposition des bénéfices — La fenêtre “Ajouter un régime” d’une entreprise '
                'individuelle : régime, raison d’un régime réel, date d’effet. », après N3.11, et son lien du sommaire',
                R_REGIME_IMPOSITION),
               ('Ajout · à la fin de la description de la carte E3.1-parametres-fiscaux-micro-entrepreneur, la phrase « Corrigée à part '
                'dans images-module-1d (lot W8) : la case devient le réglage daté “Régime d’imposition des bénéfices” d’une entreprise '
                'individuelle. »', r(R_REGIME_IMPOSITION, R_MICRO)),
               ('Ajout · la carte de N3.12-fenetre-regime-d-imposition-des-benefices, étiquette « Nouvel écran », titre « Paramètres '
                'fiscaux · régime d’imposition des bénéfices », avec ses quatre images', R_REGIME_IMPOSITION),
           ]]})
W8.append({'page': 'images-module-11/index.html', 'compte': 'galerie de la partie 11', 'facon': 'galerie', 'lot': 'W8',
           'changements': [{'texte': t, 'regles': rg} for t, rg in [
               ('Changé · « 119 écrans, chacun en mode clair et sombre, à 1 280 px et à 390 px (476 images » → « 124 écrans, chacun en '
                'mode clair et sombre, à 1 280 px et à 390 px (496 images »', R_ZERO),
               ('Changé · « 92 pages d’écrans nouveaux » → « 98 pages d’écrans nouveaux » (cinq écrans nouveaux, et C11.6, tranchée, '
                'qui rejoint les écrans nouveaux comme C11.1)', R_ZERO),
               ('Changé · « 2 pages de contradiction » → « 1 page de contradiction »', R_ZERO),
               ('Changé · « N11.1 à N11.14 » → « N11.1 à N11.17 » (chapeau des écrans nouveaux)', R_ZERO),
               ('Changé · « C11.1 est dessinée avec la décision de l’éditeur du 12/12/2026. » → « C11.1 est dessinée avec la décision '
                'de l’éditeur du 12/12/2026, C11.6 avec celle du 19/12/2026 (S067). »', R_MICRO),
               ('Changé · « (C11.5 et C11.6). C11.1 et C11.3 sont tranchées et figurent plus haut. » → « (C11.5). C11.1, C11.3 et '
                'C11.6 sont tranchées et figurent plus haut. »', R_MICRO),
               ('Changé · la section C11.6 et sa carte passent du groupe « Contradictions » au groupe « Écrans nouveaux », après la '
                'section N11.13, étiquette de la ligne de sa carte « Contradiction » → « Nouveau » ; son lien du sommaire suit, après N11.13', R_MICRO),
               ('Changé · « Proposition a de C11.6 (décision D10) : ni clôture, ni comptes annuels, ni liasse, ni FEC ; la règle '
                'installée les met en attente de l’éditeur. » → « Décision de l’éditeur du 19/12/2026 (S067) : au régime micro, ni '
                'clôture, ni inventaire, ni comptes annuels, ni liasse, ni FEC. »', R_MICRO),
               ('Changé · « Clôture, comptes annuels et FEC : attendent la décision de l’éditeur » → « Ce que la loi ne demande pas au '
                'régime micro » (description de la carte de C11.6)', R_MICRO),
               ('Changé · « Les livres d’un micro-entrepreneur, par période, avec les remboursements en négatif. » → « Les livres d’un '
                'micro-entrepreneur, par période, avec les remboursements en négatif, les ventes et les services. »',
                R_LIVRE_DISTINGUE),
               ('Changé · « la lecture seule, la société suspendue. » → « la lecture seule, la société suspendue, la sortie du '
                'micro. » (titre de la section N11.1)', R_REEL_HORS),
               ('Changé · « la validation en écriture d’à-nouveaux. » → « la validation en écriture d’à-nouveaux, le bilan '
                'd’ouverture proposé après le micro. » (titre de la section N11.14)', R_BILAN_MICRO),
               ('Ajout · les sections « N11.15 · Plafond du micro — L’alerte de l’“À faire”, sans montant. », « N11.16 · '
                'Livre-journal des recettes et des dépenses — L’édition d’un BNC à la déclaration contrôlée. » et « N11.17 · Registre '
                'des immobilisations et des amortissements — L’édition d’un BNC à la déclaration contrôlée. », après N11.14, et '
                'leurs liens du sommaire', r(R_MICRO_ALERTES, R_BNC)),
               ('Ajout · les cartes de N11.15-a-faire-plafond-du-micro, N11.1-tenue-sortie-du-micro, '
                'N11.14-bilan-d-ouverture-apres-le-micro, N11.16-livre-journal-des-recettes-et-des-depenses et '
                'N11.17-registre-des-immobilisations-et-des-amortissements, étiquette « Nouveau », avec leurs quatre images, chacune '
                'dans la section de son numéro',
                r(R_MICRO_ALERTES, R_REEL_HORS, R_BILAN_MICRO, R_BNC)),
           ]]})

TITRES = {
    'W7': 'Stripe Connect : écrans existants du paiement en ligne (partie 23, journaux d’audit des parties 23, 24 et 26)',
    'W8': 'Stripe Connect : écrans nouveaux (partie 23) ; régime micro et sortie du micro (parties 3 et 11)',
}
