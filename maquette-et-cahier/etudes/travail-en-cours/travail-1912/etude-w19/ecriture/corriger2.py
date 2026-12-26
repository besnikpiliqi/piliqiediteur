"""Seconde relecture TVA du 20/12/2026 : QW19-9 précisé (n° non donné, n° non valide, accises), tableau-de-bord l. 46, F8."""
import subprocess
RG = '/home/user/piliqiediteur/.claude/rules/'
D = "(décision de Claude, option recommandée, 20/12/2026, %s)"
C = [
 ('guichet-unique-oss.md', 15, "à un particulier d'un autre pays de l'Union ;",
  "à un particulier d'un autre pays de l'Union, ou à un professionnel qui ne donne aucun n° de TVA de l'Union, hors produit soumis à accise (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ;"),
 ('guichet-unique-oss.md', 16, "une vente à un professionnel qui a un n° de TVA de l'Union valide (livraison intracommunautaire), un bien expédié à un professionnel sans n° de TVA de l'Union valide se vendant comme à un particulier (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ;",
  "une vente à un professionnel qui donne un n° de TVA de l'Union : livraison intracommunautaire si VIES le dit valide le jour même, sinon vente à la TVA française (voir « Territoires et ventes hors de France », « VIES ») ; un produit soumis à accise expédié à un professionnel sans n° de TVA de l'Union, vendu à la TVA française, PILIQI ne connaissant pas les accises (BOI-TVA-CHAMP-10-10-40-60, § 80 ; QW19-9) ;"),
 ('territoires-et-ventes-hors-de-france.md', 49, "Un bien expédié à un client d'un autre pays de l'Union qui n'a pas de n° de TVA de l'Union valide se vend comme à un particulier, en vente à distance (voir « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) " + D % 'S291, QW19-9' + ".",
  "Un bien expédié à un client d'un autre pays de l'Union qui ne donne aucun n° de TVA de l'Union se vend comme à un particulier, en vente à distance, sauf un produit soumis à accise vendu à un professionnel, qui reste à la TVA française ; un n° donné que VIES ne dit pas valide le jour même laisse la vente à la TVA française (voir « VIES » ci-dessous, « Vente à distance dans l'Union » ci-dessous et « Guichet unique OSS ») (BOI-TVA-CHAMP-10-10-40-60, § 80) " + D % 'S291, QW19-9' + "."),
 ('tableau-de-bord.md', 46, "y entre aussi, quel que soit le régime de TVA de la société (voir « Guichet unique OSS », « Retard »)",
  "y entre aussi, quel que soit le régime de TVA de la société, jamais pour une société en lecture seule (voir « Guichet unique OSS », « Retard », « Société suspendue, résiliée ou révoquée »)"),
 ('tva-exigible-et-regimes.md', 16, "seule sa base allant sur la CA3, en ligne E3 ou E2, au mois où sa TVA devient exigible",
  "seule sa base allant sur la CA3, en ligne E3 ou E2, celle de son avoir en ligne F8, au mois où sa TVA devient exigible"),
]
fichiers = {}
for f, n, a, b in C:
    if f not in fichiers:
        fichiers[f] = open(RG + f, encoding='utf-8').read().split('\n')
    L = fichiers[f]
    assert L[n - 1].count(a) == 1, (f, n, a[:60], L[n - 1].count(a))
    L[n - 1] = L[n - 1].replace(a, b)
for f, L in fichiers.items():
    assert len(open(RG + f, encoding='utf-8').read().split('\n')) == len(L)
    open(RG + f, 'w', encoding='utf-8').write('\n'.join(L))
for f in sorted(fichiers):
    t = subprocess.run(['wc', '-m', RG + f], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8'}).stdout.split()[0]
    print(f, t, 'TROP LONG' if int(t) >= 40000 else '')
