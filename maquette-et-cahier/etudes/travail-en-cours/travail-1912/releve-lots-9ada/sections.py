"""Relevé des lots : liste des sections de chaque fichier de règles.

Une section est :
- dans `CLAUDE.md` : chaque point du protocole de rigueur, puis chaque puce
  de tête sous un titre ;
- dans `.claude/feuille-de-route.md` : chaque puce de « Fait » et chaque étape
  numérotée ;
- dans `lois-a-relire.md` : chaque titre `###` (il nomme déjà son lot) ;
- ailleurs : chaque titre `##`/`###` qui porte un thème (« Décisions de
  l'éditeur », « Façon de travailler » ne sont que des enveloppes) et chaque
  puce de tête de son bloc ; quand un bloc a au plus huit puces de tête, la
  puce de tête n'est qu'une enveloppe de thèmes : chacune de ses sous-puces
  directes est aussi une section ; plus bas, la descente se fait quand un
  groupe a au plus trois puces (« X, suite : » puis « Thème : »).

Usage : python3 -I sections.py <racine du dépôt> [<commit>]  → JSON sur la sortie
(avec un commit, les fichiers sont lus à ce commit par `git show`).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ENVELOPPES = {
    "Décisions de l'éditeur",
    "Façon de travailler",
}
SEUIL_DESCENTE = 8
PUCE = re.compile(r"^( *)(?:- |\d+(?: bis)?\. )(.*)$")


def libelle(texte: str) -> str:
    t = re.sub(r"\*\*|`", "", texte).strip()
    t = re.sub(r"^\[[ x]\]\s*", "", t)
    coupe = re.split(r" : | \(|\. |, |; ", t, maxsplit=1)[0]
    mots = coupe.split()
    if len(mots) > 9:
        coupe = " ".join(mots[:9]) + " …"
    return coupe.strip(" :.;,")


def fichiers(racine: Path) -> list[Path]:
    regles = sorted((racine / ".claude" / "rules").glob("*.md"))
    return [racine / "CLAUDE.md", racine / ".claude" / "feuille-de-route.md", *regles]


def blocs(lignes: list[str]):
    """Découpe en blocs (titre, [(n° de ligne, ligne)])."""
    titre = ""
    courant: list[tuple[int, str]] = []
    dans_entete = False
    for i, ligne in enumerate(lignes, start=1):
        if i == 1 and ligne.strip() == "---":
            dans_entete = True
            continue
        if dans_entete:
            if ligne.strip() == "---":
                dans_entete = False
            continue
        m = re.match(r"^(#{1,4}) (.*)$", ligne)
        if m:
            yield titre, len(m.group(1)), courant
            titre = m.group(2).strip()
            courant = [(i, ligne)]
            continue
        courant.append((i, ligne))
    yield titre, 0, courant


SEUIL_PROFOND = 3


def arbre_des_puces(puces):
    """Range les puces en arbre : [(ligne, texte, [enfants])]."""
    racine: list = []
    pile: list[tuple[int, list]] = [(-1, racine)]
    for i, retrait, texte in puces:
        while pile and pile[-1][0] >= retrait:
            pile.pop()
        noeud = (i, texte, [])
        pile[-1][1].append(noeud)
        pile.append((retrait, noeud[2]))
    return racine


def parcourir(noeuds, profondeur, titre, parent, ajoute, lignes):
    seuil = SEUIL_DESCENTE if profondeur == 0 else SEUIL_PROFOND
    for i, texte, enfants in noeuds:
        sorte = "puce" if profondeur == 0 else "sous-puce"
        ajoute(sorte, i, texte, titre, parent)
        if len(enfants) >= 2 and len(noeuds) <= seuil:
            parcourir(enfants, profondeur + 1, titre, libelle(texte), ajoute, lignes)
        elif len(noeuds) <= seuil and len(enfants) == 1 and enfants[0][2]:
            parcourir(enfants, profondeur + 1, titre, libelle(texte), ajoute, lignes)


def sections_du_fichier(chemin: Path, racine: Path) -> list[dict]:
    nom = chemin.name if chemin.parent.name == "rules" else str(chemin.relative_to(racine))
    return sections_du_texte(nom, chemin.read_text(encoding="utf-8").splitlines())


def fichiers_au_commit(depot: Path, commit: str) -> list[tuple[str, list[str]]]:
    """Les fichiers de règles au commit figé : (nom, lignes), dans l'ordre de `fichiers`."""
    sortie = subprocess.run(
        ["git", "-C", str(depot), "ls-tree", "--name-only", commit, ".claude/rules/"],
        capture_output=True, text=True, check=True,
    ).stdout.split()
    regles = sorted(c for c in sortie if c.endswith(".md"))
    res = []
    for chemin in ["CLAUDE.md", ".claude/feuille-de-route.md", *regles]:
        texte = subprocess.run(
            ["git", "-C", str(depot), "show", f"{commit}:{chemin}"],
            capture_output=True, text=True, check=True,
        ).stdout
        nom = chemin.rsplit("/", 1)[-1] if chemin.startswith(".claude/rules/") else chemin
        res.append((nom, texte.splitlines()))
    return res


def sections_au_commit(depot: Path, commit: str) -> list[dict]:
    tout: list[dict] = []
    for nom, lignes in fichiers_au_commit(depot, commit):
        tout.extend(sections_du_texte(nom, lignes))
    return tout


def sections_du_texte(nom: str, lignes: list[str]) -> list[dict]:
    res: list[dict] = []

    def ajoute(sorte: str, ligne: int, texte: str, titre: str, parent: str = "") -> None:
        res.append(
            {
                "fichier": nom,
                "n": len(res) + 1,
                "id": f"{nom} §{len(res) + 1}",
                "sorte": sorte,
                "ligne": ligne,
                "titre": titre,
                "parent": parent,
                "libelle": libelle(texte),
                "texte": texte.strip(),
            }
        )

    for titre, _niveau, contenu in blocs(lignes):
        if not contenu:
            continue
        premiere = contenu[0][1]
        est_titre = premiere.startswith("#")
        corps = contenu[1:] if est_titre else contenu
        niveau_titre = len(premiere) - len(premiere.lstrip("#")) if est_titre else 0
        if est_titre and niveau_titre >= 2 and titre not in ENVELOPPES:
            if nom == "lois-a-relire.md" and niveau_titre == 3:
                ajoute("titre", contenu[0][0], titre, titre)
                continue
            if nom == "lois-a-relire.md":
                # le titre général du fichier : sa partie d'en-tête est une section
                ajoute("titre", contenu[0][0], titre, titre)
                continue
            ajoute("titre", contenu[0][0], titre, titre)
        if nom == "lois-a-relire.md":
            continue
        puces = []
        for i, l in corps:
            m = PUCE.match(l)
            if m:
                puces.append((i, len(m.group(1)), m.group(2)))
        if nom in ("CLAUDE.md", ".claude/feuille-de-route.md"):
            for i, retrait, texte in puces:
                if retrait == 0:
                    sorte = "point" if re.match(r"^\s*\d", lignes[i - 1]) else "puce"
                    ajoute(sorte, i, texte, titre)
            continue
        arbre = arbre_des_puces(puces)
        parcourir(arbre, 0, titre, "", ajoute, lignes)
    return descendre(nom, lignes, res)


# Puces dont les sous-puces directes sont aussi des sections, numérotées « n.k »
# sans changer le numéro des autres : chacune porte un lot du relevé à elle seule
# (« Aide et contact », « Écrire à l'éditeur », le passage sous faketime).
DESCENTES = {
    ("ecrans.md", 23),
    ("ecrans.md", 38),
    ("outillage.md", 20),
}


def descendre(nom: str, lignes: list[str], res: list[dict]) -> list[dict]:
    sortie: list[dict] = []
    for s in res:
        sortie.append(s)
        if (nom, s["n"]) not in DESCENTES:
            continue
        m = PUCE.match(lignes[s["ligne"] - 1])
        retrait = len(m.group(1)) if m else 0
        enfant = None
        k = 0
        for i in range(s["ligne"], len(lignes)):
            l = lignes[i]
            if not l.strip():
                continue
            mm = PUCE.match(l)
            r = len(mm.group(1)) if mm else len(l) - len(l.lstrip())
            if r <= retrait:
                break
            if mm and enfant is None:
                enfant = r
            if mm and r == enfant:
                k += 1
                sortie.append(
                    {
                        "fichier": nom,
                        "n": f"{s['n']}.{k}",
                        "id": f"{nom} §{s['n']}.{k}",
                        "sorte": "sous-puce",
                        "ligne": i + 1,
                        "titre": s["titre"],
                        "parent": s["libelle"],
                        "libelle": libelle(mm.group(2)),
                        "texte": mm.group(2).strip(),
                    }
                )
    return sortie


def main() -> None:
    racine = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    if len(sys.argv) > 2:
        tout = sections_au_commit(racine, sys.argv[2])
    else:
        tout = []
        for f in fichiers(racine):
            if not f.exists():
                continue
            tout.extend(sections_du_fichier(f, racine))
    json.dump(tout, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
