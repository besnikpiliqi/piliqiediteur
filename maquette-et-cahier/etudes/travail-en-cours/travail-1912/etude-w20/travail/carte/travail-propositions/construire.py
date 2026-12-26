"""Construit propositions-regles.json et propositions-regles.md (passage à la carte),
puis simule l'application sur une copie et contrôle le résultat.
Lancer avec : python3 -I construire.py (depuis n'importe quel dossier)."""
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
CARTE = os.path.dirname(ICI)
TRAVAIL = os.path.dirname(CARTE)
DEPOT = "/home/user/piliqiediteur"
SIMU = os.path.join(ICI, "simulation")

import donnees_abonnements  # noqa: E402
import donnees_autres  # noqa: E402

RELEVE = json.load(open(os.path.join(CARTE, "releve-regles.json"), encoding="utf-8"))

def lire(rel):
    with open(os.path.join(DEPOT, rel), encoding="utf-8") as fh:
        return fh.read().split("\n")

LIGNES = {}
def lignes(rel):
    if rel not in LIGNES:
        LIGNES[rel] = lire(rel)
    return LIGNES[rel]

erreurs = []

# La caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2) : aucune proposition ne fait de la caisse
# une option, ne lui donne un prix ou une table de périodes ; ces mots ne doivent apparaître que là où HEAD les a déjà.
CAISSE_OPTION = re.compile(r"periodes_caisse|prix_caisse|Caisse de l'établissement|a sa caisse|sans caisse|vos caisses|caisse (?:ajoutée|retirée)|caisses? au comptoir|Registre sécurisé|Des caisses|Caisse en option|caisses? actives?")


def controle_caisse(fichier, ligne, ancien, nouveau):
    for m in sorted(set(CAISSE_OPTION.findall(nouveau))):
        if nouveau.count(m) > ancien.count(m):
            erreurs.append(f"caisse en option ({m!r}) : {fichier} {ligne}")
    if nouveau.lower().count("caisse") != ancien.lower().count("caisse"):
        caisses_changees.append((fichier, ligne, ancien.lower().count("caisse"), nouveau.lower().count("caisse")))


caisses_changees = []

props = []      # entrées du JSON
gardees = []    # (fichier, ligne, raison)
vues = {}

def ajoute_ligne(fichier, ligne, nouveau, raison, morceaux, origine):
    ls = lignes(fichier)
    if not (1 <= ligne <= len(ls)):
        erreurs.append(f"ligne hors du fichier : {fichier} {ligne}")
        return
    ancien = ls[ligne - 1]
    cle = (fichier, ligne)
    if cle in vues:
        erreurs.append(f"deux propositions pour {fichier} {ligne}")
        return
    vues[cle] = True
    if morceaux is not None:
        n = ancien
        for a, b in morceaux:
            c = n.count(a)
            if c != 1:
                erreurs.append(f"morceau trouvé {c} fois dans {fichier} {ligne} : {a[:90]!r}")
                continue
            n = n.replace(a, b)
        nouveau = n
    controle_caisse(fichier, ligne, ancien, nouveau)
    if nouveau == ancien:
        erreurs.append(f"rien ne change : {fichier} {ligne}")
    if nouveau.strip() == "":
        erreurs.append(f"ligne vide proposée : {fichier} {ligne}")
    props.append({"fichier": fichier, "ligne": ligne, "ancien": ancien, "nouveau": nouveau,
                  "raison": raison, "_morceaux": morceaux, "_origine": origine})

def ajoute_fin(fichier, nouveau, raison, origine):
    if nouveau.strip() == "":
        return
    controle_caisse(fichier, "fin", "", nouveau)
    props.append({"fichier": fichier, "ligne": "fin", "ancien": "", "nouveau": nouveau,
                  "raison": raison, "_morceaux": None, "_origine": origine})

def traite(e):
    t = e[0]
    if t == "R":
        _, fichier, ligne, nouveau, raison = e
        ajoute_ligne(fichier, ligne, nouveau, raison, None, "carte")
    elif t == "S":
        _, fichier, ligne, morceaux, raison = e
        ajoute_ligne(fichier, ligne, None, raison, morceaux, "carte")
    elif t == "K":
        _, fichier, ligne, raison = e
        if (fichier, ligne) in vues:
            erreurs.append(f"ligne gardée et proposée : {fichier} {ligne}")
        vues[(fichier, ligne)] = True
        gardees.append((fichier, ligne, raison))
    elif t == "F":
        _, fichier, nouveau, raison = e
        ajoute_fin(fichier, nouveau, raison, "carte")
    else:
        erreurs.append(f"type inconnu {t}")

for e in donnees_abonnements.E + donnees_autres.E:
    traite(e)

# ---------------------------------------------------------------- couverture du relevé
def rel_de(chemin):
    if chemin.startswith(DEPOT + "/"):
        return chemin[len(DEPOT) + 1:]
    return None

# Lignes que le relevé ne touchait que pour la caisse au comptoir en option (étude W27) : l'éditeur a retiré
# cette option (la caisse reste dans le forfait, commit e1a783f2) ; sans autre changement de la carte, elles restent telles quelles.
RAISON_CAISSE = ("Le relevé n'y voyait que la caisse au comptoir en option (étude W27) ; l'éditeur a retiré cette option "
                 "(la caisse reste dans le forfait, commit e1a783f2) : la ligne reste telle quelle.")
for x in RELEVE:
    rel = rel_de(x["fichier"])
    if rel is None or not x["changement"].startswith("Caisse au comptoir (plus comprise"):
        continue
    if (rel, x["ligne"]) not in vues:
        vues[(rel, x["ligne"])] = True
        gardees.append((rel, x["ligne"], RAISON_CAISSE))

manque = []
couverture_cahier = []
for x in RELEVE:
    rel = rel_de(x["fichier"])
    if rel is None:
        couverture_cahier.append(x)
        continue
    if (rel, x["ligne"]) not in vues:
        manque.append((rel, x["ligne"], x["changement"][:120]))
for m in manque:
    erreurs.append(f"ligne du relevé sans proposition ni raison : {m}")

# ---------------------------------------------------------------- simulation sur une copie
if os.path.isdir(SIMU):
    shutil.rmtree(SIMU)
fichiers_touches = sorted({p["fichier"] for p in props})
tous_regles = sorted(".claude/rules/" + n for n in os.listdir(os.path.join(DEPOT, ".claude/rules")) if n.endswith(".md"))
base = {}
simu = {}
for rel in sorted(set(tous_regles) | set(fichiers_touches) | {"CLAUDE.md", ".claude/feuille-de-route.md"}):
    base[rel] = lire(rel)
    simu[rel] = list(base[rel])
for p in props:
    if p["ligne"] != "fin":
        ls = simu[p["fichier"]]
        assert ls[p["ligne"] - 1] == p["ancien"]
        ls[p["ligne"] - 1] = p["nouveau"]
fins = {}
for p in props:
    if p["ligne"] == "fin":
        fins.setdefault(p["fichier"], []).append(p["nouveau"])
for rel, ajouts in fins.items():
    ls = simu[rel]
    # le fichier se termine par une ligne vide (retour à la ligne final) : on ajoute avant elle
    if ls and ls[-1] == "":
        simu[rel] = ls[:-1] + ajouts + [""]
    else:
        simu[rel] = ls + ajouts
for rel in simu:
    d = os.path.join(SIMU, rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    with open(d, "w", encoding="utf-8") as fh:
        fh.write("\n".join(simu[rel]))
    nb_fin = len(fins.get(rel, []))
    if len(simu[rel]) != len(base[rel]) + nb_fin:
        erreurs.append(f"nombre de lignes changé : {rel}")
    for k in range(len(base[rel])):
        if base[rel][k] != "" or (k == len(base[rel]) - 1):
            continue
    if rel.startswith(".claude/rules/"):
        n = len("\n".join(simu[rel]))
        if n >= 40000:
            erreurs.append(f"fichier trop long : {rel} {n}")

# ---------------------------------------------------------------- mots qui restent
MOTS = re.compile(r"\b(formules?|Complète|Essentielle|Étendue|Simple)\b")
restes = []
for rel in sorted(simu):
    for k, l in enumerate(simu[rel], 1):
        for m in MOTS.finditer(l):
            debut = max(0, m.start() - 70)
            restes.append((rel, k, l[debut:m.end() + 70]))

# ---------------------------------------------------------------- dates ou séances dans les textes nouveaux
DATES = re.compile(r"(décision de l'éditeur du|du \d{1,2}/\d{1,2}/20\d\d\)|\b\d{1,2}/12\b|séance)")
for p in props:
    if p["_origine"] == "carte":
        if DATES.search(p["nouveau"]):
            erreurs.append(f"date de décision dans {p['fichier']} {p['ligne']}")

# ---------------------------------------------------------------- renvois « Titre », « Ancre »
TITRES = {}
for rel in tous_regles:
    for l in simu[rel]:
        if l.startswith("# "):
            TITRES[l[2:].strip()] = rel
            break
TITRES_BASE = {}
for rel in tous_regles:
    for l in base[rel]:
        if l.startswith("# "):
            TITRES_BASE[l[2:].strip()] = rel
            break
RENVOI = re.compile(r"« ([^«»]+?) », « ((?:[^«»]|« [^«»]* »)+?) »")

def renvois_casses(textes, titres):
    casses = set()
    for rel, ls in textes.items():
        for k, l in enumerate(ls, 1):
            for m in RENVOI.finditer(l):
                t, a = m.group(1), m.group(2)
                if t not in titres:
                    continue
                cible = "\n".join(textes[titres[t]])
                if a not in cible:
                    casses.add((rel, t, a))
    return casses

avant = renvois_casses(base, TITRES_BASE)
apres = renvois_casses(simu, TITRES)
nouveaux_casses = sorted(apres - avant)
reparés = sorted(avant - apres)
for c in nouveaux_casses:
    erreurs.append(f"renvoi cassé par les propositions : {c}")
# renvois au seul titre ancien
for rel, ls in simu.items():
    for k, l in enumerate(ls, 1):
        if "« Abonnements · formules »" in l:
            erreurs.append(f"titre ancien encore cité : {rel} {k}")
        for a in ("« Changer votre formule et vos options »", "« Baisser n'efface rien »", "« Changer la formule, les options »",
                  "« Un cabinet d'expertise comptable choisit »", "« Une formule propre à une société »",
                  "« Dans la Complète, le propriétaire choisit »", "« Dans les autres formules »"):
            if a in l:
                erreurs.append(f"ancre ancienne encore citée : {rel} {k} {a}")

# ---------------------------------------------------------------- écriture des fichiers
sortie = []
for p in props:
    sortie.append({k: p[k] for k in ("fichier", "ligne", "ancien", "nouveau", "raison")})
with open(os.path.join(CARTE, "propositions-regles.json"), "w", encoding="utf-8") as fh:
    json.dump(sortie, fh, ensure_ascii=False, indent=1)

json.dump({"restes": restes, "renvois_repares": reparés, "renvois_casses_avant": sorted(avant),
           "renvois_casses_apres": sorted(apres)},
          open(os.path.join(ICI, "controle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("propositions :", len(sortie), "dont fin :", sum(1 for p in sortie if p["ligne"] == "fin"))
print("lignes gardées :", len(gardees))
print("éléments du cahier dans le relevé :", len(couverture_cahier))
for rel in sorted(fichiers_touches):
    if rel.startswith(".claude/rules/"):
        print(f"  {len(chr(10).join(simu[rel])):6d}  {rel}")
print("renvois cassés avant :", len(avant), "après :", len(apres), "réparés :", reparés)
print("mots restants :", len(restes))
print("lignes où le nombre de « caisse » change :", caisses_changees)
print("ERREURS :", len(erreurs))
for e in erreurs:
    print("  -", e)

json.dump({"gardees": gardees, "cahier": couverture_cahier, "caisses_changees": caisses_changees,
           "props_meta": [{"fichier": p["fichier"], "ligne": p["ligne"], "origine": p["_origine"],
                           "morceaux": p["_morceaux"]} for p in props]},
          open(os.path.join(ICI, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
