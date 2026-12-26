import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "organisation-du-travail.md"
ops = {}
ops[17] = ("repl", ["- Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne bloque rien et ne se répare que par "
    "la version corrective du paquet qui corrige la faille, appliquée dans un commit à part dès qu'elle existe (`outillage.md`, "
    "« Paquets ») : le compte rendu le signale en une ligne " + mention(["S256"], editeur=True) + "."],
    ["S256"], "« ne se répare pas » sans exception")
construire(NOM, ops, None, [
    "l. 30 (« faut-il une API ? », dans les treize questions) n'est visée par aucun élément ; laissée telle quelle, signalée dans le compte rendu."])
