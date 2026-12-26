import os, re, html, json, glob
from multiprocessing import Pool
BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/arbre-9e5a6807/maquette-et-cahier/en-cours'
DATA = re.compile(r'data:[^"\')\s]+')
STYLE = re.compile(r'<style\b.*?</style>', re.S | re.I)
SVG = re.compile(r'<svg\b.*?</svg>', re.S | re.I)
TAG = re.compile(r'<[^>]+>')
def t(x): return re.sub(r'\s+', ' ', html.unescape(TAG.sub(' ', x))).replace('\xa0', ' ').replace('\u202f', ' ').replace('’', "'").strip()
def one(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    s = STYLE.sub(' ', DATA.sub('data:', s))
    brut = html.unescape(s).replace('\u2011', '-').replace('\xa0', ' ').replace('\u202f', ' ')
    d = {'f': os.path.relpath(p, BASE)}
    d['moi'] = len(re.findall(r'moi[- ]?m(?:ê|e\u0302)me', brut, re.I))
    d['facture_moi'] = len(re.findall(r'factur(?:e|ez) moi|facture moi|vends moi|vendez moi', brut, re.I))
    d['autres'] = sorted(set(t(m.group(0)) for m in re.finditer(r'[^<>]{0,120}(?:ne vendez pas|vous vendez|y vend lui-même|n\'y vend pas|vendez-vous|vous facturez|ne facturez pas|y facture lui-même)[^<>]{0,120}', brut.replace('’', "'"), re.I)))
    s = SVG.sub(' ', s)
    d['bctx'] = [t(x) for x in re.findall(r'class="bctx">(.*?)</span>', s, re.S)][:1]
    who = re.findall(r'class="who-t"[^>]*>\s*<b>(.*?)</b>\s*<small>(.*?)</small>', s, re.S)
    d['who'] = [t(who[0][0]), t(who[0][1])] if who else None
    navs = re.findall(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', s, re.S)
    if navs:
        n = navs[0]
        d['nav'] = [t(a or b) for a, b in re.findall(r'class="nl">(.*?)</span>|class="ng"[^>]*>(.*?)</div>', n, re.S)]
        ten = re.findall(r'class="fi-ten".*?<b>(.*?)</b>\s*<small>(.*?)</small>', n, re.S)
        d['ten'] = [t(ten[0][0]), t(ten[0][1])] if ten else None
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    d['h1'] = t(h1[0]) if h1 else ''
    d['btn'] = sorted(set(t(x) for x in re.findall(r'<(?:button|a)\b[^>]*class="(?:fi-btn|btn)[^"]*"[^>]*>(.*?)</(?:button|a)>', s, re.S)))
    d['aside'] = [t(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', ''.join(re.findall(r'<aside class="annotation".*?</aside>', s, re.S)), re.S)]
    d['aside'] = [a for a in d['aside'] if not a.startswith('Changé · palette') and not a.startswith('Changé · contraste')]
    return d
if __name__ == '__main__':
    files = sorted(glob.glob(BASE + '/images-module-*/**/*.html', recursive=True))
    with Pool(4) as pool:
        r = pool.map(one, files, chunksize=8)
    json.dump(r, open('menus.json', 'w'), ensure_ascii=False)
    print(len(r), sum(1 for d in r if d['moi']), sum(1 for d in r if d['facture_moi']), sum(1 for d in r if d.get('nav')), sum(1 for d in r if d['who']))
