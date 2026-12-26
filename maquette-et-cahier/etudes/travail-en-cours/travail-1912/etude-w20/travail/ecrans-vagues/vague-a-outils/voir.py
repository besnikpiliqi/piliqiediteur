"""Affiche le texte visible, le menu et la bande d'une page de la maquette (lecture seule)."""
import html, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
def n(s):
    s = s.replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()
def visible(s):
    t = BANDE.sub(' ', s)
    for pat in (r'<script\b.*?</script>', r'<style\b.*?</style>', r'<head\b.*?</head>', r'<!--.*?-->'):
        t = re.sub(pat, ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '
def tx(x):
    return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))
def nav(s):
    m = re.search(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return None
    return [('#' + tx(b)) if b else tx(a) for a, b in re.findall(r'class="nl">(.*?)</span>|class="ng"[^>]*>(.*?)</div>', m.group(1), re.S)]
def bande(s):
    m = BANDE.search(s)
    if not m:
        return []
    return [tx(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)]
def sans_nav(s):
    return re.sub(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>.*?</nav>', ' ', s, flags=re.S)
if __name__ == '__main__':
    p = sys.argv[1]
    s = open(EC + p, encoding='utf-8', errors='replace').read()
    print('NAV:', nav(s))
    print('BANDE:')
    for b in bande(s):
        print('  -', b)
    print('TEXTE (sans menu):', visible(sans_nav(s))[:int(sys.argv[2]) if len(sys.argv) > 2 else 4000])
