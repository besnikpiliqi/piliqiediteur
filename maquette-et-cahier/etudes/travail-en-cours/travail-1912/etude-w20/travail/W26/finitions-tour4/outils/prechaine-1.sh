#!/bin/bash
# Finitions W26, tour 4 : début de la chaîne de la maquette cliquable v21 (une seule chaîne à la fois) : étape 1 (index global
# et inventaires des parties touchées), puis l'analyse de reindexer_finitions.py (rien n'est écrit par l'analyse).
S=/tmp/claude-0/s/776445562285/scratchpad
F=$S/etude-w20/travail/W26/finitions
O=$S/etude-w20/travail/W26/finitions-tour4
bash $F/etape1-inventaires.sh > $O/o-etape1.txt 2>&1; echo "etape1 code $?"
cd $F && timeout 1800 python3 -I reindexer_finitions.py > $O/o-reindex-analyse.txt 2>&1; echo "reindex analyse code $?"
