"""Remplace L45 dans le plan (cahier/5) par le texte de l'étude W19, corrigé après la relecture TVA ; remplace aussi la l. du
relevé « Écrans nécessaires que la maquette ne montre pas ». Usage : python3 -I plan-l45.py [--ecrire]"""
import sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w19/'
P = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
anc = open(W + 'outils/l45-ancien.txt', encoding='utf-8').read().rstrip('\n').split('\n')
nouv = open(W + 'outils/l45-nouveau.txt', encoding='utf-8').read().rstrip('\n')
def rep(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a))
    return t.replace(a, b)
nouv = rep(nouv, "QW19-1 à QW19-7, décision de Claude", "QW19-1 à QW19-10, décision de Claude")
nouv = rep(nouv, "les lignes E2, E3 et F8 de la CA3.", "les lignes E2, E3 et F8 de la CA3, la TVA du guichet n'entrant jamais dans `TvaDeLaPeriode`.")
nouv = rep(nouv, "la correction d'un avoir d'un trimestre déclaré, dans les trois ans de sa date limite.",
           "la correction d'un avoir émis après le trimestre de sa ligne, déclaré ou non, dans les trois ans de sa date limite.")
nouv = rep(nouv, "un avoir du même trimestre, d'un trimestre déclaré, au dernier jour des trois ans et au lendemain ;",
           "un avoir du même trimestre, d'un trimestre déclaré, d'un trimestre fini pas encore déposé, au dernier jour des trois ans et au lendemain, et après la déclaration finale ; la TVA du guichet jamais dans la TVA de la période, la TVA à payer de la CA3, le report du crédit ni une carte de la TVA ; une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée, sans note d'inscription, sa vente à distance refusée au-delà du seuil ; un bien expédié à un professionnel de l'Union avec un n° que VIES dit valide, avec un n° qu'il ne dit pas valide, sans n°, et un produit soumis à accise sans n° ; le registre et chacune de ses colonnes ;")
nv = nouv.split('\n')
assert len(nv) == 13
L = open(P, encoding='utf-8').read().split('\n')
i = [k for k, l in enumerate(L) if l == '#### L45 · Guichet unique OSS']
assert len(i) == 1 and L[i[0]:i[0] + 13] == anc, 'ancien texte différent'
L[i[0]:i[0] + 13] = nv
a = "1 lot porte « Attend l'écran de la maquette » : L45, dont les règles manquent aussi."
j = [k for k, l in enumerate(L) if a in l]
print('relevé', len(j))
if len(j) == 1:
    L[j[0]] = L[j[0]].replace(a, "Aucun lot ne porte plus « Attend l'écran de la maquette » : la marque de L45 est levée, ses écrans dessinés par les lots W19a à W19c de l'étude et ses règles écrites dans `guichet-unique-oss.md` (étude W19 du 20/12/2026, `etudes/etude-w19/etude-oss.md` et `etudes/etude-w19/consignes-w19.md`).")
print(len(L))
if '--ecrire' in sys.argv:
    open(P, 'w', encoding='utf-8').write('\n'.join(L))
    print('écrit')
