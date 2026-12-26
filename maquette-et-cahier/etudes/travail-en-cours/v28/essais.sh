#!/bin/bash
# essais de la version 28 en deux vagues de parts indépendantes (serveur 127.0.0.1:8765 déjà lancé sur publie-tout) ;
# résultats dans maquette-cliquable/essai-v28
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
I=/tmp/claude-0/s/776445562285/scratchpad/v25/integration
R=$MC/essai-v28; mkdir -p $R; cd $R || exit 1
curl -s -o /dev/null -w 'serveur %{http_code}\n' http://127.0.0.1:8765/essai.html
(cd $MC && python3 -I reagir/echantillon.py) > echantillon.txt 2>&1; echo "échantillon : $(tail -1 echantillon.txt)"
python3 -I $MC/essai-fenetres-liste.py $MC/publie-tout fenetres-liste.json
python3 -I $MC/essai-liens-voile-liste.py $MC/publie-tout $R/liens-voile-liste.json > liens-voile-liste.txt 2>&1; echo "liste voile $? : $(tail -1 liens-voile-liste.txt)"
python3 -I /tmp/claude-0/s/776445562285/scratchpad/v26/cote_liste.py $R/cote-liste.json
python3 -I -c "
import json
L=json.load(open('fenetres-liste.json'))
for i in range(3): json.dump(L[i::3],open('fenetres-%d.json'%i,'w'),ensure_ascii=False)
"
# vague 1
timeout 2400 node $MC/essai-tout.js > tout.txt 2>&1 &
for i in 0 1 2; do timeout 3000 node $MC/essai-fenetres.js $R/fenetres-$i.json $R/fenetres-$i.txt > fenetres-$i.log 2>&1 & done
wait
echo "tout : $(tail -1 tout.txt | cut -c1-200)"
for i in 0 1 2; do echo "fenetres $i : $(tail -1 fenetres-$i.txt | cut -c1-200)"; done
# vague 2
timeout 1500 node $MC/reagir/essai-menu.js > menu.txt 2>&1 &
timeout 1800 node $MC/reagir/essai-gestes.js > gestes.txt 2>&1 &
timeout 1200 node $MC/reagir/essai-entete.js > entete.txt 2>&1 &
timeout 1800 node $MC/essai-liens-voile.js 8765 essai.html $R/liens-voile-liste.json $R/liens-voile-essai.json > liens-voile-essai.txt 2>&1 &
wait
cp $MC/reagir/essai-gestes.json $R/
timeout 1800 node $MC/essai-liens-voile.js 8765 page.html $R/liens-voile-liste.json $R/liens-voile-page.json > liens-voile-page.txt 2>&1 &
timeout 1800 node $I/cote.js $R/cote-liste.json > cote.txt 2>&1 &
wait
for f in menu gestes entete liens-voile-essai liens-voile-page; do echo "$f : $(tail -1 $f.txt | cut -c1-300)"; done
echo "cote : $(head -12 cote.txt)"
echo fin des essais
