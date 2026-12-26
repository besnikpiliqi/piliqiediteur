import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def vue(p, a=None, b=None, nsvg=True):
    s=open(EC+p+'.html',encoding='utf-8').read()
    j=s.rfind('</style>')
    t=s[j:]
    if nsvg:
        t=re.sub(r'<svg.*?</svg>','<svg/>',t,flags=re.S)
    t=t.replace('><','>\n<')
    return t
if __name__=='__main__':
    t=vue(sys.argv[1])
    print(t)
