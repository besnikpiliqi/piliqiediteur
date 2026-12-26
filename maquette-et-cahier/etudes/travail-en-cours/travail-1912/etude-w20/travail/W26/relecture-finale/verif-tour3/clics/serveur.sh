#!/bin/bash
# Lance un serveur sur publie-tout (port 8792) le temps d'une commande, puis l'arrête par son PID.
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
if curl -s -o /dev/null http://127.0.0.1:8792/ 2>/dev/null; then echo "port 8792 déjà pris"; exit 2; fi
python3 -I -m http.server 8792 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null' EXIT
sleep 2
export NODE_PATH=$(npm root -g)
"$@"
