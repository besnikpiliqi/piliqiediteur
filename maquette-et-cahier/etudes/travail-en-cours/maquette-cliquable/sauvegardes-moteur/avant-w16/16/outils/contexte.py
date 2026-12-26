import sys,os,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *
from bs4 import BeautifulSoup
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(page):
    a=B+'images-module-1d/images-module-16-%s.html'%page
    return a if os.path.exists(a) else B+'images-module-16/%s.html'%page
def charge(page):
    s=open(src(page),encoding='utf-8').read()
    soup=BeautifulSoup(s,'lxml' if False else 'html.parser')
    return soup, extraire(soup)
def ctx(el, n=260):
    cur=el
    for _ in range(6):
        cur=cur.parent
        if cur is None: break
        if cur.name in ('tr','li','article') or (cur.name in('div','section') and len(norm(cur.get_text(' ')))>len(norm(el.get_text(' ')))+25):
            return norm(cur.get_text(' '))[:n]
    return ''
if __name__=='__main__':
    page=sys.argv[1]; idx=[int(x) for x in sys.argv[2:]]
    soup,els=charge(page)
    for d in els:
        if not idx or d['index'] in idx:
            print(d['index'],d['zone'],d['balise'],repr(d['libelle'][:50]),'|',ctx(d['el']))
