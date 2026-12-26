"""Vérifie l'étude W15 : citations des règles, classement, chemins des consignes, et chaque texte « a » des consignes dans sa page de départ.
Copie adaptée de etude-w14/verifier.py (20/12/2026) : commit c34554af, entrées T01 à T42 du tri, consignes-w15.md, lots W15<x>, 6 pages au plus par lot.

Lancer : python3 -I verifier.py
Lit seulement ; n'écrit rien.
"""
import json
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
REGLES = "/home/user/piliqiediteur/.claude/rules"
EC = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours"
DEPOT = "/tmp/claude-0/s/776445562285/scratchpad/maquette"
# Commit de la maquette lu par l'étude W15 (avant tout dessin W15).
BASE = "c34554af"


def dans_la_base(chemin):
    """Vrai si la page existait au commit BASE (lecture seule : git show)."""
    resultat = subprocess.run(
        ["git", "-C", DEPOT, "show", f"{BASE}:maquette-et-cahier/en-cours/{chemin}"],
        capture_output=True,
    )
    return resultat.returncode == 0
DECISIONS = {
    "à dessiner",
    "déjà dessiné",
    "ne se dessine pas (aucune règle)",
    "la règle manque (question à l'éditeur)",
    "ne se dessine pas (la règle l'exclut)",
    "question ouverte de l'éditeur (ne pas trancher)",
    "note seule (contradiction de données)",
}
CLES = ["num", "lot", "element", "regle", "deja_dessine", "decision", "raison"]

problemes = []


def ligne_regle(fichier, numero):
    chemin = os.path.join(REGLES, fichier)
    if not os.path.isfile(chemin):
        return None
    with open(chemin, encoding="utf-8") as f:
        lignes = f.read().split("\n")
    if numero < 1 or numero > len(lignes):
        return None
    return lignes[numero - 1]


with open(os.path.join(ICI, "citations.json"), encoding="utf-8") as f:
    citations = json.load(f)

for ref, fragment in sorted(citations.items()):
    fichier, numero = ref.rsplit(":", 1)
    texte = ligne_regle(fichier, int(numero))
    if texte is None:
        problemes.append(f"citation {ref} : fichier ou ligne introuvable")
    elif fragment not in texte:
        problemes.append(f"citation {ref} : fragment absent de la ligne : {fragment!r}")

with open(os.path.join(ICI, "classement.json"), encoding="utf-8") as f:
    classement = json.load(f)

nums = set()
compte = {}
for entree in classement:
    if list(entree.keys()) != CLES:
        problemes.append(f"classement {entree.get('num')} : clés {list(entree.keys())}")
    if entree["num"] in nums:
        problemes.append(f"classement {entree['num']} : numéro en double")
    nums.add(entree["num"])
    if entree["decision"] not in DECISIONS:
        problemes.append(f"classement {entree['num']} : décision inconnue {entree['decision']!r}")
    compte[entree["decision"]] = compte.get(entree["decision"], 0) + 1
    if entree["regle"] is not None:
        for morceau in entree["regle"].split(" ; "):
            if morceau not in citations:
                problemes.append(f"classement {entree['num']} : {morceau} sans fragment vérifié")
    for texte in (entree["raison"], entree["element"]):
        for fichier, numero in re.findall(r"([a-z0-9-]+\.md):(\d+)", texte):
            if f"{fichier}:{numero}" not in citations:
                problemes.append(f"classement {entree['num']} : {fichier}:{numero} cité dans le texte sans fragment vérifié")
    for chemin in entree["deja_dessine"]:
        if os.path.basename(chemin).startswith("depart-"):
            problemes.append(f"classement {entree['num']} : page depart-* {chemin}")
        if not os.path.isfile(os.path.join(EC, chemin)):
            problemes.append(f"classement {entree['num']} : page introuvable {chemin}")

with open("/tmp/claude-0/s/776445562285/scratchpad/tri-code/tri.json", encoding="utf-8") as f:
    tri = json.load(f)
ids_tri = set(re.findall(r'"(T\d+[a-z]?)"', json.dumps(tri, ensure_ascii=False)))
manquants = sorted(ids_tri - nums)
if manquants:
    problemes.append(f"classement : candidats sans entrée {manquants}")

chemin_consignes = os.path.join(ICI, "consignes-w15.md")
pages_nouvelles = []
if os.path.isfile(chemin_consignes):
    with open(chemin_consignes, encoding="utf-8") as f:
        consignes = f.read()
    for fichier, numero in re.findall(r"([a-z0-9-]+\.md) l\. (\d+)", consignes):
        if os.path.isfile(os.path.join(REGLES, fichier)):
            if f"{fichier}:{numero}" not in citations:
                problemes.append(f"consignes : {fichier} l. {numero} sans fragment vérifié")
        else:
            trouve = None
            for racine in (EC, os.path.join(EC, "images-module-1d")):
                if os.path.isfile(os.path.join(racine, fichier)):
                    trouve = os.path.join(racine, fichier)
            if trouve is None:
                problemes.append(f"consignes : {fichier} l. {numero} : fichier introuvable")
    for sorte, chemin in re.findall(r"^- (Départ|Page nouvelle|Page corrigée|Galerie) : `([^`]+)`", consignes, re.M):
        plein = os.path.join(EC, chemin)
        if os.path.basename(chemin).startswith("depart-"):
            problemes.append(f"consignes : page depart-* {chemin}")
        if sorte == "Page nouvelle":
            pages_nouvelles.append(chemin)
            # Les dessinateurs créent les pages nouvelles : elles ne doivent
            # pas exister dans le commit de la maquette lu par l'étude.
            if dans_la_base(chemin):
                problemes.append(f"consignes : la page nouvelle existait déjà au commit {BASE} {chemin}")
            if not os.path.isdir(os.path.dirname(plein)):
                problemes.append(f"consignes : dossier introuvable pour {chemin}")
        elif not os.path.isfile(plein):
            problemes.append(f"consignes : page introuvable ({sorte}) {chemin}")
    if len(pages_nouvelles) != len(set(pages_nouvelles)):
        problemes.append("consignes : page nouvelle en double")
    lots = re.findall(r"^## Lot (W15[a-z])", consignes, re.M)
    if len(lots) != len(set(lots)):
        problemes.append("consignes : lot en double")
    # Pages par lot : 6 au plus, aucune page (ni galerie) dans deux lots,
    # aucune page de départ changée par un lot.
    morceaux = re.split(r"^## Lot (W15[a-z])", consignes, flags=re.M)
    vues = {}
    changees = set()
    departs = set()
    for i in range(1, len(morceaux), 2):
        lot, corps = morceaux[i], re.split(r"\n## (?:Résumé|Ton compte rendu)", morceaux[i + 1])[0]
        pages = re.findall(r"^- (?:Page nouvelle|Page corrigée) : `([^`]+)`", corps, re.M)
        galeries = re.findall(r"^- Galerie : `([^`]+)`", corps, re.M)
        departs.update(re.findall(r"^- Départ : `([^`]+)`", corps, re.M))
        if len(pages) > 6:
            problemes.append(f"consignes : {lot} a {len(pages)} pages (6 au plus)")
        for chemin in pages + galeries:
            if chemin in vues and vues[chemin] != lot:
                problemes.append(f"consignes : {chemin} dans {vues[chemin]} et {lot}")
            vues[chemin] = lot
        changees.update(pages + galeries)
        print(f"  {lot} : {len(pages)} pages, {len(galeries)} galerie(s)")
    for chemin in sorted(departs & changees):
        problemes.append(f"consignes : la page de départ {chemin} est aussi changée par un lot")
    # Accord du classement et des consignes : toute page qui n'existe pas
    # encore, nommée par le classement, est une page nouvelle du lot qu'il nomme ;
    # toute page nouvelle des consignes est nommée par le classement.
    lot_de = {os.path.basename(c): l for c, l in vues.items()}
    nommees = set()
    for entree in classement:
        texte = entree["raison"] + " " + entree["element"]
        lot_dit = re.findall(r"lots? (W15[a-z])", texte)
        for nom in set(re.findall(r"([\w.-]+\.html)", texte)):
            nommees.add(nom)
            if any(os.path.basename(p) == nom for p in pages_nouvelles):
                if lot_dit and lot_de.get(nom) not in lot_dit:
                    problemes.append(f"classement {entree['num']} : {nom} dans {lot_de.get(nom)}, le classement dit {lot_dit}")
                continue
            existe = any(os.path.isfile(os.path.join(r, d, nom)) for r in (EC,) for d in [""] + [x for x in os.listdir(EC) if x.startswith("images-module") or x == "site-public"])
            if not existe:
                problemes.append(f"classement {entree['num']} : {nom} n'existe pas et n'est pas une page nouvelle des consignes")
    for p in pages_nouvelles:
        if os.path.basename(p) not in nommees:
            problemes.append(f"consignes : la page nouvelle {p} n'est nommée par aucune entrée du classement")
else:
    problemes.append("consignes-w15.md absent")


# W15 : chaque texte « a » et chaque code `a` que les consignes font partir de l'écran
# est dans la page de départ (ou la galerie), au commit BASE, lu comme la porte le lit.
import hashlib
import html as H


def _ns(t):
    return re.sub(r"\s+", " ", (t or "").replace("\u00a0", " ").replace("\u202f", " ")).strip()


def _norm(t):
    return re.sub(r"\s+", " ", _ns(t).replace("'", "’").replace("·", " ")).strip()


def _sans_bande(t):
    return re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', " ", t, flags=re.S)


def _valeur(m):
    tag = m.group(0)
    ty = re.search(r'\btype="([^"]*)"', tag)
    if ty and ty.group(1) in ("hidden", "checkbox", "radio"):
        return " "
    v = re.search(r'\bvalue="([^"]*)"', tag)
    return " %s " % v.group(1) if v else " "


def _ecran(t):
    t = re.sub(r"<(script|style|svg|title)\b.*?</\1>", " ", _sans_bande(t), flags=re.S)
    t = re.sub(r"<input\b[^>]*>", _valeur, t)
    t = re.sub(r"<[^>]+>", " ", t)
    return _ns(H.unescape(t))


def _code(t):
    t = _ns(t).replace("'", "’")
    t = re.sub(r"\s*/>", ">", t)
    return re.sub(r">\s+<", "><", t)


def _balisage(t):
    return _code(re.sub(r"<(script|style)\b.*?</\1>", " ", _sans_bande(t), flags=re.S))


def _compte(a, e):
    return len(re.findall(r"(?<!\w)" + re.escape(a) + r"(?!\w)", e))


chemin_plan = os.path.join(ICI, "plan.json")
a_relire = []
if os.path.isfile(chemin_plan) and os.path.isfile(chemin_consignes):
    with open(chemin_plan, encoding="utf-8") as f:
        plan = json.load(f)
    with open(chemin_consignes, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != plan.get("sha256"):
            problemes.append("plan.json n'est pas tiré de la dernière version des consignes : relancer plan_depuis_consignes.py")
    for lot_, pages_ in plan["lots"].items():
        for x in pages_:
            ref_chemin = x.get("depart") or (x["page"] if x.get("facon") == "galerie" else None)
            if not ref_chemin:
                continue
            r = subprocess.run(["git", "-C", DEPOT, "show", f"{BASE}:maquette-et-cahier/en-cours/{ref_chemin}"], capture_output=True)
            if r.returncode != 0:
                problemes.append(f"{x['id']} : page de départ absente au commit {BASE} : {ref_chemin}")
                continue
            ref = r.stdout.decode("utf-8", errors="replace")
            e_ref = _norm(_ecran(ref))
            b_ref = _balisage(ref)
            for v in x.get("verifs", []):
                if v["quoi"] == "parti":
                    t = _norm(v["texte"])
                    if "…" in t:
                        t = max((m.strip() for m in t.split("…")), key=len)
                    n0 = _compte(t, e_ref)
                    if v["mode"] == "zero":
                        if n0:
                            a_relire.append(f"{x['id']} l. {v['ligne']} : « {v['texte'][:60]} » est {n0} fois dans la page de départ (la consigne veut 0)")
                        continue
                    if n0 == 0:
                        problemes.append(f"{x['id']} l. {v['ligne']} : texte « a » absent de la page de départ : « {v['texte'][:90]} »")
                    elif v["mode"] == "un" and n0 < (v.get("n") or 1):
                        problemes.append(f"{x['id']} l. {v['ligne']} : « {v['texte'][:60]} » {n0} fois dans la page de départ, {v.get('n')} à retirer")
                    elif v["mode"] == "tous" and n0 > 1:
                        a_relire.append(f"{x['id']} l. {v['ligne']} : « {v['texte'][:60]} » {n0} fois dans la page de départ : tous doivent partir")
                elif v["quoi"] == "balisage_parti":
                    t = _code(v["texte"])
                    n0 = b_ref.count(t)
                    if n0 == 0:
                        problemes.append(f"{x['id']} l. {v['ligne']} : code « a » absent de la page de départ : `{v['texte'][:90]}`")
                    elif v["mode"] == "tous" and n0 > 1:
                        a_relire.append(f"{x['id']} l. {v['ligne']} : code `{v['texte'][:60]}` {n0} fois dans la page de départ : tous doivent partir")
            for nl in x.get("non_lus", []):
                problemes.append(f"{x['id']} l. {nl['ligne']} : non lu : {nl['raison'][:120]}")
else:
    problemes.append("plan.json absent : lancer plan_depuis_consignes.py")
for a in a_relire:
    print("À RELIRE", a)

print(f"{len(citations)} citations, {len(classement)} entrées, {len(pages_nouvelles)} pages nouvelles")
for decision in sorted(compte):
    print(f"  {decision} : {compte[decision]}")
for p in problemes:
    print("PROBLÈME", p)
print(f"{len(problemes)} problème(s)")
sys.exit(1 if problemes else 0)
