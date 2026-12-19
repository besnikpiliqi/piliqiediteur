import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "demonstration.md"
A = lire(NOM)
L = lambda n: A[n - 1]
ops = {}
ops[22] = ("repl", [add_mention(sub(L(22), [(
    "notée dans le plan de construction,", "notée dans la note de reprise et dans le compte rendu de chaque mise en production,")]),
    mention(["S272"]))], ["S272"], "« notée dans le plan de construction », qui n'est plus tenu à jour")
construire(NOM, ops)
