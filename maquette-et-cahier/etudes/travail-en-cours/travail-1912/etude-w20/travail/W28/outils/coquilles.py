import os, re, html, json, sys
from concurrent.futures import ProcessPoolExecutor
RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
INV = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/ecrans-par-partie.tsv'
SORTIE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28/outils/coquilles.json'

def t(x):
    x = re.sub(r'<[^>]+>', ' ', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()

def lire(chemin):
    try:
        s = open(RACINE + chemin, encoding='utf-8', errors='replace').read()
    except Exception as e:
        return chemin, {'erreur': str(e)}
    s = re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>', ' ', s, flags=re.S)
    r = {}
    m = re.search(r'<title>(.*?)</title>', s, re.S); r['title'] = t(m.group(1)) if m else ''
    m = re.search(r'<body[^>]*data-sp="([^"]*)"', s); r['sp'] = m.group(1) if m else ''
    m = re.search(r'class="bctx"[^>]*>(.*?)</span>', s, re.S); r['bctx'] = t(m.group(1)) if m else ''
    m = re.search(r'class="who-t"[^>]*>(.*?)</span>', s, re.S); r['who'] = t(m.group(1)) if m else ''
    m = re.search(r'class="fi-ten"[^>]*>(.*?)</button>', s, re.S); r['ten'] = t(m.group(1)) if m else ''
    m = re.search(r'<nav[^>]*class="side"[^>]*>(.*?)</nav>', s, re.S)
    nav = []
    if m:
        for g in re.finditer(r'<div class="ng"[^>]*>(.*?)</div>|<(?:button|a)[^>]*class="ni[^"]*"[^>]*>(.*?)</(?:button|a)>', m.group(1), re.S):
            if g.group(1) is not None:
                nav.append('#' + t(g.group(1)))
            else:
                nav.append(t(g.group(2)))
    r['nav'] = nav
    m = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    main = m.group(1) if m else s
    m = re.search(r'<h1[^>]*>(.*?)</h1>', main, re.S); r['h1'] = t(m.group(1)) if m else ''
    m = re.search(r'<aside[^>]*class="annotation"[^>]*>(.*?)</aside>', s, re.S)
    r['annot'] = t(m.group(1))[:1500] if m else ''
    r['main'] = t(main)[:6000]
    return chemin, r

if __name__ == '__main__':
    chemins = []
    for l in open(INV, encoding='utf-8').read().split('\n')[1:]:
        if l.strip():
            chemins.append(l.split('\t')[0])
    with ProcessPoolExecutor(8) as ex:
        res = dict(ex.map(lire, chemins, chunksize=20))
    json.dump(res, open(SORTIE, 'w'), ensure_ascii=False)
    print(len(res))
