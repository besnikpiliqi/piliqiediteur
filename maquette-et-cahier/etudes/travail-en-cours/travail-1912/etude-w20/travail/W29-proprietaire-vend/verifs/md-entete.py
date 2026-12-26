# Écrit proposition.md depuis proposition.json et les parties rédigées ci-dessous.
import json
from pathlib import Path

DOSSIER = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend")
entrees = json.loads((DOSSIER / "proposition.json").read_text(encoding="utf-8"))

remplacees = [e for e in entrees if e["ligne"] != "fin"]
ajoutees = [e for e in entrees if e["ligne"] == "fin"]

