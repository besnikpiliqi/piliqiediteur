import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('comptes-et-equipe.md')

# l. 53 : API (S250)
f.dele(53, ['S250'], "le responsable qui demande un jeton de l'API ou une adresse de webhook (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# après l. 78 : passages de rôle permis (S148)
f.check(78, "    - Un vendeur devient responsable de son établissement ou administrateur")
f.ins(78, [
    "    - Passages permis, et rien d'autre, la base refusant tout autre changement " + S('S148') + " :",
    "      - par le propriétaire :",
    "        - vendeur ou observateur vers l'autre rôle, vers responsable de son établissement ou vers administrateur ;",
    "        - responsable vers vendeur ou observateur de son établissement, ou vers administrateur ;",
    "        - administrateur vers responsable, vendeur ou observateur de l'établissement de son identifiant ;",
    "      - par un responsable : vendeur vers observateur, et l'inverse, dans son établissement ;",
    "      - par un administrateur autorisé à nommer les responsables : vendeur ou observateur d'un établissement de sa portée vers responsable.",
], ['S148'])

# l. 81 : API (S250)
f.dele(81, ['S250'], "révocation des jetons de l'API et désactivation des adresses de webhook à la suspension et au retrait d'un compte (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# l. 94 : compte Stripe (S251, S252)
f.rep(94, "    - Lui sont aussi réservés, avec la double authentification, le branchement, la reconnexion et la coupure du compte Stripe de la société et de celui d'un établissement, dans « Intégrations » de l'espace de la société, et le changement du secret de leurs notifications : ni un administrateur ni un responsable ne les font ; les liens de paiement se créent et se retirent par les comptes autorisés à encaisser dans l'établissement (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée, 13/12/2026) " + S('S251', 'S252') + ".",
      ['S251', 'S252'], "la condition « Si le paiement en ligne est accepté » ; le compte de paiement en ligne propre à chaque établissement", debut="    - Si le paiement en ligne est accepté")

# l. 96 : gestes de l'abonnement réservés au propriétaire (S131, cible que la synthèse avait oubliée, G3-45)
t = f.l(96)
t = sub(t, "régler une facture de PILIQI due, résilier l'abonnement,",
        "régler une facture de PILIQI due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier l'abonnement,")
t = addm(t, S('S131'))
f.rep(96, t, ['S131'], "", debut="    - Lui sont aussi réservés, avec la double authentification, jamais depuis un poste reconnu : ajouter, changer ou retirer le moyen de paiement")

# l. 104 : attestations (S175)
f.dele(104, ['S175'], "la signature des attestations dans l'application, réservée au propriétaire qui a saisi le code du courrier : aucune attestation de la société n'existe dans les règles", debut="  - Attestations : signer les attestations")

f.build()
