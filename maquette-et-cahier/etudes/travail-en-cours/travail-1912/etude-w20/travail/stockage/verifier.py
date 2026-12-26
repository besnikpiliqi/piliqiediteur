"""Vérification mécanique des propositions finales (place des documents déposés et « Stockage »).

Lancer : python3 -I verifier.py   (n'écrit que dans essai/ et verification.txt, à côté de ce fichier)

Pour chacune des deux versions, qui ne se cumulent jamais :
- « tete »  : propositions-finales.json, sur une copie des règles du dépôt (HEAD) ;
- « carte » : propositions-finales-apres-carte.json, sur une copie des règles du dépôt où les propositions
  de la carte (copie figée final/carte-propositions-regles.json) sont d'abord appliquées.
Contrôles : ligne existante et texte exactement « ancien » ; pas deux objets sur une ligne ; aucun saut de ligne
dans une ligne en place ; après application sur la copie, chaque ligne existante au même numéro, inchangée hors
les lignes en place ; chaque fichier de règles sous 40 000 caractères ; renvois résolus ; aucun renvoi cassé de
plus qu'avant ; vocabulaire ; reprise des corrections de la relecture ; dépôt inchangé.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = "/home/user/piliqiediteur"
REGLES = os.path.join(DEPOT, ".claude/rules")
ESSAI = os.path.join(ICI, "essai")
CARTE_JSON = os.path.join(ICI, "final", "carte-propositions-regles.json")
CARTE_SHA = "99d7e365f2d85c6a0ab638a82b8d170870d6569eb6591bdf90c172fed0ff5f06"
SIMULATION = os.path.join(os.path.dirname(ICI), "carte", "travail-propositions", "simulation")
CORRECTIONS = os.path.join(ICI, "critique-outils", "corrections.json")
NOUVEAU = "place-des-documents.md"
LIMITE = 40000

sortie = []
erreurs = []


def dire(*a):
    sortie.append(" ".join(str(x) for x in a))


def empreinte_depot():
    h = hashlib.sha256()
    for n in sorted(os.listdir(REGLES)):
        if not os.path.isfile(os.path.join(REGLES, n)):
            continue
        with open(os.path.join(REGLES, n), "rb") as fh:
            h.update(n.encode() + b"\0" + fh.read())
    with open(os.path.join(DEPOT, "CLAUDE.md"), "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", DEPOT, *args], capture_output=True, text=True).stdout.strip()


def court(rel):
    return rel[len(".claude/rules/"):] if rel.startswith(".claude/rules/") else rel


def chemin(racine, nom):
    return os.path.join(racine, "CLAUDE.md") if nom == "CLAUDE.md" else os.path.join(racine, ".claude", "rules", nom)


def lire_depot():
    t = {}
    for n in os.listdir(REGLES):
        if n.endswith(".md"):
            with open(os.path.join(REGLES, n), encoding="utf-8") as fh:
                t[n] = fh.read().split("\n")
    with open(os.path.join(DEPOT, "CLAUDE.md"), encoding="utf-8") as fh:
        t["CLAUDE.md"] = fh.read().split("\n")
    return t


def ecrire(racine, textes):
    if os.path.isdir(racine):
        shutil.rmtree(racine)
    for nom, ls in textes.items():
        p = chemin(racine, nom)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write("\n".join(ls))


def relire(racine):
    t = {}
    d = os.path.join(racine, ".claude", "rules")
    for n in os.listdir(d):
        with open(os.path.join(d, n), encoding="utf-8") as fh:
            t[n] = fh.read().split("\n")
    with open(os.path.join(racine, "CLAUDE.md"), encoding="utf-8") as fh:
        t["CLAUDE.md"] = fh.read().split("\n")
    return t


def appliquer_carte(base, props):
    res = {k: list(v) for k, v in base.items()}
    perimees = []
    for p in props:
        f = court(p["fichier"])
        if p["ligne"] == "fin" or f not in res:
            continue
        if res[f][p["ligne"] - 1] != p["ancien"]:
            perimees.append((f, p["ligne"]))
            continue
        res[f][p["ligne"] - 1] = p["nouveau"]
    fins = {}
    for p in props:
        if p["ligne"] == "fin" and court(p["fichier"]) in res:
            fins.setdefault(court(p["fichier"]), []).append(p["nouveau"])
    for f, aj in fins.items():
        ls = res[f]
        res[f] = ls[:-1] + aj + [""] if ls and ls[-1] == "" else ls + aj
    return res, perimees


# ------------------------------------------------------------------ renvois
R_VOIR = re.compile(r"voir « ([^»]+) »((?:, « [^»]+ »)*(?: et « [^»]+ »)?)")
R_LOCAL = re.compile(r"\((ci-dessus|ci-dessous), ((?:« [^»]+ »(?:, | et )?)+)")
R_LOCAL2 = re.compile(r"« ([^»]+) » \((ci-dessus|ci-dessous)\)")
R_ANCRE = re.compile(r"« ([^»]+) »")


def titres(t):
    d = {}
    for f, ls in t.items():
        for l in ls:
            if l.startswith("# "):
                d[l[2:].strip()] = f
                break
    return d


def debuts(ls, s):
    out = []
    for i, l in enumerate(ls):
        x = l.lstrip()
        if x.startswith("- "):
            x = x[2:]
        if x.startswith(s):
            out.append(i + 1)
    return out


def renvois_de_ligne(t, ti, f, n, texte):
    """Renvois cassés d'une ligne : liste de chaînes."""
    casses = []
    for m in R_VOIR.finditer(texte):
        T = m.group(1)
        if T not in ti:
            casses.append(f"titre absent « {T} »")
            continue
        for a in R_ANCRE.findall(m.group(2) or ""):
            if not debuts(t[ti[T]], a):
                casses.append(f"ancre absente « {T} », « {a} »")
    for m in R_LOCAL.finditer(texte):
        sens = m.group(1)
        for a in R_ANCRE.findall(m.group(2)):
            r = debuts(t[f], a)
            if not r:
                casses.append(f"ancre locale absente « {a} »")
            elif sens == "ci-dessus" and not any(x < n for x in r):
                casses.append(f"pas au-dessus « {a} »")
            elif sens == "ci-dessous" and not any(x > n for x in r):
                casses.append(f"pas au-dessous « {a} »")
    for m in R_LOCAL2.finditer(texte):
        a, sens = m.group(1), m.group(2)
        r = debuts(t[f], a)
        if not r:
            casses.append(f"ancre locale absente « {a} »")
        elif sens == "ci-dessus" and not any(x < n for x in r):
            casses.append(f"pas au-dessus « {a} »")
        elif sens == "ci-dessous" and not any(x > n for x in r):
            casses.append(f"pas au-dessous « {a} »")
    return casses


def tous_les_casses(t):
    ti = titres(t)
    res = {}
    for f, ls in t.items():
        for i, l in enumerate(ls):
            for c in renvois_de_ligne(t, ti, f, i + 1, l):
                res[(f, c)] = res.get((f, c), 0) + 1
    return res


# ------------------------------------------------------------------ une version
def verifier_version(nom, base, props_chemin):
    dire("")
    dire("=" * 78)
    dire(f"Version « {nom} » : {os.path.basename(props_chemin)}")
    dire("=" * 78)
    with open(props_chemin, encoding="utf-8") as fh:
        props = json.load(fh)
    ok = True
    cles = {"fichier", "ligne", "ancien", "nouveau", "raison"}
    racine_base = os.path.join(ESSAI, nom, "avant")
    racine_apres = os.path.join(ESSAI, nom, "apres")
    ecrire(racine_base, base)
    copie = relire(racine_base)  # on travaille sur la copie écrite, jamais sur le dépôt
    if copie != base:
        erreurs.append(f"{nom} : copie différente de sa base")
    vus = set()
    par_fichier = {}
    for i, p in enumerate(props):
        if set(p) != cles:
            erreurs.append(f"{nom} objet {i} : clés {sorted(p)}")
        f = p["fichier"]
        par_fichier.setdefault(f, [0, 0])
        if p["ligne"] == "fin":
            par_fichier[f][1] += 1
            if p["ancien"] != "":
                erreurs.append(f"{nom} objet {i} : « fin » avec un ancien")
            continue
        par_fichier[f][0] += 1
        n = p["ligne"]
        if (f, n) in vus:
            erreurs.append(f"{nom} objet {i} : deux objets sur {f}:{n}")
        vus.add((f, n))
        if f not in copie or not (1 <= n <= len(copie[f])):
            erreurs.append(f"{nom} objet {i} : ligne absente {f}:{n}")
            ok = False
            continue
        if copie[f][n - 1] != p["ancien"]:
            erreurs.append(f"{nom} objet {i} : {f}:{n} n'est pas exactement « ancien »")
            ok = False
        if "\n" in p["nouveau"] or "\r" in p["nouveau"]:
            erreurs.append(f"{nom} objet {i} : saut de ligne dans la ligne en place {f}:{n}")
        if p["nouveau"] == p["ancien"]:
            erreurs.append(f"{nom} objet {i} : rien ne change {f}:{n}")
        if copie[f].count(p["ancien"]) != 1:
            dire(f"  note : {f}:{n} : la même ligne paraît {copie[f].count(p['ancien'])} fois dans le fichier (le numéro la désigne)")
    dire(f"Objets : {len(props)} (en place {sum(v[0] for v in par_fichier.values())}, à la fin {sum(v[1] for v in par_fichier.values())})")
    for f in sorted(par_fichier):
        dire(f"  {f} : {par_fichier[f][0]} en place, {par_fichier[f][1]} à la fin")
    dire(f"Ligne existante et texte exactement « ancien » : {'oui, pour chaque objet en place' if ok else 'NON'}")
    # application sur la copie
    res = {k: list(v) for k, v in copie.items()}
    for p in props:
        if p["ligne"] != "fin":
            res[p["fichier"]][p["ligne"] - 1] = p["nouveau"]
    fins = {}
    for p in props:
        if p["ligne"] == "fin":
            fins.setdefault(p["fichier"], []).append(p["nouveau"])
    for f, aj in fins.items():
        ls = res.get(f, [""])
        res[f] = ls[:-1] + aj + [""] if ls and ls[-1] == "" else ls + aj
    ecrire(racine_apres, res)
    res = relire(racine_apres)  # relu : un objet « fin » sur plusieurs lignes devient ses lignes
    # lignes gardées au même numéro
    en_place = {(p["fichier"], p["ligne"]): p["nouveau"] for p in props if p["ligne"] != "fin"}
    garde = True
    for f, ls in copie.items():
        r = res[f]
        dern = len(ls) - 1 if ls and ls[-1] == "" else len(ls)
        for k in range(dern):
            attendu = en_place.get((f, k + 1), ls[k])
            if k >= len(r) or r[k] != attendu:
                erreurs.append(f"{nom} : {f}:{k + 1} a bougé ou changé")
                garde = False
                break
    dire(f"Chaque fichier garde ses lignes existantes au même numéro : {'oui' if garde else 'NON'}")
    if NOUVEAU in copie:
        erreurs.append(f"{nom} : {NOUVEAU} existe déjà")
    # tailles
    dire("Tailles après application (caractères, len Python = wc -m en UTF-8) :")
    for f in sorted(set(p["fichier"] for p in props)):
        avant = len("\n".join(copie[f])) if f in copie else 0
        apres = len("\n".join(res[f]))
        regle = f != "CLAUDE.md"
        etat = "" if not regle else ("sous 40 000" if apres < LIMITE else "TROP LONG")
        if regle and apres >= LIMITE:
            erreurs.append(f"{nom} : {f} {apres} caractères")
        dire(f"  {f} : {avant} -> {apres} ({len(copie.get(f, [''])) - 1} -> {len(res[f]) - 1} lignes) {etat}")
    # renvois des lignes proposées
    ti = titres(res)
    lignes_proposees = []
    for (f, n), t in en_place.items():
        lignes_proposees.append((f, n, t))
    for f in fins:
        debut = (len(copie[f]) - 1) if f in copie and copie[f][-1] == "" else len(copie.get(f, []))
        for k in range(debut, len(res[f])):
            lignes_proposees.append((f, k + 1, res[f][k]))
    casses = []
    for f, n, t in lignes_proposees:
        for c in renvois_de_ligne(res, ti, f, n, t):
            casses.append(f"{f}:{n} {c}")
    dire(f"Renvois des lignes proposées : {len(casses)} cassé(s)")
    for c in casses:
        dire("  " + c)
        erreurs.append(f"{nom} : renvoi cassé {c}")
    avant_c = tous_les_casses(copie)
    apres_c = tous_les_casses(res)
    nouveaux = {k: v for k, v in apres_c.items() if v > avant_c.get(k, 0)}
    dire(f"Renvois cassés dans tous les fichiers : {sum(avant_c.values())} avant, {sum(apres_c.values())} après ; de plus qu'avant : {len(nouveaux)}")
    for k in nouveaux:
        dire(f"  {k}")
        erreurs.append(f"{nom} : renvoi cassé de plus {k}")
    # vocabulaire
    tout = "\n".join("\n".join(ls) for ls in res.values())
    for mot in ("Prendre « Stockage »", "Place des fichiers déposés"):
        c = tout.count(mot)
        dire(f"« {mot} » dans les règles après application : {c}")
        if c:
            erreurs.append(f"{nom} : « {mot} » reste ({c})")
    if nom == "carte":
        c = sum(l.count("fichiers déposés") for ls in res.values() for l in ls)
        dire(f"« fichiers déposés » (ancien nom de la carte) après application : {c}")
        if c:
            erreurs.append(f"carte : « fichiers déposés » reste ({c})")
        c = sum(p["nouveau"].count("Abonnements · formules") for p in props)
        if c:
            erreurs.append(f"carte : « Abonnements · formules » dans {c} objet(s)")
    else:
        c = sum(p["nouveau"].count("forfait et fonctions") + p["nouveau"].count("tarifs_") for p in props)
        if c:
            erreurs.append(f"tete : vocabulaire de la carte dans {c} objet(s)")
    for p in props:
        if p["ligne"] != "fin" and p["nouveau"].count("Stockage") < p["ancien"].count("Stockage"):
            dire(f"  note : {p['fichier']}:{p['ligne']} nomme « Stockage » {p['ancien'].count('Stockage')} fois avant, {p['nouveau'].count('Stockage')} après (ligne réécrite ou renvoi : son contenu est dans {NOUVEAU})")
    dire(f"Fichier nouveau : {os.path.join(racine_apres, '.claude', 'rules', NOUVEAU)}")
    return props, res


# ------------------------------------------------------------------ déroulé
avant_empreinte = empreinte_depot()
avant_statut = git("status", "--porcelain")
tete_commit = git("rev-parse", "HEAD")
dire("Vérification des propositions finales : place des documents déposés et « Stockage »")
dire(f"Dépôt : HEAD {tete_commit} ; statut avant : {'propre' if not avant_statut else avant_statut}")
with open(CARTE_JSON, "rb") as fh:
    sha = hashlib.sha256(fh.read()).hexdigest()
dire(f"Propositions de la carte (copie figée) : {sha} {'(attendue)' if sha == CARTE_SHA else '(DIFFÉRENTE)'}")
if sha != CARTE_SHA:
    erreurs.append("copie des propositions de la carte changée")
with open(CARTE_JSON, encoding="utf-8") as fh:
    carte = json.load(fh)

TETE = lire_depot()
APRES_CARTE, perimees = appliquer_carte(TETE, carte)
dire(f"Lignes de la carte périmées par des commits du dépôt postérieurs à sa construction (gardées telles qu'au dépôt) : {perimees}")
if os.path.isdir(SIMULATION):
    simu = relire(SIMULATION)
    diff = sorted(f for f in set(simu) | set(APRES_CARTE) if simu.get(f) != APRES_CARTE.get(f))
    dire(f"Base « carte » rebâtie (dépôt + carte) comparée à la simulation de la carte : {len(diff)} fichier(s) différent(s) : {diff}")
    touches = set()
    for v in ("propositions-finales-apres-carte.json",):
        with open(os.path.join(ICI, v), encoding="utf-8") as fh:
            for p in json.load(fh):
                if p["ligne"] != "fin" and p["fichier"] in simu and simu[p["fichier"]][p["ligne"] - 1] != p["ancien"]:
                    touches.add((p["fichier"], p["ligne"]))
    dire(f"  lignes visées dont le texte diffère dans la simulation : {sorted(touches) if touches else 'aucune'}")
    dire(f"  (écarts dus aux commits du dépôt postérieurs à la simulation : {git('log', '--format=%h %s', 'e1a783f2..HEAD')!r})")

props_t, res_t = verifier_version("tete", TETE, os.path.join(ICI, "propositions-finales.json"))
props_c, res_c = verifier_version("carte", APRES_CARTE, os.path.join(ICI, "propositions-finales-apres-carte.json"))

# ------------------------------------------------------------------ reprise des corrections de la relecture
ADAPTEES = {
    "G3a": "ordre écrit pour tout geste qui change la place, pas seulement l'effacement",
    "G3b": "« un refus ne garde pas le résultat du jeton » contredisait demandes-repetees.md l. 35 : le refus s'enregistre sous son jeton et l'écran donne un jeton neuf",
    "G3c": "trois fonctions ; « après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit » (la vérification de la nuit n'en écrit pas)",
    "G4a": "même contenu, liste refaite en points-virgules, avec le doublon (M2)",
    "G4b": "même contenu, phrase à l'indicatif (« les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent … »)",
    "G7b+I3c+I4b": "même contenu, avec « (voir « Charges et TVA ») », l'autoliquidation (G7, option a) et la portée « dans la place de la société »",
    "I1": "retiré de la liste qui compte ; le fichier joint à une écriture est nommé dans « tout autre fichier reçu »",
    "I2": "même contenu, avec la preuve d'exportation, la pièce d'un réglage fiscal et le fichier joint à une écriture",
    "I3b": "même contenu, écrit « avec les fichiers rangés dans ses tables : … celles que ses clients y mettent comprises »",
    "I3d": "« pour tout compte qui ne voit pas tous les établissements » remplace le cabinet",
    "I5": "« « Stockage » est ajouté » (verbe de la carte) et la réévaluation dite seuil par seuil",
    "V20": "verbe « Ajouter « Stockage » » repris",
    "V25": "verbe « Ajouter « Stockage » » repris",
    "I6a": "même contenu, avec la source datée de chaque version",
    "I6b": "version carte : prix lu dans `tarifs_fonctions` ; version tête : prix daté avec ceux des options",
    "M1": "la carte laisse choisir les fonctions aux premières étapes (abonnements-formules.md l. 42) ; « Stockage » choisie avant prend effet à la validation, la place comprise s'appliquant jusque-là",
    "I7": "même contenu, « trois fonctions »",
    "M4+F2": "même contenu, écrit « chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus »",
    "F1b": "même contenu, avec les pièces jamais refusées avant la marque",
}
with open(CORRECTIONS, encoding="utf-8") as fh:
    corr = json.load(fh)
dire("")
dire("Reprise des 29 corrections [vérifiées] de la relecture (Y présent mot pour mot dans les deux versions, ou adaptée) :")
for c in corr:
    y = c["y"].strip()
    dans_t = (not y) or any(y in p["nouveau"] for p in props_t)
    dans_c = (not y) or any(y in p["nouveau"] for p in props_c)
    x = c["x"].strip()
    retire_t = (y != "") or not any(x in p["nouveau"] for p in props_t)
    retire_c = (y != "") or not any(x in p["nouveau"] for p in props_c)
    if dans_t and dans_c and retire_t and retire_c:
        dire(f"  {c['id']} : reprise mot pour mot")
    elif c["id"] in ADAPTEES:
        dire(f"  {c['id']} : adaptée : {ADAPTEES[c['id']]}")
    else:
        dire(f"  {c['id']} : NI REPRISE NI ADAPTÉE")
        erreurs.append(f"correction {c['id']} non reprise")
with open(os.path.join(ICI, "critique-outils", "objet-ligne41.json"), encoding="utf-8") as fh:
    o41 = json.load(fh)
for nom, props in (("tete", props_t), ("carte", props_c)):
    p41 = [p for p in props if p["fichier"] == o41["fichier"] and p["ligne"] == o41["ligne"]]
    ok41 = p41 and p41[0]["ancien"] == o41["ancien"] and "fichier accepté qui n'a rejoint aucune pièce" in p41[0]["nouveau"]
    dire(f"  objet-ligne41 ({nom}) : {'repris, renvoi vers « Place des documents déposés »' if ok41 else 'ABSENT'}")
    if not ok41:
        erreurs.append(f"objet-ligne41 absent ({nom})")

# ------------------------------------------------------------------ tests manquants de la relecture (critique.md, « Tests manquants »)
TESTS_MANQUANTS = [
    "dépôt pendant la vérification de la nuit", "compté une seule fois", "jeton neuf après l'ajout de « Stockage »",
    "document supprimé pendant le contrôle", "réévalué à la fin de « Stockage » entre 80 % et 100 %",
    "établissement fermé ou cédé", "gardée à zéro quand la société est effacée",
    "dépôt du cabinet lié et de l'expert-comptable déclaré", "pièce jointe d'un client dans un fil du cabinet",
    "avoir sur une charge validée, pièce de « Corriger »", "JPEG d'un HEIC", "comme doublon",
    "exercice effacé au bout des dix ans", "retiré en paiement à l'année", "choisi avant la validation",
    "aucun mot sur la place pour le vendeur", "`app:verifier-isolation` sur `place_documents`",
    "compartiment sans verrou resté sans ligne",
]
for nom, res in (("tete", res_t), ("carte", res_c)):
    tests = [l for l in res[NOUVEAU] if l.startswith("- Tests de la place des documents")]
    manque = [t for t in TESTS_MANQUANTS if not tests or t not in tests[0]]
    dire(f"Les 18 tests manquants de la relecture dans la règle des tests ({nom}) : {18 - len(manque)} sur 18")
    for t in manque:
        erreurs.append(f"{nom} : test manquant « {t} »")

# ------------------------------------------------------------------ dépôt inchangé
apres_empreinte = empreinte_depot()
apres_statut = git("status", "--porcelain")
inchange = apres_empreinte == avant_empreinte and apres_statut == avant_statut
dire("")
dire(f"Dépôt inchangé par la vérification (empreinte des règles et de CLAUDE.md, git status) : {'oui' if inchange else 'NON'}")
if not inchange:
    erreurs.append("le dépôt a changé pendant la vérification")
dire("")
dire(f"RÉSULTAT : {'0 erreur' if not erreurs else str(len(erreurs)) + ' erreur(s)'}")
for e in erreurs:
    dire("  " + e)
with open(os.path.join(ICI, "verification.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(sortie) + "\n")
print("\n".join(sortie))
sys.exit(1 if erreurs else 0)
