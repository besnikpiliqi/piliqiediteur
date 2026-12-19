import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('tableau-de-bord.md')

# l. 29 : comparaisons de l'année et du chiffre clé du mois en cours (S262)
t = f.l(29)
assert t.endswith(" (le 31 devenant le dernier jour d'un mois plus court) ;")
t = t[:-2] + " ; l'année se compare à l'année précédente arrêtée au même jour, le 29/02 devenant le 28/02 ; le chiffre clé du mois en cours (ci-dessous, « Graphiques du tableau de bord ») se compare au même mois de l'année précédente arrêté au même jour, de même ;"
f.rep(29, addm(t, S('S262')), ['S262'], "", debut="    - le chiffre d'affaires, ou « Mes ventes », de la semaine")

# l. 58 : API refusée (S250)
f.dele(58, ['S250'], "les entrées de l'« À faire » sur les jetons de l'API qui expirent et les adresses de webhook désactivées (API refusée par l'éditeur le 15/12/2026)", debut="  - Si l'API est acceptée")

# l. 59 : paiement par un lien avec Stripe accepté (S251)
f.rep(59, "  - L'« À faire » reçoit aussi les entrées du paiement d'une facture par un lien Stripe : contestation, trop-perçu, remboursement à noter, compte à reconnecter ou en erreur, versements à affecter, chacune pour qui « Intégrations et paiement en ligne » la nomme, dans l'établissement ou dans l'espace de la société (décision de Claude du 13/12/2026) " + S('S251') + ".",
      ['S251'], "la condition « Si le paiement en ligne est accepté » (Stripe accepté par l'éditeur le 15/12/2026)", debut="  - Si le paiement en ligne est accepté")

# l. 80 : marge brute au coût de sortie gardé (S242)
t = sub(f.l(80), "marge brute des articles suivis au coût moyen rejoué du grand livre",
        "marge brute des articles suivis au coût de sortie que chaque mouvement du grand livre a gardé (lu dans `totaux_ventes_jour`)")
f.rep(80, addm(t, S('S242')), ['S242'], "le coût moyen rejoué du grand livre", debut="  - Puis les cartes, deux colonnes")

# l. 85 : qui coche la case des graphiques (S274 ; seul le propriétaire la coche, comptes-et-equipe.md, « seul le propriétaire la coche »)
t = sub(f.l(85), "à l'administrateur et au responsable à qui il coche la case,",
        "à l'administrateur et au responsable à qui le propriétaire coche « Tableau de bord : voir les graphiques » (voir « Comptes et équipe »),")
f.rep(85, addm(t, S('S274')), ['S274'], "", debut="  - Les graphiques se montrent au propriétaire")

# après l. 89 : rapports exportables (S260)
f.ins(89, "  - Rapports exportables : « Voir les chiffres » de chaque graphique s'exporte en CSV et en XLSX, avec les mêmes colonnes, la même période et les mêmes établissements, pour qui voit le graphique, sans appel au serveur pour la mise en forme (les totaux sont déjà dans la page), chaque export inscrit au journal d'audit ; aucun autre rapport ni aucun rapport construit à la demande " + S('S260') + ".", ['S260'])

f.build()
