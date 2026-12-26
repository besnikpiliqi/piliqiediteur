import json
from PIL import Image, ImageDraw
T='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/travail-W29d/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W29d.json'))
es=[e for e in d['pages_a_corriger'] if e['sorte']!='index']
def planche(items, suffixe, larg, hmax, cols, nom):
    ims=[]
    for e in items:
        im=Image.open(EC+e['chemin'][:-5]+suffixe).convert('RGB')
        r=larg/im.width; im=im.resize((larg,int(im.height*r)))
        im=im.crop((0,0,larg,min(im.height,hmax)))
        ims.append((e['id'],im))
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    H=sum(max(i.height for _,i in r)+26 for r in rows)
    out=Image.new('RGB',(cols*(larg+10),H),(255,0,255))
    y=0
    dr=ImageDraw.Draw(out)
    for r in rows:
        x=0
        for n,i in r:
            dr.rectangle([x,y,x+larg,y+22],fill=(0,0,0)); dr.text((x+6,y+6),n,fill=(255,255,255))
            out.paste(i,(x,y+24)); x+=larg+10
        y+=max(i.height for _,i in r)+26
    out.save(T+nom)
for k in range(0,len(es),8):
    planche(es[k:k+8],'-clair-1280.webp',760,800,2,'clair-%d.png'%(k//8+1))
    planche(es[k:k+8],'-sombre-390.webp',390,1500,4,'sombre-%d.png'%(k//8+1))
