#!/bin/bash
# construit puis vérifie les parties données, quatre à la fois ; un journal par partie dans integration/c/
S=/tmp/claude-0/s/776445562285/scratchpad; M=$S/maquette-cliquable/moteur; I=$S/etude-w20/travail/vague-c-dessin/integration
cd $M
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c "python3 -I construire.py {} > $I/c/c-{}.txt 2>&1"
# la vérification lit les pages des autres parties : elle vient quand toutes sont construites
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c "python3 -I verifier.py {} >> $I/c/c-{}.txt 2>&1; cp $I/c/c-{}.txt $S/etude-w20/verif/c-{}.txt"
for p in "$@"; do echo "$p : $(grep -E 'RÉSULTAT' $I/c/c-$p.txt | tail -1)"; done
