import re,html,sys,os
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def source(n):
    f=B+'images-module-1d/images-module-06-%s.html'%n
    if os.path.exists(f): return f
    return B+'images-module-06/%s.html'%n
def texte(n):
    s=open(source(n),encoding='utf8').read()
    s=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',s,flags=re.S)
    m=re.search(r'<main.*?</main>',s,flags=re.S)
    if m: s=m.group(0)
    t=re.sub(r'<[^>]+>','|',s); t=html.unescape(t); t=re.sub(r'(\|\s*)+','|',t)
    return t
if __name__=='__main__':
    for n in sys.argv[1:]:
        print('=====',n); print(texte(n)[:int(os.environ.get('N','1800'))])
