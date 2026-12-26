import json, sys
from PIL import Image
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/WBc.json'))
pages=[e['chemin'] for e in d['pages_a_corriger']]+['images-module-24/'+n+'.html' for n in ('N24.6-facture-des-commissions','N24.6-facture-complementaire-des-commissions','N24.6-avoir-d-une-commission-remboursee')]
variant, width, per, tag = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
for k in range(0,len(pages),per):
    ims=[]
    for c in pages[k:k+per]:
        im=Image.open(EC+c[:-5]+'-'+variant+'.webp').convert('RGB')
        im=im.resize((width, int(im.size[1]*width/im.size[0])))
        ims.append(im)
    H=max(i.size[1] for i in ims)
    sheet=Image.new('RGB',(width*len(ims)+12*(len(ims)-1),H),(255,0,255))
    for n,i in enumerate(ims): sheet.paste(i,(n*(width+12),0))
    sheet.save('vues/%s-%02d.png'%(tag,k//per))
    print('%s-%02d'%(tag,k//per), sheet.size, [c.split('/')[-1][:40] for c in pages[k:k+per]])
