import re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
from lib import *
def missing(s):
    css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
    i,j=main_span(s)
    cls=set()
    for m in re.finditer(r'class="([^"]*)"',s[i:j]): cls.update(m.group(1).split())
    return sorted(c for c in cls if ('.'+c) not in css)
if __name__=='__main__':
    for n in sys.argv[1:]:
        s=open(EC+'images-module-11/'+n+'.html',encoding='utf-8').read()
        print(n,missing(s))
