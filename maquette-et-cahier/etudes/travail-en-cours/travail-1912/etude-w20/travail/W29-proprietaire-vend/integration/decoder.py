"""Décode publie-tout : renvoie {(partie, page): html} et le manifeste."""
import base64, gzip, json, os
PT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/'
def charger(pt=PT):
    man = json.load(open(pt + 'manifeste.json', encoding='utf8'))
    pages = {}
    for nn in man['ordre']:
        p = man['parties'][nn]
        d = json.load(open(pt + p['fichier'], encoding='utf8'))
        htmls = json.loads(gzip.decompress(base64.b64decode(d['z'])).decode('utf8'))
        for meta, h in zip(p['pages'], htmls):
            pages[(nn, meta[0])] = h
    return man, pages
if __name__ == '__main__':
    man, pages = charger()
    print(len(man['ordre']), 'parties', len(pages), 'pages')
