"""Aperçu en un seul fichier : images et polices comprises, liens vers les autres pages sans effet. python3 -I apercu.py PAGE SORTIE"""
import re,sys,base64,os
p,o=sys.argv[1:]; d=os.path.dirname(os.path.abspath(p)); s=open(p,encoding='utf-8').read(); T={'webp':'image/webp','woff2':'font/woff2','svg':'image/svg+xml'}
def u(f): return f"data:{T[f.rsplit('.',1)[1]]};base64,"+base64.b64encode(open(os.path.join(d,f),'rb').read()).decode()
s=re.sub(r'<link rel="preload"[^>]*>\n?','',s); s=s.replace(' loading="lazy"','')
s=re.sub(r'(src|srcset|href)="((?:images|polices)/[^"]+|favicon.svg)"',lambda m:f'{m[1]}="{u(m[2])}"',s); s=re.sub(r'url\("(polices/[^"]+)"\)',lambda m:f'url("{u(m[1])}")',s)
s=re.sub(r'(<a\b[^>]*?) href="(?!#|data:)[^"]*"',r'\1',s); s=s.replace('</style>','a{cursor:pointer}\n</style>',1)
open(o,'w',encoding='utf-8').write(s); print(len(s)//1024,'Ko')
