"""Décode une partie de publie-tout (donnees/NN.json : gzip en base64) et écrit son JSON dans un dossier donné. Lecture seule."""
import base64, gzip, json, sys
nn, sortie = sys.argv[1], sys.argv[2]
d = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/donnees/%s.json' % nn))
j = json.loads(gzip.decompress(base64.b64decode(d['z'])))
json.dump(j, open(sortie, 'w'), ensure_ascii=False)
print(type(j), list(j.keys())[:10] if isinstance(j, dict) else len(j))
