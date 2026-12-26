# Nettoie les marques de provenance des règles : garde seulement qui a décidé (Claude), sans date ni numéro.
# Usage : python3 -I marques.py essai|ecrire fichier...
import re, sys
D = r'\d{1,2}/\d{1,2}/\d{4}'
S = r'S\d+[a-z]?(?:-\d+)?'
EDITEUR = re.compile(r'\((?:décisions?|décision de l\'éditeur|décisions de l\'éditeur) du ' + D + r'(?: et (?:du )?' + D + r')*\)')
CLAUDE = re.compile(r'\(décisions? de Claude(?: du ' + D + r')?\)')
RECO = re.compile(r'\(décisions? de Claude, options? recommandées?(?:, ' + D + r')?(?:, ' + S + r')?(?:, question posée à l\'éditeur)?\)')
TOUT = re.compile(r'\([^()]*décision[^()]*\)')
def nettoie(t):
    t = EDITEUR.sub('\x00E', t)
    t = RECO.sub('\x00R', t)
    t = CLAUDE.sub('\x00C', t)
    t = re.sub(r' ?\x00E', '', t)
    t = t.replace('\x00R', '(décision de Claude, option recommandée)').replace('\x00C', '(décision de Claude)')
    # marques répétées côte à côte
    t = re.sub(r'\(décision de Claude\)(?: \(décision de Claude(?:, option recommandée)?\))+', lambda m: '(décision de Claude, option recommandée)' if 'recommandée' in m.group(0) else '(décision de Claude)', t)
    t = re.sub(r'\(décision de Claude, option recommandée\)(?: \(décision de Claude(?:, option recommandée)?\))+', '(décision de Claude, option recommandée)', t)
    return t
def sans_marques(t):
    t = re.sub(r' ?\((?:[^()]*décision[^()]*)\)', '', t)
    return re.sub(r'  +', ' ', t)
mode, fichiers = sys.argv[1], sys.argv[2:]
tot_av = tot_ap = 0; reste = []
for f in fichiers:
    t = open(f, encoding='utf-8').read()
    n = nettoie(t)
    assert sans_marques(t) == sans_marques(n), f
    assert t.count('\n') == n.count('\n'), f
    assert len(re.findall(r'^\s*- ', t, re.M)) == len(re.findall(r'^\s*- ', n, re.M)), f
    tot_av += len(t); tot_ap += len(n)
    for m in TOUT.finditer(n):
        s = m.group(0)
        if s not in ('(décision de Claude)', '(décision de Claude, option recommandée)'):
            reste.append((f, n.count('\n', 0, m.start()) + 1, s))
    if mode == 'ecrire' and n != t:
        open(f, 'w', encoding='utf-8').write(n)
    print(f'{len(t):7d} -> {len(n):7d}  {f.split("/")[-1]}')
print('total', tot_av, '->', tot_ap)
print('restes', len(reste))
for f, l, s in reste:
    print(f.split('/')[-1], l, s[:200])
