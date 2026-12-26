"""Imprime, pour chaque citation `fichier.md:ligne` (et :a-:b, `:n` après un fichier) des fichiers donnés, le début de la ligne visée."""
import re, sys, os
R = '/home/user/piliqiediteur/.claude/rules'
src = {}
def ligne(f, n):
    if f not in src:
        p = f'{R}/{f}'
        src[f] = open(p, encoding='utf-8').read().split('\n') if os.path.exists(p) else None
    s = src[f]
    if s is None: return '<<fichier absent>>'
    if n < 1 or n > len(s): return '<<hors du fichier>>'
    return s[n-1].strip()
vus = {}
for chemin in sys.argv[1:]:
    t = open(chemin, encoding='utf-8').read()
    # fichier.md:12 ; puis `:34` qui suivent dans la même phrase
    for m in re.finditer(r'([a-z0-9-]+\.md):(\d+)((?:\s*(?:[-–à,et]|à)\s*`?:?\d+`?)*)', t):
        f = m.group(1); ns = [int(m.group(2))] + [int(x) for x in re.findall(r'(\d+)', m.group(3))]
        for n in ns:
            vus.setdefault((f, n), set()).add(os.path.basename(chemin))
    # renvois `:n` seuls : on les rattache au dernier fichier cité avant eux
    dernier = None
    for m in re.finditer(r'([a-z0-9-]+\.md)(?::\d+)?|`:(\d+)`', t):
        if m.group(1): dernier = m.group(1)
        elif dernier:
            vus.setdefault((dernier, int(m.group(2))), set()).add(os.path.basename(chemin))
for (f, n) in sorted(vus):
    print(f'{f}:{n}\t{",".join(sorted(vus[(f,n)]))}\t{ligne(f, n)[:160]}')
