import re, glob, os, sys
RACINE = '/home/user/piliqiediteur/.claude/rules'
motif = re.compile(r"caisse|ticket|Je vends moi-même|fond de caisse|comptoir|Sur place|espèces|dépôts? de garantie|détaxe|addition|tables? ouvertes?|Mettre en attente", re.I)
sortie = open(sys.argv[1], 'w', encoding='utf-8')
total = 0
for f in sorted(glob.glob(RACINE + '/*.md')):
    b = os.path.basename(f)
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if motif.search(l):
            total += 1
            # extraits autour de chaque occurrence
            morceaux = []
            dernier = -1
            for m in motif.finditer(l):
                a = max(0, m.start() - 90); z = min(len(l), m.end() + 90)
                if a <= dernier:
                    continue
                morceaux.append(l[a:z].replace('\n', ' '))
                dernier = z
            sortie.write(f"{b}:{i}: " + ' […] '.join(morceaux) + '\n')
print(total)
