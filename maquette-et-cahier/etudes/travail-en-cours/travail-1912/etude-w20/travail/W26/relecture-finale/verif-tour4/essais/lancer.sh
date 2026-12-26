#!/bin/bash
# Essais v21 de la vérification indépendante du tour 4 : mêmes scripts que finitions/essais-finitions.sh (avec l'essai des liens dans le voile), sorties sous /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/essais
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
E=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/essais
if curl -s -o /dev/null http://127.0.0.1:8765/ 2>/dev/null; then echo "port 8765 déjà pris : essais non lancés"; exit 2; fi
python3 -I -m http.server 8765 --bind 127.0.0.1 --directory $MC/publie-tout > /dev/null 2>&1 &
PID=$!
echo "serveur PID $PID"
trap 'kill $PID 2>/dev/null' EXIT
sleep 2; curl -s -o /dev/null -w "serveur %{http_code}\n" http://127.0.0.1:8765/essai.html
export NODE_PATH=$(npm root -g)
cd $E
timeout 600 python3 -I -B essai-fenetres-liste.py $MC/publie-tout $E/fenetres-liste.json
timeout 3600 node essai-tout.js > $E/tout.txt 2>&1; echo $? > $E/tout.code; echo "tout code $(cat $E/tout.code) ; $(grep '^erreurs' $E/tout.txt | head -1)"
timeout 3600 node essai-fenetres.js $E/fenetres-liste.json $E/fenetres.txt > $E/fenetres.log 2>&1; echo "fenetres : $(tail -1 $E/fenetres.txt)"
cd $MC; timeout 600 python3 -I -B $E/reagir/echantillon.py; cd $E
timeout 3600 node reagir/essai-menu.js > $E/menu.txt 2>&1; echo "menu : $(tail -1 $E/menu.txt | cut -c1-200)"
timeout 3600 node reagir/essai-gestes.js > $E/gestes.txt 2>&1; echo "gestes : $(grep '^TOTAL' $E/gestes.txt)"
timeout 3600 node reagir/essai-entete.js > $E/entete.txt 2>&1; echo "entete : $(tail -1 $E/entete.txt | cut -c1-200)"
timeout 600 python3 -I -B essai-liens-voile-liste.py $MC/publie-tout $E/liens-voile-liste.json
for P in essai page; do timeout 3600 node essai-liens-voile.js 8765 $P.html $E/liens-voile-liste.json $E/liens-voile-$P.json > $E/liens-voile-$P.txt 2>&1; echo $? > $E/liens-voile-$P.code; echo "liens dans le voile ($P.html) code $(cat $E/liens-voile-$P.code) : $(head -1 $E/liens-voile-$P.txt | cut -c1-200) ; $(tail -1 $E/liens-voile-$P.txt)"; done
echo fin des essais
