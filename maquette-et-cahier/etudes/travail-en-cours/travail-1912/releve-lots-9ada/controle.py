"""Relevé des lots : contrôle du plan relevé.

Relit le plan écrit par `genere.py`, sans rien lui emprunter, et vérifie :
chaque section des règles (au commit figé) rangée une seule fois dans un lot
qui existe ; chaque lot cité par les règles présent au plan ; aucun numéro
repris ; L81 et L101 gardés et marqués retirés ; l'ordre de 3.1 ; les dépendances ;
les champs de chaque lot ajouté ; les questions ouvertes nommées.

Usage : python3 -I -B controle.py <dépôt> <plan relevé>  (sortie : rapport ;
code de sortie 1 si une vérification échoue)
"""
import re
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import rangement as RG  # noqa: E402
from sections import fichiers_au_commit, sections_du_texte  # noqa: E402

AVANT = ICI / "5-plan-de-construction.avant-releve.md"
CHAMPS = ["But", "Dépend de", "Entrée", "Code existant", "Écrans", "Ce que le lot écrit",
          "Règles appliquées", "Tests", "Vérification de l'isolation", "Fait"]
LOT = re.compile(r"\b(L\d{2,3}|CT\d)\b")

resultats: list[tuple[bool, str, list[str]]] = []


def verifier(ok: bool, titre: str, details: list[str] | None = None) -> None:
    resultats.append((ok, titre, details or []))


def titres(texte: str) -> dict[str, list[str]]:
    d: dict[str, list[str]] = {}
    for m in re.finditer(r"^#### (L\d{2,3}|CT\d) · (.*)$", texte, re.M):
        d.setdefault(m.group(1), []).append(m.group(2))
    return d


def bloc(texte: str, lot: str) -> str:
    m = re.search(rf"^#### {lot} · .*?(?=^#{{2,4}} )", texte, re.M | re.S)
    return m.group(0) if m else ""


def chaine(texte: str) -> list[str]:
    m = re.search(r"^(L01 → .*)$", texte, re.M)
    return m.group(1).split(" → ") if m else []


def lots_de(ligne: str) -> list[str]:
    phrases = [p for p in re.split(r"(?<=\.) ", ligne) if "ne dépend plus" not in p]
    return LOT.findall(" ".join(phrases))


def principal(depot: Path, plan: Path) -> int:
    texte = plan.read_text(encoding="utf-8")
    avant = AVANT.read_text(encoding="utf-8")
    fichiers = fichiers_au_commit(depot, RG.COMMIT)
    sections = []
    for nom, lignes in fichiers:
        sections.extend(sections_du_texte(nom, lignes))
    t = titres(texte)
    t_avant = titres(avant)
    ordre = chaine(texte)
    pos = {x: i for i, x in enumerate(ordre)}

    # 1. fichiers et sections
    verifier(len(fichiers) == 52, f"fichiers de règles au commit {RG.COMMIT} : {len(fichiers)} (CLAUDE.md, feuille de route, .claude/rules/*.md hors laravel-boost/)")
    i41 = texte.index("### 4.1 Rangement des règles")
    i42 = texte.index("### 4.2 Lots et sections")
    p41 = texte[i41:i42]
    vus: Counter = Counter()
    lots_ranges: dict[str, str] = {}
    mauvais_lot, mauvais_renvoi = [], []
    for m in re.finditer(r"^#### `([^`]+)` \((\d+) sections\)\n(.*?)(?=^#### |\Z)", p41, re.M | re.S):
        f = m.group(1)
        lignes = [l for l in m.group(3).split("\n") if l.startswith("| ") and not l.startswith("| § ") and not l.startswith("| ---")]
        if len(lignes) != int(m.group(2)):
            mauvais_lot.append(f"{f} : {len(lignes)} lignes pour {m.group(2)} annoncées")
        for l in lignes:
            cols = [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]]
            sid = f"{f} §{cols[0]}"
            vus[sid] += 1
            lots_ranges[sid] = cols[2]
            if cols[2] not in pos:
                mauvais_lot.append(f"{sid} → {cols[2]} (absent de l'ordre)")
            for r in LOT.findall(cols[3]):
                if r not in t:
                    mauvais_renvoi.append(f"{sid} : renvoi {r} sans titre au plan")
                elif r in RG.RETIRE:
                    mauvais_renvoi.append(f"{sid} : renvoi à {r}, retiré (permis : il dit pourquoi)") if f not in (".claude/feuille-de-route.md", "api-et-webhooks.md") else None
                elif r in pos and cols[2] in pos and pos[r] <= pos[cols[2]]:
                    mauvais_renvoi.append(f"{sid} : renvoi {r} avant ou égal à son lot {cols[2]}")
            for r in LOT.findall(cols[4]):
                if r not in pos or (cols[2] in pos and pos[r] >= pos[cols[2]]):
                    mauvais_renvoi.append(f"{sid} : appui {r} absent ou pas plus tôt que {cols[2]}")
    ids = [s["id"] for s in sections]
    manquent = [i for i in ids if vus[i] == 0]
    doubles = [i for i in ids if vus[i] > 1]
    en_trop = [i for i in vus if i not in set(ids)]
    verifier(not manquent and not doubles and not en_trop,
             f"sections rangées : {len(ids)} au commit, {sum(1 for i in ids if vus[i] == 1)} rangées une seule fois",
             [f"non rangée : {i}" for i in manquent] + [f"rangée plusieurs fois : {i}" for i in doubles] + [f"inconnue : {i}" for i in en_trop])
    verifier(not mauvais_lot, "chaque section rangée dans un lot de l'ordre de 3.1", mauvais_lot)
    verifier(not mauvais_renvoi, "renvois plus loin dans l'ordre, appuis plus tôt, tous au plan", [x for x in mauvais_renvoi if x])

    # 2. lots cités par les règles
    cites = Counter()
    for nom, lignes in fichiers:
        for l in lignes:
            for x in LOT.findall(l):
                cites[x] += 1
    absents = sorted((x for x in cites if x not in t), key=lambda x: (x[:2], int(re.sub(r"\D", "", x))))
    verifier(not absents, f"lots cités par les règles ({len(cites)} numéros différents) présents au plan", absents)

    # 3. numéros
    doublons = [x for x, v in t.items() if len(v) != 1]
    verifier(not doublons, "chaque titre de lot une seule fois en partie 3", doublons)
    nums = sorted(int(x[1:]) for x in t if x.startswith("L"))
    attendu = list(range(1, max(nums) + 1))
    verifier(nums == attendu, f"numéros L01 à L{max(nums)} tous présents, sans trou ni double", [f"manque L{i:02d}" for i in set(attendu) - set(nums)])
    nouveaux = [x[0] for x in RG.NOUVEAUX]
    verifier(nouveaux == [f"L{i}" for i in range(89, 89 + len(nouveaux))], f"lots ajoutés : {nouveaux[0]} à {nouveaux[-1]}, à la suite de L88")
    changes = [x for x in t_avant if x not in ("L81", "L82", "L83") and t_avant[x] != t.get(x)]
    verifier(not changes, "titres des lots L01 à L88 et CT1 à CT5 inchangés, hors L81 à L83", changes)
    verifier(all(x in t and "retiré" in t[x][0] and x not in pos for x in RG.RETIRE),
             f"lots retirés ({', '.join(RG.RETIRE)}) gardés, marqués « retiré », hors de l'ordre",
             [x for x in RG.RETIRE if x not in t or "retiré" not in t[x][0] or x in pos])
    verifier(all(t[x][0].startswith(RG.REECRITS[x].split(" (")[0]) for x in RG.REECRITS), "L82 et L83 réécrits sous leur titre nouveau")

    # 4. ordre
    dans_ordre = Counter(ordre)
    verifier(all(v == 1 for v in dans_ordre.values()) and set(ordre) == set(t) - set(RG.RETIRE),
             f"ordre de 3.1 : {len(ordre)} lots, chacun une fois, tous ceux du plan hors les lots retirés ({', '.join(RG.RETIRE)})",
             [x for x in set(t) - set(RG.RETIRE) - set(ordre)] + [x for x, v in dans_ordre.items() if v > 1])
    m = re.search(r"^(\d+) lots : (\d+) lots de construction .*? et (\d+) campagnes", texte, re.M)
    verifier(bool(m) and int(m.group(1)) == len(ordre) and int(m.group(2)) == sum(1 for x in ordre if x.startswith("L")) and int(m.group(3)) == sum(1 for x in ordre if x.startswith("CT")),
             "le compte de 3.1 suit l'ordre")
    ph = texte[texte.index("| Phase | Lots |"):texte.index("### 3.2 ")]
    lots_ph = []
    for l in ph.split("\n")[2:]:
        if l.startswith("| "):
            cel = l.split("|")[2]
            for morceau in cel.split(","):
                morceau = morceau.strip()
                r = re.fullmatch(r"L(\d+) à L(\d+)", morceau)
                lots_ph.extend([f"L{i:02d}" for i in range(int(r[1]), int(r[2]) + 1)] if r else [morceau])
    verifier(lots_ph == ordre, "tableau des phases : les lots de l'ordre, dans l'ordre")
    # place des lots en partie 3 dans l'ordre
    places = [m.group(1) for m in re.finditer(r"^#### (L\d{2,3}|CT\d) · ", texte, re.M) if m.group(1) not in RG.RETIRE]
    verifier(places == ordre, "les lots de la partie 3 se suivent dans l'ordre de 3.1")

    # 5. dépendances
    def violations(tx: str, ordre_tx: list[str]) -> set[str]:
        p = {x: i for i, x in enumerate(ordre_tx)}
        v = set()
        for lot in ordre_tx:
            b = bloc(tx, lot)
            m = re.search(r"^- \*\*Dépend de\*\* : (.*)$", b, re.M)
            if not m:
                continue
            for d in lots_de(m.group(1)):
                if d not in p:
                    v.add(f"{lot} dépend de {d}, absent de l'ordre")
                elif p[d] >= p[lot]:
                    v.add(f"{lot} dépend de {d}, qui vient après")
        return v
    v_apres = violations(texte, ordre)
    v_avant = violations(avant, chaine(avant))
    neuves = sorted(v_apres - v_avant)
    verifier(not neuves, "« Dépend de » : chaque lot cité vient avant (aucune violation nouvelle)", neuves)
    if v_avant & v_apres:
        verifier(True, "violations déjà dans le plan d'avant le relevé, laissées telles quelles", sorted(v_avant & v_apres))

    # 6. lots ajoutés et réécrits : champs
    manques = []
    for lot in [x for x in nouveaux if x not in RG.RETIRE] + list(RG.REECRITS):
        b = bloc(texte, lot)
        for c in CHAMPS:
            if f"- **{c}**" not in b:
                manques.append(f"{lot} : « {c} »")
        if "{{REGLES}}" in b:
            manques.append(f"{lot} : « Règles appliquées » non rempli")
    verifier(not manques, "lots ajoutés et réécrits : chaque champ du format de la partie 3", manques)
    manques_r = []
    for lot in RG.RETIRE:
        b = bloc(texte, lot)
        for c, v in (("Retiré", ""), ("Ce qui en reste", ""), ("Dépend de", " : sans objet."), ("Fait", " : sans objet")):
            if f"- **{c}**{v}" not in b:
                manques_r.append(f"{lot} : « {c} »{v}")
        if "ne se reprend jamais" not in b:
            manques_r.append(f"{lot} : numéro jamais repris")
    verifier(not manques_r, "lots retirés : « Retiré », « Ce qui en reste », « Dépend de » et « Fait » sans objet, numéro jamais repris", manques_r)
    sans = [x for x in nouveaux if x not in RG.RETIRE and x not in set(lots_ranges.values())]
    verifier(not sans, "chaque lot ajouté, hors les lots retirés, code en premier au moins une section des règles", sans)
    verifier(lots_ranges.get("tableau-de-bord.md §34") == "L29" and "S260" in bloc(texte, "L101") and "S260" in bloc(texte, "L29")
             and "S260" in bloc(texte, "L36") and not re.search(r"^\| L101 \| S260", texte, re.M),
             "S260 (pas d'export des chiffres des graphiques) : « Rapports exportables » rangé en L29, L101 retiré, L29 et L36 le testent")
    b82 = bloc(texte, "L82")
    verifier("S257-Q2" in b82 and "S257-Q7" in b82 and "9.1" in b82 and "Stripe Connect" in b82 and "traceurs de Stripe" in b82
             and "LISEZMOI-ECH-W9.md" in b82 and "N23.11" in b82 and "Attend l'écran" not in b82
             and "Attend la réponse écrite" not in b82 and "sans laquelle le lot ne commence pas" not in b82,
             "L82 charge stripe.js sur la page du lien avec l'accord du client (S257-Q2, S257-Q7), sans attendre de réponse écrite de Stripe, et cite ses écrans dessinés (W7, W8, W9)")
    verifier("sortie du micro" in bloc(texte, "L105") and "W8" in bloc(texte, "L105") and "à dessiner" not in bloc(texte, "L105"), "L105 cite l'écran dessiné de la sortie du micro (lot W8)")
    b90, b83, b84, b105 = bloc(texte, "L90"), bloc(texte, "L83"), bloc(texte, "L84"), bloc(texte, "L105")
    t44 = texte[texte.index("### 4.4 Questions ouvertes"):texte.index("### 4.5 ")]
    verifier("Attend la réponse de l'éditeur" not in b90 and "sans garde" not in b90 and "L90" in b90
             and "prestataire d'encaissement (Q24.4)" not in b83 and "Q24.5" in b83
             and "N25.21" in b84 and "W10" in b84 and not re.search(r"(?<!La marque )« Attend l'écran", b84)
             and "W11" in b105 and "passage au réel" in b105
             and not re.search(r"S138 :|S257-Q4 :|S257-Q5 :|S257-Q7 :|Q24\.4 :", t44),
             "réponses de l'éditeur du 19/12 (S138, S257-Q4, S257-Q5, S257-Q7, L90, Q24.4) : L90 sans attente, L83 n'attend que Q24.5, L84 et L105 citent W10 et W11, plus de ligne en 4.4")
    reste_m: list[str] = []
    leves_w19 = ["L45"]
    leves_w13 = ["L14", "L21", "L28", "L30", "L32", "L48", "L55", "L61", "L64", "L66", "L67"]
    leves_m = ["L07", "L08", "L09", "L10", "L17", "L24", "L31", "L33", "L36", "L37", "L38", "L40", "L50", "L53", "L58", "L62", "L63", "L68",
               "L69", "L71", "L73", "L74", "L75", "L77", "L78", "L79", "L80", "L110"]
    faux_m = [x for x in reste_m if not re.search(r"(?<!La marque )« Attend l'écran", bloc(texte, x))]
    faux_m += [x for x in leves_m if re.search(r"(?<!La marque )« Attend l'écran", bloc(texte, x)) or "relevé des marques du 19/12/2026" not in bloc(texte, x)]
    faux_m += [x for x in leves_w13 if re.search(r"(?<!La marque )« Attend l'écran", bloc(texte, x)) or "est levée le 20/12/2026" not in bloc(texte, x) or "étude W13 du 20/12/2026" not in bloc(texte, x)]
    faux_m += [x for x in leves_w19 if re.search(r"(?<!La marque )« Attend l'écran", bloc(texte, x)) or "est levée le 20/12/2026" not in bloc(texte, x) or "étude W19 du 20/12/2026" not in bloc(texte, x) or "guichet-unique-oss.md" not in bloc(texte, x)]
    t48 = re.search(r"^- \*\*Écrans nécessaires que la maquette ne montre pas\*\* : (.*)$", texte, re.M).group(1)
    faux_m += [x for x in reste_m if x not in t48]
    faux_m += [x for x in leves_w13 if x not in t48]
    faux_m += [x for x in leves_w19 if x not in t48]
    verifier(not faux_m and t48.startswith("Aucun lot ne porte plus « Attend l'écran de la maquette » : la marque de L45 est levée") and "1 lot porte" not in t48 and "12 lots portent" not in t48,
             "relevé des marques du 19/12, études W13 et W19 du 20/12 : 40 marques « Attend l'écran » levées, aucune ne reste, dit en 4.8", faux_m)
    verifier("L81" not in re.sub(r"ne dépend plus de L81", "", re.search(r"^- \*\*Dépend de\*\* : (.*)$", b82, re.M).group(1)), "L82 ne dépend plus de L81")
    verifier("L82" not in lots_de(re.search(r"^- \*\*Dépend de\*\* : (.*)$", bloc(texte, "L83"), re.M).group(1)), "L83 ne dépend plus de L82")

    # 7. questions ouvertes
    i44 = texte.index("### 4.4 Questions ouvertes")
    i45 = texte.index("### 4.5 ")
    sans_puce = []
    n_q = 0
    for l in texte[i44:i45].split("\n"):
        m = re.match(r"^\| (L\d{2,3}) \| (.*?) \| (.*?) \|$", l)
        if m and m.group(2) != "—":
            n_q += 1
            if "**Questions ouvertes (relevé des lots)**" not in bloc(texte, m.group(1)):
                sans_puce.append(m.group(1))
    verifier(not sans_puce, f"questions ouvertes : {n_q} lots les nomment en 4.4 et dans leur texte", sans_puce)

    # 8. inverse
    i43 = texte.index("### 4.3 ")
    inv = set(re.findall(r"^\| (L\d{2,3}|CT\d) \|", texte[i42:i43], re.M))
    verifier(inv == set(t), "tableau 4.2 : une ligne par lot, les lots retirés compris", sorted(set(t) ^ inv))
    verifier("{{REGLES}}" not in texte and "<!--" not in texte, "aucune marque de travail restée dans le plan")
    verifier("(4.4)" not in texte[texte.index("## 5. "):], "partie 5 : plus de renvoi à l'ancien tableau 4.4")

    ok = all(r[0] for r in resultats)
    print(f"Contrôle du relevé des lots · plan : {plan.name} · règles au commit {RG.COMMIT}\n")
    for bon, titre, details in resultats:
        print(f"[{'ok' if bon else 'ÉCHEC'}] {titre}")
        for d in details[:40]:
            print(f"    - {d}")
        if len(details) > 40:
            print(f"    … et {len(details) - 40} de plus")
    print(f"\n{'Tout est bon.' if ok else 'Des vérifications échouent.'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(principal(Path(sys.argv[1]), Path(sys.argv[2])))
