#!/bin/bash
# relier.py, puis reconstruit et vérifie les parties données ; recommence tant que la reliure change (au plus 3 fois)
S=/tmp/claude-0/s/776445562285/scratchpad; M=$S/maquette-cliquable/moteur; I=$S/etude-w20/travail/vague-b-dessin/integration
cd $S/etude-w20 && bash outils/refaire-parties.sh "$@" > $I/o-rr-avant.txt 2>&1
cd $M
for t in 1 2 3; do
  cp _reliure.json $I/_reliure-avant-relier.json
  python3 -I relier.py > $I/o-relier.txt 2>&1 || { echo relier en erreur; tail -5 $I/o-relier.txt; exit 1; }
  P=$(python3 -I -c "
import json
a=json.load(open('$I/_reliure-avant-relier.json'))['liens']; b=json.load(open('_reliure.json'))['liens']
print(' '.join(sorted(nn for nn in set(a)|set(b) if a.get(nn)!=b.get(nn))))")
  [ -z "$P" ] && [ $t -gt 1 ] && break
  echo "tour $t : reliure changée dans : $P"
  cd $S/etude-w20 && bash outils/refaire-parties.sh $(echo "$P $*" | tr ' ' '\n' | sort -u) > $I/o-rr-$t.txt 2>&1
  cd $M
  [ -z "$P" ] && break
done
for p in $(echo "$*"); do echo "$p $(python3 -I verifier.py $p 2>&1 | grep RÉSULTAT | tail -1)"; done
tail -1 $I/o-relier.txt
