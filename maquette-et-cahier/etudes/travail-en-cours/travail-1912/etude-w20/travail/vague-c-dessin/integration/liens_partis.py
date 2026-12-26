"""Liens vers une page partie dans la reliure et dans les pages assemblées (publie-tout/donnees)."""
import base64, gzip, json, re, sys, collections
from multiprocessing import Pool
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *

PUB = MC + 'publie-tout/'
M = json.load(open(PUB + 'manifeste.json'))
EXISTE = {(nn, p[0]) for nn in M['ordre'] for p in M['parties'][nn]['pages']}
X = Remplacements()
PARTIES = set(X.parties_pages)


def une(nn):
    d = json.load(open(PUB + M['parties'][nn]['fichier']))
    txt = gzip.decompress(base64.b64decode(d['z'])).decode('utf8')
    o = json.loads(txt)
    return nn, o


if __name__ == '__main__':
    res = collections.Counter(); ex = {}; total = 0
    with Pool(4) as P:
        for nn, o in P.imap_unordered(une, M['ordre']):
            assert len(o) == len(M['parties'][nn]['pages']), nn
            for p, html in zip(M['parties'][nn]['pages'], o):
                page = p[0]
                for href in re.findall(r'\shref="([^"]*)"', html):
                    m = re.match(r'(?:\.\./([^/.]+)/)?([^"#?/:]+)\.html(?:[?#]|$)', href)
                    if not m or (m.group(2) == 'index' and not m.group(1)):
                        if not m and '.html' in href:
                            res[('forme non lue', href)] += 1; ex.setdefault(('forme non lue', href), (nn, page))
                        continue
                    cible = (m.group(1) or nn, m.group(2)); total += 1
                    if cible not in EXISTE:
                        res[cible] += 1; ex.setdefault(cible, (nn, page, href))
    print('pages assemblées :', len(EXISTE), '| liens contrôlés :', total, '| vers une page absente :', sum(res.values()))
    for k, v in res.most_common(15):
        print('  ', v, k, ex[k])
    s = open(MOT + '_reliure.json').read()
    partis = [k for k in PARTIES if k not in EXISTE]
    print('pages parties :', len(partis), '| nommées dans _reliure.json :', sum(1 for nn, p in partis if '"%s:%s"' % (nn, p) in s))
