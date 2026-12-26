import sys,re,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f=sys.argv[1]
if not f.startswith('/'): f=EC+f
s=open(f,encoding='utf-8').read()
a=s.find('<main'); b=s.find('</main>')
m=s[a:b]
m=re.sub(r'<svg.*?</svg>','',m,flags=re.S)
m=re.sub(r'<(br|/p|/div|/li|/tr|/h\d|/section|/button|/a|/td|/th)[^>]*>','\n',m)
m=re.sub(r'<[^>]+>',' ',m)
m=html.unescape(m)
m=re.sub(r'[ \t]+',' ',m); m=re.sub(r'\n\s*\n+','\n',m)
print(m)
