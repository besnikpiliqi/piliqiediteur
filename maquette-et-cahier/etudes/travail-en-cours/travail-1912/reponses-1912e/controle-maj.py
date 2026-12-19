import sys
from pathlib import Path
D = Path("/tmp/claude-0/s/776445562285/scratchpad/releve-lots-9ada")
def remplacer(f, paires):
    t = (D/f).read_text(encoding="utf-8")
    for a, b in paires:
        if t.count(a) != 1:
            sys.exit(f"{f}: {t.count(a)} × {a[:80]}")
        t = t.replace(a, b)
    (D/f).write_text(t, encoding="utf-8")
remplacer("rangement.py", [
 ('COMMIT = "8ad453a9"', 'COMMIT = "f80f41a3"'),
 ('RETIRE = {"L81": "API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026)"}',
  'RETIRE = {"L81": "API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026)",\n          "L101": "Rapports exportables — retiré (pas d\'export des chiffres des graphiques, décision de l\'éditeur du 19/12/2026)"}'),
 ('14: "L29 | L36 L91 L101"', '14: "L29 | L36 L91"'),
 ('45: "L05 | L34 L101 *"', '45: "L05 | L34 *"'),
 ('47: "L05 | L101"', '47: "L05"'),
 ('34: "L101 | L05 L29"', '34: "L29 | L36"'),
])
remplacer("controle.py", [
 ("repris ; L81 gardé et marqué retiré ;", "repris ; L81 et L101 gardés et marqués retirés ;"),
 ('    verifier("L81" in t and "retiré" in t["L81"][0] and "L81" not in pos, "L81 gardé, marqué « retiré », hors de l\'ordre")\n',
  '    verifier(all(x in t and "retiré" in t[x][0] and x not in pos for x in RG.RETIRE),\n'
  '             f"lots retirés ({\', \'.join(RG.RETIRE)}) gardés, marqués « retiré », hors de l\'ordre",\n'
  '             [x for x in RG.RETIRE if x not in t or "retiré" not in t[x][0] or x in pos])\n'),
 ('f"ordre de 3.1 : {len(ordre)} lots, chacun une fois, tous ceux du plan hors L81",',
  'f"ordre de 3.1 : {len(ordre)} lots, chacun une fois, tous ceux du plan hors les lots retirés ({\', \'.join(RG.RETIRE)})",'),
 ("    for lot in nouveaux + list(RG.REECRITS):\n",
  "    for lot in [x for x in nouveaux if x not in RG.RETIRE] + list(RG.REECRITS):\n"),
 ('    verifier(not manques, "lots ajoutés et réécrits : chaque champ du format de la partie 3", manques)\n'
  '    sans = [x for x in nouveaux if x not in set(lots_ranges.values())]\n'
  '    verifier(not sans, "chaque lot ajouté code en premier au moins une section des règles", sans)\n',
  '    verifier(not manques, "lots ajoutés et réécrits : chaque champ du format de la partie 3", manques)\n'
  '    manques_r = []\n'
  '    for lot in RG.RETIRE:\n'
  '        b = bloc(texte, lot)\n'
  '        for c, v in (("Retiré", ""), ("Ce qui en reste", ""), ("Dépend de", " : sans objet."), ("Fait", " : sans objet")):\n'
  '            if f"- **{c}**{v}" not in b:\n'
  '                manques_r.append(f"{lot} : « {c} »{v}")\n'
  '        if "ne se reprend jamais" not in b:\n'
  '            manques_r.append(f"{lot} : numéro jamais repris")\n'
  '    verifier(not manques_r, "lots retirés : « Retiré », « Ce qui en reste », « Dépend de » et « Fait » sans objet, numéro jamais repris", manques_r)\n'
  '    sans = [x for x in nouveaux if x not in RG.RETIRE and x not in set(lots_ranges.values())]\n'
  '    verifier(not sans, "chaque lot ajouté, hors les lots retirés, code en premier au moins une section des règles", sans)\n'
  '    verifier(lots_ranges.get("tableau-de-bord.md §34") == "L29" and "S260" in bloc(texte, "L101") and "S260" in bloc(texte, "L29")\n'
  '             and "S260" in bloc(texte, "L36") and not re.search(r"^\\| L101 \\| S260", texte, re.M),\n'
  '             "S260 (pas d\'export des chiffres des graphiques) : « Rapports exportables » rangé en L29, L101 retiré, L29 et L36 le testent")\n'),
 ('"tableau 4.2 : une ligne par lot, L81 compris"', '"tableau 4.2 : une ligne par lot, les lots retirés compris"'),
])
print("ok")
