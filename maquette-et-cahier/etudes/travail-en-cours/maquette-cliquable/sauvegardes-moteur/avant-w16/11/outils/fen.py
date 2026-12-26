import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
src=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sources.json')))
for n in sys.argv[2:]:
    v=src[n]; f=v if isinstance(v,str) else v[1]
    s=BeautifulSoup(open(f).read(),'html.parser')
    d=s.select('[role=dialog]')
    print('==',n, 'DIALOG:' if d else 'no dialog')
    for x in d: print(' '.join(x.get_text(' ',strip=True).split())[:int(sys.argv[1])])
