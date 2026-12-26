#!/bin/bash
# usage : vue.sh dossier nom...   -> PNG dans w13a/png (essai, hors lot)
D="$1"; shift
cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours
export VARIANTES=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json
NODE_PATH=$(npm root -g) node /tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils/cap.js "$D" /tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13a/png "$@"
