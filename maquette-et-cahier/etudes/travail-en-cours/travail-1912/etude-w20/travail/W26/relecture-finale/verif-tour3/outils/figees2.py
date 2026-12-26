"""Suite du balayage : pour chaque page avec inert, la surcouche trouvée est-elle cachée (hidden, display:none, aria-hidden) ?"""
import os, re, collections
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*class="annotation".*?</aside>', re.S)
SC = re.compile(r'<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>|<!--.*?-->', re.S)
INERT = re.compile(r'<[a-zA-Z0-9]+\b[^>]*\binert\b[^>]*>')
TAG = re.compile(r'<[a-zA-Z0-9]+\b[^>]*(?:role="(?:alert)?dialog"|aria-modal="true"|class="[^"]*\b(?:voile|ov|modal|modal-fige|overlay|backdrop|scrim|pile-m__voile)\b[^"]*")[^>]*>', re.I)
res = collections.Counter(); cachees = []
for d in sorted(os.listdir(EC)):
    if not d.startswith('images-module-') or not os.path.isdir(EC + d):
        continue
    for f in sorted(os.listdir(EC + d)):
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        h = open(EC + d + '/' + f, encoding='utf8', errors='replace').read()
        if 'inert' not in h:
            continue
        hv = SC.sub('', BANDE.sub('', h))
        if not INERT.search(hv):
            continue
        tags = TAG.findall(hv)
        visibles = [t for t in tags if not re.search(r'\bhidden\b|display:\s*none|aria-hidden="true"', t)]
        if visibles:
            res['surcouche visible'] += 1
        else:
            res['surcouches toutes cachées ou absentes'] += 1
            cachees.append((d + '/' + f, tags[:2]))
print(dict(res))
for c in cachees: print('  ', c)
