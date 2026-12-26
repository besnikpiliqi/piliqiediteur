import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 6000
if not f.startswith('/'): f=EC+f
s=open(f,encoding='utf-8').read()
i=s.find('<main')
j=s.find('</main>')
b=s[i:]
b=re.sub(r'<svg.*?</svg>','',b,flags=re.S)
b=re.sub(r'<script.*?</script>','',b,flags=re.S)
b=re.sub(r' (aria-[a-z]+|viewbox|fill|stroke[a-z-]*|width|height|inert|role|tabindex|for|type|name)="[^"]*"','',b)
print(len(b)); print(b[a:a+n])
