"""Tour 2 (point 4) : sur chaque page source de Jean P. (expert-comptable déclaré, compte de l'inventaire), les phrases qui
s'adressent au propriétaire ou supposent un cabinet lié, hors de la bande. Lecture seule.
Usage : python3 -I tva_jean_p.py [--pages]   (--pages : imprime seulement la liste des sources)"""
import collections, json, os, re, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, M)
os.chdir(M)
import commun  # noqa: E402
PH = ['votre comptable', 'Votre comptable', 'votre expert-comptable', 'Votre expert-comptable', 'Votre crédit', 'vos déclarations',
      'votre TVA', 'votre accord', 'préparée par le cabinet', 'Préparée en janvier', 'vous sera envoyée', 'par le cabinet',
      'cabinet lié', 'même écran que votre', 'Faites vérifier', 'Votre cabinet', 'votre cabinet']
sources = set()
for nn in open(M + '../parties-finies.txt').read().split():
    inv = json.load(open(M + 'parties/%s/inventaire.json' % nn, encoding='utf-8'))
    src = json.load(open(M + 'parties/%s/sources.json' % nn, encoding='utf-8'))
    for p in inv['pages']:
        if commun.role_et_personne(p['compte'])[1] == 'jp jean p.' and p['page'] in src:
            sources.add(src[p['page']].replace(EC, ''))
# les copies de 1d des pages de Jean P. (servies ou non) : même nom que la source
for s in list(sources):
    c = 'images-module-1d/' + s.replace('/', '-')
    if os.path.isfile(EC + c):
        sources.add(c)
sources = sorted(x for x in sources if not os.path.basename(x).startswith('depart-'))
if '--pages' in sys.argv:
    print('\n'.join(sources))
    raise SystemExit(0)
c = collections.Counter()
for p in sources:
    s = open(EC + p, encoding='utf-8').read()
    corps = re.sub(r'<aside\b[^>]*class="annotation".*?</aside>', '', s, flags=re.S)
    corps = re.sub(r'<style.*?</style>|<script.*?</script>', '', corps, flags=re.S)
    trouve = [(ph, corps.count(ph)) for ph in PH if corps.count(ph)]
    if trouve:
        print(p, trouve)
        for ph, k in trouve:
            c[ph] += k
print(len(sources), 'pages de Jean P. ;', dict(c))
