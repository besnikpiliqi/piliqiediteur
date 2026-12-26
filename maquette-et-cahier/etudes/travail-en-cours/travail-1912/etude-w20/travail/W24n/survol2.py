import re,glob
from bs4 import BeautifulSoup
for f in sorted(glob.glob('avant/images-module-26/*.html')):
    s=open(f,encoding='utf-8').read()
    soup=BeautifulSoup(s,'html.parser')
    print('==',f.split('/')[-1])
    lis=soup.select('aside.annotation li')
    print(' L1:',lis[0].get_text()[:300])
    body=soup.body
    print(' body attrs',body.attrs)
    # enfants directs de #app, header, shell
    app=soup.select_one('#app')
    print(' app children:',[(c.name,c.get('class'),c.get('id')) for c in app.find_all(recursive=False)])
    # éléments hors #app
    print(' body children:',[(c.name,c.get('class'),c.get('id')) for c in body.find_all(recursive=False)])
    hd=soup.select_one('header.top')
    print(' header children:',[(c.name,c.get('class'),c.get('aria-label')) for c in hd.find_all(recursive=False)])
    main=soup.select_one('main')
    print(' main children:',[(c.name,c.get('class')) for c in main.find_all(recursive=False)])
    for l in lis:
        t=l.get_text()
        if re.search(r'sous le nom|tassé|établissements? ouverts?',t): print('  BANDE>',t[:240])
