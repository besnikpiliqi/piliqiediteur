"""Empreinte des sources de la maquette que le moteur lit (pages et index). Usage : python3 -I empreinte.py <sortie.json>"""
import hashlib, json, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur/'
sys.path.insert(0, M)
import commun
out = {}
for nn in open(M + '../parties-finies.txt').read().split():
    g, pg = commun.galerie(nn)
    src, _ = commun.sources(nn, pg)
    for n, (_, f) in src.items():
        out['%s:%s' % (nn, n)] = [f, hashlib.sha256(open(f, 'rb').read()).hexdigest()]
    if nn != 'roles':
        f = commun.dossier_partie(nn) + '/index.html'
        out['%s:index' % nn] = [f, hashlib.sha256(open(f, 'rb').read()).hexdigest()]
json.dump(out, open(sys.argv[1], 'w'))
print(len(out), 'empreintes')
