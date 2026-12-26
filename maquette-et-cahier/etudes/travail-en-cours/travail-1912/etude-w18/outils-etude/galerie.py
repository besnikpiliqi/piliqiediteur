"""galerie.py <dossier> <préfixe>… : titres, cartes et sommaire autour des préfixes."""
import re, sys
g = sys.argv[1]
t = open(g + '/index.html', encoding='utf-8').read()
t = re.sub(r'<svg.*?</svg>', '', t, flags=re.S)
toks = [(m.start(), re.sub(r'\s+', ' ', m.group(0))) for m in re.finditer(r'<h2[^>]*>.*?</h2>|<h3[^>]*>.*?</h3>|<section class="ecran" id="[^"]*"|<nav[^>]*>|</nav>|<li class="sommaire__groupe">.*?</li>', t, re.S)]
print('sommaire:', 'class="sommaire' in t)
for p in sys.argv[2:]:
    idx = [i for i, (_, x) in enumerate(toks) if p in x]
    if not idx:
        print('##', p, 'absent'); continue
    a, b = max(0, idx[0] - 1), min(len(toks), idx[-1] + 2)
    print('##', p)
    for _, x in toks[a:b]:
        print('   ', x[:230])
    for m in re.finditer(r'<li[^>]*><a href="#[^"]*' + re.escape(p) + r'[^"]*">.*?</a></li>', t):
        print('  SOM', m.group(0)[:200])
