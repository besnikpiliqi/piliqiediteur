"""Relevé des lots : questions encore ouvertes dans les règles au commit figé.

Repère, ligne par ligne, chaque parenthèse (ou phrase) qui dit qu'une règle
attend l'éditeur : « question posée à l'éditeur », « question ouverte »,
« (Qn.n, ouverte) », « toutes deux ouvertes », « attend l'accord écrit »,
« attend la réponse écrite », « leur service soumis » (un service extérieur
qui attend l'éditeur ; la règle générale « restent soumis à l'éditeur » de
`outillage.md` n'est pas une question), et en tire les numéros (Snnn, Snnn-Qn,
Qn.n). Usage comme module : `questions_ouvertes(depot, commit)`.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sections import fichiers_au_commit  # noqa: E402

MARQUES = [
    r"question posée à l'éditeur",
    r"[Qq]uestion ouverte(?! reste)",
    r"\(Q\d+\.\d+(?: bis)?, ouverte\)",
    r"toutes deux ouvertes",
    r"[Aa]ttend(?:ent)? l'accord écrit",
    r"[Aa]ttend la réponse écrite",
    r"leur service soumis",
]
MARQUE = re.compile("|".join(MARQUES))
NUMERO = re.compile(r"\bS\d{3}(?:-Q\d+)?\b|\bQP?\d+(?:\.\d+)?(?: bis)?\b")


def parenthese(ligne: str, pos: int) -> str:
    """La parenthèse qui contient la position, sinon la phrase."""
    debut = ligne.rfind("(", 0, pos)
    fin = ligne.find(")", pos)
    if debut != -1 and fin != -1 and ligne.rfind(")", 0, pos) < debut:
        return ligne[debut : fin + 1]
    d = max(ligne.rfind(" ; ", 0, pos), ligne.rfind(". ", 0, pos), 0)
    f = min([x for x in (ligne.find(" ; ", pos), ligne.find(". ", pos), len(ligne)) if x != -1])
    return ligne[d:f]


def questions_ouvertes(depot: Path, commit: str) -> list[dict]:
    res = []
    for nom, lignes in fichiers_au_commit(depot, commit):
        for i, ligne in enumerate(lignes, start=1):
            for m in MARQUE.finditer(ligne):
                morceau = parenthese(ligne, m.start())
                numeros = [n for n in NUMERO.findall(morceau) if not re.fullmatch(r"Q\d+", n)]
                res.append({"fichier": nom, "ligne": i, "marque": m.group(0), "numeros": numeros, "extrait": morceau.strip()[:220]})
    return res


if __name__ == "__main__":
    import json

    q = questions_ouvertes(Path(sys.argv[1]), sys.argv[2])
    json.dump(q, sys.stdout, ensure_ascii=False, indent=1)
