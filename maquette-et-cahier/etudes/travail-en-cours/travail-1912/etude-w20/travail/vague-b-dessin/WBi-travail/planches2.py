import glob, sys
from PIL import Image, ImageDraw
exec(open('planches.py').read().split("d=json.load")[0])
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
M=''
rel=[l.strip() for l in open('corr.txt') if l.strip()]
rel=[r for r in rel if not r.endswith('index.html') and 'index' not in r.split('/')[-1].lower()]
names=[E+r[:-5] for r in rel]
print(len(names))
for r in names: assert glob.glob(r+'-clair-1280.webp'), r
def sheet2(ns, suf, w, cols, maxh, out):
    tiles=[]
    for n in ns:
        im=Image.open(n+'-'+suf+'.webp').convert('RGB')
        r=w/im.width; im=im.resize((w,int(im.height*r))); im=im.crop((0,0,w,min(im.height,maxh)))
        c=Image.new('RGB',(w,im.height+16),(255,0,255)); c.paste(im,(0,16))
        ImageDraw.Draw(c).text((4,2),n.split('/')[-1].split('module-')[-1][:60],fill=(0,0,0)); tiles.append(c)
    rows=[tiles[i:i+cols] for i in range(0,len(tiles),cols)]
    S=Image.new('RGB',(cols*w+(cols-1)*6,sum(max(t.height for t in r)+6 for r in rows)),(255,0,255)); y=0
    for r in rows:
        x=0
        for t in r: S.paste(t,(x,y)); x+=w+6
        y+=max(t.height for t in r)+6
    S.save(out)
sheet2(names[:8],'clair-1280',640,4,800,'planches/k0.png')
sheet2(names[8:],'clair-1280',640,4,800,'planches/k1.png')
sheet2(names[:8],'sombre-390',360,8,1400,'planches/l0.png')
sheet2(names[8:],'sombre-390',360,8,1400,'planches/l1.png')
sheet(['images-module-24-C27-charge-en-attente-de-sa-piece','images-module-24-C11-societe-au-forfait-seul'],'sombre-390',360,2,1600,'planches/g.png') if False else None
