#!/bin/bash
# Captures d'essai (scratch) des pages que vague_a.py fait en entier : PNG dans un dossier de travail, effacés après chaque
# appel ; seul le rapport des alertes reste (rendu/rapports/<n>.json). Rien n'est écrit dans la maquette.
# Usage : capture_essai.sh [DOSSIER_DE_L_OUTIL (--dans)] [DOSSIER_DES_RAPPORTS]
D=${1:-/tmp/claude-0/s/776445562285/scratchpad/prep-vague-a/tmp/dans}
S=${2:-/tmp/claude-0/s/776445562285/scratchpad/prep-vague-a/tmp/rendu}
O=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils
export VARIANTES=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json
export NODE_PATH=$(npm root -g)
mkdir -p $S/rapports
python3 -I - "$D" > $S/appels.txt <<'PY'
import json, sys, os, collections
D = sys.argv[1].rstrip('/') + '/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
ok = set(json.load(open(D + 'faites-par-outil.json')))
par = collections.defaultdict(list)
for l in ['W29' + x for x in 'abcdefghij']:
    for e in json.load(open(W + 'lots/%s.json' % l))['pages_a_corriger']:
        if e['id'] in ok:
            par[os.path.dirname(e['chemin'])].append(e['page'])
for d, noms in sorted(par.items()):
    noms = sorted(set(noms))
    for i in range(0, len(noms), 12):
        print(d, ' '.join(noms[i:i + 12]))
PY
n=0
while read dossier noms; do
  n=$((n+1))
  timeout 1200 node $O/cap.js "$D/ec/$dossier" $S/png $noms > $S/rapports/log-$n.txt 2>&1
  cp $S/png/rapport.json $S/rapports/$n.json 2>/dev/null
  rm -rf $S/png
done < $S/appels.txt
echo FINI $n > $S/fini.txt
