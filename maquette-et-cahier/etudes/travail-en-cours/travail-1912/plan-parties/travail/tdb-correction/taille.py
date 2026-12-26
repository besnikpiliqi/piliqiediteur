import json, sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
REGLES = '/home/user/piliqiediteur/.claude/rules'
esp, nom = sys.argv[1].split('/', 1)
corps = open(f'{P}/sortie/{esp}/{nom}.md', encoding='utf-8').read()
groupes = json.load(open(f'{P}/sortie/{esp}/{nom}.regles.json', encoding='utf-8'))
src = {}
bloc = []
for g in groupes:
    st = g.get('sous_titre', '').strip()
    if st:
        bloc.append(f'### {st}\n')
    for i in g['ids']:
        f, n = i.rsplit(':', 1)
        if f not in src:
            src[f] = open(f'{REGLES}/{f}', encoding='utf-8').read().split('\n')
        bloc.append(src[f][int(n) - 1])
    bloc.append('')
texte = corps.replace('<!-- RÈGLES -->', '\n'.join(bloc).rstrip('\n'))
print('principal sans règles', len(corps), 'assemblé', len(texte))
for s in ('ecrans', 'donnees'):
    try:
        t = open(f'{P}/sortie/{esp}/{nom}.{s}.md', encoding='utf-8').read()
        print(s, len(t), f'{nom}.{s}.md' in texte)
    except FileNotFoundError:
        pass
