import re, sys
from pathlib import Path
P = Path("/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md")
t = P.read_text(encoding="utf-8")
S260 = "décision de l'éditeur du 19/12/2026, S260"
R = [
 ("114 lots : 109 lots de construction (L01 à L110, sans L81, retiré : API refusée le 15/12/2026, son numéro jamais repris) et 5 campagnes",
  f"113 lots : 108 lots de construction (L01 à L110, sans L81 ni L101, retirés : API refusée le 15/12/2026, pas d'export des chiffres des graphiques ({S260}), leur numéro jamais repris) et 5 campagnes"),
 (" → L36 → L101 → L37 → ", " → L36 → L37 → "),
 ("| L34, L100, L35, L36, L101, L37 à L41, CT2 |", "| L34, L100, L35, L36, L37 à L41, CT2 |"),
 ("; l'outil des exports CSV et XLSX sert aussi aux rapports exportables (L101).",
  f"; l'outil des exports CSV et XLSX sert aux éditions et aux listes, jamais aux graphiques, dont « Voir les chiffres » se lit à l'écran ({S260} ; L101 retiré)."),
 # L29
 ("- **Ce que le lot écrit** : au-dessus, les nouveautés de la maquette (Aujourd'hui avec le TTC en premier, raccourcis, dernières ventes, stock à surveiller) ; puis les quatre chiffres clés du mois, les filtres, « À faire » et « À surveiller » avec toutes leurs entrées, les dix-neuf graphiques (S153).",
  "- **Ce que le lot écrit** : au-dessus, les nouveautés de la maquette (Aujourd'hui avec le TTC en premier, raccourcis, dernières ventes, stock à surveiller) ; puis les quatre chiffres clés du mois, les filtres, « À faire » et « À surveiller » avec toutes leurs entrées, les dix-neuf graphiques (S153) ; « Voir les chiffres » se lit à l'écran, sans export (`tableau-de-bord.md`, « Rapports exportables », S260)."),
 ("; changer l'ordre ou retirer un graphique : préférence retenue ;\n  - isolation : aucun chiffre d'un autre établissement ;",
  "; changer l'ordre ou retirer un graphique : préférence retenue ;\n  - « Voir les chiffres » : aucun bouton d'export, et aucune route qui exporte un graphique, en CSV, en XLSX ou autrement, vérifié sur la liste des routes (`tableau-de-bord.md`, « Rapports exportables », S260) ;\n  - isolation : aucun chiffre d'un autre établissement ;"),
 # L36
 ("« À faire » de la société ; rapports exportables (étape 6), en PDF et en XLSX (S112).",
  "« À faire » de la société ; aucun export des graphiques : « Voir les chiffres » se lit à l'écran (`tableau-de-bord.md`, « Rapports exportables », S260) ; les listes s'exportent en CSV et en XLSX avec l'outil de L05 (S112)."),
 ("  - les montants additionnent les montants enregistrés, jamais une TVA recalculée ;\n  - export : mêmes requêtes que l'écran, formules désamorcées ;",
  "  - les montants additionnent les montants enregistrés, jamais une TVA recalculée ;\n  - export des listes : mêmes requêtes que l'écran, formules désamorcées ;\n  - « Voir les chiffres » des graphiques de la société : aucun bouton ni aucune route d'export (S260) ;"),
 ("les rapports exportables (S112) sont dans L101 ;",
  f"les rapports exportables, que L101 devait faire, ne se font pas ({S260} ; L101 retiré) ; S112 (listes en XLSX) reste ici ;"),
 # 4.1
 ("| 14 | Tableau de bord et rapports | L29 | L36, L101 | L91 |", "| 14 | Tableau de bord et rapports | L29 | L36 | L91 |"),
 ("| 45 | Exports | L05 | L34, L101, chaque lot (*) | — |", "| 45 | Exports | L05 | L34, chaque lot (*) | — |"),
 ("| 47 | Chaque export s'inscrit au journal d'audit de la société … | L05 | L101 | — |", "| 47 | Chaque export s'inscrit au journal d'audit de la société … | L05 | — | — |"),
 ("| 34 | Rapports exportables | L101 | — | L05, L29 |", "| 34 | Rapports exportables | L29 | L36 | — |"),
 # 4.2
 ("Dans l'ordre de 3.1 ; L81, retiré, garde sa ligne.", "Dans l'ordre de 3.1 ; L81 et L101, retirés, gardent leur ligne."),
 ("`tableau-de-bord.md` §4 à §9, §23 à §33 ;", "`tableau-de-bord.md` §4 à §9, §23 à §34 ;"),
 ("`tableau-de-bord.md` §5, §24 ; `tva-exigible-et-regimes.md` §2, §37 |", "`tableau-de-bord.md` §5, §24, §34 ; `tva-exigible-et-regimes.md` §2, §37 |"),
 ("| L101 | `tableau-de-bord.md` §34 | `.claude/feuille-de-route.md` §14 ; `emails-audit-fichiers.md` §45, §47 |",
  f"| L101 | retiré (pas d'export des chiffres des graphiques, {S260}) : aucune | — |"),
 # 4.3
 ("### 4.3 Lots ajoutés, réécrits et retiré\n", "### 4.3 Lots ajoutés, réécrits et retirés\n"),
 ("| L101 | Rapports exportables | après L36 | Espace de la société, comptabilité et facture électronique |",
  "| L101 | Rapports exportables — retiré (S260) | hors de l'ordre | — |"),
 ("Retiré :\n\n- **L81** · API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026) : sa ligne reste en 3.11, son numéro ne se reprend jamais.\n",
  f"Retirés :\n\n- **L81** · API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026) : sa ligne reste en 3.11, son numéro ne se reprend jamais.\n- **L101** · Rapports exportables — retiré (pas d'export des chiffres des graphiques, {S260}) : sa ligne reste en 3.6, après L36, son numéro ne se reprend jamais.\n"),
 ("— option a : L101, après L36.",
  f"— option a : L101, après L36. Puis l'éditeur a choisi de ne rien exporter ({S260}) : L101 est retiré, la section rangée en L29, L36 en renvoi."),
 ("S112 en L101 (et L59 pour le cabinet).",
  "S112 en L101 (et L59 pour le cabinet) ; L101 retiré (S260), S112 revient en L36."),
 # 4.4
 ("| L101 | S260 : `tableau-de-bord.md` §34 | — |\n", ""),
 # partie 4, feuille de route
 ("; rapports exportables : L101 |", "; rapports exportables : aucun (S260 ; L101 retiré) |"),
 # partie 5
 ("| S112 | Des exports XLSX | L101, L59 | marque « À revoir » en L101, L59 (L36 avant le relevé des lots) |",
  "| S112 | Des exports XLSX | L36, L59 | écrit depuis (`emails-audit-fichiers.md`, « Exports ») ; marque « À revoir » en L36, L59 (L101, retiré, la portait au relevé des lots) |"),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        sys.exit(f"{n} occurrences : {a[:90]}")
    t = t.replace(a, b)
# bloc de L101
m = re.search(r"^#### L101 · Rapports exportables\n.*?(?=^#### L37 · )", t, re.M | re.S)
if not m:
    sys.exit("bloc L101 introuvable")
nouveau = (
 "#### L101 · Rapports exportables — retiré (pas d'export des chiffres des graphiques, décision de l'éditeur du 19/12/2026)\n\n"
 "- **Retiré** : l'éditeur ne retient pas l'export des chiffres des graphiques : « Voir les chiffres » se lit à l'écran, sans export CSV ni XLSX, et aucun rapport ne se construit à la demande (décision de l'éditeur du 19/12/2026, S260, `tableau-de-bord.md`, « Rapports exportables »). Le numéro L101 ne se reprend jamais.\n"
 "- **Ce qui en reste** : L29 code la règle (`tableau-de-bord.md` §34) et son test : aucun bouton d'export sous « Voir les chiffres », aucune route qui exporte un graphique ; L36 l'applique aux graphiques de l'accueil de la société (075) ; les éditions et les listes gardent leurs exports CSV et XLSX, avec l'outil de L05 (`emails-audit-fichiers.md`, « Exports », S112) ; aucun écran n'annonce un export des graphiques.\n"
 "- **Dépend de** : sans objet.\n"
 "- **Fait** : sans objet.\n\n")
t = t[:m.start()] + nouveau + t[m.end():]
P.write_text(t, encoding="utf-8")
print("ok", t.count("L101"))
