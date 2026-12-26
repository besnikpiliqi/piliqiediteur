import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def load(p):
    return open(EC+p,encoding='utf-8').read()
def main(s):
    i=s.find('<main'); j=s.find('</main>')
    return s[i:j+7]
def txt(h):
    h=re.sub(r'<svg.*?</svg>','',h,flags=re.S)
    h=re.sub(r'</(p|div|li|tr|h\d|section|header|ul|table|thead)>','\n',h)
    h=re.sub(r'</(td|th)>',' | ',h)
    h=re.sub(r'<[^>]+>','',h)
    import html
    h=html.unescape(h)
    return re.sub(r'\n\s*\n+','\n',h)
if __name__=='__main__':
    s=load(sys.argv[1])
    m=main(s)
    if len(sys.argv)>2 and sys.argv[2]=='raw': print(m)
    else: print(txt(m))
    a=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    if len(sys.argv)>2 and sys.argv[2]=='band': print(txt(a.group(0)))
    t=re.search(r'<title>(.*?)</title>',s); print('TITLE',t.group(1))

def rawmin(h):
    h=re.sub(r'<svg.*?</svg>','<svg/>',h,flags=re.S)
    return h
