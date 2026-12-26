#!/bin/bash
# finitions, étape 1 : index global et inventaires des parties qui servent une page changée par les finitions
# (parties trouvées par leurs sources.json : finitions/parties-touchees.json ; tour 3 : avec 04, 07, 1, 11, 1b, 20b et 23, qui servent les pages d’avant le lot rendues non figées)
cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur || exit 1
timeout 900 python3 -I index_global.py | tail -2
for p in 03 04 07 1 11 13 14 15 16 17 18 19 1b 2 20 20b 21 22 23 24 25 26 26b; do
  timeout 900 python3 -I inventaire.py $p | tail -1
done
