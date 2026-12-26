import re,sys,html
def txt(p, deb='<main', fin='</main>'):
    h=open(p,encoding='utf-8').read()
    a=h.find(deb); b=h.find(fin,a)
    s=h[a:b]
    s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'<(button|a)\b[^>]*?(data-[a-z]+="[^"]*")?[^>]*>',lambda m:'[',s)
    s=re.sub(r'</(button|a)>',']',s)
    s=re.sub(r'</(tr|li|p|h\d|div|section|tbody|thead|ul)>','\n',s)
    s=re.sub(r'</t[dh]>',' | ',s)
    s=re.sub(r'<[^>]+>','',s)
    s=html.unescape(s)
    s=re.sub(r'[ \t]+',' ',s)
    s=re.sub(r'\n\s*\n+','\n',s)
    return s
if __name__=='__main__':
    print(txt(sys.argv[1]))
