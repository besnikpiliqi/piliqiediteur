import sys, re, subprocess
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/scripts')
from ecr import ecran, EC
pages = [l.strip()[2:] for l in open(sys.argv[1]) if l.strip()]
out = open(sys.argv[2], 'w')
for p in pages:
    s = ecran(p)
    out.write('=' * 20 + ' ' + p + ' (' + str(len(s)) + ')\n' + s + '\n')
