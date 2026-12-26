import re,glob,sys
from bs4 import BeautifulSoup
for f in sorted(glob.glob('avant/images-module-26/*.html')):
    s=open(f,encoding='utf-8').read()
    soup=BeautifulSoup(s,'html.parser')
    print('==',f.split('/')[-1],len(s))
    print(' title:',soup.title.string)
    who=soup.select_one('.who')
    print(' who:',who.get_text(' ',strip=True) if who else None)
    h2=[h.get_text(' ',strip=True) for h in soup.select('main h2')]
    print(' h2:',h2)
    print(' rows:',len(soup.select('.tab13__ligne')), 'cols:',[c.get_text(strip=True) for c in soup.select('.tab13__tete [role=columnheader]')])
    print(' ajout:',len(re.findall(r'class="ajout',s)),' dashed:',len(re.findall('dashed',s)),' etiquette:',len(re.findall('data-etiquette',s)))
    print(' ol verif:', 'verif-parcours' in s, ' etapes-repliees:', 'etapes-repliees' in s)
    print(' bande li:',len(soup.select('aside.annotation li')))
    print(' voile/dialog/menu:', [(e.name,e.get('class'),e.get('role')) for e in soup.select('[role=dialog],[role=menu],.voile,.menu-compte,.cloche,.notif') ][:6])
