#!/bin/bash
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
D=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour3/clics
if curl -s -o /dev/null http://127.0.0.1:8793/ 2>/dev/null; then echo "port 8793 déjà pris"; exit 2; fi
python3 -I -m http.server 8793 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null' EXIT
sleep 2
export NODE_PATH=$(npm root -g)
cd $D
timeout 900 node clics-2.js essai.html cas-2.json > $D/clics-2-essai.txt 2>&1; echo "essai code $?"
timeout 900 node clics-2.js page.html cas-2.json > $D/clics-2-page.txt 2>&1; echo "page code $?"
timeout 900 node clics-2.js page.html cas.json > $D/clics-1-page.txt 2>&1; echo "page cas 1 code $?"
