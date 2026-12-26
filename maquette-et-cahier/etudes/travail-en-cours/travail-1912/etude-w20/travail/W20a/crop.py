import sys
from PIL import Image
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
# crop.py dossier nom variante y0 y1 -> /tmp/.../c.png
d,n,v,y0,y1=sys.argv[1:6]
im=Image.open(EC+d+'/'+n+'-'+v+'.webp').convert('RGB')
w,h=im.size
im=im.crop((0,int(y0),w,min(h,int(y1))))
im.thumbnail((1300,2400))
im.save('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a/c.png'); print(w,h,im.size)
