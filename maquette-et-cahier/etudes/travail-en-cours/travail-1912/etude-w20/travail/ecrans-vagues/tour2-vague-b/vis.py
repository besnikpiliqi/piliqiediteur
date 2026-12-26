import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils')
import vb_scan
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
chemin = sys.argv[1]
s = open(EC + chemin, encoding='utf-8').read()
v = vb_scan.visible(s)
if len(sys.argv) > 2:
    for motif in sys.argv[2:]:
        for m in re.finditer(motif, v):
            print('...', v[max(0, m.start()-200):m.end()+200], '...')
            print('---')
else:
    print(v)
    print('BANDE:')
    for l in vb_scan.lignes_bande(s):
        print(' -', l)
