import os, json
base = '/tmp/claude-0/s/776445562285/scratchpad/bases-revue'
ici = base + '/2112d'
avant = base + '/2112c'
ids = [l.strip() for l in open(ici + '/ids.txt') if l.strip()]
cols = ['reponses', 'questions', 'remarques', 'ecrans']
CUT = '2026-12-21T03:30:00'
total = 0
erreurs = []
signales = []
for i in ids:
    for c in cols:
        e = f'{ici}/{i}/{c}.erreur'
        if os.path.exists(e):
            erreurs.append((i, c, open(e).read().strip()[:160]))
            continue
        d = f'{ici}/{i}/{c}'
        fichiers = sorted(os.listdir(d)) if os.path.isdir(d) else []
        total += len(fichiers)
        for f in fichiers:
            doc = json.load(open(f'{d}/{f}'))
            raisons = []
            ancien = f'{avant}/{i}/{c}/{f}'
            if os.path.exists(ancien):
                if json.load(open(ancien)) != doc:
                    raisons.append('changé depuis 2112c')
            else:
                raisons.append('absent de 2112c')
            le = doc.get('le') if isinstance(doc, dict) else None
            if le and le > CUT:
                raisons.append('écrit le ' + le)
            if raisons:
                signales.append((i, c, f[:-5], raisons, doc))
        od = f'{avant}/{i}/{c}'
        if os.path.isdir(od):
            for f in sorted(os.listdir(od)):
                if f not in fichiers:
                    signales.append((i, c, f[:-5], ['disparu depuis 2112c'], None))
print('documents lus :', total)
print('collections en erreur :', len(erreurs))
for x in erreurs:
    print('  ', x[0], x[1], x[2])
print('documents signalés :', len(signales))
for i, c, did, r, doc in signales:
    print(i, c, did, r, json.dumps(doc, ensure_ascii=False))
