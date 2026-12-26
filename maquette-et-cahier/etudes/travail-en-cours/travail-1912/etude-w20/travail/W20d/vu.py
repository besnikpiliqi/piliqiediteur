import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def court(s):
    s=re.sub(r'(data:[^"\')]{40})[^"\')]*',r'\1…',s)
    s=re.sub(r'<svg[^>]*>.*?</svg>','<svg/>',s,flags=re.S)
    return s
def main(path):
    s=open(EC+path,encoding='utf-8').read()
    return s
if __name__=='__main__':
    path=sys.argv[1]; what=sys.argv[2] if len(sys.argv)>2 else 'main'
    s=main(path)
    if what=='main':
        i=s.index('<main'); out=s[i:]
    elif what=='ann':
        out=re.search(r'<aside[^>]*class="annotation".*?</aside>',s,re.S).group(0)
        out=re.sub(r'<[^>]+>','',out.replace('</li>','\n'))
    elif what=='head':
        i=s.index('</head>'); out=s[:0]
    elif what=='side':
        i=s.index('<header class="top">'); j=s.index('<main'); out=s[i:j]
    else:
        out=s
    out=court(out)
    a=int(sys.argv[3]) if len(sys.argv)>3 else 0
    b=int(sys.argv[4]) if len(sys.argv)>4 else 12000
    print(out[a:a+b])
