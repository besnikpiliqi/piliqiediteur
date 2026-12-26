#!/bin/bash
# Clics réels de la vérification du tour 4 : serveur lancé ici sur 8794, arrêté par son PID.
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
D=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/clics
if curl -s -o /dev/null http://127.0.0.1:8794/ 2>/dev/null; then echo "port 8794 déjà pris"; exit 2; fi
python3 -I -m http.server 8794 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
echo "serveur PID $PID"
trap 'kill $PID 2>/dev/null' EXIT
sleep 2
export NODE_PATH=$(npm root -g)
cd $D
for P in essai page; do timeout 1800 node clics4.js 8794 $P.html $D/cas4.json $D/clics-$P.json > $D/clics-$P.txt 2>&1; echo "$P code $?"; done
