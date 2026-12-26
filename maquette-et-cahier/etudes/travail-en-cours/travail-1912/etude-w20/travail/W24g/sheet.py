import sys
from PIL import Image
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
v=sys.argv[1]; items=sys.argv[2:]
ims=[]
for it in items:
    d,n=it.split('/')
    im=Image.open(EC+f'{d}/{n}-{v}.webp').convert('RGB'); w,h=im.size
    if '1280' in v:
        c=im.crop((730,int(h*0.47),w,h)).resize(((w-730)//2, (h-int(h*0.47))//2))
    else:
        c=im.crop((0,int(h*0.5),w,h)).resize((w//2,(h-int(h*0.5))//2))
    ims.append(c)
W=sum(i.width for i in ims)+10*(len(ims)-1); H=max(i.height for i in ims)
out=Image.new('RGB',(W,H),'white'); x=0
for i in ims: out.paste(i,(x,0)); x+=i.width+10
out.save('s.png'); print(out.size)
