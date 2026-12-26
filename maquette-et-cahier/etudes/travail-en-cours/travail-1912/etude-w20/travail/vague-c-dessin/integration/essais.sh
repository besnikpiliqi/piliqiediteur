#!/bin/bash
# essais de la version 24 (serveur 127.0.0.1:8765 déjà lancé sur publie-tout) ; résultats dans maquette-cliquable/essai-v24
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
R=$MC/essai-v24
cd $R || exit 1
curl -s -o /dev/null -w 'serveur %{http_code}\n' http://127.0.0.1:8765/essai.html
timeout 1500 node $MC/essai-tout.js > tout.txt 2>&1; echo "tout code $? ; $(tail -1 tout.txt)"
python3 -I $MC/essai-fenetres-liste.py $MC/publie-tout fenetres-liste.json
timeout 3000 node $MC/essai-fenetres.js $R/fenetres-liste.json $R/fenetres.txt > fenetres.log 2>&1; echo "fenetres code $? : $(tail -1 fenetres.txt)"
timeout 900 node $MC/reagir/essai-menu.js > menu.txt 2>&1; echo "menu code $? : $(tail -1 menu.txt | cut -c1-200)"
timeout 1500 node $MC/reagir/essai-gestes.js > gestes.txt 2>&1; echo "gestes code $? : $(tail -1 gestes.txt | cut -c1-200)"; cp $MC/reagir/essai-gestes.json $R/
timeout 900 node $MC/reagir/essai-entete.js > entete.txt 2>&1; echo "entete code $? : $(tail -1 entete.txt | cut -c1-200)"
python3 -I $MC/essai-liens-voile-liste.py $MC/publie-tout $R/liens-voile-liste.json > liens-voile-liste.txt 2>&1; echo "liste voile $? : $(tail -1 liens-voile-liste.txt)"
for p in essai.html page.html; do n=${p%.html}; [ $n = essai ] && f=essai || f=page; timeout 1500 node $MC/essai-liens-voile.js 8765 $p $R/liens-voile-liste.json $R/liens-voile-$f.json > liens-voile-$f.txt 2>&1; echo "liens dans le voile ($p) code $? : $(tail -1 liens-voile-$f.txt | cut -c1-300)"; done
echo fin des essais
