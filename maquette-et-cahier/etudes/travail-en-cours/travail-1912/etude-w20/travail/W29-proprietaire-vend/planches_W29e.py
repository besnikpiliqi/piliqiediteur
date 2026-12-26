from PIL import Image, ImageDraw
import os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/planches-W29e/'
os.makedirs(OUT,exist_ok=True)
d='images-module-1d/images-remises-p1-p2-'; r='images-remises-p1-p2/'; c='images-module-2c/'
noms=['PR1-postes-reconnus-bulle','PR1-postes-reconnus-vide','PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']
pages=[d+n for n in noms]+[r+n for n in noms]+[r+'PR1-postes-reconnus-proprietaire']+[c+n for n in ['PR1-postes-reconnus-bulle','PR1-postes-reconnus-proprietaire','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']]
assert len(pages)==19
def vig(p,v,w):
    im=Image.open(EC+p+'-'+v+'.webp').convert('RGB')
    im=im.resize((w,round(im.height*w/im.width)))
    return im
lot=4
for k in range(0,len(pages),lot):
    cellules=[]
    for i,p in enumerate(pages[k:k+lot]):
        a=vig(p,'clair-1280',900); b=vig(p,'sombre-390',300)
        h=max(a.height,min(b.height,a.height+250))
        cell=Image.new('RGB',(1210,h+24),(255,0,255))
        ImageDraw.Draw(cell).text((6,6),'C%d %s'%(k+i+1,p),fill=(255,255,255))
        cell.paste(a,(0,24)); cell.paste(b.crop((0,0,300,min(b.height,h))),(910,24))
        cellules.append(cell)
    H=sum(c.height+8 for c in cellules)
    f=Image.new('RGB',(1210,H),(255,0,255)); y=0
    for c_ in cellules: f.paste(c_,(0,y)); y+=c_.height+8
    f.save(OUT+'planche-%d.png'%(k//lot+1))
    print(k//lot+1,f.size,[vig(p,'sombre-390',390).height for p in pages[k:k+lot]])
