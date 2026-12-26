"""publie-tout : liens « a[href] » vers une page (hors « # », http, mailto) placés dans un voile de fenêtre marqué
data-essai="affichage" (.voile, .ov, .pile-m__voile, .modal-fige, [data-a=mclose-bg], [data-a=m1fermerfenetre-fond]).
Le gestionnaire de clic de page.html (gestes) rend « true » pour ce voile sans preventDefault : le navigateur suit alors le
href brut, hors de la maquette (404). Lecture seule ; écrit le relevé dans le fichier donné."""
import base64, gzip, json, sys
from bs4 import BeautifulSoup
PT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/'
man = json.load(open(PT + 'manifeste.json'))
SEL = '.voile, .ov, .pile-m__voile, .modal-fige, [data-a="mclose-bg"], [data-a="m1fermerfenetre-fond"]'
out = []; tot_pages = 0
for nn, p in man['parties'].items():
    d = json.load(open(PT + p['fichier']))
    pages = json.loads(gzip.decompress(base64.b64decode(d['z'])))
    for i, h in enumerate(pages):
        if not isinstance(h, str) or 'data-essai="affichage"' not in h:
            continue
        so = BeautifulSoup(h, 'lxml')
        n = 0
        for v in so.select(SEL):
            if v.get('data-essai') != 'affichage':
                continue
            for a in v.select('a[href]'):
                href = a.get('href')
                if href.startswith('#') or href.startswith('http') or href.startswith('mailto') or href.startswith('tel'):
                    continue
                if a.find_parent(attrs={'data-essai': ['hors', 'manque', 'a-decider']}) or a.get('data-essai') in ('hors', 'manque', 'a-decider'):
                    continue
                # le premier ancêtre (ou soi) marqué affichage/sans-effet doit être ce voile
                g = a if a.get('data-essai') in ('affichage', 'sans-effet') else a.find_parent(attrs={'data-essai': ['affichage', 'sans-effet']})
                if g is not v:
                    continue
                n += 1
                out.append([nn, i, p['pages'][i][0], ' '.join(a.get_text(' ').split())[:40], href, a.get('data-essai')])
        if n:
            tot_pages += 1
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
print('liens dans un voile « affichage » :', len(out), 'sur', tot_pages, 'pages')
from collections import Counter
print(Counter(x[0] for x in out).most_common())
print('pages du tour 3 :', [x for x in out if 'F21.1-077' in x[2] or 'R15.2-a-faire-filtre' in x[2] or 'sarah-v' in x[2] or 'N17.12' in x[2]][:10])
