import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils')
import vb_scan
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
motif = sys.argv[1]; n = int(sys.argv[2])
for chemin in sys.argv[3:]:
    s = open(EC + chemin, encoding='utf-8').read()
    v = vb_scan.visible(s)
    print('=====', chemin)
    vus = 0
    for m in re.finditer(motif, v):
        print('  ...', v[max(0, m.start()-n):m.end()+n].replace('\n', ' '), '...')
        vus += 1
    if not vus: print('  (rien)')
