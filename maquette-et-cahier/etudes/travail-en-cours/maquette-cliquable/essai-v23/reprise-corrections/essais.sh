#!/bin/bash
# fenêtres, gestes et en-tête rejoués sur l'assemblage de 21 h 15 (serveur 127.0.0.1:8765 déjà là)
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
R=$MC/essai-v23/reprise-corrections
cd $R || exit 1
(cd $MC/publie-tout && find . -type f -print0 | sort -z | xargs -0 sha256sum) > publie-tout-avant.sha
python3 -I $MC/essai-fenetres-liste.py $MC/publie-tout fenetres-liste.json
timeout 3000 node $MC/essai-fenetres.js $R/fenetres-liste.json $R/fenetres.txt > fenetres.log 2>&1; echo "fenetres code $? : $(tail -1 fenetres.txt)"
timeout 1500 node $R/essai-gestes.js > gestes.txt 2>&1; echo "gestes code $? : $(tail -1 gestes.txt | cut -c1-200)"
timeout 900 node $R/essai-entete.js > entete.txt 2>&1; echo "entete code $? : $(tail -1 entete.txt | cut -c1-200)"
(cd $MC/publie-tout && find . -type f -print0 | sort -z | xargs -0 sha256sum) > publie-tout-apres.sha
cmp publie-tout-avant.sha publie-tout-apres.sha && echo "publie-tout inchangé pendant les essais"
echo fin des essais
