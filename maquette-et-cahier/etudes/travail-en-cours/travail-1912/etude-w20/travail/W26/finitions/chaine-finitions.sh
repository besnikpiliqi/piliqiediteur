#!/bin/bash
# Finitions W26 : fin de la chaîne d'intégration de la maquette cliquable v21, une seule fois, à partir de « appliquer »
# (les étapes d'avant — onglets, recaler, preparer, suite, manuel, corrigees, faire-decisions — ont leur résultat dans les
# w20.json, réindexés par reindexer_finitions.py ; liens_finitions.py y a posé les entrées « W26-finitions »).
# Assemblage sans arrêter de serveur : aucun serveur n'est lancé ici.
R=/tmp/claude-0/s/776445562285/scratchpad
W=$R/etude-w20
F=$W/travail/W26/finitions
cd $W || exit 1
timeout 900 python3 -I outils/integrer.py appliquer > $F/o-chaine-appliquer.txt 2>&1 && echo "appliquer ok"
P=$(ls $R/maquette-cliquable/moteur/parties/*/w20.json | sed 's#.*/parties/##;s#/w20.json##' | tr '\n' ' ')
echo "parties : $P"
bash outils/refaire-parties.sh $P
cd $R/maquette-cliquable/moteur && timeout 900 python3 -I relier.py > $W/verif/o-relier.txt 2>&1; rc=$?; echo "relier code $rc"; tail -2 $W/verif/o-relier.txt | cut -c1-400; [ $rc -eq 0 ] || exit 3
cd $R/maquette-cliquable && timeout 2400 bash refaire-tout.sh > $W/verif/o-refaire-tout.txt 2>&1; echo "refaire-tout code $?"; grep -E 'RÉSULTAT|ERREUR|Erreur' $W/verif/o-refaire-tout.txt | sed 's/^[^ ]* //' | sort | uniq -c | head -40
cd $R/maquette-cliquable/moteur && timeout 900 python3 -I assembler.py ../publie-tout > $W/verif/o-assembler.txt 2>&1; echo "assembler code $?"; tail -3 $W/verif/o-assembler.txt
cd $R/maquette-cliquable && (printf '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0;font:14px system-ui}[hidden]{display:none!important}img{max-width:100%%}</style></head><body>'; cat publie-tout/page.html; printf '</body></html>') > publie-tout/essai.html
echo fin
