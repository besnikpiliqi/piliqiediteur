import json,sys,os
from PIL import Image, ImageDraw
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/W29i-planches/'
os.makedirs(OUT,exist_ok=True)
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W29i.json'))
pages=[e for e in d['pages_a_corriger'] if e['page']!='index']
def img(e,v,w,hmax):
    p=EC+e['chemin'][:-5]+'-'+v+'.webp'
    im=Image.open(p).convert('RGB')
    r=w/im.width
    im=im.resize((w,int(im.height*r)),Image.LANCZOS)
    if im.height>hmax: im=im.crop((0,0,w,hmax))
    return im
def planche(nom,ids,v,w,cols,hmax):
    ims=[(e['id'],img(e,v,w,hmax)) for e in pages if e['id'] in ids]
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    H=sum(max(i.height for _,i in r)+24 for r in rows)
    can=Image.new('RGB',(cols*(w+10),H),(255,0,255))
    y=0
    dr=ImageDraw.Draw(can)
    for r in rows:
        x=0
        for n,i in r:
            dr.rectangle([x,y,x+w,y+22],fill=(0,0,0)); dr.text((x+4,y+5),n,fill=(255,255,255))
            can.paste(i,(x,y+22)); x+=w+10
        y+=max(i.height for _,i in r)+24
    can.save(OUT+nom+'.png'); print(OUT+nom+'.png',can.size)
a=sys.argv
planche(a[1],a[2].split(','),a[3],int(a[4]),int(a[5]),int(a[6]))
