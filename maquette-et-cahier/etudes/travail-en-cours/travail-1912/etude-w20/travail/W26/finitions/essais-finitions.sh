#!/bin/bash
# Finitions W26 : essais de la maquette cliquable v21 sur publie-tout, avec un serveur lancé ici et arrêté par son PID.
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
E=$MC/essai-v21
cd $MC || exit 1
if curl -s -o /dev/null http://127.0.0.1:8765/ 2>/dev/null; then echo "port 8765 déjà pris : essais non lancés"; exit 2; fi
python3 -I -m http.server 8765 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null' EXIT
sleep 2; curl -s -o /dev/null -w "serveur %{http_code}\n" http://127.0.0.1:8765/essai.html
export NODE_PATH=$(npm root -g)
timeout 600 python3 -I essai-fenetres-liste.py publie-tout $E/fenetres-liste.json
timeout 3600 node essai-tout.js > $E/tout.txt 2>&1; echo $? > $E/tout.code; echo "tout code $(cat $E/tout.code) ; $(grep '^erreurs' $E/tout.txt | head -1)"
timeout 3600 node essai-fenetres.js $E/fenetres-liste.json $E/fenetres.txt > $E/fenetres.log 2>&1; echo "fenetres : $(tail -1 $E/fenetres.txt)"
timeout 600 python3 -I reagir/echantillon.py
timeout 3600 node reagir/essai-menu.js > $E/menu.txt 2>&1; echo "menu : $(tail -1 $E/menu.txt | cut -c1-200)"
timeout 3600 node reagir/essai-gestes.js > $E/gestes.txt 2>&1; cp reagir/essai-gestes.json $E/essai-gestes.json; echo "gestes : $(grep '^TOTAL' $E/gestes.txt)"
timeout 3600 node reagir/essai-entete.js > $E/entete.txt 2>&1; echo "entete : $(tail -1 $E/entete.txt | cut -c1-200)"
# liens posés dans le voile d'une fenêtre (finitions W26, tour 4) : chaque lien cliqué pour de vrai, sur essai.html et page.html
timeout 600 python3 -I essai-liens-voile-liste.py publie-tout $E/liens-voile-liste.json
for P in essai page; do timeout 3600 node essai-liens-voile.js 8765 $P.html $E/liens-voile-liste.json $E/liens-voile-$P.json > $E/liens-voile-$P.txt 2>&1; echo $? > $E/liens-voile-$P.code; echo "liens dans le voile ($P.html) code $(cat $E/liens-voile-$P.code) : $(head -1 $E/liens-voile-$P.txt | cut -c1-200) ; $(tail -1 $E/liens-voile-$P.txt)"; done
echo fin des essais
