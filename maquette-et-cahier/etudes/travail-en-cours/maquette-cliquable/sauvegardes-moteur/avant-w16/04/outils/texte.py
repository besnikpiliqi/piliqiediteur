import sys,re,os,html
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(p):
    f=B+'images-module-1d/images-module-04-'+p+'.html'
    if os.path.exists(f): return f
    return B+'images-module-04/'+p+'.html'
def txt(p):
    s=open(src(p),encoding='utf-8').read()
    s=re.sub(r'<style.*?</style>|<script.*?</script>','',s,flags=re.S)
    s=re.sub(r'<(br|/div|/p|/li|/tr|/h\d|/button|/a|/td|/th)[^>]*>','\n',s)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s)
    return re.sub(r'[ \t]+',' ',re.sub(r'\n\s*\n+','\n',s))
if __name__=='__main__':
    for p in sys.argv[1:]: print('=====',p); print(txt(p))
