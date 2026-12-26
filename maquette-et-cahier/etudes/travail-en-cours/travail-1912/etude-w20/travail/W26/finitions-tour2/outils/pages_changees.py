"""Tour 2 : pages que finitions.py changerait (attendu ≠ page actuelle) ; avec --garder, copie de chaque page et de ses
captures dans avant-finitions-tour2/ (pages/ et captures/, « / » → « __ »), sans écraser une copie déjà gardée.
Usage : python3 -I pages_changees.py [--garder] [--liste <fichier>]"""
import glob, os, shutil, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
A = R + 'etude-w20/travail/W26/avant-finitions-tour2/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, F)
import finitions as FIN  # noqa: E402
ch = []
for c in FIN.PAGES:
    src = FIN.copie_de(c) if os.path.isfile(FIN.copie_de(c)) else EC + c
    att = FIN.appliquer_etapes(FIN.lire(src), FIN.etapes(c), True, c)
    if FIN.lire(EC + c) != att:
        ch.append(c)
print(len(ch), 'pages changées')
if '--liste' in sys.argv:
    open(sys.argv[sys.argv.index('--liste') + 1], 'w').write('\n'.join(ch) + '\n')
if '--garder' in sys.argv:
    os.makedirs(A + 'pages', exist_ok=True)
    os.makedirs(A + 'captures', exist_ok=True)
    n = 0
    for c in ch:
        d = A + 'pages/' + c.replace('/', '__')
        if not os.path.isfile(d):
            shutil.copy2(EC + c, d)
        for w in glob.glob(EC + c[:-5] + '-*.webp'):
            if os.path.basename(w).startswith('depart-'):
                continue
            dw = A + 'captures/' + w.replace(EC, '').replace('/', '__')
            if not os.path.isfile(dw):
                shutil.copy2(w, dw)
                n += 1
    print('copies gardées ; captures :', n)
