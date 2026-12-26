"""Applique au cahier 4 les entrées de l'étude W19 (cahier4-propose.md), corrigées après la relecture TVA du 20/12/2026.
Usage : python3 -I cahier4.py [--ecrire]  (sans --ecrire : vérifie seulement)"""
import re, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w19/'
C4 = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/4-a-faire-verifier-par-un-professionnel.md'
prop = open(W + 'cahier4-propose.md', encoding='utf-8').read()
blocs = re.findall(r'```markdown\n(.*?)\n```', prop, re.S)
assert len(blocs) == 3, len(blocs)
d10, rr, tab = blocs
def rep(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a))
    return t.replace(a, b)
# D10
d10 = rep(d10, "(l'année de l'inscription et les deux suivantes, puis de deux ans en deux ans sauf dénonciation)",
          "(l'année de la demande d'inscription et les deux suivantes, puis de deux ans en deux ans sauf dénonciation)")
# R465
rr = rep(rr, "L'inscription vaut option, pour l'année de sa date d'effet et les deux suivantes,",
         "L'inscription vaut option, pour l'année de la demande d'inscription et les deux suivantes,")
rr = rep(rr, "PILIQI prépare la déclaration de chaque trimestre, pays par pays, type et taux, avec ses corrections (un avoir d'un trimestre déclaré corrige ce trimestre, dans les trois ans) ;",
         "PILIQI prépare la déclaration de chaque trimestre, pays par pays, type et taux, avec ses corrections (un avoir émis après le trimestre de sa ligne, déclaré ou non, corrige ce trimestre, dans les trois ans ; après la déclaration finale d'une société sortie, il se régularise auprès du pays du client, hors de PILIQI) ;")
rr = rep(rr, "- Un registre par trimestre, téléchargeable, gardé dix ans ; un « À faire » au retard, sans pénalité calculée.",
         "- Un registre par trimestre, téléchargeable, gardé dix ans, avec tout ce qu'exige le règlement 282/2011, art. 63 quater ; un « À faire » au retard, sans pénalité calculée.\n"
         "- Une société sans TVA en France (franchise en base, remboursement forfaitaire agricole, activité exonérée) ne note pas d'inscription : au-delà du seuil, sa vente à distance reste refusée (QW19-8, option a). Un bien expédié à un client de l'Union qui ne donne aucun n° de TVA de l'Union se vend comme à un particulier, sauf un produit soumis à accise vendu à un professionnel, qui reste à la TVA française ; un n° que VIES ne dit pas valide laisse la vente à la TVA française (QW19-9, option a). Un moyen de transport neuf et un bien monté ou installé n'entrent jamais au guichet : limite connue (QW19-10, option a).")
rr = rep(rr, "- Un expert-comptable qui dépose pour son client par délégation sur le portail peut-il noter le dépôt dans PILIQI à la place du propriétaire, sans accord écrit de celui-ci ?",
         "- Un expert-comptable qui dépose pour son client par délégation sur le portail peut-il noter le dépôt dans PILIQI à la place du propriétaire, sans accord écrit de celui-ci ?\n"
         "- L'option de l'inscription court-elle de l'année de la demande, comme le dit le BOFiP pour l'ancien article 259 D (« deux années civiles en plus de celle au cours de laquelle elle a été exercée »), ou de l'année de la date d'effet ?\n"
         "- Une société en franchise en base qui dépasse le seuil doit-elle passer par le guichet, et PILIQI peut-il lui laisser la franchise sur ses autres ventes (CIBS L. 233-14) ?\n"
         "- Un bien expédié à un professionnel qui ne donne aucun n° de TVA de l'Union : vente à distance ou livraison taxée en France (BOI-TVA-CHAMP-10-10-40-60, § 80) ?")
rr = rep(rr, "**État.** Décision prise le 20/12/2026 (décision de Claude, option recommandée ; QW19-4, QW19-6 et QW19-7 a). Règles proposées le 20/12/2026 (`guichet-unique-oss.md`, nouveau ;",
         "**État.** Décision prise le 20/12/2026 (décision de Claude, option recommandée ; QW19-4, QW19-6 à QW19-10 a). Règles écrites le 20/12/2026 et relues par le relecteur TVA, onze corrections appliquées (`guichet-unique-oss.md`, nouveau ; `activites-et-limites.md`, `isolation-espace-de-la-societe.md`,")
rr = rep(rr, "Règles proposées le 20/12/2026 (`guichet-unique-oss.md` ; ajout à `outillage.md`).",
         "Règles écrites le 20/12/2026 (`guichet-unique-oss.md` ; ajout à `outillage.md`).")
rr = rep(rr, "- CA3 : la base des ventes à distance du guichet en ligne E3, celle des services du guichet en ligne E2, leurs avoirs en ligne F8, sans TVA ; la TVA des achats se déduit sur la CA3 comme toujours.",
         "- CA3 : la base des ventes à distance du guichet en ligne E3, celle des services du guichet en ligne E2, les avoirs des unes et des autres en ligne F8, sans TVA ; la TVA du guichet n'entre jamais dans la TVA de la période (`TvaDeLaPeriode`), la TVA à payer, le report du crédit ni une carte de la TVA ; la TVA des achats se déduit sur la CA3 comme toujours.")
rr = rep(rr, "Règles proposées le 20/12/2026 (`guichet-unique-oss.md` ; ajouts à `comptabilite.md`, `declaration-de-tva.md`, `facture-electronique.md`). Contradiction relevée : `declaration-de-tva.md`, « E3 reste vide ».",
         "Règles écrites le 20/12/2026 (`guichet-unique-oss.md` ; ajouts à `comptabilite.md`, `declaration-de-tva.md`, `facture-electronique.md`, `tva-exigible-et-regimes.md`). Contradiction corrigée : `declaration-de-tva.md`, « E3 reste vide », remplacé.")
# tableau
tab = rep(tab, "Décision prise le 20/12/2026 (étude W19 ; QW19-4, QW19-6 et QW19-7 a) ; maquette : lots W19a à W19c ; réponse en attente |",
          "Décision prise le 20/12/2026 (étude W19 ; QW19-4, QW19-6 à QW19-10 a) ; règles écrites et relues ; maquette : lots W19a à W19c ; réponse en attente |")
tab = rep(tab, "Décision prise le 20/12/2026 (QW19-1 et QW19-5 a) ; maquette : lot W19a ; réponse en attente |",
          "Décision prise le 20/12/2026 (QW19-1 et QW19-5 a) ; règles écrites ; maquette : lot W19a ; réponse en attente |")
tab = rep(tab, "Décision prise le 20/12/2026 (QW19-3 a) ; contradiction relevée (« E3 reste vide ») ; réponse en attente |",
          "Décision prise le 20/12/2026 (QW19-3 a) ; règles écrites, contradiction « E3 reste vide » corrigée ; réponse en attente |")
tab = rep(tab, "CA3 lignes E3, E2 et F8 ;", "CA3 lignes E3, E2 et F8, TVA hors de la TVA de la période ;")
assert 'proposées' not in rr + tab, [l for l in (rr + tab).split('\n') if 'proposées' in l]
L = open(C4, encoding='utf-8').read().split('\n')
n0 = len(L)
# 4. ligne D10 du tableau
i = [k for k, l in enumerate(L) if l.startswith("| D10 | Vente à distance dans l'Union | ")]
assert len(i) == 1
assert L[i[0]].endswith(' |')
L[i[0]] = L[i[0]][:-2] + " ; complétée le 20/12/2026 (étude W19, guichet unique, R465) |"
# 3. lignes du tableau à la fin
assert L[-1].startswith('| R464 |') or (L[-1] == '' and L[-2].startswith('| R464 |'))
fin = len(L) if L[-1] != '' else len(L) - 1
L[fin:fin] = tab.split('\n')
# 2. R465-R467 avant « ## Textes que personne… »
j = [k for k, l in enumerate(L) if l.startswith("## Textes que personne n'a pu relire mot pour mot le 09/12/2026")]
assert len(j) == 1 and L[j[0] - 1] == ''
L[j[0]:j[0]] = rr.split('\n') + ['']
# 1. complément de D10 avant « ## D11 · … »
k = [m for m, l in enumerate(L) if l.startswith('## D11 · Guyane, Mayotte et collectivités d')]
assert len(k) == 1 and L[k[0] - 1] == '' and L[k[0] - 2].startswith('- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 12). »')
L[k[0]:k[0]] = d10.split('\n') + ['']
print(n0, '→', len(L))
if '--ecrire' in sys.argv:
    open(C4, 'w', encoding='utf-8').write('\n'.join(L))
    print('écrit')
