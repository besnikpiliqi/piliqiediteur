#!/bin/bash
# Affiche un article du CIBS (annexe de l'ordonnance 2026-671) : art.sh 213-13
f=/tmp/claude-0/s/776445562285/scratchpad/sources/jo/ord2026-671.txt
for a in "$@"; do
awk -v a="Article L. $a" 'NR>1190 { t=$0; gsub(/^ +| +$/,"",t); if (t==a) {p=1; print "=== " t; next} if (p && t ~ /^Article L\. [0-9]/) {p=0} if (p && t !~ /JOURNAL OFFICIEL/) print $0 }' "$f"
done
