import re, sys, glob, os, json
motif = re.compile(sys.argv[1], re.I)
exclure = set(sys.argv[2].split(',')) if len(sys.argv) > 2 and sys.argv[2] else set()
largeur = 110
for f in sorted(glob.glob('/home/user/piliqiediteur/.claude/rules/*.md')):
    b = os.path.basename(f)
    if b in exclure:
        continue
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        ms = list(motif.finditer(l))
        if not ms:
            continue
        morceaux = []
        dernier = -1
        for m in ms:
            a = max(0, m.start() - largeur); z = min(len(l), m.end() + largeur)
            if a <= dernier:
                continue
            morceaux.append(l[a:z].replace('\n', ' '))
            dernier = z
        print(f"{b}:{i}: " + ' […] '.join(morceaux))
