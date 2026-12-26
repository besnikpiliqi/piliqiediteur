import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
import json,os,re
from btns import reg,EC
bad=0
for n,v in reg.items():
    p=EC+v['dossier']+'/'+n+'.html'; s=open(p,encoding='utf-8').read()
    a=re.search(r'<aside class="annotation"[^>]*>(.*?)</aside>',s,re.S)
    if not a: print('pas de bande',n);bad+=1;continue
    first=re.search(r'<li>(.*?)</li>',a.group(1),re.S).group(1)
    if 'Nouvel écran' not in first: print('1ère ligne',n,first[:60]);bad+=1
    body=s.replace(a.group(0),'')
    j=body.rfind('</style>'); body=body[j:]
    for m in ('data-etiquette','class="ajout','correction"','"ajout"',' ajout ','prévenu','magasin','Magasin'):
        if m in body: print('marque',n,m);bad+=1
    for sz in ('clair-1280','clair-390','sombre-1280','sombre-390'):
        im=EC+v['dossier']+'/'+n+'-'+sz+'.webp'
        if not os.path.exists(im) or os.path.getmtime(im)+2<os.path.getmtime(p): print('image',n,sz);bad+=1
# B pages
B=[('images-module-16','N16.7-plan-standard-du-cabinet'),('images-module-16','N16.7-modele-de-la-plaquette'),('images-module-16','N16.7-modele-de-la-plaquette-apres'),('images-module-16','N16.7-fenetre-ajouter-subdivision-plan-standard'),('images-module-16','N16.7-fenetre-ajouter-subdivision-plan-standard-apres'),('images-module-16','N16.7-fenetre-designer-compte-plan-standard'),('images-module-16','N16.7-fenetre-designer-compte-plan-standard-apres'),('images-module-16','R16.4-banque-tenue-par-mon-cabinet'),('images-module-17','R17.2-revision-cycles-et-visas'),('images-module-17','N17.1-cloture-etape-4-revision-visee'),('images-module-17','N17.6-lettre-de-mission-modele-et-rubriques')]
for d,n in B:
    p=EC+d+'/'+n+'.html'; s=open(p,encoding='utf-8').read()
    a=re.search(r'<aside class="annotation"[^>]*>(.*?)</aside>',s,re.S)
    if 'Corrigé le 20/12/2026' not in a.group(1): print('B sans ligne corrigé',n);bad+=1
    body=s.replace(a.group(0),''); body=body[body.rfind('</style>'):]
    for m in ('data-etiquette','class="ajout','correction"','"ajout"','prévenu','l. 28','l. 61','QW13-2'):
        if m in body: print('B marque',n,m);bad+=1
    for sz in ('clair-1280','clair-390','sombre-1280','sombre-390'):
        im=EC+d+'/'+n+'-'+sz+'.webp'
        if not os.path.exists(im) or os.path.getmtime(im)+2<os.path.getmtime(p): print('B image',n,sz);bad+=1
print('bad',bad)
