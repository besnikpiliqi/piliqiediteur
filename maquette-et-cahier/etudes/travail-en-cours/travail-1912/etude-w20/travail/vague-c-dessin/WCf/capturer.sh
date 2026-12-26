#!/bin/bash
# usage : capturer.sh <dossier>... ; capture les pages WCf de chacun de ces dossiers
SC=/tmp/claude-0/s/776445562285/scratchpad
cd $SC/maquette/maquette-et-cahier/en-cours || exit 1
for d in "$@"; do
  libre=$(df --output=avail -B1M /tmp | tail -1 | tr -d ' ')
  [ "$libre" -lt 1536 ] && { echo "ARRÊT : ${libre} Mo libres"; exit 2; }
  noms=$(awk -F'\t' -v d="$d/" '$2=="WCf" && $3=="corriger" && index($1,d)==1 {sub(d,"",$1); sub(/\.html$/,"",$1); print $1}' $SC/etude-w20/travail/ecrans-vagues/vague-c-table.tsv)
  bash $SC/dessin-1d/outils/cap-lot.sh ECH-WCf "$d" $noms || exit 1
done
