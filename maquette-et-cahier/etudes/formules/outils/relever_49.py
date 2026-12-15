"""Relève les pages HTML de en-cours/ (hors depart-*) qui montrent le prix d'images de 49 € de l'abonnement.

Usage : python3 -I relever_49.py <dossier en-cours> <sortie.json>

Une page est retenue quand son texte visible (hors style et script) montre « 49 € » ou « 49,00 € »
sans chiffre devant (ni « 126,49 € », ni « 1 249,00 € ») et qu'au moins une occurrence parle
de l'abonnement (abonnement, par établissement, jours sur, prix fictif, facture de PILIQI, avoir de PILIQI).
Les autres occurrences (prix d'un ticket, d'un service) sont comptées à part, sans retenir la page.
"""
import html as htmlmod
import json
import os
import re
import sys

racine = sys.argv[1]
sortie = sys.argv[2]

MOTIF = re.compile(r"(?<![\d,.])(?<!\d\s)(?<!\d )(?<!\d )[−-]?49(?:[,.]00)?\s*€")
INDICES = re.compile(
    r"abonnement|par établissement|jours? sur \d|sur 3[01]\b|sur 2[89]\b|prix fictif|PILIQI|"
    r"Espace du cabinet|établissements? (?:ouverts?|comptés?)|par mois|Total HT prévu|"
    r"compté|K7Q2XD9M4PTH8WRC|H3M8WQ5R2NXV7D4P|× 49",
    re.I,
)


def texte_visible(brut: str) -> str:
    sans_style = re.sub(r"<style.*?</style>", " ", brut, flags=re.S)
    sans_script = re.sub(r"<script.*?</script>", " ", sans_style, flags=re.S)
    texte = htmlmod.unescape(re.sub(r"<[^>]+>", " ", sans_script))
    return re.sub(r"\s+", " ", texte)


def annotation(texte: str) -> tuple[str, str]:
    """Sépare la page dessinée de sa bande « Annotation de maquette »."""
    i = texte.find("Annotation de maquette")
    if i < 0:
        return texte, ""
    return texte[:i], texte[i:]


resultats = []
ecartees = []
for dossier, sous, fichiers in os.walk(racine):
    sous[:] = sorted(d for d in sous if not d.startswith("depart-"))
    for nom in sorted(fichiers):
        if not nom.endswith(".html") or nom.startswith("depart-"):
            continue
        chemin = os.path.join(dossier, nom)
        with open(chemin, encoding="utf-8", errors="replace") as f:
            brut = f.read()
        notes = re.findall(r'<aside[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', brut, flags=re.S)
        page = texte_visible(re.sub(r'<aside[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', " ", brut, flags=re.S))
        note = texte_visible(" ".join(notes))
        if not notes:
            page, note = annotation(page)
        dans_page = []
        dans_note = []
        autres = []
        for partie, liste in ((page, dans_page), (note, dans_note)):
            for m in MOTIF.finditer(partie):
                avant = partie[max(0, m.start() - 160): m.start()]
                apres = partie[m.end(): m.end() + 80]
                extrait = (avant + m.group(0) + apres).strip()
                if INDICES.search(avant + apres):
                    liste.append(extrait[-230:])
                else:
                    autres.append(extrait[-140:])
        rel = os.path.relpath(chemin, racine)
        if dans_page or dans_note:
            resultats.append({
                "page": rel,
                "dans_la_page": len(dans_page),
                "dans_l_annotation": len(dans_note),
                "extraits": (dans_page + dans_note)[:4],
            })
        elif autres:
            ecartees.append({"page": rel, "extraits": autres[:2]})

with open(sortie, "w", encoding="utf-8") as f:
    json.dump({"retenues": resultats, "ecartees": ecartees}, f, ensure_ascii=False, indent=1)
print(len(resultats), "pages retenues ;", len(ecartees), "pages écartées (autre 49 €)")
