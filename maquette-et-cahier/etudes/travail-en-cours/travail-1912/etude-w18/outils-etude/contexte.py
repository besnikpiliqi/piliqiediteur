"""contexte.py <texte> <fichier de liste (page n)> [largeur] : contexte visible (hors bande) de chaque occurrence, groupé. Lecture seule."""
import re, sys, html, collections
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def ecran(t):
    t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ')).replace("'", '’')
x = sys.argv[1]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 40
grp = collections.defaultdict(list)
for l in open(sys.argv[2]):
    p = l.split()[0]
    e = ecran(open(EC + p, encoding='utf-8').read())
    for m in re.finditer(re.escape(x), e):
        grp[e[max(0, m.start() - w):m.end() + 15]].append(p)
for k, v in sorted(grp.items(), key=lambda kv: -len(kv[1])):
    print(len(v), '«', k, '»', ' | '.join(sorted(set(v)))[:600])
