# Génère proposition.json (W29) depuis le texte réel des fichiers : chaque « avant » est la ligne lue,
# chaque « apres » la ligne entière, bâtie par des remplacements qui doivent tomber une seule fois,
# ou donnée entière. Contrôle ensuite le résultat sur une copie en mémoire.
import json
import sys
from pathlib import Path

DEPOT = Path("/home/user/piliqiediteur")
SORTIE = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/proposition.json")

R = ".claude/rules/"

# (fichier, ligne, remplacements [(ancien, nouveau)] ou None, ligne entière ou None, raison)
