#!/bin/bash
# Avant de modifier un fichier existant du plan : copie dans ../retires/plan-finitions/ (même chemin relatif) s'il n'y
# est pas déjà, et copie de l'état d'avant cette correction dans corrections-2/avant/ (même chemin relatif).
# Usage : garder.sh <chemin relatif au plan> …
set -eu
P=/tmp/claude-0/s/776445562285/scratchpad/plan-parties
R=/tmp/claude-0/s/776445562285/scratchpad/retires/plan-finitions
A=$P/travail/plan-finitions/corrections-2/avant
for f in "$@"; do
  [ -f "$P/$f" ] || { echo "absent : $f"; continue; }
  if [ ! -e "$R/$f" ]; then mkdir -p "$(dirname "$R/$f")"; cp -p "$P/$f" "$R/$f"; echo "retires : $f"; else echo "retires (déjà) : $f"; fi
  if [ ! -e "$A/$f" ]; then mkdir -p "$(dirname "$A/$f")"; cp -p "$P/$f" "$A/$f"; fi
done
