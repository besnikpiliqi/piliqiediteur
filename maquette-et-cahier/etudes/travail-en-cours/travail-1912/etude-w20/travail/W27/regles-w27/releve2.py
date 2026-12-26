import re, glob, os, sys
RACINE = '/home/user/piliqiediteur/.claude/rules'
motif = re.compile(r"(?<![Ee]n)caisses?\b|tickets?\b|Je vends moi-même|comptoir|Sur place|espèces|dépôts? de garantie|détaxe|addition provisoire|Imprimer l.addition|une table\b|tables ouvertes|Mettre en attente|ventes? en attente", re.I)
exclure = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else set()
sortie = open(sys.argv[1], 'w', encoding='utf-8')
total = 0
for f in sorted(glob.glob(RACINE + '/*.md')):
    b = os.path.basename(f)
    if b in exclure: continue
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        ms = list(motif.finditer(l))
        if not ms: continue
        total += 1
        morceaux = []; dernier = -1
        for m in ms:
            a = max(0, m.start() - 130); z = min(len(l), m.end() + 130)
            if a <= dernier: continue
            morceaux.append(l[a:z].replace('\n', ' ')); dernier = z
        sortie.write(f"{b}:{i}: " + ' […] '.join(morceaux) + '\n')
print(total)
