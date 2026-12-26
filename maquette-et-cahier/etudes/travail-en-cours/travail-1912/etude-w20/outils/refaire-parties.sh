#!/bin/bash
# reconstruit et vérifie les parties données (13 et 24 par leur refaire.sh)
cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur
V=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif
for p in "$@"; do
  if [ -f parties/$p/outils/refaire.sh ]; then
    (cd parties/$p/outils && bash refaire.sh) > $V/c-$p.txt 2>&1
  else
    { python3 -I construire.py $p; python3 -I verifier.py $p; } > $V/c-$p.txt 2>&1
  fi
  echo "$p : $(grep -E 'RÉSULTAT' $V/c-$p.txt | tail -1)"
done
