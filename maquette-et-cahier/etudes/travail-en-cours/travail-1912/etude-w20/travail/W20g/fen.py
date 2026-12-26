import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def fen(p):
    s=open(EC+p,encoding='utf-8').read()
    i=s.find('<div class="voile')
    b=s[i:]
    b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
    return b
def annot(p):
    s=open(EC+p,encoding='utf-8').read()
    m=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    return re.sub(r'<svg.*?</svg>','',m.group(0),flags=re.S)
if __name__=='__main__':
    for p in sys.argv[1:]:
        print('#####',p); print(fen(p)); 
