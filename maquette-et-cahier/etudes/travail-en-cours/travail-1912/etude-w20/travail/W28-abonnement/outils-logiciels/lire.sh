#!/bin/bash
# usage: lire.sh nom url
B=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement
code=$(curl -sSL -m 40 -A "Mozilla/5.0 (X11; Linux x86_64)" -o "$B/pages-logiciels/$1.html" -w "%{http_code} %{url_effective} %{size_download}" "$2")
python3 -I "$B/outils-logiciels/texte.py" "$B/pages-logiciels/$1.html" > "$B/pages-logiciels/$1.txt"
echo "$1 $code $(wc -c < "$B/pages-logiciels/$1.txt")"
