"""Données par partie pour proposition.md : lignes sources, taille, lots, écrans, boutons."""
import os, re, json, collections
ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(ICI)


def plages():
    """{partie: {fichier: [(a, b), …]}} : suites de lignes non vides consécutives du fichier."""
    seq = collections.defaultdict(list)
    for l in open(os.path.join(OUT, 'regles-par-partie.tsv'), encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if len(c) >= 3 and c[1].isdigit():
            seq[c[0]].append((int(c[1]), c[2].replace('commun:', 'commun/', 1)))
    res = collections.defaultdict(lambda: collections.defaultdict(list))
    for f, l in seq.items():
        cur = None
        for i, p in l:
            if cur and cur[0] == p:
                cur[2] = i
            else:
                if cur:
                    res[cur[0]][f].append((cur[1], cur[2]))
                cur = [p, i, i]
        if cur:
            res[cur[0]][f].append((cur[1], cur[2]))
    return res


def texte_plages(d):
    out = []
    for f in sorted(d):
        r = ','.join('%d' % a if a == b else '%d-%d' % (a, b) for a, b in d[f])
        out.append('%s %s' % (re.sub(r'\.md$', '', f), r))
    return ' ; '.join(out)


def ecrans():
    pages = collections.Counter(); codes = collections.defaultdict(set)
    for l in json.load(open(os.path.join(ICI, 'ecrans.json'), encoding='utf-8')):
        if l['partie'].startswith('aucune'):
            continue
        pages[l['partie']] += 1
        codes[l['partie']].add(l['code'])
    return pages, {k: len(v) for k, v in codes.items()}


def boutons():
    n = collections.Counter(); autre = collections.Counter(); vers = collections.defaultdict(collections.Counter)
    for l in open(os.path.join(OUT, 'boutons-par-ecran.tsv'), encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if len(c) < 7 or c[0] == 'écran' or c[0].startswith('#'):
            continue
        p = c[5]
        if p.startswith('('):
            continue
        n[p] += 1
        if c[2] == 'mène à' and c[4] not in (p, '?', ''):
            autre[p] += 1
            vers[p][c[4]] += 1
    return n, autre, vers


def tout():
    st = json.load(open(os.path.join(ICI, 'regles-stats.json'), encoding='utf-8'))
    lots = json.load(open(os.path.join(ICI, 'lots.json'), encoding='utf-8'))
    pl = plages()
    pg, cd = ecrans()
    nb, au, vers = boutons()
    parties = set(st['size']) | set(pg) | set(nb)
    parties.discard('en-tête')
    d = {}
    for p in parties:
        lo = lots.get(p, {})
        d[p] = {
            'taille': st['size'].get(p, 0), 'lignes': st['cnt'].get(p, 0),
            'sources': texte_plages(pl.get(p, {})),
            'lots': sorted(lo, key=lambda x: (-lo[x], int(re.sub(r'\D', '', x)))),
            'pages': pg.get(p, 0), 'codes': cd.get(p, 0),
            'boutons': nb.get(p, 0), 'autre': au.get(p, 0),
            'vers': vers.get(p, collections.Counter()).most_common(3),
        }
    return d


if __name__ == '__main__':
    d = tout()
    tot = sum(len(v['sources']) for v in d.values())
    print('parties', len(d), 'caractères des sources', tot)
    for p in sorted(d, key=lambda x: -len(d[x]['sources']))[:10]:
        print(len(d[p]['sources']), p)
