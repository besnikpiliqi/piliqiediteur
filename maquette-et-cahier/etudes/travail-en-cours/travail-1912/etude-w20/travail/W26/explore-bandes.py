import re, os, sys, collections, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barres as B
def txt(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()
ONG = r'(Paie et DSN|Juridique|Conseil et IS|onglets?)'
MOTS = r"(cach|absent|n[’']appara[iî]t pas|n[’']y appara|ne s[’']y montre|ne se montre|qu[’']aux r[ôo]les qui l|n[’']a pas l[’']onglet|sans l[’']onglet|sans les onglets|pas dans (la|sa) barre|retir|ôté|enlev|masqu|ne voit pas|invisible|ne figure|hors de (la|sa) barre|n[’']en a pas)"
c = collections.Counter(); ex = collections.defaultdict(list)
for d, f in B.pages():
    s = open(os.path.join(B.EC, d, f), encoding='utf-8').read()
    for m in re.finditer(r'<aside class="annotation".*?</aside>', s, re.S):
        for li in re.findall(r'<li>(.*?)</li>', m.group(0), re.S):
            t = txt(li)
            if re.search(r'(Paie et DSN|Juridique|Conseil et IS)', t) and re.search(MOTS, t, re.I):
                k = re.sub(r'\d', '#', t[:110])
                c[k] += 1; ex[k].append(f'{d}/{f}')
for k, v in c.most_common(80):
    print(v, '|', k, '|', ex[k][0])
print(len(c), sum(c.values()))
