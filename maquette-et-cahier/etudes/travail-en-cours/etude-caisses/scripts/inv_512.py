import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/scripts')
from ecr import ecran
pages = [l.strip()[2:] for l in open(sys.argv[1]) if l.strip()]
skip = set(l.strip()[2:] for l in open(sys.argv[2]) if l.strip()) if len(sys.argv) > 2 else set()
for p in pages:
    if p in skip: continue
    s = ecran(p)
    m = re.search(r'Dossiers › Dossier (\d+) \1 (.{0,30})', s)
    soc = m.group(2) if m else ('SAS Mobile Express' if 'Mobile Express' in s else '?')
    snips = []
    for mm in re.finditer(r'BQ01[^€]{0,80}€?|512\d*[^€]{0,90}€[^€]{0,40}€?|Banque Exemple[^€]{0,120}€|198 490[,\d]*|196 163[,\d]*', s):
        snips.append(mm.group(0))
    print('##', p, '|', soc)
    for x in snips[:8]: print('    ', x[:200])
