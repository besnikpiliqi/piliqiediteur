import glob, sys, json
from PIL import Image, ImageDraw
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/'
def sheet(names, suf, w, cols, maxh, out):
    tiles=[]
    for n in names:
        im=Image.open(M+n+'-'+suf+'.webp').convert('RGB')
        r=w/im.width; im=im.resize((w,int(im.height*r)))
        im=im.crop((0,0,w,min(im.height,maxh)))
        c=Image.new('RGB',(w,im.height+16),(255,0,255)); c.paste(im,(0,16))
        ImageDraw.Draw(c).text((4,2),n.split('module-')[1][:70],fill=(0,0,0))
        tiles.append(c)
    rows=[tiles[i:i+cols] for i in range(0,len(tiles),cols)]
    H=sum(max(t.height for t in r)+6 for r in rows)
    S=Image.new('RGB',(cols*w+(cols-1)*6,H),(255,0,255)); y=0
    for r in rows:
        x=0
        for t in r: S.paste(t,(x,y)); x+=w+6
        y+=max(t.height for t in r)+6
    S.save(out)
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/WBi.json'))
ids=sorted({f.split('/')[-1][:-len('-clair-1280.webp')] for f in glob.glob(M+'images-module-24-[CW]*-clair-1280.webp') if any(k in f for k in ('C08','C10','C11','C12','C2','W30-alerte'))})
print(len(ids))
for i in range(0,16,4):
    sheet(ids[i:i+4],'clair-1280',800,2,900,'planches/c%d.png'%(i//4))
for i in range(0,16,8):
    sheet(ids[i:i+8],'sombre-390',360,8,1500,'planches/s%d.png'%(i//8))
