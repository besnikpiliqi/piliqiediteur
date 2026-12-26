import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; maxh=int(sys.argv[2]); imgs=sys.argv[3:]
W=600; tiles=[]
for p in imgs:
    im=Image.open(p).convert('RGB'); r=W/im.width; im=im.resize((W,int(im.height*r))); 
    if im.height>maxh: im=im.crop((0,0,W,maxh))
    tiles.append((p,im))
H=max(t[1].height for t in tiles)+22
c=Image.new('RGB',(len(tiles)*(W+8),H),'white'); d=ImageDraw.Draw(c)
for i,(p,im) in enumerate(tiles):
    c.paste(im,(i*(W+8),22)); d.text((i*(W+8)+4,5),p.split('/')[-1][:80],fill='red')
c.save(out)
