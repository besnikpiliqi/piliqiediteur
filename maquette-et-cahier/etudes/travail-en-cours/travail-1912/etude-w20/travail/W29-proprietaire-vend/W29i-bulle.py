import re,glob,html
a=b=0
for p in glob.glob('images-module-*/*.html'):
    if 'depart-' in p: continue
    s=open(p,encoding='utf-8').read()
    u=html.unescape(s).replace('\u2019',"'")
    if 'aucun mouvement d' in u and 'fermer' in u:
        if a<6: print('BULLE',p)
        a+=1
    m=re.search(r'<button[^>]*(disabled|aria-disabled)[^>]*>(?:(?!</button>).)*?Fermer ma caisse',s,re.S)
    if m:
        if b<6: print('GRISE',p,m.group(0)[-300:])
        b+=1
print(a,b)
