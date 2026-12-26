import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('societe-et-etablissements.md')

# l. 20 : société révoquée comprise (S181)
t = f.l(20)
t = sub(t, "  - Une société suspendue ou résiliée met tous ses établissements", "  - Une société suspendue, résiliée ou révoquée met tous ses établissements")
t = addm(t, S('S181'))
f.rep(20, t, ['S181'], "", debut="  - Une société suspendue ou résiliée met tous ses établissements")

# l. 28 : SIRET repris par la nouvelle société du même SIREN (S094, question à l'éditeur)
t = f.l(28)
t = sub(t, "ou d'un établissement dont le territoire a été mal lu au répertoire ; le refus",
        "ou d'un établissement dont le territoire a été mal lu au répertoire, et sauf à un établissement de la société qui inscrit de nouveau le même SIREN après l'effacement ou la révocation de la première (voir « Inscription et vérification de la société », « Vérification de la société ») ; le refus")
t = addm(t, S('S094', editeur=True))
f.rep(28, t, ['S094'], "", debut="  - Une société et un établissement ne se suppriment jamais.")

# après l. 92 (fin de « Identité et réglages communs ») : territoire du siège (S135) et nom de la société retapé (S179)
f.check(92, "    - Chaque changement d'un réglage qui touche la conformité")
f.check(93, "  - Établissements :")
f.ins(92, "    - Territoire du siège : il se lit au répertoire Sirene, au code de la commune de l'établissement siège, comme celui d'un établissement (voir `inscription-et-verification.md`, « Il se lit au code de la commune »), à l'inscription puis à chaque revérification, et se garde daté sur la société ; un transfert du siège vers un autre territoire prend effet à la date que donne le répertoire et s'inscrit au journal d'audit ; les lignes de la société d'une facture de PILIQI prennent le territoire du siège en vigueur le dernier jour de la période facturée, et leurs jours se comptent au calendrier de ce territoire " + S('S135') + ".", ['S135'])
f.ins(92, "    - Partout où le nom de la société est retapé, il se compare au nom tel qu'il est écrit, majuscules et accents compris, seuls les espaces de tête et de fin étant ôtés " + S('S179') + ".", ['S179'])

f.build()
