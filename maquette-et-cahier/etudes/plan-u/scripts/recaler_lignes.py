"""Recale les numéros de ligne des règles cités par le plan U, après des lignes ajoutées seulement.

Base : le commit des règles lu par l'étude (7fa07931). Cible : HEAD du dépôt des règles.
Les lignes ayant été seulement ajoutées, l'ancienne ligne n devient n + (lignes ajoutées avant elle).
Usage : python3 -I recaler_lignes.py [--ecrire]
Sans --ecrire : contrôle et compte seulement.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

BASE = '7fa07931'
DEPOT = '/home/user/piliqiediteur'
U = Path('/tmp/claude-0/s/776445562285/scratchpad/etude-u')
ECRIRE = '--ecrire' in sys.argv

diff = subprocess.run(['git', '-C', DEPOT, 'diff', '-U0', BASE, 'HEAD', '--', '.claude/rules/'],
                      capture_output=True, text=True, check=True).stdout
ajouts = {}
fichier = None
for l in diff.split('\n'):
    m = re.match(r'^\+\+\+ b/\.claude/rules/(.+)$', l)
    if m:
        fichier = m.group(1)
        ajouts[fichier] = []
        continue
    m = re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l)
    if m:
        ancien_n = int(m.group(2)) if m.group(2) is not None else 1
        nouveau_n = int(m.group(4)) if m.group(4) is not None else 1
        if ancien_n != 0:
            raise SystemExit('ligne retirée ou réécrite dans ' + fichier + ' : ' + l)
        ajouts[fichier].append((int(m.group(1)), nouveau_n))


def nouvelle(f, n):
    return n + sum(c for apres, c in ajouts.get(f, []) if apres < n)


# Vérifie le recalage : la ligne ancienne n et la nouvelle ont le même texte.
for f in ajouts:
    avant = subprocess.run(['git', '-C', DEPOT, 'show', BASE + ':.claude/rules/' + f], capture_output=True, text=True, check=True).stdout.split('\n')
    apres = Path(DEPOT, '.claude/rules', f).read_text(encoding='utf-8').split('\n')
    for n in range(1, len(avant) + 1):
        if avant[n - 1] != apres[nouvelle(f, n) - 1]:
            raise SystemExit('recalage faux : %s l. %d' % (f, n))

NOMS = '|'.join(re.escape(f) for f in sorted(ajouts, key=len, reverse=True))
CITE = re.compile(r'(?<![\w-])(' + NOMS + r')')
compte = {'citations': 0, 'changees': 0}
detail = {}


def recaler(texte):
    out = []
    pos = 0
    for m in CITE.finditer(texte):
        if m.start() < pos:
            continue
        f = m.group(1)
        debut = m.end()
        # la zone du fichier s'arrête au prochain « ; », au prochain nom de fichier « .md » ou à la fin
        fin_pv = texte.find(';', debut)
        fin_md = texte.find('.md', debut)
        if fin_md >= 0:
            # la zone s'arrête au début du nom de fichier qui suit, pour que ce nom soit lu à son tour
            k = fin_md
            while k > debut and (texte[k - 1].isalnum() or texte[k - 1] in '-_'):
                k -= 1
            fin_md = k
        fins = [x for x in (fin_pv, fin_md) if x >= 0]
        fin = min(fins) if fins else len(texte)
        zone = texte[debut:fin]

        def rempl(mm):
            n = int(mm.group(1))
            nn = nouvelle(f, n)
            compte['citations'] += 1
            if nn != n:
                compte['changees'] += 1
                detail['%s l. %d → l. %d' % (f, n, nn)] = detail.get('%s l. %d → l. %d' % (f, n, nn), 0) + 1
            return 'l. %d' % nn
        out.append(texte[pos:debut])
        out.append(re.sub(r'\bl\. (\d+)', rempl, zone))
        pos = fin
    out.append(texte[pos:])
    return ''.join(out)


def parcourir(o):
    if isinstance(o, dict):
        return {k: parcourir(v) for k, v in o.items()}
    if isinstance(o, list):
        return [parcourir(v) for v in o]
    if isinstance(o, str):
        return recaler(o)
    return o


# --seulement-aussi : ne traite que les fichiers donnés après --aussi (le plan est déjà recalé ;
# le recaler deux fois décalerait ses numéros une seconde fois).
SEUL = '--seulement-aussi' in sys.argv
textes = {}
if not SEUL:
    plan = json.loads((U / 'plan.json').read_text(encoding='utf-8'))
    plan2 = parcourir(plan)
    for nom in ('questions.txt', 'etats-et-couleurs.md', 'site-public-erreurs.md'):
        textes[nom] = recaler((U / nom).read_text(encoding='utf-8'))
# fichiers de plus, donnés après --aussi (scripts qui écrivent des citations)
if '--aussi' in sys.argv:
    for chemin in sys.argv[sys.argv.index('--aussi') + 1:]:
        textes[str(Path(chemin).resolve())] = recaler(Path(chemin).read_text(encoding='utf-8'))

for k in sorted(detail):
    print('%5d  %s' % (detail[k], k))
print('citations lues :', compte['citations'], '; changées :', compte['changees'])
if ECRIRE:
    if not SEUL:
        (U / 'plan.json').write_text(json.dumps(plan2, ensure_ascii=False, indent=1), encoding='utf-8')
    for nom, t in textes.items():
        (U / nom).write_text(t, encoding='utf-8')  # un chemin absolu remplace U
    print('écrit')
