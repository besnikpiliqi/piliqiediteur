import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('activites-et-limites.md')

# après l. 19 : ce qui empêche de décocher une case (S149)
f.check(19, "  - Elles se cochent à la création de l'établissement")
f.ins(19, [
    "    - Une case ne se décoche plus dès que l'établissement a, brouillons compris " + S('S149') + " :",
    "      - pour « Revente d'articles » : un produit suivi en stock, une facture d'achat, un avoir fournisseur ou un inventaire d'ouverture ;",
    "      - pour « Objets d'occasion » : un livre de police ouvert ou une ligne du livre ;",
    "      - pour « Restauration » : une ligne de vente « Sur place » ou « À emporter » ;",
    "      - pour « Hébergement » : un séjour ou un état de la taxe de séjour ;",
    "      - pour « Chantiers » : un chantier ;",
    "      - pour « Location » : un contrat de location ou un dépôt de garantie.",
], ['S149'])

# l. 27 : ce qu'a tout établissement, avec ce qui dépend de la formule (S130 ; reprend abonnements-formules.md, « Dans ce qu'a tout établissement », « L'Essentielle ajoute les devis en ligne » et « La Complète ajoute »)
f.rep(27, [
    "  - Ce qu'a tout établissement, sans case (charges : décision de l'éditeur du 16/12/2026 ; devis en ligne : décision de l'éditeur du 17/12/2026 ; paiement par un lien : décision de l'éditeur du 18/12/2026) " + S('S130') + " :",
    "    - services ; articles fabriqués ou préparés par l'entreprise, sans stock suivi (voir « Clients, produits, fournisseurs ») ;",
    "    - devis (dans la Simple, émis par « Émettre » seulement ; « Envoyer par e-mail » et le lien du devis dans l'Essentielle et au-dessus), acomptes, factures, avoirs, paiements, relances ;",
    "    - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ;",
    "    - lignes exonérées avec leur motif, si la société en a déclaré ;",
    "    - ventes hors de France, celles qui portent sur des biens dès qu'il vend des articles, achetés ou fabriqués ;",
    "    - facture électronique et e-reporting ;",
    "    - équipe, postes reconnus, téléchargements, archivage dix ans ;",
    "    - charges dans l'Étendue et la Complète seulement ; paiement d'une facture par un lien avec Stripe dans la Complète seulement (voir « Abonnements · formules »).",
], ['S130'], "les charges dans tout établissement, quelle que soit la formule", debut="  - Ce qu'a tout établissement, sans case :")

f.build()
