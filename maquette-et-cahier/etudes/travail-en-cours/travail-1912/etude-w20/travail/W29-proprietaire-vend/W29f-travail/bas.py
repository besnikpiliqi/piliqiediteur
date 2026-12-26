from PIL import Image, ImageDraw
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/'
J='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/W29f-travail/'
def planche(nom,pages,h=1300):
    S=Image.new('RGB',(len(pages)*400,h+30),(255,0,255))
    for i,p in enumerate(pages):
        b=Image.open(EC+p+'-sombre-390.webp').convert('RGB'); b=b.resize((390,round(b.height*390/b.width)))
        S.paste(b.crop((0,max(0,b.height-h),390,b.height)),(i*400,30))
        ImageDraw.Draw(S).text((i*400+4,8),p.replace('images-module-2-','')[:55],fill=(0,0,0))
    S.save(J+nom+'.png')
planche('b1',['REF-1-menu-proprietaire-espace-de-la-societe','REF-6-menu-proprietaire-panneau-de-montreuil','images-module-2-T7-transmission-caisse-ouverte','images-module-2-T1-transmission-proposition'])
planche('b2',['images-module-2-T2-transmission-refus','images-module-2-T5-transmission-adresse-changee','images-module-2-T5-transmission-adresse-prise','images-module-2-T5-transmission-mot-de-passe','images-module-2-T6-transmission-mot-de-passe-identifiant'])
