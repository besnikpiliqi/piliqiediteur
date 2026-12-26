from PIL import Image, ImageDraw
import sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
J='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/W29f-travail/'
def planche(nom, pages, hmax):
    tuiles=[]
    for p in pages:
        a=Image.open(EC+p+'-clair-1280.webp').convert('RGB'); b=Image.open(EC+p+'-sombre-390.webp').convert('RGB')
        a=a.resize((1000,round(a.height*1000/a.width))); b=b.resize((390,round(b.height*390/b.width)))
        h=min(max(a.height,b.height),hmax)
        t=Image.new('RGB',(1410,h+30),(255,0,255))
        t.paste(a.crop((0,0,1000,min(a.height,h))),(0,30)); t.paste(b.crop((0,0,390,min(b.height,h))),(1020,30))
        ImageDraw.Draw(t).text((5,8),p+f'  hauteurs {a.height} / {b.height}',fill=(0,0,0))
        tuiles.append(t)
    S=Image.new('RGB',(1410,sum(t.height+15 for t in tuiles)),(255,0,255)); y=0
    for t in tuiles: S.paste(t,(0,y)); y+=t.height+15
    S.save(J+nom+'.png'); print(nom,S.size)
m='images-module-1d/'
planche('p1',['images-module-04/N4.13-transmission-propriete-societe-administrateur-fo'],2600)
planche('p2',[m+'REF-1-menu-proprietaire-espace-de-la-societe',m+'REF-2-menu-proprietaire-espace-client-propose'],1500)
planche('p3',[m+'REF-6-menu-proprietaire-panneau-de-montreuil',m+'images-module-2-T3-transmission-acceptee'],1500)
planche('p4',[m+'images-module-2-T1-transmission-proposition',m+'images-module-2-T7-transmission-caisse-ouverte'],1900)
planche('p5',[m+'images-module-2-T2-transmission-refus',m+'images-module-2-T5-transmission-adresse-changee',m+'images-module-2-T5-transmission-adresse-prise'],1500)
planche('p6',[m+'images-module-2-T5-transmission-mot-de-passe',m+'images-module-2-T6-transmission-mot-de-passe-identifiant'],1500)
