"""Relevé des lots : écrit le plan de construction relevé.

Lit le plan d'avant le relevé (`5-plan-de-construction.avant-releve.md`), les
règles au commit figé (`sections.py`, `questions.py`), le rangement
(`rangement.py`) et le texte des lots ajoutés, réécrits et retiré
(`lots.md`) ; écrit le plan relevé. Chaque remplacement vérifie que son
ancre existe une seule fois, sinon le script s'arrête sans rien écrire.

Usage : python3 -I -B genere.py <dépôt> <plan à écrire>
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import rangement as RG  # noqa: E402
from questions import questions_ouvertes  # noqa: E402
from sections import fichiers_au_commit, sections_du_texte  # noqa: E402

SOURCE = ICI / "5-plan-de-construction.avant-releve.md"
LOTS_MD = ICI / "lots.md"
RESOLU = ICI / "_rangement-resolu.json"

ANCIENNES_PHASES = [
    ("Socle et fondations", range(1, 13), []),
    ("Catalogue, achats et stock", range(13, 20), []),
    ("Ventes, caisse sécurisée et activités des établissements", range(20, 34), ["CT1"]),
    ("Espace de la société, comptabilité et facture électronique", range(34, 42), ["CT2"]),
    ("Occasion (étape 14) et guichet unique OSS", range(42, 46), []),
    ("Cabinets et lien avec le client", range(46, 53), []),
    ("Production comptable du cabinet (M01 à M18)", range(53, 71), []),
    ("Autres missions du cabinet (M19 à M25)", range(71, 78), []),
    ("Étapes 7 à 13 de la feuille de route", range(78, 85), ["CT3", "CT4"]),
    ("Mise en production", range(85, 89), ["CT5"]),
]
PHASE_COMPTA = "Comptabilité de la société (étape 5)"
LOTS_COMPTA = ["L102", "L103", "L104", "L105"]


class Echec(Exception):
    pass


def remplacer(texte: str, ancien: str, nouveau: str) -> str:
    n = texte.count(ancien)
    if n != 1:
        raise Echec(f"ancre trouvée {n} fois : {ancien[:90]!r}")
    return texte.replace(ancien, nouveau)


def num(lot: str) -> int:
    return int(lot[1:]) if lot.startswith("L") else 1000 + int(lot[2:])


def ordre_naturel(n: str) -> list:
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", n)]


def nom_lot(i: int) -> str:
    return f"L{i:02d}"


# ---------------------------------------------------------------- rangement

def developper(tok: str) -> list[str]:
    m = re.fullmatch(r"L(\d+)-L(\d+)", tok)
    if m:
        return [nom_lot(i) for i in range(int(m[1]), int(m[2]) + 1) if nom_lot(i) not in RG.RETIRE]
    return [tok]


def lire_valeur(v: str) -> tuple[str, list[str]]:
    prim, _, ren = v.partition("|")
    toks = []
    for t in ren.split():
        toks.extend(developper(t))
    return prim.strip(), toks


def cle(n):
    return n if isinstance(n, int) else str(n)


def ranger(sections: list[dict], chaine: list[str]) -> list[dict]:
    """Range chaque section ; un renvoi plus tôt que le lot dans l'ordre devient
    un appui (« s'appuie sur ») : le lot rangé est le premier qui la code."""
    pos = {x: i for i, x in enumerate(chaine)}
    res = []
    for s in sections:
        table = RG.R.get(s["fichier"])
        if table is None:
            raise Echec(f"fichier sans rangement : {s['fichier']}")
        v = table.get(cle(s["n"]))
        if v is None and isinstance(s["n"], str):
            v = table.get(s["n"])
        if v is None and s["fichier"] == "lois-a-relire.md":
            m = re.match(r"(L\d+) · ", s["titre"])
            if m:
                v = m.group(1)
        if v is None:
            v = table.get("*")
        if v is None:
            raise Echec(f"section non rangée : {s['id']}")
        prim, ren = lire_valeur(v)
        if prim not in pos:
            raise Echec(f"{s['id']} rangée dans {prim}, absent de l'ordre")
        appuis = sorted({r for r in ren if r in pos and pos[r] < pos[prim]}, key=pos.get)
        suite = [r for r in ren if r == "*" or (r in pos and pos[r] > pos[prim]) or r in RG.RETIRE]
        autres = [r for r in ren if r not in appuis and r not in suite]
        if autres:
            raise Echec(f"{s['id']} : renvois inconnus {autres}")
        suite = sorted(set(suite), key=lambda r: (r == "*", pos.get(r, -1)))
        note = RG.NOTES.get((s["fichier"], s["n"]), "")
        res.append({**{k: s[k] for k in ("fichier", "n", "id", "ligne", "titre", "libelle", "sorte")},
                    "lot": prim, "renvois": suite, "appuis": appuis, "note": note})
    return res


# ---------------------------------------------------------------- ordre

def chaine_ancienne(texte: str) -> list[str]:
    m = re.search(r"^(L01 → .*)$", texte, re.M)
    if not m:
        raise Echec("chaîne de 3.1 introuvable")
    return m.group(1).split(" → ")


def chaine_nouvelle(ancienne: list[str]) -> list[str]:
    chaine = [x for x in ancienne if x not in RG.RETIRE]
    reste = list(RG.NOUVEAUX)
    while reste:
        avance = False
        for item in list(reste):
            lot, _titre, apres = item
            if apres in chaine:
                chaine.insert(chaine.index(apres) + 1, lot)
                reste.remove(item)
                avance = True
        if not avance:
            raise Echec(f"lots sans place : {[x[0] for x in reste]}")
    return chaine


def phases(chaine: list[str]) -> dict[str, str]:
    phase = {}
    for nomp, plage, ct in ANCIENNES_PHASES:
        for i in plage:
            phase[nom_lot(i)] = nomp
        for c in ct:
            phase[c] = nomp
    suit = {lot: apres for lot, _t, apres in RG.NOUVEAUX}
    for lot, _t, _a in RG.NOUVEAUX:
        if lot in LOTS_COMPTA:
            phase[lot] = PHASE_COMPTA
            continue
        p = suit[lot]
        while p in suit and p not in phase:
            p = suit[p]
        phase[lot] = phase[p]
    return phase


def compacter(lots: list[str]) -> str:
    """« L03 à L08 » pour une suite d'au moins trois numéros qui se suivent."""
    out, i = [], 0
    while i < len(lots):
        j = i
        while (j + 1 < len(lots) and lots[j].startswith("L") and lots[j + 1].startswith("L")
               and num(lots[j + 1]) == num(lots[j]) + 1):
            j += 1
        if j - i >= 2:
            out.append(f"{lots[i]} à {lots[j]}")
        else:
            out.extend(lots[i:j + 1])
        i = j + 1
    return ", ".join(out)


# ---------------------------------------------------------------- lots.md

def lire_lots() -> dict[str, str]:
    t = LOTS_MD.read_text(encoding="utf-8")
    blocs = dict(re.findall(r"<!-- LOT (L\d+) -->\n(.*?)\n<!-- FIN -->", t, re.S))
    attendus = {x[0] for x in RG.NOUVEAUX} | set(RG.REECRITS) | set(RG.RETIRE)
    if set(blocs) != attendus:
        raise Echec(f"lots.md : {sorted(set(blocs) ^ attendus)}")
    return blocs


def plages(ns: list) -> str:
    ent = sorted(n for n in ns if isinstance(n, int))
    autres = [n for n in ns if not isinstance(n, int)]
    out, i = [], 0
    while i < len(ent):
        j = i
        while j + 1 < len(ent) and ent[j + 1] == ent[j] + 1:
            j += 1
        out.append(f"§{ent[i]}" if i == j else (f"§{ent[i]}, §{ent[j]}" if j == i + 1 else f"§{ent[i]} à §{ent[j]}"))
        i = j + 1
    return ", ".join(out + [f"§{n}" for n in autres])


def par_fichier(items: list[dict]) -> dict[str, list[dict]]:
    d = defaultdict(list)
    for s in items:
        d[s["fichier"]].append(s)
    return d


def regles_du_lot(lot: str, ranges: list[dict]) -> str:
    prem = par_fichier([s for s in ranges if s["lot"] == lot])
    ren = par_fichier([s for s in ranges if lot in s["renvois"] and s["lot"] != lot])
    morceaux = []
    for f, ss in prem.items():
        if len(ss) <= 8:
            morceaux.append(f"`{f}` : " + ", ".join(f"« {s['libelle']} » (§{s['n']})" for s in ss))
        else:
            morceaux.append(f"`{f}` : {plages([s['n'] for s in ss])}")
    txt = " ; ".join(morceaux) if morceaux else "aucune section n'y est rangée en premier"
    if ren:
        txt += " ; en renvoi, codées d'abord par un autre lot : " + " ; ".join(
            f"`{f}` {plages([s['n'] for s in ss])}" for f, ss in ren.items())
    return txt + " ; et ce qui vaut dans chaque lot (4.2, « * »)."


# ---------------------------------------------------------------- blocs de la partie 3

def bornes(lignes: list[str], lot: str) -> tuple[int, int]:
    debut = [i for i, l in enumerate(lignes) if re.match(rf"^#### {lot} · ", l)]
    if len(debut) != 1:
        raise Echec(f"titre de {lot} trouvé {len(debut)} fois")
    i = debut[0]
    j = i + 1
    while j < len(lignes) and not re.match(r"^#{2,4} ", lignes[j]):
        j += 1
    return i, j


def remplacer_bloc(lignes: list[str], lot: str, texte: str) -> list[str]:
    i, j = bornes(lignes, lot)
    return lignes[:i] + texte.split("\n") + [""] + lignes[j:]


def inserer_apres(lignes: list[str], lot: str, texte: str) -> list[str]:
    _i, j = bornes(lignes, lot)
    return lignes[:j] + texte.split("\n") + [""] + lignes[j:]


def ajouter_puce(lignes: list[str], lot: str, puce: str) -> list[str]:
    i, j = bornes(lignes, lot)
    fait = [k for k in range(i, j) if lignes[k].startswith("- **Fait**")]
    if fait:
        k = fait[-1]
    else:
        k = j
        while k - 1 > i and lignes[k - 1].strip() == "":
            k -= 1
    return lignes[:k] + [puce] + lignes[k:]


RELEVE = {
    "L04": "les états de chaque compte (actif, suspendu, retiré) se gardent datés, au jour près : les comptes du forfait (L83) les lisent (écart 3 de 4.3)",
    "L05": "la fonction unique des effacements, liste fermée de `conservation-et-effacements.md`, naît ici, L79 et L80 y ajoutant leurs lignes (écart 4 de 4.3) ; l'outil des exports CSV et XLSX sert aussi aux rapports exportables (L101)",
    "L09": "le choix de la formule aux premières étapes (N24.11) écrit la formule de la société par L90 ; tant que L90 attend la réponse de l'éditeur (écart 1 de 4.3), ce choix se code avec lui",
    "L13": "les compteurs des listes (S92) sont dans L92, qui porte leur marque",
    "L21": "le compte des factures émises de chaque jour (factures comptées, L83) et les cumuls du régime micro (L105) s'écrivent ici, dans la transaction de l'émission, en tables de totaux (L91) (écart 2 de 4.3)",
    "L22": "les cumuls du régime micro qui suivent les encaissements (L105) s'écrivent ici, dans la transaction de l'encaissement (écart 2 de 4.3)",
    "L25": "le devis signé hors de l'établissement, ses sept jours et la rétractation sont dans L97 (écart 18 de 4.3)",
    "L34": "les notes de frais du compte (S82) et les indemnités kilométriques sont dans L100, qui porte la marque de S82 (écart 13 de 4.3)",
    "L36": "les rapports exportables (S112) sont dans L101 ; la « Trésorerie » se code ici sans le solde de la banque ni « Semaines à venir », que L103 ajoute (écart 17 de 4.3)",
    "L37": "la comptabilité générale de la société (tenue, écritures saisies, banque, clôture, comptes annuels, régime micro) est dans L102 à L105",
    "L40": "le compte des factures reçues de chaque jour (factures comptées, L83) s'écrit ici, dans la transaction de la réception (écart 2 de 4.3)",
    "L48": "le lien avec un cabinet et l'expert-comptable déclaré n'existent que dans la Complète : garde de L90 ; leur fin par une baisse de formule : L83",
    "L56": "l'adresse de collecte d'un dossier attend l'accord de l'éditeur sur la réception des e-mails, service encore ouvert (`emails-audit-fichiers.md`, « lot à part » ; écart 16 de 4.3) ; la lecture automatique des pièces, refusée le 15/12/2026, ne se code pas",
    "L57": "la banque de la société (import de ses relevés, `comptes_bancaires_societe`, `operations_bancaires`) est dans L103 ; ce lot garde la banque d'un dossier du cabinet (M05) et reprend le même code d'import (écart 6 de 4.3)",
    "L78": "aucune fiche de transfert : `achats-et-stock.md` et `societe-et-etablissements.md` refusent tout transfert de marchandises entre établissements (Q19.2 bis) ; le lot fait la fiche de comptage et la fiche de casse, pas celle de transfert (écart 5 de 4.3)",
    "L79": "la fonction unique des effacements vient de L05 (écart 4 de 4.3)",
    "L84": "les écrans des procédures exceptionnelles sont dans L107 ; le lot garde l'espace, les opérateurs, les gestes à deux et le journal de l'éditeur (écart 9 de 4.3)",
}


def puce_releve(lot: str) -> str:
    return f"- **Relevé des lots (19/12/2026)** : {RELEVE[lot]}."


# ---------------------------------------------------------------- questions et lois

def section_de_ligne(ranges_fichier: list[dict], ligne: int) -> dict:
    avant = [s for s in ranges_fichier if s["ligne"] <= ligne]
    return max(avant, key=lambda s: s["ligne"]) if avant else min(ranges_fichier, key=lambda s: s["ligne"])


def questions_par_lot(depot: Path, ranges: list[dict]) -> dict[str, dict[str, set]]:
    pf = par_fichier(ranges)
    res: dict[str, dict[str, set]] = defaultdict(lambda: defaultdict(set))
    for q in questions_ouvertes(depot, RG.COMMIT):
        s = section_de_ligne(pf[q["fichier"]], q["ligne"])
        nums = q["numeros"] or ["sans numéro"]
        # « S257, S257-Q1, question posée » : la question est S257-Q1, S257 n'en est que la source
        nums = [n for n in nums if not any(m.startswith(n + "-Q") for m in nums)]
        for n in nums:
            res[s["lot"]][n].add(f"`{q['fichier']}` §{s['n']}")
    return res


def guillemets(texte: str) -> list[tuple[int, str]]:
    out, prof, debut = [], 0, 0
    for i, c in enumerate(texte):
        if c == "«":
            if prof == 0:
                debut = i
            prof += 1
        elif c == "»" and prof:
            prof -= 1
            if prof == 0:
                out.append((debut, texte[debut + 1:i].strip()))
    return out


def lois(depot: Path, ranges: list[dict], chaine: list[str]) -> list[dict]:
    textes = dict(fichiers_au_commit(depot, RG.COMMIT))
    pf = par_fichier(ranges)
    titre_lot = None
    res = []
    for ligne in textes["lois-a-relire.md"]:
        m = re.match(r"^### (?:(L\d+) · |Comptabilité de la société)", ligne)
        if m:
            titre_lot = m.group(1) or "L102"
            continue
        m = re.match(r"^- \*\*(S\d{3}(?:-Q\d+)?)\*\*", ligne)
        if not m or not titre_lot:
            continue
        pos = re.search(r"Règles? :", ligne)
        refs = []
        if pos:
            partie = ligne[pos.end():]
            fichiers = [(f.start(), f.group(1)) for f in re.finditer(r"`([a-z0-9-]+\.md)`", partie)]
            for p, phrase in guillemets(partie):
                avant = [f for f in fichiers if f[0] < p]
                if not avant:
                    continue
                fichier = avant[-1][1]
                trouve = None
                for k, l in enumerate(textes.get(fichier, []), start=1):
                    if phrase in l or phrase in re.sub(r"`|\*\*", "", l):
                        trouve = k
                        break
                if trouve is None:
                    refs.append({"fichier": fichier, "phrase": phrase, "section": None, "lot": None})
                elif fichier not in pf:
                    refs.append({"fichier": fichier, "phrase": phrase, "section": None, "lot": None, "codent": []})
                else:
                    s = section_de_ligne(pf[fichier], trouve)
                    codent = [] if "*" in s["renvois"] else [s["lot"]] + [r for r in s["renvois"] if r in chaine]
                    refs.append({"fichier": fichier, "phrase": phrase, "section": s["id"], "lot": s["lot"], "codent": codent})
        aussi = re.findall(r"L\d+", ligne.split("Aussi", 1)[1]) if "Aussi" in ligne else []
        plus_tot = []
        if titre_lot in chaine:
            for r in refs:
                for lot in r.get("codent", []):
                    if lot in chaine and chaine.index(lot) < chaine.index(titre_lot) and lot not in plus_tot:
                        plus_tot.append(lot)
            plus_tot.sort(key=chaine.index)
        res.append({"element": m.group(1), "titre": titre_lot, "aussi": aussi, "refs": refs, "plus_tot": plus_tot})
    return res


# ---------------------------------------------------------------- partie 4

def tableaux_par_fichier(ranges: list[dict]) -> str:
    out = []
    for f, ss in par_fichier(ranges).items():
        out.append(f"#### `{f}` ({len(ss)} sections)\n")
        out.append("| § | Section | Lot | Renvois | S'appuie sur |")
        out.append("| --- | --- | --- | --- | --- |")
        notes = []
        for s in ss:
            ren = ", ".join("chaque lot (*)" if r == "*" else r for r in s["renvois"]) or "—"
            lib = s["libelle"].replace("|", "\\|")
            app = ", ".join(s["appuis"]) or "—"
            out.append(f"| {s['n']} | {lib} | {s['lot']} | {ren} | {app} |")
            if s["note"]:
                notes.append(f"- §{s['n']} : {s['note']}.")
        out.append("")
        if notes:
            out.extend(notes)
            out.append("")
    return "\n".join(out)


def tableau_inverse(ranges: list[dict], chaine: list[str]) -> str:
    out = ["| Lot | Sections qu'il code le premier | Renvois : sections qu'il applique aussi |", "| --- | --- | --- |"]
    # les appuis se lisent en 4.1 (colonne « S'appuie sur »)
    ordre = list(chaine)
    ordre.insert(ordre.index("CT3") + 1, "L81")
    for lot in ordre:
        if lot in RG.RETIRE:
            out.append(f"| {lot} | retiré (API refusée le 15/12/2026) : aucune | — |")
            continue
        prem = par_fichier([s for s in ranges if s["lot"] == lot])
        ren = par_fichier([s for s in ranges if lot in s["renvois"] and s["lot"] != lot])
        a = " ; ".join(f"`{f}` {plages([s['n'] for s in ss])}" for f, ss in prem.items()) or "—"
        b = " ; ".join(f"`{f}` {plages([s['n'] for s in ss])}" for f, ss in ren.items()) or "—"
        out.append(f"| {lot} | {a} | {b} |")
    etoile = par_fichier([s for s in ranges if "*" in s["renvois"]])
    out.append("")
    out.append("Valent dans chaque lot (« * »), après leur premier lot : " + " ; ".join(
        f"`{f}` {plages([s['n'] for s in ss])}" for f, ss in etoile.items()) + ".")
    return "\n".join(out)


ECARTS = [
    ("La garde des fonctions de chaque formule (route, action, tâche, menus) était dans L83, alors que chaque lot d'une fonction gardée la demande avant ; or `abonnements.md` (« Le code de l'abonnement attend l'accord écrit de l'éditeur » sur Q24.4 et Q24.5, avec une décision de l'éditeur du 19/12/2026 citée dans la même parenthèse que S104) et la feuille de route (étape 12, S096, S253) font attendre le code de l'abonnement jusqu'à cet accord.",
     "option a, recommandée mais non appliquée, parce qu'elle contredirait une décision écrite : L90 installe dans le socle la formule datée et la garde, sans attendre Q24.4 ni Q24.5, et L83 n'écrit que l'abonnement, sa facturation et son encaissement ; la question reste ouverte pour l'éditeur. D'ici sa réponse, la règle écrite prime (option b) : L90 garde sa place dans l'ordre avec la marque « Attend la réponse de l'éditeur », chaque lot code sa fonction sans garde, et L90, quand il se code, pose la garde de chaque fonction déjà faite."),
    ("Factures comptées et cumuls du régime micro : la règle les veut écrits dans la transaction de l'émission, de la réception ou de l'encaissement, en tables de totaux, mais L21, L22 et L40 ne les écrivaient pas.",
     "option a : chaque table naît avec son premier écrivain (L21, L22, L40), comme toute table de totaux (L91) ; L83 et L105 les lisent."),
    ("Comptes du forfait : la règle compte chaque compte actif à un moment du jour ; le plan ne gardait pas l'histoire datée des états d'un compte.",
     "option a : L04 et L12 gardent chaque état d'un compte daté, au jour près ; L83 les lit."),
    ("Effacements : L79 effaçait avec la fonction unique que L80 crée ensuite.",
     "option a : L05 installe la fonction et sa liste fermée ; L79 et L80 y ajoutent leurs lignes."),
    ("L78 prévoyait une fiche de transfert entre établissements, que `achats-et-stock.md` et `societe-et-etablissements.md` refusent (Q19.2 bis).",
     "option a : L78 ne fait pas de fiche de transfert ; la règle prime (`nouveau-piliqi.md`)."),
    ("3.2 rangeait la banque de la société (`connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`) dans L57, banque d'un dossier du cabinet ; la règle fait entrer la banque de la société par l'import de ses relevés, sans service extérieur.",
     "option a : L103 crée `comptes_bancaires_societe` et `operations_bancaires` ; `connexions_bancaires` ne se crée pas tant que l'agrégateur bancaire, service ouvert (Q23.6), n'est pas accepté."),
    ("Les rapports exportables étaient dans L36 ; la règle (S260) les fait sortir de chaque graphique, par le serveur, après les tables de totaux.",
     "option a : L101, après L36."),
    ("Le site public et les pages légales (étape 15) n'avaient pas de lot.",
     "option a : L110, avant CT5 ; chaque page attend l'accord de l'éditeur sur ses idées et son image."),
    ("Les procédures de l'éditeur à l'écran étaient dans L84, déjà le plus gros lot.",
     "option a : L107, juste après L84 et avant CT4."),
    ("L82 dépendait de L81, retiré, et L83 de L82, alors que l'encaissement de l'éditeur n'est pas le paiement par Stripe des factures des sociétés.",
     "option a : L82 dépend de L90, L97, L103 et des lots de vente ; L83 de L90 et des lots qu'il lit, plus de L82."),
    ("`lois-a-relire.md` range des éléments sous « Comptabilité de la société (lot à créer au plan) » et sous « L82 · Intégrations externes », titres que le relevé change.",
     "option a : renommer ces titres « L102 · Comptabilité générale de la société » (avec L104 et L105 en « aussi ») et « L82 · Paiement d'une facture par un lien Stripe » au prochain lot qui touche ce fichier ; le relevé ne touche pas aux règles."),
    ("La consigne du relevé parle de 53 fichiers de règles ; il y en a 52 au commit b5f4453d (`CLAUDE.md`, `.claude/feuille-de-route.md` et 50 fichiers de `.claude/rules/`, hors `laravel-boost/`).",
     "option a : 52 fichiers, tous rangés ; aucun 53e n'est inventé."),
    ("Les notes de frais du compte (S82) étaient marquées en L34 sans y être écrites.",
     "option a : L100, avec les indemnités kilométriques."),
    ("L'ancien tableau 4.4 ne citait que 22 fichiers de règles.",
     "option a : 4.1 range chaque section des 52 fichiers ; 4.2 en donne l'inverse."),
    ("La fiche individuelle de police et le registre des métaux précieux sont tenus hors de PILIQI selon `activites-et-limites.md` ; la consigne du relevé demande un lot.",
     "option a : L106 code seulement leur mention à la case de l'activité et dans l'aide, comme la règle le dit. Option b : les tenir dans PILIQI, après une règle écrite par l'éditeur."),
    ("`emails-audit-fichiers.md` renvoie l'adresse de collecte à un « lot à part », service encore soumis à l'éditeur.",
     "option a : pas de lot nouveau ; L56 la porte comme attente de l'accord de l'éditeur."),
    ("La « Trésorerie » de L36 montre le solde de la banque, qui vient de L103, plus tard.",
     "option a : L36 code la page sans le solde ni « Semaines à venir », que L103 ajoute."),
    ("L25 parlait de la rétractation, que la règle tient avec le devis signé hors de l'établissement.",
     "option a : L97, après L27, qui l'envoie."),
    ("Partie 5 : S92, S82 et S112 marquaient L13, L34, L36 et L59.",
     "option a : S92 en L92, S82 en L100, S112 en L101 (et L59 pour le cabinet)."),
    ("Services extérieurs (5.9) : Q23.1 est close (Stripe), Q23.8 et Q23.12 sont sans objet (refusés le 15/12/2026), Q22.1 aussi (API refusée) ; Q23.6, Q23.7, Q23.9 à Q23.11 restent ouvertes.",
     "option a : 5.9 dit l'état de chaque service selon `outillage.md` ; aucun lot ne code un service ouvert."),
    ("L'ancien 4.5 disait la formule « Q24.1 ouverte » ; elle est close (quatre formules du 19/12/2026).",
     "option a : 4.8 le dit ; L90 et L83 suivent `abonnements-formules.md`."),
    ("CT2 relance la campagne « après les étapes 2, 3 et 5 », mais la comptabilité générale de la société (étape 5 : L102 à L105) vient après les cabinets, dont elle a besoin (L48 à L50), donc après CT2 ; CT1, CT2 et CT3 disaient aussi « tout ce que L01 à L33, L41, L80 ont construit », alors que des lots ajoutés se placent entre eux.",
     "option a : CT2 teste l'étape 5 de L35 et L37, CT3 teste L102 à L105 ; chaque campagne couvre « les lots d'avant elle dans l'ordre de 3.1 »."),
    ("La piste de l'éditeur du 19/12/2026 (à l'année, compter les factures sur l'année payée) est une question ouverte de `abonnements-formules.md` (S097).",
     "option a : L83 compte par mois civil, comme la règle l'écrit, sans trancher ; une réponse de l'éditeur change la règle avant le lot."),
]


def partie4(ranges, chaine, phase, qpl, lo, ancienne_4) -> str:
    n_sect = len(ranges)
    nfich = len(par_fichier(ranges))
    out = [
        "## 4. Tableaux de couverture",
        "",
        f"Ces tableaux se relisent à chaque changement de la maquette, du cahier ou des règles. Le relevé des lots du 19/12/2026 (`nouveau-piliqi.md`, « Relevé des lots ») a rangé chaque section des règles du commit b5f4453d dans un lot : {n_sect} sections de {nfich} fichiers (`CLAUDE.md`, `.claude/feuille-de-route.md` et les fichiers de `.claude/rules/`, hors `laravel-boost/`) ; 4.1 à 4.4 en sortent, contrôlés par ses scripts (`sections.py`, `rangement.py`, `genere.py`, `controle.py`, gardés avec le relevé). Les tableaux 4.7 et 4.8 se tirent du texte des lots de la partie 3 ; le tableau 4.9, de `cahier/8-reprise-du-code-existant/`.",
        "",
        "Une section est un titre de thème et chaque puce de tête de son bloc (et, dans un bloc d'au plus huit puces, chaque sous-puce directe) ; son numéro « § » est son rang dans le fichier. Une section qui sert plusieurs lots va au premier qui la code ; les autres sont des renvois, plus loin dans l'ordre. Un principe qui vaut partout va au lot du socle qui l'installe, avec « chaque lot (*) ». « S'appuie sur » nomme les lots plus tôt dont la section reprend le travail (fonction, table, écran) sans le refaire.",
        "",
        "### 4.1 Rangement des règles, fichier par fichier",
        "",
        tableaux_par_fichier(ranges),
        "### 4.2 Lots et sections",
        "",
        "Dans l'ordre de 3.1 ; L81, retiré, garde sa ligne.",
        "",
        tableau_inverse(ranges, chaine),
        "",
        "### 4.3 Lots ajoutés, réécrits et retiré",
        "",
        "Les numéros déjà cités ne changent jamais ; les lots ajoutés prennent L89 et la suite, sans que leur numéro dise leur place, que 3.1 donne.",
        "",
        "| Lot | Titre | Place dans l'ordre | Phase |",
        "| --- | --- | --- | --- |",
    ]
    for lot, titre, apres in RG.NOUVEAUX:
        out.append(f"| {lot} | {titre} | après {apres} | {phase[lot]} |")
    out += [
        "",
        "Réécrits :",
        "",
    ]
    for lot, titre in RG.REECRITS.items():
        out.append(f"- **{lot}** · {titre}.")
    out += [
        "",
        "Retiré :",
        "",
    ]
    for lot, titre in RG.RETIRE.items():
        out.append(f"- **{lot}** · {titre} : sa ligne reste en 3.11, son numéro ne se reprend jamais.")
    out += ["", "Écarts entre les règles et le plan, et ce que le relevé en fait (l'option a est appliquée, sauf à l'écart 1, où elle contredirait une décision écrite) :", ""]
    for i, (ecart, option) in enumerate(ECARTS, start=1):
        out.append(f"{i}. {ecart} — {option}")
    out += [
        "",
        "### 4.4 Questions ouvertes et lois à relire, lot par lot",
        "",
        "Une question ouverte est nommée par le lot qui code sa règle, sans être tranchée : le lot code la règle écrite, et une réponse de l'éditeur, quand elle vient, change la règle (`organisation-du-travail.md`). Les éléments de `lois-a-relire.md` sont donnés sous le lot où ce fichier les range ; « relire dès » nomme un lot plus tôt dans l'ordre qui code déjà la règle visée, comme le veut ce fichier (« si le plan change, un élément se relit au premier lot qui code la règle qu'il vise »).",
        "",
        "| Lot | Questions ouvertes (numéro : sections) | Lois à relire |",
        "| --- | --- | --- |",
    ]
    lois_par_lot = defaultdict(list)
    for e in lo:
        lois_par_lot[e["titre"]].append(e["element"] + (" (voir sous le tableau)" if e["plus_tot"] else ""))
    for lot in chaine:
        q = qpl.get(lot, {})
        lq = lois_par_lot.get(lot, [])
        if not q and not lq:
            continue
        qtxt = " ; ".join(f"{n} : {', '.join(sorted(v))}" for n, v in sorted(q.items(), key=lambda kv: ordre_naturel(kv[0]))) or "—"
        out.append(f"| {lot} | {qtxt} | {', '.join(lq) or '—'} |")
    tot = [e for e in lo if e["plus_tot"]]
    if tot:
        out += ["", "Éléments dont la règle visée est dans une section qu'un lot plus tôt dans l'ordre code aussi : l'élément se relit au premier de ces lots qui code la phrase visée, sinon sous son lot.", ""]
        for e in tot:
            vus, morceaux = set(), []
            for r in e["refs"]:
                if r["section"] and r["section"] not in vus:
                    vus.add(r["section"])
                    f, n = r["section"].split(" §")
                    morceaux.append(f"`{f}` §{n} ({', '.join(r['codent']) or 'principe de chaque lot'})")
            refs = " ; ".join(morceaux)
            out.append(f"- {e['element']}, rangé sous {e['titre']} : {refs} ; lots plus tôt : {', '.join(e['plus_tot'])}.")
    introuvables = [(e["element"], r["fichier"], r["phrase"]) for e in lo for r in e["refs"] if r["section"] is None]
    if introuvables:
        out += ["", "Phrases de `lois-a-relire.md` que la règle citée ne porte plus mot pour mot (à relire au lot) :", ""]
        for el, f, ph in introuvables:
            out.append(f"- {el} : `{f}`, « {ph} ».")
    out += ["", ancienne_4]
    return "\n".join(out)


# ---------------------------------------------------------------- principal

def principal(depot: Path, cible: Path) -> None:
    texte = SOURCE.read_text(encoding="utf-8")
    sections = []
    for nom, lignes in fichiers_au_commit(depot, RG.COMMIT):
        sections.extend(sections_du_texte(nom, lignes))
    ancienne = chaine_ancienne(texte)
    chaine = chaine_nouvelle(ancienne)
    ranges = ranger(sections, chaine)
    phase = phases(chaine)
    lots_txt = lire_lots()
    titres = {lot: titre for lot, titre, _ in RG.NOUVEAUX}

    # 3.1
    nb_constr = sum(1 for x in chaine if x.startswith("L"))
    nb_ct = sum(1 for x in chaine if x.startswith("CT"))
    plus_haut = max(num(x) for x in chaine if x.startswith("L"))
    texte = remplacer(
        texte,
        "93 lots : 88 lots de construction (L01 à L88) et 5 campagnes de tests (CT1 à CT5), dans cet ordre :",
        f"{nb_constr + nb_ct} lots : {nb_constr} lots de construction (L01 à L{plus_haut}, sans L81, retiré : API refusée le 15/12/2026, son numéro jamais repris) et {nb_ct} campagnes de tests (CT1 à CT5), dans cet ordre (relevé des lots du 19/12/2026 : L89 à L{plus_haut} prennent leur place ici, leur numéro ne la dit pas) :",
    )
    texte = remplacer(texte, " → ".join(ancienne), " → ".join(chaine))
    ancien_tableau = texte[texte.index("| Phase | Lots |"):texte.index("### 3.2 ")]
    lignes_phase = ["| Phase | Lots |", "| --- | --- |"]
    vues = []
    for x in chaine:
        if phase[x] not in vues:
            vues.append(phase[x])
    for p in vues:
        lignes_phase.append(f"| {p} | {compacter([x for x in chaine if phase[x] == p])} |")
    texte = texte.replace(ancien_tableau, "\n".join(lignes_phase) + "\n\n", 1)

    # 3.2
    texte = remplacer(
        texte,
        "| 11 · Banque de la société | 3 | L57 (`connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`) |",
        "| 11 · Banque de la société | 3 | L103 (`comptes_bancaires_societe`, `operations_bancaires`) ; `connexions_bancaires` ne se crée pas : la banque de la société entre par l'import de ses relevés, l'agrégateur bancaire restant un service ouvert (Q23.6) ; L57 reprend le même import pour un dossier du cabinet (relevé des lots) |",
    )
    texte = remplacer(
        texte,
        "| 16 · Référentiels du site | 8 | L16 (`taux_tva_territoires`),",
        "| 16 · Référentiels du site | 8 | L90 (`formules_abonnement`, d'après les quatre formules du 19/12/2026), L16 (`taux_tva_territoires`),",
    )
    texte = remplacer(
        texte,
        "- le stock avancé, les pièces jointes, les contacts, les coordonnées bancaires des fournisseurs, les demandes RGPD, l'API et ses webhooks, les intégrations, les abonnements, les comptes et les opérations de l'éditeur : L78 à L84.",
        "- le stock avancé, les pièces jointes, les contacts, les coordonnées bancaires des fournisseurs, les demandes RGPD, le paiement d'une facture par un lien Stripe, les abonnements, les comptes et les opérations de l'éditeur : L78 à L80, L82 à L84 ; l'API, refusée, ne crée aucune table (L81 retiré) ;\n"
        "- ce que le relevé des lots ajoute : la formule datée de la société, `formules_societe` (L90) ; les tables de totaux de chaque lot qui les écrit et leur registre (L91) ; les commandes aux fournisseurs (L93) ; les modèles des déclinaisons et le réglage de la remise de fidélité (L96) ; les modèles répétés (L98) ; les véhicules, les trajets et le barème kilométrique (L100) ; les écritures saisies, les mois figés, les lettrages, `soldes_comptes_jour` et `lignes_a_lettrer` de la société (L102) ; les immobilisations, les travaux d'inventaire et la clôture de la société (L104) ; les cumuls du régime micro (L21, L22, L105).",
    )

    texte = remplacer(
        texte,
        "Chaque lot porte donc la marque « Attend l'écran de la maquette » pour ses écrans, et ses tables en « Entrée ».",
        "Chaque lot porte donc la marque « Attend l'écran de la maquette » pour ses écrans, et ses tables en « Entrée ». Relevé des lots (19/12/2026) : depuis, les études des parties 23 à 25 ont dessiné les écrans de L82, L83, L84 et L107, que leur « Écrans » cite ; L82 attend encore celui de la connexion du compte Stripe par Stripe Connect.",
    )

    # CT1 à CT3
    texte = remplacer(texte, "- **But** : la campagne de l'étape « 1 bis », sur tout ce que L01 à L33 ont construit.",
                      "- **But** : la campagne de l'étape « 1 bis », sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit (L01 à L33 et les lots que le relevé des lots y place).")
    texte = remplacer(texte, "- **But** : relancer CT1 sur tout ce que L01 à L41 ont construit (étapes 2, 3 et 5 de la feuille de route).",
                      "- **But** : relancer CT1 sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit (étapes 2 et 3 de la feuille de route, et l'étape 5 de L35 et L37 ; L102 à L105, qui viennent après les cabinets, se testent en CT3 : écart 23 de 4.3).")
    texte = remplacer(texte, "- **Ce que la campagne fait** : comme CT1, avec en plus la plateforme agréée remplacée par sa fausse implémentation, les clôtures du mois et de l'exercice, et l'export comptable.",
                      "- **Ce que la campagne fait** : comme CT1, avec en plus la plateforme agréée remplacée par sa fausse implémentation, les clôtures du mois et de l'exercice, et l'export comptable ; la comptabilité générale de la société (L102 à L105) se teste en CT3 (écart 23 de 4.3).")
    texte = remplacer(texte, "- **But** : relancer la campagne sur tout ce que L01 à L80 ont construit, comme le demande l'étape 9.",
                      "- **But** : relancer la campagne sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit, comme le demande l'étape 9, dont la comptabilité générale de la société (L102 à L105, écart 23 de 4.3).")
    texte = remplacer(texte, "3. prix unitaires HT en millionièmes d'euro (le PU HT enregistré à six décimales de `prix-et-tva.md`) : L16, L17, L18, L21 à L25 ;",
                      "3. prix unitaires HT en millionièmes d'euro (le PU HT enregistré à six décimales de `prix-et-tva.md`) : L16, L17, L18, L21 à L25, et les lots ajoutés qui portent un PU HT : L93, L96, L98 ;")
    texte = remplacer(texte, "4. suppression en cascade des lignes d'un brouillon, contre RG-BD-07 : L17, L18, L19, L21 à L25, L55.",
                      "4. suppression en cascade des lignes d'un brouillon, contre RG-BD-07 : L17, L18, L19, L21 à L25, L55, et les lots ajoutés qui ont des lignes en brouillon : L93, L98.")

    # CT4, CT5
    texte = remplacer(texte, "- **But** : relancer la campagne sur tout ce que L01 à L84 ont construit, comme le demande l'étape 13.\n- **Dépend de** : L84.",
                      "- **But** : relancer la campagne sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit, comme le demande l'étape 13.\n- **Dépend de** : L84, L107.")
    texte = remplacer(texte, "comme CT3, avec en plus l'API, les intégrations par leurs fausses implémentations, les abonnements et les procédures de l'éditeur.",
                      "comme CT3, avec en plus le paiement d'une facture par un lien Stripe par sa fausse implémentation, les formules et les abonnements, et les procédures de l'éditeur à l'écran (L107) ; l'API, refusée, n'existe pas (L81 retiré).")
    i_ct5 = texte.index("#### CT5 · ")
    j_ct5 = texte.index("#### L88 · ")
    bloc = texte[i_ct5:j_ct5]
    bloc2 = remplacer(bloc, "- **Dépend de** : L87.", "- **Dépend de** : L87, L108, L109, L110.")
    texte = texte[:i_ct5] + bloc2 + texte[j_ct5:]

    # partie 5
    texte = remplacer(texte, "| S82 | Le vendeur dépose ses propres notes de frais | L34 | marque « À revoir » en L34 |",
                      "| S82 | Le vendeur dépose ses propres notes de frais | L100 | marque « À revoir » en L100 (L34 avant le relevé des lots) |")
    texte = remplacer(texte, "| S92 | Des compteurs dans les listes | L13 | marque « À revoir » en L13 |",
                      "| S92 | Des compteurs dans les listes | L92 | écrit depuis (`ecrans.md`, « Compteurs d'une liste ») ; L92 (L13 avant le relevé des lots) |")
    texte = remplacer(texte, "| S111 | De nouvelles entrées d'audit | L51, L79, L81 | marque « À revoir » en L51 |",
                      "| S111 | De nouvelles entrées d'audit | L51, L79 (L81 retiré) | marque « À revoir » en L51 |")
    texte = remplacer(texte, "| S112 | Des exports XLSX | L36, L59 | marque « À revoir » en L36, L59 |",
                      "| S112 | Des exports XLSX | L101, L59 | marque « À revoir » en L101, L59 (L36 avant le relevé des lots) |")
    texte = remplacer(texte, "Le lot qui applique ce fichier (4.4) écrit d'abord sa règle, puis la code.",
                      "Le lot où 4.1 range ce fichier écrit d'abord sa règle, puis la code.")
    texte = remplacer(texte, "| Agrégateur bancaire, EBICS ou DSP2 (Q23.6, ouverte) | `outillage.md` ; S116 ; `cahier/1` § 30 | L57 |",
                      "| Agrégateur bancaire, EBICS ou DSP2 (Q23.6, ouverte) | `outillage.md` ; S116 ; `cahier/1` § 30 | L57, L103 : d'ici l'accord, la banque entre par l'import des relevés |")
    texte = remplacer(texte, "| Lecture des pièces (OCR) (Q23.8, ouverte) | `outillage.md` ; S116 | L56 |",
                      "| Lecture des pièces (OCR) : refusée (décision de l'éditeur du 15/12/2026) ; Q23.8 sans objet | `outillage.md` ; S116 | aucun |")
    texte = remplacer(texte, "| API publique REST, webhooks, OAuth 2.0 (Q22.1 de l'étude de la partie 22 ; OAuth 2.0 aussi Q23.12 de l'étude de la partie 23 ; ouvertes) | `outillage.md` | L81 (« Entrée ») |",
                      "| API publique REST, webhooks, OAuth 2.0 : refusés (décision de l'éditeur du 15/12/2026) ; Q22.1 et Q23.12 sans objet ; PILIQI n'est que client de l'OAuth de Stripe (S257-Q1) | `outillage.md` ; `api-et-webhooks.md` | aucun : L81 retiré ; L01 écrit le test « aucune route /api » |")
    texte = remplacer(texte, "| Prestataire de paiement en ligne (Q23.1 de l'étude de la partie 23, ouverte) | `outillage.md` ; `cahier/1` § 30 ; feuille de route, étape 11 | L82 (« Entrée ») |",
                      "| Prestataire de paiement en ligne : Stripe, accepté (décision de l'éditeur du 15/12/2026), par Stripe Connect (décision de l'éditeur du 19/12/2026, S257) ; Q23.1 close | `outillage.md` ; `integrations-et-paiement-en-ligne.md` ; feuille de route, étape 11 | L82 (« Entrée » : réponse écrite de Stripe sur la clause « France » 9.1, S257-Q2) |")
    texte = remplacer(texte, "| Outils comptables et outils du client : connecteurs, OAuth 2.0 (Q23.12 de l'étude de la partie 23, ouverte) | `outillage.md` ; `cahier/1` § 30 ; feuille de route, étape 11 | L82 (« Entrée ») |",
                      "| Outils comptables et outils du client : connecteurs refusés (décision de l'éditeur du 15/12/2026) ; Q23.12 sans objet | `outillage.md` ; `cahier/1` § 30 | aucun |")
    texte = remplacer(texte, "| Hébergeur, coffre des clés, second site des sauvegardes, domaine de la démonstration | S117 ; `demonstration.md` | L87, L88 |",
                      "| Hébergeur, coffre des clés, second site des sauvegardes, domaine de la démonstration : Scaleway, région de Paris, accepté (`outillage.md`) | S117 ; `demonstration.md` ; `outillage.md` | L87, L109, L88 |\n| Page de l'état du service, sur une instance Scaleway à part (S264, question posée à l'éditeur) | `outillage.md` | L109 |")

    # partie 4 : l'ancienne devient 4.5 à 4.9
    i4 = texte.index("## 4. Tableaux de couverture")
    i5 = texte.index("## 5. ")
    ancienne_4 = texte[i4:i5]
    a4 = ancienne_4[ancienne_4.index("### 4.1 Étapes"):]
    d44 = a4.index("### 4.4 Fichiers de règles")
    f44 = a4.index("### 4.5 Ce que la couverture")
    a4 = a4[:d44] + a4[f44:]
    for ancien, nouveau in [("### 4.1 Étapes", "### 4.5 Étapes"), ("### 4.2 Modules", "### 4.6 Modules"),
                            ("### 4.3 Écrans", "### 4.7 Écrans"), ("### 4.5 Ce que la couverture", "### 4.8 Ce que la couverture"),
                            ("### 4.6 Code existant", "### 4.9 Code existant"), ("4.6 en donne les totaux", "4.9 en donne les totaux")]:
        a4 = remplacer(a4, ancien, nouveau)
    for ancien, nouveau in [
        ("| L01 à L33 (L30 à L33 : activités des établissements, TA) |", "| L01 à L33 (L30 à L33 : activités des établissements, TA) ; L89 à L99, ajoutés par le relevé des lots |"),
        ("| 5 · Comptabilité | L35, L37, L49 |", "| 5 · Comptabilité | L35, L37, L49 ; la comptabilité générale de la société : L102 à L105 |"),
        ("| 6 · Tableau de bord et rapports | L29, L36 |", "| 6 · Tableau de bord et rapports | L29, L36 ; tables de totaux et vérification de chaque nuit : L91 ; compteurs des listes : L92 ; rapports exportables : L101 |"),
        ("| 10 · API v1 et webhooks | L81 |", "| 10 · API v1 et webhooks | sans objet (API refusée le 15/12/2026) : L81 retiré, son numéro jamais repris ; L01 écrit le test « aucune route /api » |"),
        ("| 11 · Intégrations externes | L82 |", "| 11 · Paiement d'une facture par un lien Stripe | L82 |"),
        ("| 12 · Abonnements | L83 |", "| 12 · Abonnements | L90 (formule et garde des fonctions), L83 |"),
        ("| L84, CT4 |", "| L84, L107, CT4 |"),
        ("| L42, L43, L44, puis L45,", "| L42, L43, L44, L106, puis L45,"),
        ("| 15 · Mise en production | L85, L86, L87, CT5, L88 |", "| 15 · Mise en production | L85, L86, L108, L87, L109, L110, CT5, L88 |"),
        ("L71 (ENF-23, ENF-24), L85 à L88, CT5 |", "L71 (ENF-23, ENF-24), L85 à L88, L89 (faketime), L109 (hébergement, reprise après une panne), CT5 |"),
        ("L71, L72, L74, L77, L81, L82 ; liste en 5.9 |", "L71, L72, L74, L77, L82, L103 (L81 retiré) ; liste en 5.9 |"),
        ("- **Étapes, modules, fichiers de règles** : aucun sans lot.", "- **Étapes, modules, fichiers de règles** : aucun sans lot ; chaque section des règles a son lot (4.1, relevé des lots du 19/12/2026)."),
        ("- la formule, ses limites et son prix : L83, qui attend l'accord de l'éditeur (Q24.1 de l'étude de la partie 24, ouverte) ;",
         "- la formule, ses limites et son prix : écrits depuis (quatre formules du 19/12/2026, `abonnements-formules.md` ; Q24.1 close) : L90 et L83 ;"),
    ]:
        a4 = remplacer(a4, ancien, nouveau)
    m = re.search(r"^- \*\*Écrans nécessaires que la maquette ne montre pas\*\* : .*$", a4, re.M)
    if not m:
        raise Echec("puce des écrans nécessaires introuvable")
    a4 = a4[:m.end()] + " Relevé des lots : L81, retiré, n'attend plus rien ; L82 attend aussi la connexion du compte Stripe par Stripe Connect, L105 la sortie du micro (lot W7 de l'étude, en cours), L110 les pages légales." + a4[m.end():]
    m = re.search(r"^### 4\.7 Écrans.*?\n(?=### 4\.8)", a4, re.M | re.S)
    a4 = a4[:m.end()].rstrip("\n") + "\n\nLes lots ajoutés par le relevé citent, dans leur « Écrans », leurs images de `en-cours/` (études des parties et des logiciels comparables, site public). Restent à dessiner : la connexion du compte Stripe par Stripe Connect (L82), la sortie du micro (L105, lot W7 de l'étude, en cours) et les pages légales (L110).\n\n" + a4[m.end():]

    qpl = questions_par_lot(depot, ranges)
    lo = lois(depot, ranges, chaine)
    nouvelle_4 = partie4(ranges, chaine, phase, qpl, lo, a4.rstrip("\n") + "\n")
    texte = texte[:i4] + nouvelle_4 + "\n" + texte[i5:]

    # partie 3 : blocs
    lignes = texte.split("\n")
    for lot in list(RG.RETIRE) + list(RG.REECRITS):
        lignes = remplacer_bloc(lignes, lot, lots_txt[lot].replace("{{REGLES}}", regles_du_lot(lot, ranges)))
    for lot, _t, _a in RG.NOUVEAUX:
        if "{{REGLES}}" not in lots_txt[lot]:
            raise Echec(f"{lot} sans « Règles appliquées »")
    places = list(RG.NOUVEAUX)
    while places:
        for item in list(places):
            lot, _t, apres = item
            if any(re.match(rf"^#### {apres} · ", l) for l in lignes):
                corps = lots_txt[lot].replace("{{REGLES}}", regles_du_lot(lot, ranges))
                if lot == LOTS_COMPTA[0]:
                    corps = ("### 3.8 bis Comptabilité de la société (étape 5)\n\n"
                             "Ajoutée par le relevé des lots : la comptabilité générale de la société, que la Complète ouvre (étape 5), après les cabinets, dont elle partage le code avec la production comptable (L53 à L65), et avant elle.\n\n" + corps)
                lignes = inserer_apres(lignes, apres, corps)
                places.remove(item)
    for lot in chaine:
        if lot in RELEVE:
            lignes = ajouter_puce(lignes, lot, puce_releve(lot))
        q = qpl.get(lot)
        if q:
            nums = ", ".join(sorted((n for n in q if n != "sans numéro"), key=ordre_naturel))
            sans = "une question ouverte sans numéro" if "sans numéro" in q else ""
            liste = " ; et ".join(x for x in (nums, sans) if x)
            lignes = ajouter_puce(lignes, lot, f"- **Questions ouvertes (relevé des lots)** : {liste} (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle.")
    texte = "\n".join(lignes)

    # contrôle léger avant d'écrire
    for lot in chaine:
        if len(re.findall(rf"^#### {lot} · ", texte, re.M)) != 1:
            raise Echec(f"titre de {lot} absent ou en double")
    cible.write_text(texte, encoding="utf-8")
    RESOLU.write_text(json.dumps({"chaine": chaine, "phase": phase, "titres": titres, "sections": ranges,
                                  "lois": lo, "questions": {k: {n: sorted(v) for n, v in d.items()} for k, d in qpl.items()}},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"écrit : {cible} ({len(texte.encode('utf-8'))} octets) ; {len(ranges)} sections ; {len(chaine)} lots dans l'ordre")


if __name__ == "__main__":
    try:
        principal(Path(sys.argv[1]), Path(sys.argv[2]))
    except Echec as e:
        print(f"ÉCHEC : {e}", file=sys.stderr)
        sys.exit(1)
