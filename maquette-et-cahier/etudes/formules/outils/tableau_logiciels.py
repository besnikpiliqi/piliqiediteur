"""Écrit, depuis logiciels.json, les deux tableaux de comparaison de l'étude (prix, puis règles de chaque offre).
Usage : python3 -I tableau_logiciels.py logiciels.json tableau-logiciels.md"""
import json, sys
src, out = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding='utf-8'))
cellule = lambda t: (t or '').replace('|', '/').replace('\n', ' ')
familles = {}
for r in L:
    familles[r['famille']] = familles.get(r['famille'], 0) + 1
lus_page = sum(1 for r in L if r['mode'].startswith('lu (page'))
with open(out, 'w', encoding='utf-8') as m:
    m.write(f"Fiches : {len(L)} ; par famille : " + ', '.join(f"{k} {v}" for k, v in familles.items())
            + f". Lues sur la page elle-même : {lus_page} ; par recherche : {len(L) - lus_page}.\n\n")
    m.write("Tableau 1 — formules, prix et unité payée\n\n")
    m.write("| Logiciel | Famille | Formules et prix | Unité payée | Mise en avant | Source (lu le, comment) |\n|---|---|---|---|---|---|\n")
    for r in L:
        m.write(f"| {cellule(r['nom'])} | {r['famille']} | {cellule(r['formules'])} | {cellule(r['unite'])} | {cellule(r['mise_en_avant'])} | {cellule(r['url'])} ({r['lu_le']}, {r['mode']}) |\n")
    m.write("\nTableau 2 — limites, fonctions, engagement, remise, essai, options, limite atteinte\n\n")
    m.write("| Logiciel | Limites | Fonctions par formule | Engagement | Remise à l'année | Essai | Options payantes | À la limite | Remarque |\n|---|---|---|---|---|---|---|---|---|\n")
    for r in L:
        m.write(f"| {cellule(r['nom'])} | {cellule(r['limites'])} | {cellule(r['fonctions'])} | {cellule(r['engagement'])} | {cellule(r['remise_annuelle'])} | {cellule(r['essai'])} | {cellule(r['options'])} | {cellule(r['a_la_limite'])} | {cellule(r['remarque'])} |\n")
print(len(L), 'fiches', familles, 'lues sur la page', lus_page)
