import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(p):
    return open(EC+p,encoding='utf-8').read()
def court(s):
    s=re.sub(r'data:[a-z/+\-0-9]+;base64,[A-Za-z0-9+/=]+','data:…',s)
    return s
if __name__=='__main__':
    s=court(lire(sys.argv[1]))
    mode=sys.argv[2] if len(sys.argv)>2 else 'body'
    if mode=='body':
        i=s.find('<body'); print(s[i:])
    elif mode=='head':
        i=s.find('<body'); print(s[:i])
    elif mode=='all': print(s)
