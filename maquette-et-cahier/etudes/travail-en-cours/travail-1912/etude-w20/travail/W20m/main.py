import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
ch=sys.argv[1]
s=lire(ch)
i=s.index('<main class="main"'); j=s.index('</main>',i)
m=s[i:j]
m=lite(m); m=re.sub(r'<svg.*?</svg>','<svg/>',m,flags=re.S)
k=s.find('<div class="voile')
print('LEN',len(s),'main',len(m),'voile at',k)
print(m[:int(sys.argv[2]) if len(sys.argv)>2 else 6000])
if k>=0 and len(sys.argv)>3:
    v=lite(s[k:]); v=re.sub(r'<svg.*?</svg>','<svg/>',v,flags=re.S); print('VOILE',v[:4000])
