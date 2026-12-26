"""Lot W27, réduit après l'annulation de l'option « Caisse » (commit e1a783f2, décision de l'éditeur du 22/12) :
ne garde que les corrections qui ne dépendent pas de l'option. Construit propositions-regles.json et .md sur les règles
de HEAD, vérifie chaque remplacement et applique le tout à une copie (archi/regles-apres/)."""
import json, os, shutil, subprocess

R = '/home/user/piliqiediteur/.claude/rules/'
T = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/'
COPIE = T + 'archi/regles-apres/'
BASE_SHA = 'e1a783f2'
sha = subprocess.run(['git', '-C', '/home/user/piliqiediteur', 'log', '-1', '--format=%h', '--', '.claude/rules'], capture_output=True, text=True).stdout.strip()
assert sha.startswith(BASE_SHA[:7]) or sha == '', ('les règles ont changé depuis ' + BASE_SHA, sha)

def lignes(f):
    with open(R + f, encoding='utf-8') as h:
        txt = h.read()
    assert txt.endswith('\n'), f
    return txt[:-1].split('\n')

CHANGE = []  # (fichier, ligne, ancien, nouveau, raison)
def ch(f, n, ancien, nouveau, raison):
    CHANGE.append((f, n, ancien, nouveau, raison))

ch('administration-de-l-editeur.md', 32, "au plus 490 en plus", "au plus 480 en plus",
   "Le commit 78026949 met les factures en plus à 480 au plus (500 factures par mois, `abonnements-formules.md` l. 33) ; cette ligne disait encore 490 (critique indépendante, constat 1).")
ch('facture-electronique.md', 100,
   "  - Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées.",
   "  - Les ventes aux particuliers sont déclarées par journée ayant des opérations, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture (décision de Claude, option recommandée) ; elles sont suivies jusqu'à l'accusé de réception, journées manquées rattrapées.",
   "Les fiches de la DGFiP « e-reporting, données de transaction » et « données de paiement » (impots.gouv.fr, août 2026 ; CGI, art. 290 et 290 A) demandent des données additionnées par jour de vente et par jour d'encaissement, sans lien avec une clôture de caisse ; la clôture du jour sert à les recouper (étude de droit W27, point 5, R7). Indépendant de l'option retirée.")
ch('caisse-et-clotures.md', 52,
   "puis leur net, qui est la base de l'e-reporting, moins les lignes",
   "puis leur net, que l'e-reporting de la journée recoupe, moins les lignes",
   "Avec `facture-electronique.md` l. 100 ci-dessus, le net de la clôture recoupe l'e-reporting de la journée, il n'en est pas la base (critique indépendante, constat 3).")
ch('lois-a-relire.md', 64,
   "(loi n° 2026-103, art. 125 ; ACTU-2026-00073).",
   "(loi n° 2026-103, art. 125 ; ACTU-2026-00073). L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ».",
   "Ce que l'étude de droit du lot a lu le 22/12/2026 ; la question reste ouverte. Indépendant de l'option retirée.")

sortie, raisons = [], []
for f, n, a, b, raison in CHANGE:
    L = lignes(f)
    actuel = L[n - 1]
    assert actuel.count(a) == 1, (f, n, a[:60])
    sortie.append({'fichier': f, 'ligne': n, 'actuel': actuel, 'nouveau': actuel.replace(a, b, 1)})
    raisons.append(raison)

if os.path.isdir(COPIE):
    shutil.rmtree(COPIE)
os.makedirs(COPIE)
bilan = {}
for f in sorted({x['fichier'] for x in sortie}):
    L = lignes(f)
    N = list(L)
    for x in sortie:
        if x['fichier'] == f:
            N[x['ligne'] - 1] = x['nouveau']
    txt = '\n'.join(N) + '\n'
    open(COPIE + f, 'w', encoding='utf-8').write(txt)
    assert len(txt) < 40000, (f, len(txt))
    bilan[f] = (len(L), len(N), len('\n'.join(L) + '\n'), len(txt))
json.dump(sortie, open(T + 'propositions-regles.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'numeros': [x['ligne'] for x in sortie], 'bilan': bilan, 'base': BASE_SHA}, open(T + 'archi/numeros-apres.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

md = ["# Lot W27 · Propositions de règles qui restent après l'annulation de l'option « Caisse »\n",
      "L'éditeur a retiré l'option payante de la caisse (commit e1a783f2, 22/12) : la caisse reste comprise dans le forfait de tout établissement. Les propositions W27 sur l'option (prix, proposition à la validation, établissement sans caisse, périodes de caisse, vocabulaire) sont retirées, gardées pour mémoire dans `retires/`. Restent ces quatre corrections, qui ne dépendent pas de l'option. Règles sous `/home/user/piliqiediteur/.claude/rules/` au commit " + BASE_SHA + ", lues seulement ; chaque changement donne la ligne, son texte actuel entier et son texte nouveau entier. Le même contenu est dans `propositions-regles.json` ; la copie appliquée est dans `archi/regles-apres/`.\n",
      '| Fichier | Lignes | Caractères avant | Caractères après |', '|---|---|---|---|']
for f, (a, b, c, d) in bilan.items():
    md.append('| `%s` | %d | %d | %d |' % (f, a, c, d))
md.append('')
for x, r in zip(sortie, raisons):
    md += ['## `%s` · ligne %d\n' % (x['fichier'], x['ligne']), 'Actuel :\n', '```text\n' + x['actuel'] + '\n```\n', 'Nouveau :\n', '```text\n' + x['nouveau'] + '\n```\n', 'Raison : ' + r + '\n']
open(T + 'propositions-regles.md', 'w', encoding='utf-8').write('\n'.join(md))
print(len(sortie), 'entrées', bilan)
