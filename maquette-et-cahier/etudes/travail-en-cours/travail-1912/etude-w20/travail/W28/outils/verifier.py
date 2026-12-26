import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EC = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/"
d = json.load(open(os.path.join(W, "etude-ecrans.json"), encoding="utf-8"))
err = []
if set(d) != {"existants", "menus", "nouveaux"}:
    err.append("clés : %s" % sorted(d))
cles = {"existants": {"page", "compte", "changement"}, "menus": {"compte", "entree", "decision", "remplacement"}, "nouveaux": {"nom", "depart", "compte", "bouton", "modele", "regle"}}
for k, attendu in cles.items():
    for i, e in enumerate(d[k]):
        if set(e) != attendu:
            err.append("%s[%d] clés %s" % (k, i, sorted(e)))
        for v in e.values():
            if not isinstance(v, str) or not v.strip():
                err.append("%s[%d] valeur vide" % (k, i))
noms = {os.path.basename(n["nom"]).replace(".html", "") for n in d["nouveaux"]}
for e in d["existants"]:
    if not os.path.isfile(EC + e["page"]):
        err.append("page absente : " + e["page"])
for n in d["nouveaux"]:
    if os.path.exists(EC + n["nom"]):
        err.append("nom déjà pris : " + n["nom"])
    if not os.path.isfile(EC + n["modele"]):
        err.append("modèle absent : " + n["modele"])
    dep = n["depart"]
    if dep.endswith("(nouveau)"):
        if dep.replace(" (nouveau)", "") not in noms:
            err.append("départ nouveau inconnu : " + dep)
    elif not os.path.isfile(EC + dep):
        err.append("départ absent : " + dep)
    for mot in ("(décision de l'éditeur, précisée par Claude, option recommandée)", "(décision de Claude, option recommandée)", "(décision de l'éditeur)"):
        if mot in n["regle"]:
            break
    else:
        err.append("règle sans marque : " + n["nom"])
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "coquilles.json"), encoding="utf-8"))
entrees = " ".join(m["entree"] for m in d["menus"])
for ref, prefixe in (("REF-11-menu-proprietaire-espace-du-cabinet", "Espace du cabinet (REF-11) · "), ("REF-13-menu-proprietaire-panneau-du-cabinet", "(REF-13) · "), ("REF-14-menu-proprietaire-administration-du-cabinet", "(REF-14) · ")):
    nav = R["en-cours/images-module-1d/%s.html" % ref]["nav"]
    lignes = [m["entree"] for m in d["menus"] if prefixe in m["entree"]]
    for x in nav:
        if x.startswith("#"):
            continue
        lab = x.replace("’", "'")
        if lab[:4].isdigit():
            lab = "Dossiers 0427"
        if lab.startswith("Règles fiscales"):
            lab = "Règles fiscales 2027.4"
        if not any(lab in l.replace("’", "'") for l in lignes):
            err.append("%s : entrée sans décision : %s" % (ref, x))
tout = json.dumps(d, ensure_ascii=False)
for c in ("Claire D.", "Paul R.", "Inès B.", "Sarah V.", "Marc L.", "L. Garnier"):
    if c not in " ".join(m["compte"] for m in d["menus"]):
        err.append("compte absent des menus : " + c)
print("existants", len(d["existants"]), "menus", len(d["menus"]), "nouveaux", len(d["nouveaux"]))
print("\n".join(err) if err else "aucune erreur")
