import sys,re,html,os
n,p=sys.argv[1],sys.argv[2]
b='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f=b+f'images-module-1d/images-module-{n}-{p}.html'
if not os.path.exists(f): f=b+f'images-module-{n}/{p}.html'
s=open(f,encoding='utf-8').read()
s=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S)
s=re.sub(r'<button','\n[[BTN ',s); 
s=re.sub(r'<[^>]+>',' ',s)
s=html.unescape(s); s=re.sub(r'[ \t]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
print(s[:int(sys.argv[3]) if len(sys.argv)>3 else 3500])
