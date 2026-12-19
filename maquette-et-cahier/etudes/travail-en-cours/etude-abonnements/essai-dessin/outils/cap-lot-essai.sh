#!/bin/bash
# usage : cap-lot.sh <lot> <dossier-de-pages> nom...
# capture les variantes (clair et sombre, 1280 et 390, ou celles de variantes.json), WebP sans perte dans le même dossier ;
# chaque lot a son propre dossier PNG et son propre rapport, pour que les lots tournent en même temps sans se gêner.
LOT="$1"; D="$2"; shift 2
R=/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/essai-dessin/captures
O=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils
P=$R/$LOT/png
mkdir -p $P
export VARIANTES=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json
NODE_PATH=$(npm root -g) node $O/cap.js "$D" $P "$@"
python3 -I - "$R/$LOT" <<'PY'
import json,sys
d=sys.argv[1]
new=json.load(open(d+'/png/rapport.json'))
try: old=json.load(open(d+'/rapport-cumule.json'))
except Exception: old={}
old.update(new); json.dump(old,open(d+'/rapport-cumule.json','w'),ensure_ascii=False,indent=1)
PY
python3 -I $O/towebp.py $P "$D"
rm -f $P/*.png
