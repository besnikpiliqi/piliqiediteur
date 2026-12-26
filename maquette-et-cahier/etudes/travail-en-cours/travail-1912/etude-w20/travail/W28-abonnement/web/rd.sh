#!/bin/bash
# usage: rd.sh name url  -> name.txt (page rendue, texte seul)
cd "$(dirname "$0")"
timeout 90 google-chrome --headless=new --no-sandbox --disable-gpu --proxy-server="$HTTPS_PROXY" --virtual-time-budget=25000 --dump-dom "$2" > "$1.html" 2>/dev/null
python3 -I - "$1" <<'PY'
import re,html,sys
n=sys.argv[1]
s=open(n+'.html',errors='ignore').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
t=re.sub(r'</t[dh]>',' | ',t)
t=re.sub(r'<[^>]+>','\n',t)
t=html.unescape(t)
t=re.sub(r'\n\s*\|\s*',' | ',t)
t=re.sub(r'\n\s*\n+','\n',t)
open(n+'.txt','w').write(t)
print(n,len(s),len(t))
PY
