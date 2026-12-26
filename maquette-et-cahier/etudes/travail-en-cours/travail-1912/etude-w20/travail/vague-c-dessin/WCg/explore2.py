import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def m(p):
    s=open(EC+p,encoding='utf8').read()
    b=s[s.index('<body'):]
    b=re.sub(r'<aside.*?</aside>','',b,flags=re.S)
    b=re.sub(r'<nav [^>]*id="side".*?</nav>','<NAV/>',b,flags=re.S)
    b=re.sub(r'<svg\b.*?</svg>','<svg/>',b,flags=re.S)
    return re.sub(r'<(script|style)\b[^>]*>.*?</\1>',lambda x:'<%s len=%d/>'%(x[1],len(x[0])),b,flags=re.S)
for p in sys.argv[1:]:
    print('=====',p); print(m(p))
