# Usage : python3 -I voir.py <page…> : titre, menu des dossiers, texte du corps et de la bande
import re, sys, html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(x):
    x=re.sub(r'<(script|style|svg)\b.*?</\1>','',x,flags=re.S)
    x=re.sub(r'</(p|div|li|h\d|tr|section|button|a|header|label|legend|dt|dd)>','\n',x)
    x=html.unescape(re.sub('<[^>]*>',' ',x))
    return re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',x)).strip()
for p in sys.argv[1:]:
    s=open(EC+p,encoding='utf8').read()
    print('=====',p,len(s))
    print('titre:',re.search(r'<title>(.*?)</title>',s,re.S)[1])
    n=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)
    if n: print('menu:',' | '.join(t.strip() for t in txt(n[0]).split('\n') if t.strip()))
    m=re.search(r'<main\b[^>]*>.*?</main>',s,re.S)
    body=s[s.index('<body'):]
    body=re.sub(r'<nav\b[^>]*id="side".*?</nav>','',body,flags=re.S)
    print(txt(body))
