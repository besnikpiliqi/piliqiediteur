import json, sys, re
T = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
limite = int(sys.argv[1])
for p in sys.argv[2:]:
    t = T[p]
    i = t.find('\nPILIQI\n')
    corps = t[i:] if i >= 0 else t
    # retire le menu : coupe après le titre répété si possible
    print('=====', p)
    print(corps[:limite])
