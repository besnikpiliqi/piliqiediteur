import sys,re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
for f in sys.argv[1:]:
    s=open(EC+f).read()
    m=re.search(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>',s,re.S)
    print('########',f)
    print(m.group(0) if m else 'PAS DE BANDE')
