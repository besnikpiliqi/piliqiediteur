import os, re, html, json, glob
from multiprocessing import Pool
BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/arbre-9e5a6807/maquette-et-cahier/en-cours'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/w29-releve/texte'
DATA = re.compile(r'data:[^"\')\s]+')
STYLE = re.compile(r'<style\b.*?</style>', re.S | re.I)
SVG = re.compile(r'<svg\b.*?</svg>', re.S | re.I)
BLOCK = re.compile(r'</?(?:div|p|li|ul|ol|h[1-6]|tr|table|section|header|footer|nav|aside|main|br|button|label|td|th|summary|details|option|select|fieldset|legend|article|figure|figcaption|dl|dt|dd)\b[^>]*>', re.I)
TAG = re.compile(r'<[^>]+>')
INPUT = re.compile(r'<input\b[^>]*>', re.I)

def repl_input(m):
    t = m.group(0)
    if re.search(r'type\s*=\s*["\']?checkbox', t, re.I):
        return ' [CASE%s%s] ' % (' cochee' if re.search(r'\schecked\b', t, re.I) else '', ' grisee' if re.search(r'\sdisabled\b', t, re.I) else '')
    v = re.search(r'value\s*=\s*"([^"]*)"', t)
    return ' [CHAMP %s] ' % (v.group(1) if v else '')

def texte(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    s = DATA.sub('data:', s)
    s = STYLE.sub(' ', s)
    s = SVG.sub(' ', s)
    s = INPUT.sub(repl_input, s)
    s = BLOCK.sub('\n', s)
    s = TAG.sub(' ', s)
    s = html.unescape(s).replace('\xa0', ' ').replace('\u202f', ' ').replace('’', "'")
    lines = [re.sub(r'[ \t\r]+', ' ', l).strip() for l in s.split('\n')]
    return '\n'.join(l for l in lines if l)

def one(p):
    rel = os.path.relpath(p, BASE)
    dst = os.path.join(OUT, rel + '.txt')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    t = texte(p)
    open(dst, 'w', encoding='utf-8').write(t)
    return rel

if __name__ == '__main__':
    files = sorted(glob.glob(BASE + '/images-module-*/**/*.html', recursive=True))
    with Pool(4) as pool:
        n = sum(1 for _ in pool.imap_unordered(one, files, chunksize=8))
    print(n, 'pages')
