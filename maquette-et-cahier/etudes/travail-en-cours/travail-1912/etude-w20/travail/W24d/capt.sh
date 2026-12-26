#!/bin/bash
# usage: capt.sh dossier nom...
cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours
D=$1; shift
for n in "$@"; do
 for t in $(seq 1 30); do l=$(df / | tail -1 | awk '{print $4}'); if [ $l -gt 60000 ]; then break; fi; sleep 10; done
 for essai in 1 2 3; do
  out=$(bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W24d $D $n 2>&1)
  if echo "$out" | grep -q -e ENOSPC -e ERREUR -e 'No space'; then sleep 20; else break; fi
 done
 echo "$out" | grep -v '^$' | tail -5
done
