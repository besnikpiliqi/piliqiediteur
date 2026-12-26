import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
for ch in sys.argv[1:]:
    s=lire(ch)
    print('=====',ch,len(s))
    print(re.search(r'<title>(.*?)</title>',s,re.S).group(1))
    m=re.search(r'<header class="top">.*?</header>',s,re.S)
    h=re.sub(r'<svg.*?</svg>','',m.group(0),flags=re.S)
    print(re.findall(r'title="([^"]*)"',h), re.findall(r'<b>(.*?)</b><small>(.*?)</small>',h))
    n=re.search(r'<nav.*?</nav>',s,re.S).group(0)
    n=re.sub(r'<svg.*?</svg>','',n,flags=re.S)
    print(re.findall(r'<button class="(ni[^"]*)"[^>]*?(?:data-r=\'([^\']*)\')?[^>]*><span class="nl">(.*?)</span>',n))
    print(re.findall(r'<div class="ng[^"]*">(.*?)</div>',n))
    print('ten:',re.findall(r'<button class="fi-ten".*?</button>',n)[:2])
