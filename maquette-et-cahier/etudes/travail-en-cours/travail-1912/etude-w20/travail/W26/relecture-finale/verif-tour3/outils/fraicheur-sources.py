"""Fraîcheur de l'assemblage : aucune source (sources.json des parties) ni galerie images-module-*/index.html plus récente
que publie-tout/manifeste.json. Lecture seule."""
import glob, json, os, time
R = '/tmp/claude-0/s/776445562285/scratchpad/'
MC = R + 'maquette-cliquable/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
t0 = os.path.getmtime(MC + 'publie-tout/manifeste.json')
print('assemblage (manifeste.json) :', time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(t0)), 'UTC')
srcs = set()
for f in glob.glob(MC + 'moteur/parties/*/sources.json'):
    srcs |= set(json.load(open(f)).values())
plus = sorted(s for s in srcs if os.path.getmtime(s) > t0)
print('sources :', len(srcs), '; plus récentes :', len(plus), plus[:10])
gal = sorted(glob.glob(EC + 'images-module-*/index.html'))
gplus = [g for g in gal if os.path.getmtime(g) > t0]
print('galeries :', len(gal), '; plus récentes :', len(gplus), gplus)
