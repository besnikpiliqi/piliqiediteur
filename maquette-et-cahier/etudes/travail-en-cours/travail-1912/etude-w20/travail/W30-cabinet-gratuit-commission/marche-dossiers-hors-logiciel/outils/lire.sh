#!/bin/bash
# usage: lire.sh nom url
B=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/marche-dossiers-hors-logiciel
code=$(curl -sSL --compressed -m 40 -A "Mozilla/5.0 (X11; Linux x86_64)" -o "$B/dl/pages/$1.html" -w "%{http_code} %{url_effective} %{size_download}" "$2")
if head -c4 "$B/dl/pages/$1.html" | grep -q '%PDF'; then pdftotext -layout "$B/dl/pages/$1.html" "$B/dl/pages/$1.txt"; else python3 -I "$B/outils/texte.py" "$B/dl/pages/$1.html" > "$B/dl/pages/$1.txt"; fi
echo "$1 $code $(wc -c < "$B/dl/pages/$1.txt")"
