"""Tour 4 : échange des lettres a et e de QW30-6 bis dans calculs.py.

organisation-du-travail.md veut que la recommandation de Claude soit l'option a : la manière retenue (centime
toujours à la charge de l'éditeur, appelée « option e » par la vérification du tour 4) devient l'option a, et la
TVA contenue arrondie au plus près (ancienne option a) devient l'option e. Seuls les textes changent ; les noms des
fonctions (facture_a, ht_e, borne_e_micro) restent et le docstring dit ce qu'ils calculent.

Usage : python3 -I patch_lettres_calculs.py ANCIEN NOUVEAU
"""
import re
import sys

ANCIEN, NOUVEAU = sys.argv[1], sys.argv[2]
s = open(ANCIEN, encoding='utf-8').read()


def r(vieux, neuf, fois=1):
    global s
    assert s.count(vieux) == fois, (vieux[:100], s.count(vieux))
    s = s.replace(vieux, neuf)


# 1. Mentions au singulier « option a » / « option e » (et majuscule) : échange par jetons.
s = re.sub(r'\b([Oo]ption) a\b', r'\1 @@A@@', s)
s = re.sub(r'\b([Oo]ption) e\b', r'\1 @@E@@', s)
s = s.replace('@@A@@', 'e').replace('@@E@@', 'a')
assert '@@' not in s

# 2. Lettres seules dans le tableau du point 14 (a = au plus près, e = centime à la charge de l'éditeur).
r("{sans} totaux sans HT exact ; a au-dessous {dessous}", "{sans} totaux sans HT exact ; e au-dessous {dessous}")
r("f'au-dessus {dessus} ; e toujours un centime au-dessus, différente de a dans {differents} cas ; '",
  "f'au-dessus {dessus} ; a toujours un centime au-dessus, différente de e dans {differents} cas ; '")
r("f'TVA de e au-dessus de la TVA contenue", "f'TVA de a au-dessus de la TVA contenue")
r("f'ligne de e (n <= {N_LIGNES_EXPLICITES}, cas différents de a) :",
  "f'ligne de a (n <= {N_LIGNES_EXPLICITES}, cas différents de e) :")
r("(a = option e, e = option a)", "(a = option a, e = option e)")

# 3. Docstring : dates des lettres et noms des fonctions.
r("Manière retenue (option a de QW30-6 bis, recommandée depuis le tour 4), pour chaque taux de la facture :",
  "Manière retenue (option a de QW30-6 bis, recommandée ; « option e » dans la vérification du tour 4, les lettres\n"
  "a et e ayant été échangées au tour 4 pour que l'option recommandée soit l'a), pour chaque taux de la facture :")
r("alternative de QW30-6 bis, se calcule par facture_a(), pour la comparer à la manière retenue (points 14 et 15).",
  "alternative de QW30-6 bis, se calcule par facture_a(), pour la comparer à la manière retenue (points 14 et 15).\n"
  "Les noms des fonctions gardent les lettres d'avant le tour 4 : facture_a() calcule l'option e (au plus près),\n"
  "ht_e() et borne_e_micro() l'option a (manière retenue).")
r(" 14. sens du centime et option a de QW30-6 bis (tour 3) :",
  " 14. sens du centime et option a de QW30-6 bis (tour 3, alors lettrée e) :")
r(" 15. tour 4, option a retenue :", " 15. tour 4, option a retenue (« option e » de la vérification) :")
r("les totaux dont la TVA écrite dépasse la TVA contenue dans R, et de combien, avec a et avec e (0,22 €, 1 à",
  "les totaux dont la TVA écrite dépasse la TVA contenue dans R, et de combien, avec a et avec e (0,22 €, 1 à")
r("d'une commission entière, 1 à 300 commissions ; avoirs de `fr_` partiels ou entiers tirés au hasard), avec e et\n"
  "     avec a ;",
  "d'une commission entière, 1 à 300 commissions ; avoirs de `fr_` partiels ou entiers tirés au hasard), avec a et\n"
  "     avec e ;")
r("hors de la forme non arrondie, à 8,5 % et à 21 %, avec e. Graines propres.",
  "hors de la forme non arrondie, à 8,5 % et à 21 %, avec a. Graines propres.")

# 4. Noms des options dans les boucles du point 15 (le nom « a » désigne désormais la manière retenue).
r("for nom, f in (('a', facture_a), ('e', facture)):", "for nom, f in (('a', facture), ('e', facture_a)):")
r("for nom, tv in (('e', tva_cumul), ('a', lambda C, tt: arrondi(C * tt, 1000 + tt))):",
  "for nom, tv in (('a', tva_cumul), ('e', lambda C, tt: arrondi(C * tt, 1000 + tt))):", fois=2)
r("nom == 'e'", "nom == 'a'", fois=3)

open(NOUVEAU, 'w', encoding='utf-8').write(s)
print('écrit', NOUVEAU)
