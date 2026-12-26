#!/bin/bash
# assemble publie-tout (l'ancien va dans /dev/shm/retires), écrit index.html et essai.html, contrôle les liens
MC=/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable; I=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration
mkdir -p /dev/shm/retires/v24
[ -d $MC/publie-tout ] && mv $MC/publie-tout /dev/shm/retires/v24/publie-tout-$(date +%s%N)
cd $MC && python3 -I moteur/assembler.py publie-tout | tail -1 || exit 1
python3 -I - <<'P'
d='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/'
b=open(d+'page.html',encoding='utf8').read()
open(d+'index.html','w',encoding='utf8').write(b)
open(d+'essai.html','w',encoding='utf8').write('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0;font:14px system-ui}[hidden]{display:none!important}img{max-width:100%}</style></head><body>'+b+'</body></html>')
P
python3 -I $I/liens_partis.py
