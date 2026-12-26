#!/bin/bash
# Finitions W26, tour 4 : suite de la chaîne (une seule chaîne à la fois), après l'analyse de reindexer_finitions.py :
# réindexation écrite (à partir des copies d'avant les finitions), contexte de la partie 13, liens explicites, integrer
# appliquer, relier, liens génériques, puis la fin de la chaîne (finitions/chaine-finitions.sh). Ni faire-decisions ni « suite ».
S=/tmp/claude-0/s/776445562285/scratchpad
W=$S/etude-w20
F=$W/travail/W26/finitions
O=$W/travail/W26/finitions-tour4
cd $F || exit 1
timeout 1800 python3 -I reindexer_finitions.py --ecrire > $O/o-reindex-ecrire.txt 2>&1; rc=$?; echo "reindexer --ecrire code $rc"; tail -3 $O/o-reindex-ecrire.txt; [ $rc -eq 0 ] || exit 3
timeout 900 python3 -I reindexer_contexte.py --ecrire > $O/o-contexte.txt 2>&1; rc=$?; tail -8 $O/o-contexte.txt; echo "contexte code $rc"; [ $rc -eq 0 ] || exit 3
timeout 900 python3 -I liens_finitions.py --explicites > $O/o-explicites.txt 2>&1; rc=$?; tail -3 $O/o-explicites.txt; echo "explicites code $rc"; [ $rc -eq 0 ] || exit 3
cd $W && timeout 900 python3 -I outils/integrer.py appliquer > $O/o-integrer.txt 2>&1; rc=$?; echo "integrer code $rc"; [ $rc -eq 0 ] || exit 3
cd $S/maquette-cliquable/moteur && timeout 900 python3 -I relier.py > $O/o-relier-1.txt 2>&1; rc=$?; echo "relier code $rc"; tail -1 $O/o-relier-1.txt | cut -c1-300; [ $rc -eq 0 ] || exit 3
cd $F && timeout 900 python3 -I liens_finitions.py --generiques > $O/o-generiques.txt 2>&1; rc=$?; head -12 $O/o-generiques.txt; echo "génériques code $rc"; [ $rc -eq 0 ] || exit 3
timeout 5400 bash $F/chaine-finitions.sh > $O/o-chaine-finitions.txt 2>&1; echo "chaine code $?"
