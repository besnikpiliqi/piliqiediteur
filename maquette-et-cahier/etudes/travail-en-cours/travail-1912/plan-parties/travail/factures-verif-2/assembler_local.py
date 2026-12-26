import sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
V = P + '/travail/factures-verif-2/assemble'
src = open(P + '/outils/assembler.py', encoding='utf-8').read()
src = src.replace("f'{P}/parties/", "f'" + V + "/parties/")
src = src.replace("f'{P}/donnees/porte-assemblage.txt'", "'" + V + "/porte.txt'")
src = src.replace("[:4000]", "")
assert src.count(V + '/porte.txt') == 2, src.count(V + '/porte.txt')
assert src.count(V + '/parties/') >= 3
sys.argv = ['assembler.py'] + sys.argv[1:]
exec(compile(src, 'assembler_local', 'exec'), {'__name__': '__main__'})
