import sys
from PIL import Image
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d,n,v,y0,y1=sys.argv[1:6]
x0=int(sys.argv[6]) if len(sys.argv)>6 else 600
im=Image.open(EC+f'{d}/{n}-{v}.webp'); w,h=im.size
print(w,h)
im.crop((x0,int(y0),w,min(h,int(y1)))).save(f'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24g/c.png')
