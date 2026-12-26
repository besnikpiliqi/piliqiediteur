T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
e = open(f'{S}/tableau-de-bord.ecrans.md', encoding='utf-8').read()
g = open(f'{T}/gen/geste-role.md', encoding='utf-8').read()
assert '## Geste × rôle' not in e
k = e.index('\n### C21b.1 ')
# avant le premier écran : après le catalogue et ses écarts
e = e[:k + 1] + g + '\n' + e[k + 1:]
open(f'{S}/tableau-de-bord.ecrans.md', 'w', encoding='utf-8').write(e)
d = open(f'{S}/tableau-de-bord.donnees-2.md', encoding='utf-8').read()
td = open(f'{T}/gen/tests-donnees.md', encoding='utf-8').read()
assert '## Tests des périodes' not in d
d = d.rstrip('\n') + '\n\n' + td
d = d.replace("(portée et lecteurs, tables lues : là).", "(portée et lecteurs, tables lues : là) ; elle porte aussi les tests des périodes, des montants, des totaux et des lectures de la section 7.", 1)
open(f'{S}/tableau-de-bord.donnees-2.md', 'w', encoding='utf-8').write(d)
for f in ['tableau-de-bord.md', 'tableau-de-bord.ecrans.md', 'tableau-de-bord.ecrans-2.md', 'tableau-de-bord.donnees.md', 'tableau-de-bord.donnees-2.md']:
    print(f, len(open(f'{S}/{f}', encoding='utf-8').read()))
