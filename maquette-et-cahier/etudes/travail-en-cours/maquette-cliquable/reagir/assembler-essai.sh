#!/bin/bash
# assemble publie-tout, relance le serveur d'essai (127.0.0.1:8765) et écrit essai.html
cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable
pkill -f "http.server 8765" 2>/dev/null; sleep 1
(cd moteur && timeout 900 python3 -I assembler.py ../publie-tout | tail -1)
(cd publie-tout && nohup python3 -I -m http.server 8765 --bind 127.0.0.1 > /dev/null 2>&1 &)
(printf '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0;font:14px system-ui}[hidden]{display:none!important}img{max-width:100%%}</style></head><body>'; cat publie-tout/page.html; printf '</body></html>') > publie-tout/essai.html
sleep 1; curl -s -o /dev/null -w "serveur %{http_code}\n" http://127.0.0.1:8765/essai.html
