import os
from PIL import Image
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
LI='le tableau des dossiers du propriétaire s’appelle « Vos clients »'
pb=[]
pages=[l.strip() for l in open(R+'etude-w20/travail/W24r/pages.txt') if l.strip()]
hautes=set(l.strip() for l in open(R+'etude-w20/travail/W24r/pages-hautes.txt') if l.strip())
for p in pages:
    s=open(EC+p,encoding='utf-8').read()
    if s.count('</svg>Vos clients</h2>')!=1: pb.append(p+' : titre « Vos clients »')
    if '</svg>Vos dossiers</h2>' in s: pb.append(p+' : « Vos dossiers » reste')
    lig=[x for x in (LI, '· disposition et titre « Vos clients » de l’écran du modèle repris,', '· le fond suit l’écran du modèle, titre « Vos clients » compris,') if s.count(x)==1]
    if len(lig)!=1: pb.append(p+' : ligne de bande'); continue
    if (p in hautes) != (lig[0]!=LI): pb.append(p+' : ligne de bande de la mauvaise sorte')
    if s.index(lig[0])<s.index('<aside') or s.index(lig[0])>s.index('</aside>'): pb.append(p+' : ligne hors de la bande')
    if not s.rstrip().endswith('</html>'): pb.append(p+' : fin')
    m=os.path.getmtime(EC+p)
    for v in ['clair-1280','sombre-1280','clair-390','sombre-390']:
        im=EC+p[:-5]+'-'+v+'.webp'
        if not os.path.exists(im): pb.append(p+' : image absente '+v); continue
        if os.path.getmtime(im)<m: pb.append(p+' : image plus ancienne '+v)
        try: Image.open(im).load()
        except Exception as e: pb.append(p+' : image illisible '+v)
for x in pb: print(x)
print(len(pb),'problème' if len(pb)<2 else 'problèmes')
