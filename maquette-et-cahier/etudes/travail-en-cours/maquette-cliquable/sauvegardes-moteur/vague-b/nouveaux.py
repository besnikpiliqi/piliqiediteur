import json,re,os
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
for x in 'abcdefghi':
    d=json.load(open(R+'etude-w20/lots/WB%s.json'%x))
    for e in d['ecrans_nouveaux']:
        c=e['chemin']; dos,nom=os.path.split(c)
        if dos=='images-module-1d':
            mm=re.match(r'images-module-([0-9a-z]+)-(.+)\.html',nom); gal='images-module-'+mm.group(1); pg=mm.group(2)
        else: gal=dos; pg=nom[:-5]
        s=open(EC+gal+'/index.html').read()
        ins = bool(re.search(r'<(section|article) class="ecran[^"]*" id="%s"'%re.escape(pg),s))
        print(x, e['id'], c, 'GALERIE' if ins else ('lien' if (pg+'.html') in s else 'ABSENT'), '| dep', (e.get('page_de_depart') or '').split('/')[-1], '|', len([f for f in ['clair-1280','clair-390','sombre-1280','sombre-390'] if os.path.exists(EC+c[:-5]+'-'+f+'.webp')]))
