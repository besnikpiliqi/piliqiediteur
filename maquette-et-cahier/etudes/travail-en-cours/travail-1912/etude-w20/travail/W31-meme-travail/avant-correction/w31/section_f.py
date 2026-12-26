import json, os, collections
ICI = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(ICI)
SRC = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
def ch(base, f): return os.path.join(base, f) if f == 'CLAUDE.md' else os.path.join(base, '.claude', 'rules', f)
rap = json.load(open(os.path.join(ICI, 'rapport.json'), encoding='utf-8'))
mq = {'': 'sans marque', 'décision de Claude': '(décision de Claude)', 'précisée par Claude': '(précisée par Claude)', 'Q1': "règle de l'éditeur, voir Q1", 'Q2': "règle de l'éditeur, voir Q2"}
par = collections.OrderedDict()
for r in rap: par.setdefault(r['fichier'], []).append(r)
taille = []
for f in par:
    a = len(open(ch(SRC, f), encoding='utf-8').read()); b = len(open(ch(os.path.join(ICI, 'regles-copie'), f), encoding='utf-8').read())
    taille.append((f, a, b))
out = ["## (f) Lignes des règles à changer\n",
"Sur `regles-w30-fusion`. Chaque ligne est remplacée à sa place. Les trois ajouts vont à la fin de leur fichier.\n",
"Pour chaque ligne, on donne :",
"- son « avant » exact : la ligne entière quand elle change toute, sinon le morceau qui change, contrôlé mot pour mot par `w31/appliquer.py` ;",
"- son « après » ;",
"- la marque du texte nouveau : sans marque pour ce que l'éditeur vient de dire, « (décision de Claude) », ou « (précisée par Claude) » pour un détail que Claude a réglé.\n",
"Quand un texte de Claude entre dans une ligne de l'éditeur, sa marque est écrite juste après lui. La copie appliquée est `w31/regles-copie/`, et le différentiel est `w31/modifs.diff`.\n",
"Taille de chaque fichier changé, en caractères (avant → après) ; tous restent sous 40 000 :"]
for f, a, b in taille: out.append(f"- `{f}` : {a} → {b}")
out.append("\nLe détail ôté de `cabinets.md` va en fin de `cabinets-suite.md` (« Même travail », « Tests du même travail »), et celui des tables va en fin de `tables-de-la-base-suite.md` (« Tables communes »).\n")
for f, lst in par.items():
    out.append(f"### `{f}`\n")
    for r in sorted(lst, key=lambda r: r['ligne']):
        m = '; '.join(mq[x] for x in r['marques'])
        p = []
        for av, ap in r['morceaux']:
            if av == 'LIGNE ENTIÈRE': p.append(f"ligne entière. Avant : « {r['avant'].strip()} ». Après : « {ap} »")
            elif av == 'AJOUT EN FIN': p.append(f"ajout en fin de fichier : « {ap} »")
            elif av == 'MARQUE': p.append(f"marque {ap} écrite après le texte nouveau")
            elif ap == '': p.append(f"retirer « {av} »")
            else: p.append(f"« {av} » → « {ap} »")
        out.append(f"- l. {r['ligne']} [{m}] : " + ' ; puis '.join(p))
    out.append('')
open(os.path.join(ICI, 'parts', '2.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
txt = ''.join(open(os.path.join(ICI, 'parts', n), encoding='utf-8').read() for n in ('1.md', '2.md', '3.md'))
open(os.path.join(B, 'conception.md'), 'w', encoding='utf-8').write(txt)
print('conception', len(txt), 'fichiers', len(taille), 'max après', max(t[2] for t in taille))
