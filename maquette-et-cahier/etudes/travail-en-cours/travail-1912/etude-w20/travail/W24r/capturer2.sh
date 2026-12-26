#!/bin/bash
cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours
for d in $(cut -d/ -f1 /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24r/pages-hautes.txt | sort -u); do
  noms=$(grep "^$d/" /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24r/pages-hautes.txt | sed "s#^$d/##; s#\.html\$##")
  bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24r $d $noms
done
echo FIN-CAPTURE
