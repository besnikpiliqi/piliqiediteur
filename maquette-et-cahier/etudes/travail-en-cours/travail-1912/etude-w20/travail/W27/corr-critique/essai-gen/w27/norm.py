"""Texte visible normalisé d'une page de la maquette (sans la bande, les scripts, les styles ni l'en-tête HTML)."""
import html, re
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
def visible(s):
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = t.replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    t = re.sub(r'\s+', ' ', t)
    return t
def n(s):
    s = s.replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()
def lire(chemin):
    return visible(open(chemin, encoding='utf-8', errors='replace').read())
if __name__ == '__main__':
    import sys
    EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
    p, toks = sys.argv[1], sys.argv[2:]
    t = lire(EC + p)
    for k in toks:
        k2 = n(k)
        print('##', k2, t.count(k2))
        for m in re.finditer(re.escape(k2), t):
            print('   …' + t[max(0, m.start() - 90):m.end() + 60] + '…')
