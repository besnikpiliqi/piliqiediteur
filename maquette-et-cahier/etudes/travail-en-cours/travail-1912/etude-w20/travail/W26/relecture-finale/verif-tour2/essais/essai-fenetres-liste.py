"""Liste des pages de la maquette cliquable qui ont une fenêtre ouverte, pour essai-fenetres.js.

Usage :  python3 -I essai-fenetres-liste.py <dossier de publication> <liste.json>
Lit <dossier>/manifeste.json (ordre des pages de chaque partie) et moteur/parties/NN/sortie/<page>.html.
"""
import json
import os
import re
import sys

ICI = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable'
VOILE = re.compile(r'class="(?:voile|ov|pile-m__voile)[ "]')


def main():
    dest, sortie = sys.argv[1], sys.argv[2]
    man = json.load(open(os.path.join(dest, 'manifeste.json'), encoding='utf8'))
    out = []
    for nn, p in man['parties'].items():
        for i, page in enumerate(p['pages']):
            f = os.path.join(ICI, 'moteur', 'parties', nn, 'sortie', page[0] + '.html')
            if not os.path.isfile(f):
                raise SystemExit('page absente : %s' % f)
            s = open(f, encoding='utf8').read()
            corps = s[s.find('<body'):]
            if VOILE.search(corps):
                out.append([nn, i, page[0]])
    json.dump(out, open(sortie, 'w', encoding='utf8'), ensure_ascii=False)
    print('%d pages à fenêtre' % len(out))


if __name__ == '__main__':
    main()
