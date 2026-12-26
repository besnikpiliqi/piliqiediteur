import sys
from PIL import Image, ImageDraw
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def app(f):
    im=Image.open(f).convert('RGB')
    w,h=im.size
    fond=im.getpixel((3,3))
    y=3
    while y<h-1 and sum(abs(a-b) for a,b in zip(im.getpixel((3,y)),fond))<6: y+=1
    return im.crop((0,y,w,h))
def planche(noms, variante, cols, larg, haut, sortie):
    vign=[]
    for n in noms:
        im=app(EC+n+'-'+variante+'.webp')
        r=larg/im.width
        im=im.resize((larg,int(im.height*r)))
        im=im.crop((0,0,larg,min(haut,im.height)))
        v=Image.new('RGB',(larg,haut+22),(255,0,255))
        ImageDraw.Draw(v).text((4,5),n.split('/')[-1][-60:],fill=(255,255,255))
        v.paste(im,(0,22)); vign.append(v)
    rows=(len(vign)+cols-1)//cols
    out=Image.new('RGB',(cols*(larg+8),rows*(haut+30)),(255,0,255))
    for i,v in enumerate(vign): out.paste(v,((i%cols)*(larg+8),(i//cols)*(haut+30)))
    out.save(sortie)
    print(out.size)
P='images-module-1d/images-module-23-N23'
a=[P+x for x in ('.1-compte-a-reconnecter','.1-compte-branche','.1-compte-coupe-d-office','.1-compte-coupe','.1-compte-en-attente-de-verification','.1-compte-en-erreur','.1-compte-non-branche','.1-compte-poste-reconnu','.1-compte-societe-suspendue')]
b=[P+x for x in ('.1-versements','.2-notifications-vide','.2-notifications','.6-fenetre-brancher-le-compte','.6-fenetre-brancher-titulaire-refuse','.6-fenetre-changer-le-secret','.6-fenetre-couper-le-compte','.6-fenetre-double-authentification')]
c=['images-module-23/N23.1-compte-debranche','images-module-23/N23.1-compte-vue-du-responsable','images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe','images-module-23/N23.1-compte-branche-cayenne','images-module-23/N23.1-compte-branche-sans-commission','images-module-23/N23.6-fenetre-brancher-case-cochee']
for k,l in (('a',a),('b',b),('c',c)):
    planche(l,'clair-1280',3,640,620,k+'-clair.png')
    planche(l,'sombre-390',len(l) if k=='c' else 5,390,1100,k+'-sombre.png')
