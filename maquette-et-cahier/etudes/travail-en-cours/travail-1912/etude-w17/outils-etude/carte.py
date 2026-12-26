"""carte.py <dossier> <préfixe> : dernière carte du préfixe (tête, phrase), titre qui suit, chapeau."""
import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
g, p = sys.argv[1], sys.argv[2]
t = open(EC + g + '/index.html', encoding='utf-8').read()
t = re.sub(r'<svg.*?</svg>', '', t, flags=re.S)
cs = [m for m in re.finditer(r'<section class="ecran" id="([^"]+)"', t) if m.group(1) == p or m.group(1).startswith(p + '-')]
print('cartes', [m.group(1) for m in cs])
m = cs[-1]
fin = t.find('</section>', m.start())
el = t[m.start():fin]
print('TETE', re.sub(r'\s+', ' ', re.search(r'<div class="ecran__tete">.*?</div>', el, re.S).group(0))[:400])
ph = re.search(r'<p>(.*?)</p>', el, re.S)
print('PHRASE', ph.group(1)[:400] if ph else None)
nx = re.search(r'<h2[^>]*>.*?</h2>|<h3 id="[^"]*"[^>]*>.*?</h3>|<section class="ecran"', t[fin:], re.S)
print('SUIVANT', re.sub(r'\s+', ' ', nx.group(0))[:300] if nx else None)
som = [x for x in re.findall(r'<li><a href="#[^"]*">[^<]*</a></li>', t) if p in x]
print('SOMMAIRE', som)
ch = re.search(r'<p class="chapeau">(.*?)</p>', t, re.S)
print('CHAPEAU', ch.group(1) if ch else None)
