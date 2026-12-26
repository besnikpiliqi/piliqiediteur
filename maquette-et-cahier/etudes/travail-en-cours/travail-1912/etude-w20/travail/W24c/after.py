import re,sys,html as H
sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24c")
from txt import txt
def after(s):
    i=s.index('<p class="roles-ici13">'); j=s.index('</p>',i)+4
    return j
if __name__=='__main__':
    f=sys.argv[1]; s=open(f,encoding='utf-8').read()
    j=after(s)
    print(s[s.index('<p class="roles-ici13">'):j])
    print('=====')
    print(txt(s[j:]))
