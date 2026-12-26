#!/bin/bash
# chaîne complète des 16 lots W20 : préparer, téléchargements, appliquer, parties, reliure, assemblage
R=/tmp/claude-0/s/776445562285/scratchpad
W=$R/etude-w20
cd $W || exit 1
L="W20a W20b W20c W20d W20e W20f W20g W20h W20i W20j W20k W20l W20m W20n W20o W20p W20r W20s W20t W20u W21"
timeout 1500 python3 -I outils/integrer.py preparer $L || echo "preparer code $?"
timeout 600 python3 -I outils/integrer.py telechargements || echo "telechargements code $?"
timeout 1500 python3 -I outils/integrer.py suite || echo "suite code $?"
timeout 900 python3 -I outils/integrer.py manuel || echo "manuel code $?"
timeout 900 python3 -I outils/integrer.py appliquer && echo "appliquer ok"
P=$(ls $R/maquette-cliquable/moteur/parties/*/w20.json | sed 's#.*/parties/##;s#/w20.json##' | tr '\n' ' ')
echo "parties : $P"
bash outils/refaire-parties.sh $P
cd $R/maquette-cliquable/moteur && timeout 900 python3 -I relier.py > $W/verif/o-relier.txt 2>&1; rc=$?; echo "relier code $rc"; tail -5 $W/verif/o-relier.txt; [ $rc -eq 0 ] || exit 3
cd $R/maquette-cliquable && timeout 2400 bash refaire-tout.sh > $W/verif/o-refaire-tout.txt 2>&1; echo "refaire-tout code $?"; grep -E 'RÉSULTAT|ERREUR|Erreur' $W/verif/o-refaire-tout.txt | sort | uniq -c | head -40
cd $R/maquette-cliquable && timeout 900 bash reagir/assembler-essai.sh > $W/verif/o-assembler.txt 2>&1; echo "assembler code $?"; tail -5 $W/verif/o-assembler.txt
echo fin
