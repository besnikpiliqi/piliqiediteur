"""Recale, dans des scripts, les seules citations « fichier.md l. N » où les numéros suivent le nom
du fichier sans autre texte (« l. N, l. M », « l. N et l. M », « l. N à l. M »).
Usage : python3 -I recaler_scripts.py [--ecrire] fichier…"""
import re
import subprocess
import sys
from pathlib import Path

BASE, DEPOT = '7fa07931', '/home/user/piliqiediteur'
diff = subprocess.run(['git', '-C', DEPOT, 'diff', '-U0', BASE, 'HEAD', '--', '.claude/rules/'], capture_output=True, text=True, check=True).stdout
ajouts, f = {}, None
for l in diff.split('\n'):
    m = re.match(r'^\+\+\+ b/\.claude/rules/(.+)$', l)
    if m:
        f = m.group(1); ajouts[f] = []; continue
    m = re.match(r'^@@ -(\d+),0 \+\d+(?:,(\d+))? @@', l)
    if m:
        ajouts[f].append((int(m.group(1)), int(m.group(2) or 1)))
    elif l.startswith('@@'):
        raise SystemExit('pas un ajout seul : ' + l)
longueur = {x: len(Path(DEPOT, '.claude/rules', x).read_text(encoding='utf-8').split('\n')) for x in ajouts}
NOMS = '|'.join(re.escape(x) for x in sorted(ajouts, key=len, reverse=True))
CHAINE = re.compile(r'(?<![\w-])(' + NOMS + r')(`?\s+)(l\. \d+(?:(?:, | et | à )l\. \d+)*)')
detail = {}
def rempl(m):
    f = m.group(1)
    def un(mm):
        n = int(mm.group(1)); nn = n + sum(c for a, c in ajouts[f] if a < n)
        if nn > longueur[f]:
            raise SystemExit('%s l. %d hors du fichier' % (f, nn))
        if nn != n:
            k = '%s l. %d → l. %d' % (f, n, nn); detail[k] = detail.get(k, 0) + 1
        return 'l. %d' % nn
    return m.group(1) + m.group(2) + re.sub(r'l\. (\d+)', un, m.group(3))
for chemin in [a for a in sys.argv[1:] if not a.startswith('--')]:
    p = Path(chemin); t = p.read_text(encoding='utf-8'); t2 = CHAINE.sub(rempl, t)
    if '--ecrire' in sys.argv and t2 != t:
        p.write_text(t2, encoding='utf-8')
for k in sorted(detail): print('%4d  %s' % (detail[k], k))
