"""Vérifie l'étude W16 : citations des règles, classement, consignes, plan, et chaque texte « a »
des consignes dans sa page de la base.
Adapté de etude-w15/verifier.py (20/12/2026) : W16 corrige surtout des pages qui existent ; la base
est HEAD (aujourd'hui c34554af ; après le commit de W15, ce commit).

Lancer : python3 -I verifier.py
Lit seulement ; n'écrit rien (git : show, status, rev-parse seulement).
"""
import hashlib
import html as H
import json
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
REGLES = "/home/user/piliqiediteur/.claude/rules"
DEPOT = "/tmp/claude-0/s/776445562285/scratchpad/maquette"
EC_REL = "maquette-et-cahier/en-cours/"
EC = os.path.join(DEPOT, EC_REL)
SCRATCH = "/tmp/claude-0/s/776445562285/scratchpad"
BASE = "HEAD"
CONSIGNES = os.path.join(ICI, "consignes-w16.md")
PLAN = os.path.join(ICI, "plan.json")
# Points de l'étude (1 à 11) et points ajoutés par l'appelant (12 à 14) : chacun a au moins une entrée.
POINTS = [f"P{n:02d}" for n in range(1, 15)]
DECISIONS = {
    "à corriger",
    "à dessiner",
    "déjà dessiné",
    "laissé (pas une erreur)",
    "à trancher (contradiction de règles)",
    "à trancher hors de W16",
}
AVEC_LOT = {"à corriger", "à dessiner"}
CLES = ["num", "lot", "element", "regle", "deja_dessine", "decision", "raison"]
LIMITE_PAGES = 41
LIMITE_NOUVELLES = 6
LIMITE_LOTS = 8

problemes = []
avertissements = []


def git(*args):
    return subprocess.run(["git", "-C", DEPOT, *args], capture_output=True)


def lire_base(rel):
    r = git("show", f"{BASE}:{EC_REL}{rel}")
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def lire_travail(rel):
    p = os.path.join(EC, rel)
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8") as f:
        return f.read()


def ligne_regle(fichier, numero):
    chemin = os.path.join(REGLES, fichier)
    if not os.path.isfile(chemin):
        return None
    with open(chemin, encoding="utf-8") as f:
        lignes = f.read().split("\n")
    if numero < 1 or numero > len(lignes):
        return None
    return lignes[numero - 1]


def fragments(valeur):
    return valeur if isinstance(valeur, list) else [valeur]


# --- A. Citations -----------------------------------------------------------
with open(os.path.join(ICI, "citations.json"), encoding="utf-8") as f:
    citations = json.load(f)
citees = citations["citees"]
perimees = citations["perimees"]

for ref, valeur in sorted(citees.items()):
    fichier, numero = ref.rsplit(":", 1)
    texte = ligne_regle(fichier, int(numero))
    if texte is None:
        problemes.append(f"citation {ref} : fichier ou ligne introuvable")
        continue
    for fragment in fragments(valeur):
        if fragment not in texte:
            problemes.append(f"citation {ref} : fragment absent de la ligne : {fragment!r}")

for ref, valeur in sorted(perimees.items()):
    fichier, numero = ref.rsplit(":", 1)
    texte = ligne_regle(fichier, int(numero))
    if texte is None:
        problemes.append(f"renvoi périmé {ref} : fichier ou ligne introuvable")
    elif valeur["dit"] not in texte:
        problemes.append(f"renvoi périmé {ref} : la ligne ne dit plus {valeur['dit']!r}")
    for juste in valeur["se_lit"]:
        if juste not in citees:
            problemes.append(f"renvoi périmé {ref} : {juste} n'est pas une citation vérifiée")

# --- B. Consignes : lecture -------------------------------------------------
if not os.path.isfile(CONSIGNES):
    print("PROBLÈME consignes-w16.md absent")
    sys.exit(1)
with open(CONSIGNES, encoding="utf-8") as f:
    consignes = f.read()
with open(CONSIGNES, "rb") as f:
    sha_consignes = hashlib.sha256(f.read()).hexdigest()

lots_consignes = re.findall(r"^## Lot (W16[a-z]) · ", consignes, re.M)
sections_consignes = set(re.findall(r"^### (W16[a-z]-\d+) · ", consignes, re.M))
if len(lots_consignes) != len(set(lots_consignes)):
    problemes.append("consignes : lot en double")
if len(lots_consignes) > LIMITE_LOTS:
    problemes.append(f"consignes : {len(lots_consignes)} lots ({LIMITE_LOTS} au plus)")

# Renvois aux règles : « fichier.md l. 12 », « l. 12 et l. 14 », « l. 12, l. 14 », « l. 26 à l. 29 », « l. 70 à 72 ».
GROUPE = re.compile(r"([a-z0-9-]+\.md) l\. (\d+(?:(?:, | et | à )(?:l\. )?\d+)*)")


def lignes_du_groupe(texte):
    nums = []
    morceaux = re.split(r"(, | et | à )", texte)
    precedent = None
    i = 0
    while i < len(morceaux):
        n = int(morceaux[i].replace("l. ", ""))
        if precedent is not None and morceaux[i - 1] == " à ":
            nums.extend(range(precedent + 1, n + 1))
        else:
            nums.append(n)
        precedent = n
        i += 2
    return nums


def entre_guillemets(ligne, pos):
    avant = ligne[:pos]
    if avant.count("«") > avant.count("»"):
        return True
    # Partie « avant » d'un changement de HTML : - HTML : `a` → `b`
    if ligne.lstrip().startswith("- HTML :") and "→" in ligne[pos:]:
        return True
    return False


for n_ligne, ligne in enumerate(consignes.split("\n"), 1):
    for m in GROUPE.finditer(ligne):
        fichier = m.group(1)
        if not os.path.isfile(os.path.join(REGLES, fichier)):
            problemes.append(f"consignes l. {n_ligne} : {fichier} n'est pas un fichier de règles")
            continue
        for numero in lignes_du_groupe(m.group(2)):
            ref = f"{fichier}:{numero}"
            if ref in citees:
                continue
            if ref in perimees:
                if not entre_guillemets(ligne, m.start()):
                    problemes.append(f"consignes l. {n_ligne} : renvoi périmé {ref} donné hors d'un texte d'avant cité")
                continue
            problemes.append(f"consignes l. {n_ligne} : {ref} sans fragment vérifié")
    for chemin in re.findall(r"\b(etude-[a-z0-9-]+/[A-Za-z0-9_./-]+\.md)\b", ligne):
        if not os.path.isfile(os.path.join(SCRATCH, chemin)):
            problemes.append(f"consignes l. {n_ligne} : fichier introuvable {chemin}")

# Les autres fichiers de l'étude : chaque renvoi aux règles est une citation vérifiée.
for nom in ("plan-a-ajouter.md", "donnees-fixes-a-ajouter.md", "prompt-dessin-w16.txt"):
    chemin = os.path.join(ICI, nom)
    if not os.path.isfile(chemin):
        problemes.append(f"{nom} absent")
        continue
    with open(chemin, encoding="utf-8") as f:
        texte = f.read().replace("`", "")
    for n_ligne, ligne in enumerate(texte.split("\n"), 1):
        for m in GROUPE.finditer(ligne):
            for numero in lignes_du_groupe(m.group(2)):
                ref = f"{m.group(1)}:{numero}"
                if ref not in citees:
                    problemes.append(f"{nom} l. {n_ligne} : {ref} sans fragment vérifié")

# Pages nouvelles, départs, galeries.
pages_nouvelles = []
departs = set()
for sorte, chemin in re.findall(r"^- (Départ|Page nouvelle|Galerie) : `([^`]+)`", consignes, re.M):
    if os.path.basename(chemin).startswith("depart-"):
        problemes.append(f"consignes : page depart-* nommée ({sorte}) {chemin}")
    if sorte == "Page nouvelle":
        pages_nouvelles.append(chemin)
        if lire_base(chemin) is not None:
            problemes.append(f"consignes : la page nouvelle existe déjà dans {BASE} : {chemin}")
        if os.path.exists(os.path.join(EC, chemin)):
            problemes.append(f"consignes : la page nouvelle existe déjà dans le dossier de travail : {chemin}")
        if not os.path.isdir(os.path.dirname(os.path.join(EC, chemin))):
            problemes.append(f"consignes : dossier introuvable pour {chemin}")
    else:
        if lire_base(chemin) is None:
            problemes.append(f"consignes : {sorte.lower()} absente de {BASE} : {chemin}")
        if sorte == "Départ":
            departs.add(chemin)
if len(pages_nouvelles) != len(set(pages_nouvelles)):
    problemes.append("consignes : page nouvelle en double")

# --- C. Plan ----------------------------------------------------------------
plan = None
if not os.path.isfile(PLAN):
    problemes.append("plan.json absent : lancer verif/plan_depuis_consignes.py --base HEAD")
else:
    with open(PLAN, encoding="utf-8") as f:
        plan = json.load(f)
    if plan.get("sha256") != sha_consignes:
        problemes.append("plan.json n'est pas tiré de la dernière version des consignes : relancer verif/plan_depuis_consignes.py --base HEAD")
    if plan.get("base") != "HEAD":
        problemes.append(f"plan.json tiré de la base {plan.get('base')!r}, pas de HEAD")
    if sorted(plan["lots"]) != sorted(lots_consignes):
        problemes.append(f"plan.json : lots {sorted(plan['lots'])}, consignes {sorted(lots_consignes)}")

# Textes non lus : le lecteur des consignes du plan, importé (il ne lance rien à l'import).
sys.path.insert(0, os.path.join(ICI, "verif"))
sys.path.insert(0, os.path.join(ICI, "outils-etude"))
import plan_depuis_consignes as PC  # noqa: E402
import facon as F  # noqa: E402

_lots_lus, non_lus = PC.lire_consignes(CONSIGNES)
for n_ligne, texte in non_lus:
    problemes.append(f"consignes l. {n_ligne} : texte non lu : {texte[:120]}")

# Fichiers changés ou nouveaux dans le dossier de travail, lus à l'instant (W15 a fait son commit,
# 72467841) : aucun n'est une page d'un lot W16, qui se dessinerait ailleurs en ce moment.
r = git("status", "--short", "--untracked-files=all", "--", EC_REL)
pages_w15 = set()
for l in r.stdout.decode("utf-8").splitlines():
    chemin = l[3:].strip().strip('"')
    if chemin.startswith(EC_REL):
        pages_w15.add(chemin[len(EC_REL):])


def _ns(t):
    return re.sub(r"\s+", " ", (t or "").replace("\u00a0", " ").replace("\u202f", " ")).strip()


def _sans_bande(t):
    return re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', " ", t, flags=re.S)


def _ecran(t):
    t = _sans_bande(t)
    t = re.sub(r"<head\b.*?</head>", " ", t, flags=re.S)
    t = re.sub(r"<(script|style|svg|template|title)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return _ns(H.unescape(t).replace("'", "’"))


def _texte(a):
    return _ns(a.replace("'", "’"))


lot_de_page = {}
compte_lot = {}
if plan is not None:
    for lot, d in plan["lots"].items():
        nouvelles = 0
        for rel, x in d["pages"].items():
            if rel in lot_de_page:
                problemes.append(f"{rel} dans {lot_de_page[rel]} et {lot}")
            lot_de_page[rel] = lot
            if rel in pages_w15:
                problemes.append(f"{lot} : {rel} est changée ou nouvelle dans le dossier de travail (git status)")
            if os.path.basename(rel).startswith("depart-"):
                problemes.append(f"{lot} : page depart-* {rel}")
            if rel in departs:
                problemes.append(f"{lot} : la page de départ {rel} est aussi changée")
            fac = x["facon"]
            if fac in ("nouveau", "ajout-a-part"):
                nouvelles += 1
                continue
            base = lire_base(rel)
            if base is None:
                problemes.append(f"{lot} : {rel} absente de {BASE}")
                continue
            travail = lire_travail(rel)
            if travail != base:
                problemes.append(f"{lot} : {rel} a changé depuis {BASE} dans le dossier de travail")
            attendu = F.facon(rel)
            if fac == "galerie":
                if attendu[1] != "galerie":
                    problemes.append(f"{lot} : {rel} donnée galerie, le test dit {attendu[1]}")
            elif fac == "copie":
                if attendu[1] != f"copie de {x['source']}":
                    problemes.append(f"{lot} : {rel} copie de {x['source']}, le test dit {attendu[1]}")
            elif attendu != (rel, fac):
                problemes.append(f"{lot} : {rel} donnée {fac}, le test dit {attendu}")
            ecran = _ecran(base)
            balisage = _sans_bande(base)
            for v in x["verifs"]:
                sorte = v[0]
                if sorte == "texte":
                    if _texte(v[1]) not in ecran:
                        problemes.append(f"{lot} {v[-1]} : « {v[1][:70]} » absent de l'écran de {rel} dans {BASE}")
                elif sorte == "retire":
                    for a in v[1]:
                        if _texte(a) not in ecran:
                            problemes.append(f"{lot} {v[-1]} : « {a[:70]} » (retiré) absent de l'écran de {rel} dans {BASE}")
                elif sorte in ("html", "html_retire"):
                    if v[1] not in balisage:
                        problemes.append(f"{lot} {v[-1]} : HTML `{v[1][:70]}` absent de {rel} dans {BASE}")
                elif sorte in ("ajout", "html_ajout"):
                    pass
                else:
                    problemes.append(f"{lot} {v[-1]} : vérification inconnue {sorte}")
        compte_lot[lot] = len(d["pages"])
        if len(d["pages"]) > LIMITE_PAGES:
            problemes.append(f"{lot} : {len(d['pages'])} pages ({LIMITE_PAGES} au plus)")
        if nouvelles > LIMITE_NOUVELLES:
            problemes.append(f"{lot} : {nouvelles} pages nouvelles ({LIMITE_NOUVELLES} au plus)")
    nouvelles_plan = sorted(rel for d in plan["lots"].values() for rel, x in d["pages"].items() if x["facon"] in ("nouveau", "ajout-a-part"))
    if nouvelles_plan != sorted(pages_nouvelles):
        problemes.append(f"pages nouvelles : plan {nouvelles_plan}, consignes {sorted(pages_nouvelles)}")
    # Le résumé des lots dit le nombre de pages de chaque lot.
    for lot, n in re.findall(r"^\| (W16[a-z]) \| [^|]+ \| (\d+) \|$", consignes, re.M):
        if compte_lot.get(lot) != int(n):
            problemes.append(f"résumé : {lot} a {compte_lot.get(lot)} pages, le résumé dit {n}")

# --- D. Classement ----------------------------------------------------------
with open(os.path.join(ICI, "classement.json"), encoding="utf-8") as f:
    classement = json.load(f)

nums = set()
compte = {}
noms_nouveaux = {os.path.basename(p) for p in pages_nouvelles}
for entree in classement:
    num = entree.get("num")
    if list(entree.keys()) != CLES:
        problemes.append(f"classement {num} : clés {list(entree.keys())}")
        continue
    if num in nums:
        problemes.append(f"classement {num} : numéro en double")
    nums.add(num)
    decision = entree["decision"]
    if decision not in DECISIONS:
        problemes.append(f"classement {num} : décision inconnue {decision!r}")
    compte[decision] = compte.get(decision, 0) + 1
    if decision in AVEC_LOT:
        if not entree["lot"]:
            problemes.append(f"classement {num} : « {decision} » sans lot")
        else:
            for lot in entree["lot"].split(" ; "):
                if lot not in lots_consignes:
                    problemes.append(f"classement {num} : lot {lot} absent des consignes")
    elif entree["lot"] is not None:
        problemes.append(f"classement {num} : « {decision} » avec un lot ({entree['lot']})")
    for morceau in entree["regle"].split(" ; "):
        if morceau not in citees:
            problemes.append(f"classement {num} : {morceau} sans fragment vérifié")
    texte = entree["element"] + " " + entree["raison"]
    for fichier, numero in re.findall(r"([a-z0-9-]+\.md):(\d+)", texte):
        ref = f"{fichier}:{numero}"
        if ref not in citees and ref not in perimees:
            problemes.append(f"classement {num} : {ref} cité dans le texte sans fragment vérifié")
    for section in re.findall(r"\b(W16[a-z]-\d+)\b", texte):
        if section not in sections_consignes:
            problemes.append(f"classement {num} : section {section} absente des consignes")
    for chemin in entree["deja_dessine"]:
        if os.path.basename(chemin).startswith("depart-"):
            problemes.append(f"classement {num} : page depart-* {chemin}")
        if not os.path.isfile(os.path.join(EC, chemin)):
            problemes.append(f"classement {num} : page introuvable {chemin}")
    for nom in set(re.findall(r"([\w.-]+\.html)", texte)):
        if nom in noms_nouveaux:
            continue
        existe = any(
            os.path.isfile(os.path.join(EC, d, nom))
            for d in [""] + [x for x in os.listdir(EC) if x.startswith("images-") or x == "site-public"]
        )
        if not existe:
            problemes.append(f"classement {num} : {nom} n'existe pas et n'est pas une page nouvelle des consignes")
for point in POINTS:
    if not any(n == point or (n.startswith(point) and n[len(point):].isalpha()) for n in nums):
        problemes.append(f"classement : point {point} sans entrée")
nommees = {nom for e in classement for nom in re.findall(r"([\w.-]+\.html)", e["element"] + " " + e["raison"])}
for p in pages_nouvelles:
    if os.path.basename(p) not in nommees:
        problemes.append(f"classement : la page nouvelle {p} n'est nommée par aucune entrée")

# --- Bilan ------------------------------------------------------------------
head = git("rev-parse", "--short", "HEAD").stdout.decode().strip()
print(f"base {BASE} = {head} ; {len(citees)} citations, {len(perimees)} renvois périmés, {len(classement)} entrées, {len(pages_nouvelles)} pages nouvelles")
for decision in sorted(compte):
    print(f"  {decision} : {compte[decision]}")
for lot in sorted(compte_lot):
    print(f"  {lot} : {compte_lot[lot]} pages")
print(f"  fichiers changés ou nouveaux dans le dossier de travail : {len(pages_w15)}")
for a in avertissements:
    print("AVERTISSEMENT", a)
for p in problemes:
    print("PROBLÈME", p)
print(f"{len(problemes)} problème(s), {len(non_lus)} texte(s) non lu(s)")
sys.exit(1 if problemes else 0)
