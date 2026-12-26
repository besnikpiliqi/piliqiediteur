"""python3 -I planche.py VUE LARGEUR SORTIE PAGE... : met côte à côte les vues de plusieurs pages, coupées en colonnes"""
import sys
from PIL import Image
D='/tmp/claude-0/s/776445562285/scratchpad/site-bleu/coup/'; k,w,o=sys.argv[1],int(sys.argv[2]),sys.argv[3]; H=1900; C=[]
for n in sys.argv[4:]:
    a=Image.open(f'{D}{n}-{k}.png').convert('RGB'); a=a.resize((w,round(a.size[1]*w/a.size[0])),Image.LANCZOS)
    C+=[a.crop((0,y,w,min(a.size[1],y+H))) for y in range(0,a.size[1],H)]
im=Image.new('RGB',(len(C)*(w+10),max(c.size[1] for c in C)),'#888')
for i,c in enumerate(C): im.paste(c,(i*(w+10),0))
im.save(D+o,quality=80); print(o,im.size)
