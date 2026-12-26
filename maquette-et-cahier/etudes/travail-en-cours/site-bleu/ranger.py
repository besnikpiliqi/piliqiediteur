"""Range les pages du site dans la maquette : python3 -I ranger.py (site/ vers en-cours/site-public et images-module-2b)."""
import os,re,glob,shutil
B='/tmp/claude-0/s/776445562285/scratchpad/';S=B+'site-bleu/site/';E=B+'maquette/maquette-et-cahier/en-cours/';SP=E+'site-public/';N=E+'images-module-2b/';V='/dev/shm/retires/site-public-avant/'
os.makedirs(V,exist_ok=True)
for f in glob.glob(S+'SP*.html'): shutil.copy(f,SP)
for d in ('images','polices'):
    for f in glob.glob(S+d+'/*'): shutil.copy(f,SP+d+'/')
shutil.copy(S+'favicon.svg',SP)
for f in glob.glob(S+'N*.html'):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'((?:href|src|srcset)="|url\("?)(polices/|images/|favicon\.svg|SP\d)',r'\1../site-public/\2',s)
    s=s.replace('"../images-module-2b/','"')
    n=os.path.basename(f); open(N+n,'w',encoding='utf-8').write(s)
    c=E+'images-module-1d/images-module-2b-'+n
    if os.path.exists(c): open(c,'w',encoding='utf-8').write(re.sub(r'(href=")(N\d|C1)',r'\1../images-module-2b/\2',s))
used=set()
for f in glob.glob(SP+'*.html')+glob.glob(N+'N9*.html')+glob.glob(N+'N1[0-2]*.html'):
    used|=set(re.findall(r'images/([\w.-]+\.(?:webp|png|svg|jpg))',open(f,encoding='utf-8').read()))
old=[f for f in os.listdir(SP+'images') if f not in used]
os.makedirs(V+'images',exist_ok=True)
for f in old: shutil.move(SP+'images/'+f,V+'images/'+f)
print('images gardées',len(os.listdir(SP+'images')),'sorties',len(old),'manquantes',[x for x in used if not os.path.exists(SP+'images/'+x)])
# liens
ko=set()
for f in glob.glob(SP+'SP*.html')+glob.glob(N+'N9*.html')+glob.glob(N+'N1[0-2]*.html')+glob.glob(E+'images-module-1d/images-module-2b-N*.html'):
    for u in re.findall(r'(?:href|src|srcset)="([^"#:]+?)(?:#[^"]*)?"',open(f,encoding='utf-8').read()):
        if not os.path.exists(os.path.normpath(os.path.dirname(f)+'/'+u.split(' ')[0].split('?')[0])): ko.add((os.path.basename(f),u))
print('liens cassés',len(ko),sorted(ko)[:12])
