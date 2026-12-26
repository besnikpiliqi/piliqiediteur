# planche de vignettes : python3 -I planche.py sortie.png largeur hauteur_max page1 page2 ... (chemins sous EC, sans -clair-1280.webp)
import sys
from PIL import Image, ImageDraw
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
out=sys.argv[1]; W=int(sys.argv[2]); maxh=int(sys.argv[3]); pages=sys.argv[4:]
tiles=[]
for p in pages:
    f=EC+p.replace('.html','')+'-clair-1280.webp' if not p.endswith('.png') else p
    try: im=Image.open(f).convert('RGB')
    except Exception as e: print('absent',f); continue
    r=W/im.width; im=im.resize((W,int(im.height*r)))
    if im.height>maxh: im=im.crop((0,0,W,maxh))
    tiles.append((p,im))
H=max(t[1].height for t in tiles)+16
c=Image.new('RGB',(len(tiles)*(W+6),H),'white'); d=ImageDraw.Draw(c)
for i,(p,im) in enumerate(tiles):
    c.paste(im,(i*(W+6),16)); d.text((i*(W+6)+2,2),p.split('/')[-1][:int(W/6)],fill='red')
c.save(out); print(c.size)
