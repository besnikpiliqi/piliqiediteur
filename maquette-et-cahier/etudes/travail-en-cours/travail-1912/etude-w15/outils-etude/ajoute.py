"""Ajoute ou remplace des entrées de classement.json et de citations.json.

Lit sur l'entrée standard un JSON {"classement": [entrées], "citations": {clé: fragment}}.
Chaque citation se vérifie tout de suite contre la règle telle qu'elle est.
"""
import json, sys, os
ICI = '/tmp/claude-0/s/776445562285/scratchpad/etude-w15/'
R = '/home/user/piliqiediteur/.claude/rules/'
d = json.load(sys.stdin)
cl_f, ci_f = ICI + 'classement.json', ICI + 'citations.json'
cl = json.load(open(cl_f, encoding='utf-8')) if os.path.exists(cl_f) else []
ci = json.load(open(ci_f, encoding='utf-8')) if os.path.exists(ci_f) else {}
mauvais = 0
for k, frag in d.get('citations', {}).items():
    f, n = k.rsplit(':', 1)
    ligne = open(R + f, encoding='utf-8').read().split('\n')[int(n) - 1]
    if frag not in ligne:
        print('CITATION INEXACTE', k, '::', frag)
        mauvais += 1
    else:
        ci[k] = frag
for e in d.get('classement', []):
    cles = ["num", "lot", "element", "regle", "deja_dessine", "decision", "raison"]
    assert list(e) == cles, list(e)
    for r in e['regle'].split(' ; '):
        if r and r not in ci:
            print('règle sans citation', e['num'], r)
    cl = [x for x in cl if x['num'] != e['num']] + [e]
cl.sort(key=lambda x: x['num'])
json.dump(cl, open(cl_f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(dict(sorted(ci.items())), open(ci_f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('classement', len(cl), 'citations', len(ci), 'inexactes', mauvais)
