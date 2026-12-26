#!/bin/bash
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
E=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif/essais
if curl -s -o /dev/null http://127.0.0.1:8765/ 2>/dev/null; then echo "port 8765 déjà pris"; exit 2; fi
python3 -I -m http.server 8765 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
echo "serveur PID $PID"
trap 'kill $PID 2>/dev/null' EXIT
sleep 2
export NODE_PATH=$(npm root -g)
cd $E
timeout 600 python3 -I essai-fenetres-liste.py $MC/publie-tout $E/fenetres-liste.json
timeout 3600 node essai-fenetres.js $E/fenetres-liste.json $E/fenetres.txt > $E/fenetres.log 2>&1; echo "fenetres : $(tail -1 $E/fenetres.txt)"
echo fin
