"""Balaie toute la maquette (hors depart-) : établissement du menu (bloc fi-ten), entrée active (t de data-r), compte de
l'en-tête. Écrit menus.json dans le dossier donné en argument (défaut : le dossier courant)."""
import json, os, re, glob, html, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
out = {}
def net(x):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
for f in glob.glob(EC + '/images-module-*/*.html'):
    b = os.path.basename(f)
    if b.startswith('depart-') or b == 'index.html':
        continue
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<style.*?</style>|<script.*?</script>|<aside class="annotation".*?</aside>', '', s, flags=re.S)
    nav = re.search(r'<nav[^>]*class="side"[^>]*>(.*?)</nav>', s, re.S)
    etab, actif = '', ''
    if nav:
        m = re.search(r'class="fi-ten"[^>]*>(.*?)</button>', nav.group(1), re.S) or re.search(r'class="fi-ten[^"]*"(.*?)</(?:button|div)>', nav.group(1), re.S)
        etab = net(m.group(1)) if m else ''
        m = re.search(r'<(button|a)[^>]*class="ni on"[^>]*>(.*?)</\1>', nav.group(1), re.S)
        actif = net(m.group(2)) if m else ''
    h = re.search(r'<header.*?</header>', s, re.S)
    t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    out[os.path.relpath(f, EC)] = {'etab': etab, 'actif': actif, 'tete': net(h.group(0))[-110:] if h else '', 'h1': net(t.group(1))[:90] if t else ''}
json.dump(out, open(os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'menus.json'), 'w'), ensure_ascii=False, indent=0)
print(len(out), 'pages')
