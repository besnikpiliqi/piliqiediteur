import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('donnees-personnelles.md')

# l. 21 : calendrier de l'échéance (S163, G3-105)
t = f.l(21)
t = sub(t, "(reçue le 31/01/2027 : le 28/02/2027 ; reçue le 31/01/2028 : le 29/02/2028), en jours civils de la société ;",
        "(reçue le 31/01/2027 : le 28/02/2027 ; reçue le 31/01/2028 : le 29/02/2028), au calendrier du territoire du siège de la société (voir « Société et établissements », « Territoire du siège ») ;")
t = addm(t, S('S163'))
f.rep(21, t, ['S163'], "« en jours civils de la société », qui ne nommait aucun calendrier", debut="  - L'échéance est la réception plus un mois")

# l. 39 : Stripe, destinataire choisi par la société (S251)
f.rep(39, "  - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; la politique de confidentialité le dit (voir « Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28) (décision de Claude du 13/12/2026) " + S('S251') + ".",
      ['S251'], "la condition « Si le paiement en ligne est accepté »", debut="  - Si le paiement en ligne est accepté")

# l. 42 : API (S250)
f.dele(42, ['S250'], "jetons de l'API et adresses de webhook dans l'avis d'une violation (API refusée par l'éditeur le 15/12/2026)", debut="  - Si l'API est acceptée")

# l. 43 : comptes Stripe à reconnecter (S251)
f.rep(43, "  - L'avis dit aussi les comptes Stripe de la société passés « à reconnecter » par la procédure, dont le propriétaire change les secrets (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) " + S('S251') + ".",
      ['S251'], "la condition « Si le paiement en ligne est accepté »", debut="  - Si le paiement en ligne est accepté")

# l. 46 : pièces d'identité gardées (S099)
t = f.l(46)
t = sub(t, "hors les pièces de la vérification de la société, effacées à la décision de l'éditeur (voir « Inscription et vérification de la société ») ;",
        "hors les pièces de la vérification de la société, effacées à la décision de l'éditeur (voir « Inscription et vérification de la société »), et celles d'une demande de récupération ou de transfert forcé, effacées à leur terme (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Pièces d'une demande de récupération ») ;")
t = addm(t, S('S099'))
f.rep(46, t, ['S099'], "", debut="  - PILIQI ne garde aucune copie d'une pièce d'identité")

# après l. 51 (fin de « Départ ») : comptes d'une société effacée et clés croisées (S200)
f.check(51, "  - « Effacer maintenant » attend la fin de la réception des factures")
f.ins(51, "  - Un compte ne se supprime jamais : à l'effacement de sa société, il se vide comme elle (nom remplacé par « Compte effacé »), sa ligne restant pour les clés des autres sociétés ; chaque ligne qui cite un compte d'une autre société garde aussi le nom et la qualité de son auteur, écrits au moment du geste, qui sont ceux qu'elle montre ; les clés entre deux sociétés refusent toute suppression (`ON DELETE RESTRICT`) " + S('S200') + ".", ['S200'])

f.build()
