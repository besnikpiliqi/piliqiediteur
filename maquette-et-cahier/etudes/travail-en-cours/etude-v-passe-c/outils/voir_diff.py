"""Différences de style qu'apporte la passe C à une page (lecture au commit 9d3c173b, rien n'est écrit) :
python3 -I voir_diff.py <page> [--a-part]"""
import difflib, re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c')
import palette_c as C
rel = sys.argv[1]
t = C.git(C.COMMIT_BASE)(rel)
n, k, st, sig = C.regles_c(t)
print('déclarations', k, 'signalements', sig)
print('règles trouvées', st)
def morceaux(x):
    x = re.sub(r'url\(data:[^)]*\)', 'url(data:…)', x)
    return re.sub(r'([{}])', r'\1\n', x).split('\n')
for l in difflib.unified_diff(morceaux(t), morceaux(n), lineterm='', n=0):
    if not l.startswith('@@'):
        print(l[:300])
