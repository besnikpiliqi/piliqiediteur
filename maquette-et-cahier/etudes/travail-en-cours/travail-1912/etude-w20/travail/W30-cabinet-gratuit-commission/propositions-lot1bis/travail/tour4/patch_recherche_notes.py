"""Tour 4 : notes en tête des compléments d'avant le tour 4 et l. 245 de recherche-droit.md (patch en place, après ecrire_documents.py)."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def r(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:100], s.count(vieux))
    s = s.replace(vieux, neuf)


NOTE = ("Calcul et lettres d'avant le tour 4 : ici, le HT est R ÷ (1 + taux) arrondi au plus près et la TVA celle que "
        "contient R, une manière qui est aujourd'hui l'option e de QW30-6 bis, et « option a » la désigne. La règle "
        "applique depuis le tour 4 l'option a, le centime toujours à la charge de l'éditeur, pour la facture et pour la "
        "TVA des avoirs tirée du cumul ; la borne des lignes y passe de 1,5 à 1,6 centime, et la déduction se vérifie "
        "pour les deux options (complément du tour 4, qui prime).\n\n")
r("## Complément : 0,22 € TTC partout\n\n", "## Complément : 0,22 € TTC partout\n\n" + NOTE)
r("## Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711\n\n",
  "## Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711\n\n" + NOTE)
r("C'est exactement la TVA de l'option e de QW30-6 bis, qui met ce centime à la charge de l'éditeur",
  "C'est exactement la TVA de l'option a de QW30-6 bis (« option e » avant le tour 4), qui met ce centime à la charge de l'éditeur")
V = "point à vérifier avant le code si l'éditeur choisit l'option e."
assert s.count(V) == 2, s.count(V)  # l. 245 (complément 0,22 €) et l. 390 (complément du tour 3)
s = s.replace(V, "point à vérifier avant le code pour l'une et l'autre option de QW30-6 bis (complément du tour 4).")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
