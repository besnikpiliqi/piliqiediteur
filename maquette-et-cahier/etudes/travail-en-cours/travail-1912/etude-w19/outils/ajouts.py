"""ajouts.py : simule les ajouts en fin de puce de l'étude W19 sur des copies, dans etude-w19/simulation/.
Lecture seule des règles. python3 -I ajouts.py [--md] """
import json, os, subprocess, sys
RG = '/home/user/piliqiediteur/.claude/rules/'
SIM = '/tmp/claude-0/s/776445562285/scratchpad/etude-w19/simulation/'
AJ = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w19/outils/ajouts.json', encoding='utf-8'))
par_fichier = {}
for a in AJ:
    par_fichier.setdefault(a['fichier'], []).append(a)
ok = True
res = []
for f, lst in par_fichier.items():
    lignes = open(RG + f, encoding='utf-8').read().split('\n')
    avant = subprocess.run(['wc', '-m', RG + f], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8'}).stdout.split()[0]
    for a in lst:
        l = lignes[a['ligne'] - 1]
        if not l.endswith(a['fin']):
            ok = False
            print('FIN DIFFÉRENTE', f, a['ligne'], repr(l[-80:]))
            continue
        lignes[a['ligne'] - 1] = l + a['ajout']
    open(SIM + f, 'w', encoding='utf-8').write('\n'.join(lignes))
    apres = subprocess.run(['wc', '-m', SIM + f], capture_output=True, text=True, env={'LC_ALL': 'C.UTF-8'}).stdout.split()[0]
    res.append((f, avant, apres))
for f, a, b in res:
    print('%s : %s → %s%s' % (f, a, b, '  TROP LONG' if int(b) >= 40000 else ''))
print('ok' if ok else 'ERREURS')
