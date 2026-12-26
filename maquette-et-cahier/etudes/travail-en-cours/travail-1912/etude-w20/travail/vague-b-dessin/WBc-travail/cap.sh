#!/bin/bash
# comme cap-lot.sh, mais la conversion en WebP se fait une image à la fois (mémoire)
set -e
D="$1"; shift
R=/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-WBc
O=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils
mkdir -p $R/png
export VARIANTES=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json
cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours
NODE_PATH=$(npm root -g) timeout 500 node $O/cap.js "$D" $R/png "$@"
timeout 500 python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/WBc-travail/webp.py /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/$D
