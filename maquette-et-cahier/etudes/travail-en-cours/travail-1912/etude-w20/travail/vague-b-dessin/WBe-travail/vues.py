import json, sys
from PIL import Image
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
tops=json.load(open('tops.json'))
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/WBe.json'))
pages=[e['chemin'] for e in d['pages_a_corriger'] if e['sorte']!='index']
def img(c,var,w,maxh):
    im=Image.open(EC+c[:-5]+'-'+var+'.webp').convert('RGB')
    css=1280 if var.endswith('1280') else 390
    k=im.size[0]/css
    y=int(tops[c][str(css)]*k)
    if y<im.size[1]-10: im=im.crop((0,y,im.size[0],im.size[1]))
    im=im.resize((w,int(im.size[1]*w/im.size[0])))
    return im.crop((0,0,w,min(im.size[1],maxh)))
def sheet(ids,var,w,maxh,name,per):
    for k in range(0,len(ids),per):
        ims=[img(pages[i],var,w,maxh) for i in ids[k:k+per]]
        H=max(i.size[1] for i in ims)
        s=Image.new('RGB',(w*len(ims)+10*(len(ims)-1),H),(255,0,255))
        for n,i in enumerate(ims): s.paste(i,(n*(w+10),0))
        s.save('vues/%s-%d.png'%(name,k//per)); print(name,k//per,s.size,[pages[i].split('/')[-1][:30] for i in ids[k:k+per]])
# C1..C19 : index 0..18
sheet([0,1,2,3,4,5],'clair-1280',640,1100,'a',3)
sheet([6,7,8,15],'clair-1280',640,1100,'b',2)
sheet([9,10,11,12,13,14],'clair-1280',640,1400,'c',3)
sheet([16,17,18],'clair-1280',640,1400,'d',3)
sheet([0,1,2,3,4,5,6,7,8,15],'sombre-390',300,1500,'e',5)
sheet([9,10,11,12,13,14,16,17,18],'sombre-390',300,2200,'f',5)
