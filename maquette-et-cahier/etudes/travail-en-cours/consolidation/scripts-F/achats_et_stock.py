import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-F')
from moteur import construire, ecrire, ecrire_journal, lire

F = 'achats-et-stock.md'
D = 'décision de Claude, option recommandée, 19/12/2026'
old = lire(F)

l79 = old[78]
p_old = "(entrée d'achat : TVA déductible de sa ligne ; inventaire d'ouverture : son taux de TVA déduite à l'achat ; entrée d'un transfert : celle de son bon ; objet sur la marge ou entré par le livre de police : rien ; une sortie la garde)"
p_new = "(entrée d'achat : TVA déductible de sa ligne ; inventaire d'ouverture : son taux de TVA déduite à l'achat ; objet sur la marge ou entré par le livre de police : rien ; une sortie la garde)"
assert l79.count(p_old) == 1
fin79 = "fait son écriture (voir « Comptabilité de la société ») ;"
assert l79.endswith(fin79)
new79 = l79.replace(p_old, p_new)[:-2] + " (" + D + ", S003) ;"

l75 = old[74]
assert l75.startswith("    - une fiche de stock est de comptage, de casse ou de transfert (voir « Transfert entre établissements de la société ») ; ")
assert l75.endswith("un article fabriqué n'entre dans aucune fiche ;")
new75 = l75.replace("de comptage, de casse ou de transfert (voir « Transfert entre établissements de la société ») ;", "de comptage ou de casse ;")[:-2] + " (" + D + ", S003) ;"

disp_transfert = "le transfert entre établissements (fiche de transfert en sortie et en entrée, son bon, sa TVA déduite), que societe-et-etablissements.md (« aucun transfert de marchandises entre établissements ») exclut"

rep = {
    25: ("  - Une facture d'achat ou un avoir fournisseur saisi à la main porte la pièce du fournisseur (PDF ou photo), jointe à la saisie, conservée comme un document et jamais retirée après la validation, et la date de la facture du fournisseur ; sans elle, il se valide mais reste marqué « pièce du fournisseur manquante » dans « À faire » jusqu'à ce qu'elle soit jointe. Un achat reçu par la plateforme agréée n'en exige pas (" + D + ", S250).",
         ['S250'], "l'achat reçu par l'API (API refusée par l'éditeur le 15/12/2026)"),
    46: ("    - PILIQI refuse, quel que soit l'écran, un achat ou un inventaire qui porte deux lignes du même produit (" + D + ", S250) ;",
         ['S250'], "« ou l'API »"),
    47: ("    - deux lignes du même produit d'une facture reçue, au même taux de TVA, se réunissent d'office en une, à la quantité totale et au prix moyen, comme deux prix d'un même produit (ci-dessus, « le même produit à deux prix »), l'écran le disant (« 2 lignes du fournisseur réunies ») ; deux lignes du même produit à deux taux passent en saisie manuelle (" + D + ", S013).",
         ['S013'], "« à trancher au lot de cette étape »"),
    48: ("  - Un avoir fournisseur se crée à la main, depuis le menu « Avoirs fournisseur » ou depuis la fiche d'une facture d'achat (les avoirs reçus par la plateforme agréée y viendront aussi) (" + D + ", S250) :",
         ['S250'], "« ou par l'API »"),
    62: ("    - S'ajoute aux documents de la liste ci-dessus, et la base l'accepte de même : la fiche de comptage ou de casse validée de l'établissement, un mouvement par ligne qui a un écart ou une quantité, au nom de qui la valide (voir « Comptage, casse et don ») (décision de Claude du 13/12/2026) (" + D + ", S003).",
         ['S003'], "la fiche de transfert et sa mention « transfert : décision de Claude, option recommandée, 13/12/2026 »"),
    70: ("      - L'inventaire qui régularise une quantité négative est une fiche de comptage validée (décision de Claude du 13/12/2026) (" + D + ", S003).",
         ['S003'], "l'entrée d'un transfert qui régularise une quantité négative, et sa mention"),
    75: (new75, ['S003'], "la fiche de transfert et le renvoi à « Transfert entre établissements de la société »"),
    79: (new79, ['S003'], "« entrée d'un transfert : celle de son bon »"),
    119: ("- Transfert entre établissements (Q19.2 bis, décision de Claude, option recommandée, 14/12/2026) : aucun transfert de marchandises entre établissements (`societe-et-etablissements.md`, « aucun transfert de marchandises entre établissements », venue des décisions de l'éditeur du 09/10/2026) ; les écrans du transfert se retirent de la maquette (" + D + ", S003).",
          ['S003', 'citation'],
          "la liste des lignes neutralisées (« Transfert entre établissements de la société » et ses lignes, fiche de transfert, entrée d'un transfert, ligne du transfert de l'isolation du stock avancé, transfert de developpement.md, caisse-et-clotures.md, emails-audit-fichiers.md), devenue sans objet puisque ces lignes sont supprimées ou réécrites ici et par leurs agents ; « Tant que l'éditeur ne choisit pas le transfert » et « prime sur Q19.2 a » ; la référence cassée « paiements-et-avoirs.md l. 104 » (G1-30) ; la citation « societe-et-etablissements.md l. 96 », devenue une ancre. Non écrite : la seconde moitié proposée par S003 (« un établissement qui reçoit des marchandises d'un autre les enregistre par une facture d'achat ou son inventaire d'ouverture »), contraire à catalogue.md (« Le SIREN de la société elle-même est refusé sur une fiche de client ou de fournisseur »)."),
}

sup = {
    89: (['S003'], disp_transfert + " : « Transfert entre établissements de la société », deux documents sans lien en base"),
    90: (['S003'], disp_transfert + " : la fiche de transfert en sortie, son bon et sa confirmation du même territoire"),
    91: (['S003'], disp_transfert + " : l'entrée d'un transfert, au coût et à la TVA déduite recopiés du bon"),
    99: (['S003'], disp_transfert + " : la ligne du transfert de l'isolation du stock avancé (la ligne « Isolation du stock avancé » reste)"),
}

old, new, anciennes, nouvelles = construire(F, rep=rep, sup=sup)
ecrire(F, new)
ecrire_journal(F, anciennes, nouvelles)
print('ok', F, len(old), '->', len(new))
