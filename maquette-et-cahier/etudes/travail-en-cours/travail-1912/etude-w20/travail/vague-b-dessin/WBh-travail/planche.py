import sys
from PIL import Image, ImageDraw
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-25/'
P='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/WBh-travail/planches/'
def app(nom, v):
    """Image sans la bande d'annotation : coupe sous le dernier trait bleu plein de la bande."""
    im=Image.open(EC+nom+'-'+v+'.webp').convert('RGB')
    w,h=im.size; x=5
    px=im.load(); haut=0
    for y in range(0,min(h,9000)):
        r,g,b=px[x,y]
        if b>180 and r<120 and b-r>100: haut=y
    return im.crop((0,haut+1,w,h))
def planche(sortie, noms, v, larg):
    ims=[]
    for n in noms:
        im=app(n,v); r=larg/im.width
        ims.append(im.resize((larg,int(im.height*r))))
    H=max(i.height for i in ims)+24
    S=Image.new('RGB',(larg*len(ims)+12*(len(ims)-1),H),(255,0,255))
    d=ImageDraw.Draw(S); x=0
    for n,i in zip(noms,ims):
        S.paste(i,(x,24)); d.rectangle([x,0,x+larg,23],fill=(0,0,0)); d.text((x+4,6),n[:60],fill=(255,255,255)); x+=larg+12
    S.save(P+sortie+'.png'); print(P+sortie+'.png',S.size)
planche(sys.argv[1], sys.argv[4:], sys.argv[2], int(sys.argv[3]))
