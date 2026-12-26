"""Écrit les règles W19 dans le dépôt : ajouts en fin de puce, trois remplacements, nouveau fichier, ligne de CLAUDE.md."""
import json, shutil, subprocess
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w19/'
DEP = '/home/user/piliqiediteur/'
RG = DEP + '.claude/rules/'
AJ = json.load(open(W + 'outils/ajouts.json', encoding='utf-8'))
DEC = "(décision de Claude, option recommandée, 20/12/2026, %s)"
# Remplacements : (fichier, ligne, ancien texte, nouveau texte) ; l'ajout de la même ligne est alors omis.
REMPL = [
    ('declaration-de-tva.md', 63, 'E3 reste vide ;',
     "E3, la base des ventes à distance du guichet unique (OSS) ; pour une société qui y est inscrite, E2 prend aussi la base de ses services et F8 leurs avoirs, sans TVA (voir « Guichet unique OSS », « CA3 et e-reporting ») " + DEC % 'S307' + " ;"),
    ('activites-et-limites.md', 54, "guichet unique OSS des ventes à distance dans l'Union (voir « Territoires et ventes hors de France ») ;",
     "du guichet unique OSS, codé au lot L45 (voir « Guichet unique OSS »), le régime hors Union, le régime de l'importation (IOSS), l'immatriculation dans un autre pays de l'Union et la vente à distance d'une société sortie du guichet, même après la dénonciation de son option " + DEC % 'S291, QW19-7' + " ;"),
    ('territoires-et-ventes-hors-de-france.md', 73, "déclarée par le guichet unique (OSS), qu'un lot ajouté après l'étape 14 codera.",
     "déclarée par le guichet unique (OSS), codé au lot L45 : le refus ne vaut que pour une société qui n'y est pas inscrite, avec le message de « Guichet unique OSS », « Lectures » " + DEC % 'S304' + "."),
]
omis = {(f, l) for f, l, _, _ in REMPL}
fichiers = {}
def lignes(f):
    if f not in fichiers:
        fichiers[f] = open(RG + f, encoding='utf-8').read().split('\n')
    return fichiers[f]
for f, n, ancien, nouveau in REMPL:
    L = lignes(f)
    assert L[n - 1].count(ancien) == 1, (f, n)
    L[n - 1] = L[n - 1].replace(ancien, nouveau)
for a in AJ:
    f, n = a['fichier'], a['ligne']
    if (f, n) in omis:
        continue
    L = lignes(f)
    assert L[n - 1].endswith(a['fin']), (f, n)
    L[n - 1] = L[n - 1] + a['ajout']
for f, L in fichiers.items():
    avant = len(open(RG + f, encoding='utf-8').read().split('\n'))
    assert avant == len(L)
    open(RG + f, 'w', encoding='utf-8').write('\n'.join(L))
shutil.copyfile(W + 'guichet-unique-oss.md', RG + 'guichet-unique-oss.md')
c = open(DEP + 'CLAUDE.md', encoding='utf-8').read().split('\n')
i = [k for k, l in enumerate(c) if l.startswith('| Territoires (DOM, Guyane')]
assert len(i) == 1
ligne = "| Guichet unique OSS : champ, inscription notée et sa fin, taux des pays de l'Union, prix, pays et trimestre d'une ligne, avoirs, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre, comptes, lectures, CA3 et e-reporting | `guichet-unique-oss.md` |"
assert ligne not in c
c.insert(i[0] + 1, ligne)
open(DEP + 'CLAUDE.md', 'w', encoding='utf-8').write('\n'.join(c))
for f in sorted(list(fichiers) + ['guichet-unique-oss.md']):
    t = subprocess.run(['wc', '-m', RG + f], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8'}).stdout.split()[0]
    print(f, t, 'TROP LONG' if int(t) >= 40000 else '')
