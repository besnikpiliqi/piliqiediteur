from PIL import Image, ImageDraw
P='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def v(path,w,h=None,y0=0):
    im=Image.open(path).convert('RGB'); im=im.resize((w,round(im.height*w/im.width)))
    return im.crop((0,y0,w,y0+h)) if h else im
# fenetres 1d
f=Image.new('RGB',(970,3*560),(255,0,255))
for i,n in enumerate(['PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer']):
    b=EC+'images-module-1d/images-remises-p1-p2-'+n
    f.paste(v(b+'-clair-1280.webp',640,550),(0,i*560)); f.paste(v(b+'-sombre-390.webp',320,550,380),(650,i*560))
f.save(P+'avant-2c-W29e/fenetres1d.png')
# 2c avant / apres
rows=[]
for n in ['PR1-postes-reconnus-bulle','PR1-postes-reconnus-proprietaire']:
    for src in [P+'avant-2c-W29e/'+n, EC+'images-module-2c/'+n]:
        a=v(src+'-clair-1280.webp',800); s=v(src+'-sombre-390.webp',320)
        ya=next(y for y in range(a.height) if 1) 
        rows.append((a,s,src))
H=sum(max(a.height,600)+20 for a,s,_ in rows)
g=Image.new('RGB',(1130,H),(255,0,255)); y=0
for a,s,src in rows:
    h=max(a.height,600)
    g.paste(a,(0,y)); g.paste(s.crop((0,0,320,min(s.height,h))),(810,y)); y+=h+20
g.save(P+'avant-2c-W29e/avant-apres.png'); print(g.size)
