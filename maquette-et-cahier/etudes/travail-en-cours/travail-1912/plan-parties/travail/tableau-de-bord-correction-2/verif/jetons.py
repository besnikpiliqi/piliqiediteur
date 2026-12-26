# Lecture seule : jetons d'avant-origine (`…`, « … », fichier.md:N, nombres) absents des fichiers actuels de la partie.
import re, glob, os
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
O = B + 'travail/tableau-de-bord-correction-2/avant-origine/'
cur = ''
for f in glob.glob(B + 'sortie/etablissement/tableau-de-bord*'):
    if f.endswith(('.relecture.md', '.relecture.json', '.corrections.md', '.corrections-2.md')): continue
    cur += open(f).read() + '\n'
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'"))
curn = norm(cur)
absents = {}
for f in ['tableau-de-bord.md', 'tableau-de-bord.ecrans.md', 'tableau-de-bord.donnees.md']:
    t = open(O + f).read()
    jetons = set(re.findall(r'`[^`\n]+`', t)) | set(re.findall(r'«[^»\n]+»', t)) | set(re.findall(r'[a-z0-9-]+\.md:\d+', t))
    jetons |= set(re.findall(r'(?<![\w.])\d[\d  ]*\d(?![\w.])|(?<![\w.,])\d(?![\w.,])', t)) - set()
    for j in sorted(jetons):
        jn = norm(j)
        if jn.strip() and jn not in curn:
            absents.setdefault(f, []).append(j)
for f, l in absents.items():
    print('##', f, len(l))
    for j in l: print('   ', j[:160])
