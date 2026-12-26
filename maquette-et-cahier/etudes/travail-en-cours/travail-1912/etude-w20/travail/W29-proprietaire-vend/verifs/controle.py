# Contrôle indépendant de proposition.json et proposition.md contre le dépôt.
import json, re
from pathlib import Path
DEPOT = Path("/home/user/piliqiediteur")
D = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend")
e = json.loads((D / "proposition.json").read_text(encoding="utf-8"))
md = (D / "proposition.md").read_text(encoding="utf-8")
err = []
fichiers = {}
for x in e:
    f = x["fichier"]
    if f not in fichiers:
        fichiers[f] = (DEPOT / f).read_text(encoding="utf-8").split("\n")
    L = fichiers[f]
    if x["ligne"] != "fin":
        if L[x["ligne"] - 1] != x["avant"]:
            err.append(f"avant différent {f}:{x['ligne']}")
    if x["apres"].strip() not in md:
        err.append(f"après absent du md {f}:{x['ligne']}")
    if x["ligne"] != "fin" and x["avant"].strip() not in md:
        err.append(f"avant absent du md {f}:{x['ligne']}")
    a = x["apres"]
    if "  " in a.strip() or a != a.rstrip():
        err.append(f"espace double ou de fin {f}:{x['ligne']}")
    if "désormais" in a.lower() or "@" in a:
        err.append(f"mot interdit {f}:{x['ligne']}")
    n_av = x["avant"].count("option recommandée")
    n_ap = a.count("option recommandée")
    print(f"{f}:{x['ligne']} option recommandée {n_av} -> {n_ap} ; décision de Claude {x['avant'].count('décision de Claude')} -> {a.count('décision de Claude')}")
# tailles
for f, L in fichiers.items():
    L = list(L)
    fins = [x["apres"] for x in e if x["fichier"] == f and x["ligne"] == "fin"]
    for x in e:
        if x["fichier"] == f and x["ligne"] != "fin":
            L[x["ligne"] - 1] = x["apres"]
    if fins:
        L = L[:-1] + fins + [""] if L[-1] == "" else L + fins
    t = "\n".join(L)
    print(f, len(t), "octets", len(t.encode("utf-8")))
    if f.startswith(".claude/rules/") and len(t) >= 40000:
        err.append(f"taille {f}")
for q in range(1, 11):
    if f"**QW29-{q} ·" not in md:
        err.append(f"question QW29-{q} absente")
print("ERREURS" if err else "AUCUNE ERREUR", err)
