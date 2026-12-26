#!/bin/bash
# usage : capturer.sh [motif]  — capture les pages du lot (pages.txt), dossier par dossier, l'une après l'autre
R=/tmp/claude-0/s/776445562285/scratchpad; W=$R/etude-w20/travail/vague-c-dessin/WCl
cd $R/maquette/maquette-et-cahier/en-cours
for d in $(grep -E "${1:-.}" $W/pages.txt | xargs -n1 dirname | sort -u); do
  [ $(df --output=avail -B1M /tmp | tail -1) -lt 1536 ] && { echo "ARRÊT : moins de 1,5 Go"; exit 1; }
  n=$(grep -E "${1:-.}" $W/pages.txt | grep "^$d/" | xargs -n1 basename | sed 's/\.html$//')
  bash $R/dessin-1d/outils/cap-lot.sh ECH-WCl $d $n 2>&1 | tail -3
done
