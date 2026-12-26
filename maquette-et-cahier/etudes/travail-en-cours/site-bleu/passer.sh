#!/bin/bash
# Construit et contrôle des pages, plusieurs à la fois : débordements aux quatre largeurs, contrastes, vues. bash passer.sh SP8-abonnements ...
cd "$(dirname "$0")"; mkdir -p /dev/shm/site-bleu-coup; [ -e coup ] || ln -s /dev/shm/site-bleu-coup coup; python3 -I construire.py $(for p in "$@"; do echo ${p%%-*}; done | sort -u) || exit 1
une(){ p=$1; f=$PWD/site/$p.html; { node vue.js $f coup/$p-1280.png 1280 900 light 1; node vue.js $f coup/$p-390.png 390 844 light 1; node vue.js $f coup/$p-720.png 720 900 light 1; node vue.js $f coup/$p-1024.png 1024 800 light 1; node vue.js $f coup/$p-sombre.png 1280 900 dark 1; node vue.js $f coup/$p-390-sombre.png 390 844 dark 1; node contraste.js $f; } 2>&1 | sed 's/manque red-hat[^ ]*woff2//;s/manque inter[^ ]*woff2//' | sed "s/^/$p /"; }
export -f une; printf '%s\n' "$@" | xargs -P "$(nproc)" -I{} bash -c 'une {}'
python3 -I - "$@" <<'PY'
import sys
from PIL import Image
for p in sys.argv[1:]:
    for k,w in (('1280',620),('sombre',620),('720',480),('390',300)):
        a=Image.open(f'coup/{p}-{k}.png').convert('RGB'); a=a.resize((w,round(a.size[1]*w/a.size[0])),Image.LANCZOS); H=1500; n=-(-a.size[1]//H); im=Image.new('RGB',(n*(w+12),min(H,a.size[1])),'#888')
        for i in range(n): im.paste(a.crop((0,i*H,w,min(a.size[1],(i+1)*H))),(i*(w+12),0))
        im.save(f'coup/{p}-{k}.jpg',quality=82)
PY
