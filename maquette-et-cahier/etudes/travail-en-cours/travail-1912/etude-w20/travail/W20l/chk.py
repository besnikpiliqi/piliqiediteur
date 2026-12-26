import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from obs import *
for I in sys.argv[1:]:
    s=lire(dos(I)+'/'+nom(I)+'.html')
    m=re.search(r'<main class="main" id="main">(.*?)</main>',s,re.S).group(1)
    print('=====',I,len(s),'aside' ,'inert' in s, 'voile' in s)
    print(sorted(set(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',b)).strip()[:40] for b in re.findall(r'<button.*?</button>',m,re.S))))
    print(re.findall(r'<input[^>]*type="checkbox"',m)[:3], 'ajout' in m)
    print(re.findall(r'<li class="ni on|<button class="ni on".*?nl">(.*?)<',s,re.S))
