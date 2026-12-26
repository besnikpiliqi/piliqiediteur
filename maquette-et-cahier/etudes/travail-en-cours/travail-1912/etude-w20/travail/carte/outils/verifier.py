"""Vérification indépendante des propositions du passage à la carte.

Lancer : python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/verifier.py
Lit seulement : propositions-regles.json (la liste à appliquer), le dépôt (lecture seule) et les fichiers
de travail de la carte ; n'importe aucun script de construction. Applique les propositions dans une copie
(carte/essai-regles/), jamais dans le dépôt, et écrit le résultat dans carte/verification.txt."""
import itertools
import json
import os
import re
import shutil
import subprocess
from decimal import Decimal, ROUND_HALF_UP

DEPOT = "/home/user/piliqiediteur"
OUTILS = os.path.dirname(os.path.abspath(__file__))
CARTE = os.path.dirname(OUTILS)
ESSAI = os.path.join(CARTE, "essai-regles")
STOCKAGE = os.path.join(os.path.dirname(CARTE), "stockage", "propositions-finales-apres-carte.json")
AVANT = os.path.join(OUTILS, "critique", "avant")
LIMITE = 40000

sortie = []
erreurs = []


def dire(t=""):
    sortie.append(t)


def erreur(t):
    erreurs.append(t)
    dire("  ERREUR : " + t)


def lire_lignes(chemin):
    with open(chemin, encoding="utf-8") as fh:
        return fh.read().split("\n")


def court(rel):
    return rel.replace(".claude/rules/", "")


# ------------------------------------------------------------------ état du dépôt
def git(*args):
    try:
        return subprocess.run(["git", "-C", DEPOT, *args], capture_output=True, text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.SubprocessError) as e:
        return f"(git indisponible : {e})"


tete = git("log", "-1", "--format=%h %s")
modifs = git("status", "--porcelain", "--", ".claude", "CLAUDE.md")
dire("Vérification des propositions du passage à la carte")
dire("=" * 52)
dire(f"Dépôt lu (lecture seule) : {DEPOT}, commit {tete}")
dire(f"Règles modifiées dans le dépôt et non commitées : {'aucune' if not modifs else modifs}")
dire(f"Copie de travail : {ESSAI}")
dire("")

props = json.load(open(os.path.join(CARTE, "propositions-regles.json"), encoding="utf-8"))
fins = [p for p in props if p["ligne"] == "fin"]
dire(f"Propositions : {len(props)}, dont {len(fins)} lignes « fin »")
dire("")

# ------------------------------------------------------------------ (a) chaque « ancien » est la ligne actuelle
dire("(a) Chaque « ancien » est exactement la ligne de ce numéro dans le fichier actuel")
regles = sorted(".claude/rules/" + n for n in os.listdir(os.path.join(DEPOT, ".claude/rules")) if n.endswith(".md"))
tous = sorted(set(regles) | {"CLAUDE.md", ".claude/feuille-de-route.md"} | {p["fichier"] for p in props})
base = {}
for rel in tous:
    chemin = os.path.join(DEPOT, rel)
    if not os.path.isfile(chemin):
        erreur(f"fichier introuvable dans le dépôt : {rel}")
        continue
    base[rel] = lire_lignes(chemin)
vues = set()
n_ok = 0
for i, p in enumerate(props):
    for cle in ("fichier", "ligne", "ancien", "nouveau", "raison"):
        if cle not in p:
            erreur(f"n° {i} : champ « {cle} » absent")
    rel, ln = p["fichier"], p["ligne"]
    if "\n" in p["nouveau"] or "\r" in p["nouveau"]:
        erreur(f"n° {i} ({court(rel)} {ln}) : saut de ligne dans « nouveau »")
    if not p["nouveau"].strip():
        erreur(f"n° {i} ({court(rel)} {ln}) : « nouveau » vide")
    if not p["raison"].strip():
        erreur(f"n° {i} ({court(rel)} {ln}) : raison vide")
    if ln == "fin":
        if p["ancien"] != "":
            erreur(f"n° {i} ({court(rel)} fin) : « ancien » non vide")
        continue
    if not isinstance(ln, int):
        erreur(f"n° {i} : ligne ni entière ni « fin » : {ln!r}")
        continue
    if (rel, ln) in vues:
        erreur(f"n° {i} : deux propositions pour {court(rel)} l. {ln}")
    vues.add((rel, ln))
    ls = base.get(rel, [])
    if not 1 <= ln <= len(ls):
        erreur(f"n° {i} : ligne {ln} hors de {court(rel)} ({len(ls)} lignes)")
        continue
    if ls[ln - 1] != p["ancien"]:
        erreur(f"n° {i} : {court(rel)} l. {ln} : « ancien » différent de la ligne actuelle")
        continue
    if p["nouveau"] == p["ancien"]:
        erreur(f"n° {i} : {court(rel)} l. {ln} : rien ne change")
        continue
    n_ok += 1
dire(f"  {n_ok} lignes sur {len(props) - len(fins)} : « ancien » exact")
dire("")

# ------------------------------------------------------------------ application dans la copie
if os.path.isdir(ESSAI):
    shutil.rmtree(ESSAI)


def appliquer(liste):
    res = {rel: list(ls) for rel, ls in base.items()}
    for p in liste:
        if p["ligne"] != "fin" and p["fichier"] in res and isinstance(p["ligne"], int) and 1 <= p["ligne"] <= len(res[p["fichier"]]):
            res[p["fichier"]][p["ligne"] - 1] = p["nouveau"]
    ajout = {}
    for p in liste:
        if p["ligne"] == "fin":
            ajout.setdefault(p["fichier"], []).append(p["nouveau"])
    for rel, nouvelles in ajout.items():
        ls = res[rel]
        res[rel] = (ls[:-1] + nouvelles + [""]) if ls and ls[-1] == "" else (ls + nouvelles)
    return res, ajout


essai, ajouts = appliquer(props)
for rel, ls in essai.items():
    d = os.path.join(ESSAI, rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    with open(d, "w", encoding="utf-8") as fh:
        fh.write("\n".join(ls))

# ------------------------------------------------------------------ (b) nombre de lignes
dire("(b) Chaque fichier existant garde son nombre de lignes, plus ses lignes « fin »")
n_fich = 0
for rel in sorted(essai):
    attendu = len(base[rel]) + len(ajouts.get(rel, []))
    if len(essai[rel]) != attendu:
        erreur(f"{court(rel)} : {len(essai[rel])} lignes au lieu de {attendu}")
        continue
    changees = {p["ligne"] for p in props if p["fichier"] == rel and p["ligne"] != "fin"}
    fin_base = len(base[rel]) - (1 if base[rel] and base[rel][-1] == "" else 0)
    for k in range(fin_base):
        if (k + 1) not in changees and essai[rel][k] != base[rel][k]:
            erreur(f"{court(rel)} l. {k + 1} : changée sans proposition")
    n_fich += 1
touches = sorted({p["fichier"] for p in props})
dire(f"  {n_fich} fichiers contrôlés ({len(touches)} touchés par les propositions) ; lignes « fin » : "
     + ", ".join(f"{court(r)} +{len(v)}" for r, v in sorted(ajouts.items())))
dire("")

# ------------------------------------------------------------------ (c) tailles
dire("(c) Chaque fichier de règles reste sous 40 000 caractères (len() de Python, comme wc -m en UTF-8)")
tailles = []
for rel in regles:
    n = len("\n".join(essai[rel]))
    tailles.append((n, rel))
    if n >= LIMITE:
        erreur(f"{court(rel)} : {n} caractères")
tailles.sort(reverse=True)
for n, rel in tailles[:6]:
    avant = len("\n".join(base[rel]))
    dire(f"  {n:6d}  {court(rel)} (aujourd'hui {avant})")
dire(f"  CLAUDE.md : {len(chr(10).join(essai['CLAUDE.md']))} caractères ; feuille-de-route.md : {len(chr(10).join(essai['.claude/feuille-de-route.md']))} (hors de la limite des fichiers de règles)")
dire("")

# ------------------------------------------------------------------ (d) noms de formules
dire("(d) Aucun nom de formule ne reste dans les règles, hors d'un sens qui n'est pas une formule")
NOMS = re.compile(r"\b(Simple|Essentielle|Étendue|Complète)\b")
# Les quatre noms n'ont aucun autre sens permis dans les règles : toute occurrence est une erreur.
n_noms = 0
for rel in sorted(essai):
    for k, l in enumerate(essai[rel], 1):
        for m in NOMS.finditer(l):
            n_noms += 1
            erreur(f"{court(rel)} l. {k} : « {m.group(0)} » : …{l[max(0, m.start() - 60):m.end() + 60]}…")
dire(f"  Simple, Essentielle, Étendue, Complète : {n_noms} occurrence(s) après application")
# Le mot « formule » : chaque occurrence doit avoir un sens permis, listé ici avec son contexte.
SENS = [
    ("nom du fichier abonnements-formules.md", re.compile(r"abonnements-formules\.md")),
    ("la carte : PILIQI n'a pas de formule", re.compile(r"PILIQI n'a pas de formule")),
    ("tableur : une cellule n'est jamais une formule", re.compile(r"aucune formule|comme une formule|jamais comme une formule")),
    ("hébergement : formule à prix unique", re.compile(r"formule à prix unique|formule de 120,00 €|la formule ne se vend pas|« Une formule à prix unique")),
    ("prix de vente : formule d'arrondi du barème", re.compile(r"selon la formule que l'établissement|La formule se calcule|Ces trois formules|Quand la formule donnerait|sa formule y tombe|même formule \(l'euro|avant la formule|quand la formule donnerait")),
    ("TVA : formule de calcul de la répartition", re.compile(r"suit la même formule, avec R'")),
]
MOT = re.compile(r"\b[Ff]ormules?\b")
compte_sens = {}
for rel in sorted(essai):
    for k, l in enumerate(essai[rel], 1):
        for m in MOT.finditer(l):
            fen = l[max(0, m.start() - 70):m.end() + 70]
            trouve = None
            for nom, rx in SENS:
                for mm in rx.finditer(l):
                    if mm.start() - 5 <= m.start() <= mm.end() + 5 or (mm.start() <= m.start() < mm.end()):
                        trouve = nom
                        break
                if trouve:
                    break
            if trouve is None:
                erreur(f"{court(rel)} l. {k} : « formule » sans sens permis : …{fen}…")
            else:
                compte_sens.setdefault(trouve, []).append(f"{court(rel)} l. {k}")
for nom, lieux in compte_sens.items():
    dire(f"  « formule » au sens « {nom} » : {len(lieux)} ({', '.join(sorted(set(lieux)))})")
for rel in sorted(essai):
    for k, l in enumerate(essai[rel], 1):
        for ancre in ("« Abonnements · formules »", "« Changer votre formule et vos options »", "« Une formule propre à une société »",
                      "« Dans la Complète, le propriétaire choisit »", "« Dans les autres formules »", "formule propre"):
            if ancre in l:
                erreur(f"{court(rel)} l. {k} : titre ou ancre des formules encore cité : {ancre}")
dire("")

# ------------------------------------------------------------------ renvois « Titre », « Ancre »
dire("Renvois « Titre », « Ancre » : aucun nouveau renvoi cassé")
RENVOI = re.compile(r"« ([^«»]+?) », « ((?:[^«»]|« [^«»]* »)+?) »")


def titres(textes):
    t = {}
    for rel in regles:
        for l in textes[rel]:
            if l.startswith("# "):
                t[l[2:].strip()] = rel
                break
    return t


def casses(textes):
    ti = titres(textes)
    res = set()
    for rel, ls in textes.items():
        for l in ls:
            for m in RENVOI.finditer(l):
                if m.group(1) in ti and m.group(2) not in "\n".join(textes[ti[m.group(1)]]):
                    res.add((court(rel), m.group(1), m.group(2)))
    return res


c_avant, c_apres = casses(base), casses(essai)
for c in sorted(c_apres - c_avant):
    erreur(f"renvoi cassé par les propositions : {c}")
dire(f"  cassés avant : {len(c_avant)} (hors du sujet, inchangés) ; après : {len(c_apres)} ; nouveaux : {len(c_apres - c_avant)}")
dire("")

# ------------------------------------------------------------------ défauts de la critique, un par un
dire("Défauts de la critique : contrôles sur les textes")


def prop(rel_fin, debut=None, ligne=None):
    for p in props:
        if p["fichier"].endswith(rel_fin) and ((ligne is not None and p["ligne"] == ligne) or (debut is not None and p["nouveau"].lstrip().startswith(debut))):
            return p
    erreur(f"proposition introuvable : {rel_fin} {ligne or debut}")
    return {"nouveau": "", "raison": ""}


def doit(cond, texte):
    if cond:
        dire("  ok : " + texte)
    else:
        erreur(texte)


plafond = prop("abonnements-formules.md", debut="- Plafond (")
doit("n'existe que si, au moins un jour compté" in plafond["nouveau"] and "quand la somme de ces lignes dépasse le montant plafonné, une ligne" not in plafond["nouveau"],
     "1 · la ligne « Plafond » n'existe que si un jour compté dépasse 79 €")
doit("77,50 + 4,00" not in plafond["nouveau"] and "71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT" in plafond["nouveau"],
     "1 · l'exemple 77,50 − 2,50 = 75,00 est gardé")
md = open(os.path.join(CARTE, "propositions-regles.md"), encoding="utf-8").read()
w28 = md.split("## Lignes qui attendent la page dédiée", 1)[-1].split("\n## ", 1)[0]
doit("l. 99 à 102" in w28 and "cabinets.md" in w28, "2 · cabinets.md l. 99 à 102 dans « attend W28 »")
for ln in (99, 100, 101):
    p = prop("cabinets.md", ligne=ln)
    doit("Complète" not in p["nouveau"] and "formule" not in p["nouveau"] and ("selon son abonnement" in p["nouveau"] or (ln == 99 and "aucun choix de son abonnement" in p["nouveau"])),
         f"2 · cabinets.md l. {ln} : plus aucun mot des formules, rien de l'abonnement du cabinet décidé")
doit(not any(p["fichier"].endswith("cabinets.md") and p["ligne"] == 102 for p in props), "2 · cabinets.md l. 102 gardée telle quelle")
p = prop("declaration-de-tva.md", ligne=52)
doit("qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note" in p["nouveau"],
     "3 · declaration-de-tva.md l. 52 : la société avec « TVA en temps réel », le cabinet pour sa propre TVA sans fonction")
doit("declaration-de-tva.md l. 52, partie cabinet" in w28 and "comptabilite.md l. 15, partie cabinet" in w28,
     "3 · declaration-de-tva.md l. 52 et comptabilite.md l. 15 (parties cabinet) dans « attend W28 »")
cons = open(os.path.join(CARTE, "consignes-ecrans.md"), encoding="utf-8").read()
for page in ("images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html",
             "images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html",
             "images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html",
             "images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html",
             "images-module-24/N24-confirmation-verifie-apres-appel-alerte.html",
             "images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html",
             "images-module-26/E26.6-journal-d-audit-heure-repetee.html"):
    doit(f"- `{page}` :" in cons, f"4 et 5 · consigne pour {page}")
doit("Page retirée : le stock bas est dans le forfait" in cons and "lien n° 34" in cons, "4 · N5.13 « formule légère » retirée, avec ses liens")
calculs = {c["nom"]: c for c in json.load(open(os.path.join(CARTE, "travail-propositions", "calculs.json"), encoding="utf-8"))}
troc = [c for n, c in calculs.items() if n.startswith("Troc Multimédia")]
doit(len(troc) == 1 and troc[0]["ht"] == "47,00 €" and troc[0]["ttc"] == "56,40 €" and "56,40 € TTC restent dus" in cons,
     "5 · Troc Multimédia : 47,00 € HT, 56,40 € TTC, calculé et repris par E24.10")
ann = cons.split("## Annotations et index à réécrire", 1)[-1].split("\n## ", 1)[0]
for page in ("E6.11-paiement-en-ligne-choisi", "E6.11-paiement-en-ligne-sans-compte-stripe", "N11.14-bilan-d-ouverture", "N11.15-faire-r-lemoine",
             "E5.9-prix-de-vente.html", "E5.9-prix-de-vente-lecture-seule", "E5.4-liste-achats.html", "E5.4-liste-achats-lecture-seule",
             "E5.4-liste-achats-vide", "N7.15-guichet-unique-oss", "E7.9-tva-de-la-societe-guichet-unique", "N24.11-societe-invitee-par-son-cabinet",
             "images-module-05/index.html", "images-module-11/index.html", "images-module-13/index.html", "images-module-24/index.html",
             "images-module-25/index.html"):
    if page not in ann:
        erreur(f"6 · annotation ou index absent : {page}")
doit("Les annotations et les index de partie qui citent une formule se réécrivent" in cons, "6 · ligne commune des annotations et 17 pages listées")
for nom, chemin in (("propositions-regles.md", "propositions-regles.md"), ("propositions-regles.json", "propositions-regles.json"),
                    ("releve-regles.md", "releve-regles.md"), ("releve-regles.json", "releve-regles.json"),
                    ("consignes-ecrans.md", "consignes-ecrans.md"), ("questions.md", "questions.md")):
    t = open(os.path.join(CARTE, chemin), encoding="utf-8").read()
    for mauvais in ("Cette fonction n'est pas dans votre forfait", "Hors de votre forfait", "fenêtre avant un ajout inutile", "Ajouter « [fonction] »"):
        if mauvais in t:
            erreur(f"7 et 9 · « {mauvais} » encore dans {nom}")
dire("  ok : 7 et 9 · ni « Cette fonction n'est pas dans votre forfait », ni « Hors de votre forfait », ni « fenêtre avant un ajout inutile »")
qu = open(os.path.join(CARTE, "questions.md"), encoding="utf-8").read()
doit("Où : abonnements-formules.md l. 19 (le prix)" in qu, "8 · Q1 renvoie à abonnements-formules.md l. 19, où est le prix")
doit("QW27-6" in qu and "## Q18 ·" in qu, "7 et 9 · QW27-6 tranchée dans Q11 ; Q18 pour le texte du refus")
fp = prop("abonnements-formules.md", debut="- Fonctions prises et garde commune")
for mot in ("le plafond de 79 €", "la remise de 15 % à l'année", "celui d'une facture au-delà", "1 établissement, 1 compte en plus du propriétaire, 20 factures par mois",
            "`tarifs_propres`", "sécurité au niveau des lignes", "filtre explicite et testé"):
    if mot not in fp["nouveau"]:
        erreur(f"10 · « {mot} » absent de « Fonctions prises »")
dire("  ok : 10 · `tarifs_abonnement` liste ses valeurs ; le forfait propre a sa table `tarifs_propres`")
PLACE = ("une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction "
         "de chaque dépôt compté et de chaque effacement qui retire un fichier compté")
lieux = [p for p in props if PLACE in p["nouveau"]]
doit(sorted(court(p["fichier"]) for p in lieux) == ["abonnements-formules.md", "emails-audit-fichiers.md", "tables-de-la-base.md"],
     "11 · une seule phrase pour la place utilisée, dans les trois lignes")
tb = [p for p in props if p["fichier"].endswith("tables-de-la-base.md")]
doit([p["nouveau"].split(" (")[0] for p in tb] == ["## Tables de l'abonnement", "- Abonnement"], "11 · la ligne de tables-de-la-base.md a sa section, hors de « Modèles »")
for p in props:
    t = p["nouveau"].lstrip(" ")
    for m in re.finditer(r"\S  +\S| [,.](?![.\d])", t):
        erreur(f"12 · espace en trop : {court(p['fichier'])} l. {p['ligne']} : …{t[max(0, m.start() - 30):m.end() + 30]}…")
dire("  ok : 12 · aucun espace en trop dans les textes nouveaux" if not any("12 ·" in e for e in erreurs) else "  12 · voir les erreurs")
cab = prop("abonnements-formules.md", ligne=27)
doit(cab["nouveau"].endswith("(décision de l'éditeur).") and "décision de Claude" not in cab["nouveau"], "13 · « un cabinet n'a jamais « Votre comptable » » : décision de l'éditeur")
inutile = prop("abonnements-formules.md", debut="- Ce qui ne sert pas")
doit("remboursement forfaitaire agricole" in inutile["nouveau"] and "exonérée de TVA" in inutile["nouveau"] and "remboursement forfaitaire agricole" in qu,
     "14 · « TVA en temps réel » grisée aussi au remboursement forfaitaire agricole et en activité exonérée (règle et Q11)")
de = lire_lignes(os.path.join(CARTE, "decision-editeur.md"))
doit(all("l. 55" in de[n - 1] for n in (6, 43, 47)), "15 · decision-editeur.md l. 6, 43 et 47 marquées « remplacée par la l. 55 »")
re_md = open(os.path.join(CARTE, "releve-ecrans.md"), encoding="utf-8").read()
doit("### Stock (remplace" not in re_md and "### Stock des produits (dans le forfait" in re_md and "### Caisse au comptoir (étude W27, remplacée par decision-editeur.md l. 55" in re_md,
     "15 · familles « Stock » et « Caisse au comptoir » du relevé des écrans marquées")
pl = prop("emails-audit-fichiers.md", debut="- Place des fichiers déposés")
doit("que la loi fait garder" not in pl["nouveau"] and "les pièces du livre de police, les pièces de la vérification de la société, les pièces d'un chantier, l'attestation d'assurance" in pl["nouveau"]
     and "loi oblige" not in qu, "16 · exclusions nommées une à une, sans « que la loi fait garder »")
c17 = prop("comptabilite.md", ligne=17)
doit("« Comptabilité » (ligne 15), et donc « Charges »" in c17["raison"], "17 · raison de comptabilite.md l. 17")
cc = prop("abonnements-formules.md", ligne=24)
doit("la marge brute et les meilleurs produits" in cc["nouveau"], "18 · « Chiffres clés » : les meilleurs produits")
DATES = re.compile(r"(décision de l'éditeur du|du \d{1,2}/\d{1,2}/20\d\d\)|\b\d{1,2}/12\b|séance)")
for p in props:
    if DATES.search(p["nouveau"]):
        erreur(f"date de décision dans {court(p['fichier'])} {p['ligne']}")
dire("  ok : aucune date de décision dans les textes nouveaux" if not any("date de décision" in e for e in erreurs) else "  dates : voir les erreurs")
dire("")

# ------------------------------------------------------------------ plafond : essai de tous les cas
dire("Plafond : tous les cas d'un mois (forfait, 512 jeux de fonctions, une fonction ajoutée n'importe quel jour, mois de 28 à 31 jours, société comptée tout le mois, 26 ou 13 jours)")
FONCTIONS = [800, 800, 500, 500, 500, 800, 1500, 1500, 2000]
FORFAIT, PLAF = 1300, 7900


def arr(x):
    return int(Decimal(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


cas = fausses_avant = positives = sans_jour = mauvais_total = trop_plein = 0
ecart_max = 0
for jm in (28, 29, 30, 31):
    for js in sorted({jm, 26, 13}):
        for r in range(10):
            for jeu in itertools.combinations(range(9), r):
                p0 = FORFAIT + sum(FONCTIONS[i] for i in jeu)
                lignes0 = [arr(Decimal(FORFAIT) * js / jm)] + [arr(Decimal(FONCTIONS[i]) * js / jm) for i in jeu]
                ajouts = [(None, None)] + [(a, d) for a in range(9) if a not in jeu for d in range(1, js + 1)]
                for a, d in ajouts:
                    cas += 1
                    if a is None:
                        lignes, p1, jours_avant, jours_apres = lignes0, p0, js, 0
                    else:
                        jours_apres = js - d + 1
                        jours_avant = d - 1
                        p1 = p0 + FONCTIONS[a]
                        lignes = lignes0 + [arr(Decimal(FONCTIONS[a]) * jours_apres / jm)]
                    somme = sum(lignes)
                    plafonne = arr(Decimal(jours_avant * min(p0, PLAF) + jours_apres * min(p1, PLAF)) / jm)
                    depasse = (jours_avant > 0 and p0 > PLAF) or (jours_apres > 0 and p1 > PLAF)
                    ligne_plafond = plafonne - somme if (depasse and somme > plafonne) else 0
                    if not depasse and somme > plafonne:
                        fausses_avant += 1
                    if ligne_plafond > 0:
                        positives += 1
                    if ligne_plafond and not depasse:
                        sans_jour += 1
                    total = somme + ligne_plafond
                    if ligne_plafond and total != plafonne:
                        mauvais_total += 1
                    if js == jm and a is None and total > PLAF:
                        trop_plein += 1
                    if not depasse:
                        ecart_max = max(ecart_max, total - arr(Decimal(PLAF) * js / jm))
doit(positives == 0, f"aucune ligne du plafond positive ({cas} cas)")
doit(sans_jour == 0, "aucune ligne du plafond sans un jour au-delà de 79 €")
doit(mauvais_total == 0, "avec la ligne du plafond, le total est le montant plafonné")
doit(trop_plein == 0, "un mois entier ne dépasse jamais 79,00 € HT pour le forfait et les fonctions")
dire(f"  la règle d'avant la critique aurait mis une fausse ligne du plafond dans {fausses_avant} de ces cas ; la règle corrigée, dans aucun")
dire(f"  sans aucun jour au-delà de 79 €, l'arrondi ligne par ligne peut dépasser 79 € × jours ÷ jours du mois d'au plus {ecart_max} centime(s) (jour à 79 € pile)")
fichier_avant = os.path.join(AVANT, "calculs.json")
if os.path.isfile(fichier_avant):
    av = {c["nom"]: c for c in json.load(open(fichier_avant, encoding="utf-8"))}
    changes = [n for n in av if av[n] != calculs.get(n)]
    doit(not changes, f"calculs.json : les {len(av)} montants d'avant la critique sont inchangés (nouveau : Troc Multimédia)")
dire("")

# ------------------------------------------------------------------ étude du stockage, qui s'applique après la carte
dire("Étude du stockage (propositions-finales-apres-carte.json, appliquée après la carte) : ses « ancien » contre la carte corrigée")
if os.path.isfile(STOCKAGE):
    st = json.load(open(STOCKAGE, encoding="utf-8"))
    avant_props = os.path.join(AVANT, "propositions-regles.json")
    carte_avant = appliquer(json.load(open(avant_props, encoding="utf-8")))[0] if os.path.isfile(avant_props) else None
    a_refaire = []
    for o in st:
        rel = o["fichier"]
        if rel.startswith(DEPOT + "/"):
            rel = rel[len(DEPOT) + 1:]
        if rel not in essai and ".claude/rules/" + rel in essai:
            rel = ".claude/rules/" + rel
        if o["ligne"] == "fin":
            continue
        if rel not in essai:
            dire(f"  fichier de l'étude du stockage hors des règles d'aujourd'hui : {rel} l. {o['ligne']}")
            continue
        ln = o["ligne"]
        ici = essai[rel][ln - 1] if 1 <= ln <= len(essai[rel]) else None
        if ici != o["ancien"]:
            avant_ok = carte_avant is not None and 1 <= ln <= len(carte_avant[rel]) and carte_avant[rel][ln - 1] == o["ancien"]
            a_refaire.append((court(rel), ln, "changée par la critique" if avant_ok else "ne correspondait déjà pas avant la critique"))
    for rel, ln, pourquoi in a_refaire:
        dire(f"  à refaire dans l'étude du stockage : {rel} l. {ln} ({pourquoi})")
    dire(f"  {len(a_refaire)} objet(s) à refaire sur {sum(1 for o in st if o['ligne'] != 'fin')} lignes numérotées ; ce n'est pas une erreur de la carte : l'étude du stockage se rebâtit sur ce fichier avant d'être appliquée")
else:
    dire("  fichier de l'étude du stockage introuvable : rien à comparer")
dire("")

# ------------------------------------------------------------------ résultat
dire("=" * 52)
dire(f"RÉSULTAT : {len(erreurs)} erreur(s)")
for e in erreurs:
    dire("  - " + e)
with open(os.path.join(CARTE, "verification.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(sortie) + "\n")
print("\n".join(sortie))
