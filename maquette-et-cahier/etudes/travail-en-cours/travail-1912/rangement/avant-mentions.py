import sys, json
B = sys.argv[1]
ecrire = '--ecrire' in sys.argv
R = [
 ('plan-u/plan.md', " (plan.json ; copie d'avant `plan.avant-W91.json`)", " (plan.json)"),
 ('plan-u/plan.md', " Copie d'avant : `plan.avant-W87.json`.", ""),
 ('plan-u/plan.md', " Copie d'avant : `verif/porte-lot.avant-mots-entiers.py`.", ""),
 ('plan-v/plan.md', " ; liste d’avant : `scripts/passe-p-liste.avant-sans-page-a-part.json`)", ")"),
 ('controles/LISEZMOI.md', " (copie d'avant : `etude-u/plan.avant-W91.json`)", ""),
 ('controles/LISEZMOI.md', " (copies d'avant : `controles/c-etats.avant-J23.py`, `etude-u/plan.avant-W87.json`)", ""),
 ('controles/LISEZMOI.md', "Copies d'avant : `tout.avant-v.py`, `LISEZMOI.avant-v.md`, `exceptions.avant-v.json`, `c-compteurs.avant-v.py`. ", ""),
 ('controles/LISEZMOI.md', " (copie d'avant : `exceptions.avant-v.json`)", ""),
 ('controles/LISEZMOI.md', " (copie d'avant : `c-bande-ecran.avant-classes.py`)", ""),
 ('controles/LISEZMOI.md', " (copie d'avant : `c-compteurs.avant-entrees.py`)", ""),
]
textes = {}
for f, a, b in R:
    t = textes.setdefault(f, open(B + f, encoding='utf-8').read())
    n = t.count(a)
    assert n == 1, (f, a, n)
    textes[f] = t.replace(a, b)
f = 'plan-v/plan.json'
t = open(B + f, encoding='utf-8').read()
a = ',\n   "liste_d_avant": "etude-v/scripts/passe-p-liste.avant-sans-page-a-part.json"\n'
assert t.count(a) == 1
t2 = t.replace(a, '\n')
json.loads(t2)
textes[f] = t2
for f, t in textes.items():
    reste = [l for l in t.split('\n') if "d'avant :" in l or "d’avant :" in l]
    print(f, 'mentions restantes :', len(reste))
    if ecrire:
        open(B + f, 'w', encoding='utf-8').write(t)
print('écrit' if ecrire else 'essai seulement')
