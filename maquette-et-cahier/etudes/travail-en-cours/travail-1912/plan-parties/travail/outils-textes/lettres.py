import re,glob,html,sys
from concurrent.futures import ProcessPoolExecutor
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
R1=re.compile(r'(?:<tr[^>]*><td[^>]*>[^<]</td></tr>){4,}'); R2=re.compile(r'(?:<(li|option|p|span|div|b|button|td|th)(?: [^>]*)?>[A-Za-zéèà ]</\1>\s*){6,}')
def un(f):
    t=open(f,encoding='utf-8',errors='ignore').read(); i=t.find('<body'); b=t[i:]; o=[]
    for r in (R1,R2):
        for m in r.finditer(b): o.append(re.sub(r'<[^>]+>','',m[0])[:90])
    return f[len(E):],o
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for f,o in ex.map(un,glob.glob(E+'images-module-*/*.html')+glob.glob(E+'site-public/*.html'),chunksize=40):
            if o: print(f,o)
