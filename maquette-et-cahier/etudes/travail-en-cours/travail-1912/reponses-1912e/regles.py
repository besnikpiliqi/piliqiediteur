import sys
from pathlib import Path
D = Path("/home/user/piliqiediteur/.claude")
R = [
 (D/"rules/tableau-de-bord.md",
  "  - Rapports exportables : « Voir les chiffres » de chaque graphique s'exporte en CSV et en XLSX, avec les mêmes colonnes, la même période et les mêmes établissements, pour qui voit le graphique, par le serveur, avec l'outil des exports (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Exports »), qui relit les mêmes tables de totaux et inscrit l'export au journal d'audit dans la même requête ; aucun autre rapport ni aucun rapport construit à la demande (décision de Claude, option recommandée, 19/12/2026, S260 ; fichier fait par le serveur : décision de Claude, option recommandée, 19/12/2026, S260, question posée à l'éditeur).",
  "  - Rapports exportables : aucun ; « Voir les chiffres » de chaque graphique se lit à l'écran, sans export CSV ni XLSX ni bouton d'export, et aucun rapport ne se construit à la demande ; les éditions et les listes gardent leurs exports (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Exports ») (décision de l'éditeur du 19/12/2026, S260)."),
 (D/"feuille-de-route.md",
  " Reste aussi : les rapports exportables (décision de Claude, option recommandée, 19/12/2026, S259).",
  " Les rapports exportables ne se font pas : « Voir les chiffres » de chaque graphique se lit à l'écran (décision de l'éditeur du 19/12/2026, S260)."),
 (D/"rules/nouveau-piliqi.md",
  " passage sous faketime aux changements d'heure et d'année ; rapports exportables ; réservation non honorée ;",
  " passage sous faketime aux changements d'heure et d'année ; rapports exportables (retirés ensuite : décision de l'éditeur du 19/12/2026, S260) ; réservation non honorée ;"),
]
textes = {}
for f, a, b in R:
    t = textes.get(f) or f.read_text(encoding="utf-8")
    if t.count(a) != 1:
        sys.exit(f"{f.name}: {t.count(a)} occurrences")
    textes[f] = t.replace(a, b)
for f, t in textes.items():
    f.write_text(t, encoding="utf-8")
print("ok")
