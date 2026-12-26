from PIL import Image
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
T = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/W29c-travail/vieux/'
noms = ['images-module-08/E8.8-creation-premier-hebergement', 'images-module-1d/images-module-12-E12.6-limites-occasion', 'images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation']
for suf in ('clair-1280', 'sombre-390'):
    ims = [Image.open(EC + n + '-' + suf + '.webp').convert('RGB') for n in noms]
    ims = [i.resize((700, round(i.height * 700 / i.width))) if suf == 'clair-1280' else i.resize((390, round(i.height * 390 / i.width))) for i in ims]
    f = Image.new('RGB', (sum(i.width for i in ims) + 40, max(i.height for i in ims)), (255, 0, 255))
    x = 0
    for i in ims:
        f.paste(i, (x, 0)); x += i.width + 20
    f.save(T + 'vue-' + suf + '.png')
    print(f.size)
