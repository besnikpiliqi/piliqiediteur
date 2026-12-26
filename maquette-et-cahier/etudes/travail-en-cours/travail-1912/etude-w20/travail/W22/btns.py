import sys,re,json,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
reg=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22/registre.json'))
def btns(dos,n):
    s=open(EC+dos+'/'+n+'.html',encoding='utf-8').read()
    j=s.rfind('</style>'); t=s[j:]
    a=t.index('<div id="app">'); t=t[a:]
    # retire le chrome : header et nav side
    t=re.sub(r'<header class="top">.*?</header>','',t,flags=re.S)
    t=re.sub(r'<nav class="side".*?</nav>','',t,flags=re.S)
    t=re.sub(r'<svg.*?</svg>','',t,flags=re.S)
    out=[]
    for m in re.finditer(r'<(a|button)\b([^>]*)>(.*?)</\1>',t,re.S):
        txt=re.sub(r'<[^>]+>','',m.group(3)); txt=html.unescape(txt).strip()
        cl=re.search(r'class="([^"]*)"',m.group(2))
        if txt and ('bouton' in (cl.group(1) if cl else '') or 'filtre' in (cl.group(1) if cl else '') or 'tab' in (cl.group(1) if cl else '')): out.append(txt)
    return out
if __name__=='__main__':
    for n,v in reg.items():
        b=btns(v['dossier'],n)
        seen=[]; [seen.append(x) for x in b if x not in seen]
        print(n,'|',' ¦ '.join(seen))
