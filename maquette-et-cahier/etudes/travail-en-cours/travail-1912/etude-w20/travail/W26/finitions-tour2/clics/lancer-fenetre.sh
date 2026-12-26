#!/bin/bash
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
D=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions-tour2/clics
if curl -s -o /dev/null http://127.0.0.1:8782/ 2>/dev/null; then echo "port 8782 déjà pris"; exit 2; fi
python3 -I -m http.server 8782 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null' EXIT
sleep 2
export NODE_PATH=$(npm root -g)
cd $D
timeout 900 node clics-fenetre.js > $D/clics-fenetre.txt 2>&1; echo "code $?"
