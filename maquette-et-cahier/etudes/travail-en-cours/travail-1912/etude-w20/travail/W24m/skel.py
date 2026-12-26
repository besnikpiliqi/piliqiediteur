import sys,re
from bs4 import BeautifulSoup
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
b=s.index('<body')
body=s[b:]
body=re.sub(r'<style\b.*?</style>','<style/>',body,flags=re.S)
body=re.sub(r'<script\b.*?</script>','<script/>',body,flags=re.S)
soup=BeautifulSoup(body,'html.parser')
def walk(el,d,maxd):
    for c in el.children:
        if getattr(c,'name',None):
            if c.name in ('svg','path'): continue
            cls=' '.join(c.get('class',[]))
            t=c.get_text(' ',strip=True)[:70]
            print('  '*d+f'<{c.name} class="{cls}" {("id="+c["id"]) if c.get("id") else ""}> {t}')
            if d<maxd: walk(c,d+1,maxd)
walk(soup.body,0,int(sys.argv[2]) if len(sys.argv)>2 else 3)
