import sys,re,html
from html.parser import HTMLParser
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('style','script','svg'): s.skip+=1
        if t in('p','div','li','tr','h1','h2','h3','aside','main','table','ul','header','nav','section'): s.out.append('\n')
        if t in('td','th','span','a','button','b'): s.out.append(' ')
    def handle_endtag(s,t):
        if t in('style','script','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
for f in sys.argv[1:]:
    p=T(); p.feed(open(f,encoding='utf-8').read())
    txt=re.sub(r'[ \t]+',' ',''.join(p.out)); txt=re.sub(r'\s*\n\s*','\n',txt)
    print('=====',f); print(txt.strip())
