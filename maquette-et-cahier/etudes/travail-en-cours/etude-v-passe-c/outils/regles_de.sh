#!/bin/bash
# usage : regles_de.sh <page> <motif grep -E> : règles du style de la page dont le texte suit le motif (lecture seule, commit 9d3c173b)
timeout 120 python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/outils/voir.py "$1" --regles '.' | grep -E -- "$2" | cut -c1-330
