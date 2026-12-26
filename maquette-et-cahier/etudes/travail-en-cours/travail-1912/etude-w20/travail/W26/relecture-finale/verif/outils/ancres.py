"""Liste les ancres d'une page de sortie de la maquette cliquable (lecture seule).
Usage : python3 -I ancres.py NN page [filtre]"""
import sys, re, html
MC = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
nn, page = sys.argv[1], sys.argv[2]
filtre = sys.argv[3] if len(sys.argv) > 3 else ''
s = open(MC + nn + '/sortie/' + page + '.html', encoding='utf8').read()
for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', s, re.S):
    attrs, txt = m.group(1), m.group(2)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', txt))).strip()
    href = re.search(r'href="([^"]*)"', attrs)
    cls = re.search(r'class="([^"]*)"', attrs)
    de = re.search(r'data-essai="([^"]*)"', attrs)
    if filtre and filtre.lower() not in t.lower(): continue
    print('%-45s | %-70s | %s | %s' % (t[:45], href.group(1) if href else '-', de.group(1) if de else '-', cls.group(1) if cls else ''))
