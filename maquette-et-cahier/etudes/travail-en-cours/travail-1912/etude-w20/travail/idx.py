import os,re,json,sys,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def info(path):
    s=open(path,encoding='utf8',errors='ignore').read()
    t=re.search(r'<title>(.*?)</title>',s,re.S)
    t=html.unescape(t.group(1)).strip() if t else ''
    h1=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S)
    h1=re.sub(r'<[^>]+>','',html.unescape(h1.group(1))).strip() if h1 else ''
    return t,h1,s
if __name__=='__main__':
    pat=re.compile(sys.argv[1])
    for d in sorted(os.listdir(EC)):
        if not d.startswith('images-module'):continue
        for f in sorted(os.listdir(EC+d)):
            if f.endswith('.html') and pat.search(f):
                t,h1,s=info(EC+d+'/'+f)
                print(d.replace('images-module-',''),f[:-5],'|',h1[:80])
