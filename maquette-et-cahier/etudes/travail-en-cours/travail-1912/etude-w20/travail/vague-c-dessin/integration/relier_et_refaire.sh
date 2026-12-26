#!/bin/bash
# relier.py puis reconstruit et vérifie toutes les parties ; recommence tant que la reliure change (au plus 3 fois)
S=/tmp/claude-0/s/776445562285/scratchpad; M=$S/maquette-cliquable/moteur; I=$S/etude-w20/travail/vague-c-dessin/integration
cd $M
for t in 1 2 3; do
  cp _reliure.json $I/_reliure-avant-relier.json
  python3 -I relier.py > $I/o-relier.txt 2>&1 || { echo relier en erreur; tail -5 $I/o-relier.txt; exit 1; }
  P=$(python3 -I -c "
import json
a=json.load(open('$I/_reliure-avant-relier.json'))['liens']; b=json.load(open('_reliure.json'))['liens']
print(' '.join(sorted(nn for nn in set(a)|set(b) if a.get(nn)!=b.get(nn))))")
  echo "tour $t : reliure changée dans : $P"
  [ -z "$P" ] && break
  bash $I/refaire_v24.sh $(cat ../parties-finies.txt) > $I/o-rr-$t.txt 2>&1
done
tail -3 $I/o-relier.txt
cd $M
for p in $(cat ../parties-finies.txt); do echo "$p $(grep -E 'RÉSULTAT|^ERREURS' $I/c/c-$p.txt | tail -2 | tr '\n' ' ')"; done
