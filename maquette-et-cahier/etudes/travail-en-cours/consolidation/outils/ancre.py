"""Vérifie des ancres : chaque ancre doit apparaître une seule fois dans le fichier de règles,
et on signale les éléments (hors loi-a-relire) qui réécrivent ou suppriment sa ligne."""
import json, sys, os
RULES = '/home/user/piliqiediteur/.claude/rules'
SYN = '/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json'
d = json.load(open(SYN))
idx = {}
for x in d:
    if x['classe'] == 'loi-a-relire':
        continue
    for o in x['ou']:
        if o.get('ligne'):
            idx.setdefault((o['fichier'], o['ligne']), []).append((x['id'], x['classe'], o['mode'], o.get('texte_consolide') or '', x['option_a']))

def check(fichier, ancre):
    path = os.path.join(RULES, fichier)
    lines = open(path, encoding='utf-8').read().split('\n')
    hits = [i + 1 for i, l in enumerate(lines) if ancre in l]
    out = f'{fichier} « {ancre} » -> lignes {hits} ({len(ancre.split())} mots)'
    warn = []
    if len(hits) != 1:
        warn.append('PAS UNIQUE' if hits else 'ABSENTE')
    for h in hits:
        for (sid, cl, mode, tc, oa) in idx.get((fichier, h), []):
            survive = ancre in tc or ancre in oa
            warn.append(f'l.{h} visée par {sid} ({cl}, {mode}) ; ancre dans le nouveau texte : {survive}')
    return out + ('\n    ' + '\n    '.join(warn) if warn else '')

if __name__ == '__main__':
    pairs = json.load(open(sys.argv[1]))
    for f, a in pairs:
        print(check(f, a))
