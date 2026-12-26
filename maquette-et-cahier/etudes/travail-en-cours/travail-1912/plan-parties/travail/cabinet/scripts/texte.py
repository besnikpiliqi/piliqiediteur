import re, html, sys
BASE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
n = int(sys.argv[1])
for p in sys.argv[2:]:
    t = open(BASE + p, encoding='utf-8').read()
    i = t.find('<div id="app">')
    t = t[i:] if i >= 0 else t
    t = re.sub(r'<nav class="side".*?</nav>', '', t, flags=re.S)
    t = re.sub(r'<style.*?</style>', '', t, flags=re.S); t = re.sub(r'<script.*?</script>', '', t, flags=re.S); t = re.sub(r'<svg.*?</svg>', '', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' | ', t); t = html.unescape(re.sub(r'(\s*\|\s*)+', ' | ', t))
    print('#', p); print(t[:n]); print()
