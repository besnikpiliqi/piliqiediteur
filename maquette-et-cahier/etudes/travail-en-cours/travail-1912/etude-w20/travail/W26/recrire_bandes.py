"""Réécrit les pages déjà passées par onglets.py quand son plan change (bande corrigée) : onglets.py lui-même n'écrit que
sur la copie « avant ». Page restée égale à l'ancien plan (avant-relecture/ancien-plan.json) : le nouveau plan est écrit ;
page changée entre-temps par un autre lot : seules les lignes de bande changées par ce plan sont remplacées en place."""
import json, os, re, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import onglets as O
ancien = json.load(open(os.path.join(ICI, 'avant-relecture', 'ancien-plan.json')))
par_cle = O.matrice()
cpt, pages, err = collections.Counter(), [], []
LI = re.compile(r'<li><b>Changé</b> · Barre des onglets du dossier .*?</li>', re.S)
essai = '--essai' in sys.argv
for x in O.cibles():
    src, edits, info = O.plan_page(x, par_cle, depuis_avant=True)
    if not edits:
        continue
    new = O.appliquer(src, edits)
    old = ancien[x['f']]
    if old == new:
        continue
    f = os.path.join(B.EC, x['f'])
    cur = O.lire(f)
    if cur == new:
        cpt['deja'] += 1
        continue
    if cur == old:
        cpt['ecrite'] += 1
        out = new
    else:
        a, n = LI.findall(old), LI.findall(new)
        if len(a) != 1 or len(n) != 1 or cur.count(a[0]) != 1:
            err.append('%s : changée par un autre lot, bande introuvable' % x['f']); continue
        out = cur.replace(a[0], n[0])
        cpt['en_place'] += 1
    pages.append(x['f'])
    if not essai:
        O.ecrire(f, out)
print(dict(cpt))
for p in pages:
    print('  ', p)
for e in err:
    print('ERREUR', e)
json.dump(pages, open(os.path.join(ICI, 'avant-relecture', 'bandes-reecrites.json'), 'w'), ensure_ascii=False)
sys.exit(1 if err else 0)
