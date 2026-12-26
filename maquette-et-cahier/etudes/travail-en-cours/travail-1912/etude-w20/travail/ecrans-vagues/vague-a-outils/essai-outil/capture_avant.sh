#!/bin/bash
# Mêmes captures que capture_essai.sh, sur les pages de la maquette telles qu'elles sont (avant l'outil), pour comparer les alertes.
EC=/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours
S=/tmp/claude-0/s/776445562285/scratchpad/prep-vague-a/tmp/rendu
O=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils
export VARIANTES=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json
export NODE_PATH=$(npm root -g)
mkdir -p $S/rapports-avant
n=0
while read dossier noms; do
  n=$((n+1))
  timeout 1200 node $O/cap.js "$EC/$dossier" $S/png-avant $noms > $S/rapports-avant/log-$n.txt 2>&1
  cp $S/png-avant/rapport.json $S/rapports-avant/$n.json 2>/dev/null
  rm -rf $S/png-avant
done < $S/appels-avant.txt
echo FINI $n > $S/fini-avant.txt
