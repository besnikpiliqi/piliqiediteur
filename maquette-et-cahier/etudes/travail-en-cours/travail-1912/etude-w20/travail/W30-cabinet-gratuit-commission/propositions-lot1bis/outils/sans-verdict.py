import json, sys
racine = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30/.claude/rules/'
v = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot1bis/outils/verdicts.json', encoding='utf-8'))
fichier = sys.argv[1]; debut = int(sys.argv[2]); fin = int(sys.argv[3])
ls = open(racine + fichier, encoding='utf-8').read().split('\n')
juges = set(int(k) for k in v.get(fichier, {}))
for i, l in enumerate(ls, 1):
    if debut <= i <= fin and i not in juges and l.strip() and not l.startswith('  - "') and l.strip() != '---':
        print('%d\t%s' % (i, l))
