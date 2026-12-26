import re,html,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
skip=('palette au contraste','contraste AA des couleurs')
for p in sys.argv[1:]:
    s=open(EC+p,encoding='utf-8').read()
    m=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    print('=====',p)
    if not m: print('(pas de bande)'); continue
    for li in re.findall(r'<li[^>]*>(.*?)</li>',m.group(0),re.S):
        t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',li))).strip()
        if any(k in t for k in skip): continue
        print(' -',t[:900])
