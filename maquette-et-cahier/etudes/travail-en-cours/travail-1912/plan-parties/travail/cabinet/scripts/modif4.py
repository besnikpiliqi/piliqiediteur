P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/cabinet/scripts/construire.py'
s = open(P, encoding='utf-8').read()
a = """au pied du menu)', 'partie': 'commun/versions-des-regles-fiscales',
     'raison': "Ses écrans (E3.4, F3.10 à F3.13, N3.9) et ses règles sont rangés avec les versions des règles fiscales, communes à tous les espaces."},"""
b = """au pied du menu)', 'partie': 'commun/veille-et-mises-a-jour',
     'raison': "Même page des versions des règles fiscales dans tous les espaces (E3.4, F3.10 à F3.13, N3.9) ; ses règles sont au fichier commun commun/versions-des-regles-fiscales."},"""
if s.count(a) != 1: raise SystemExit('motif absent')
s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
