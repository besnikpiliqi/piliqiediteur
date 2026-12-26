import json,os,glob,sys,collections
R='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
S=R+'sauvegardes-moteur/vague-a/apres-reindex/'
C=('decision','cible','cible_hors','candidats_hors','ecran','au_plus_proche','w20','libelle')
def lire(f): return {(x['page'],x['index']):x for x in json.load(open(f))['entrees']}
tot=collections.Counter(); ex=collections.defaultdict(list)
for f in sorted(glob.glob(R+'moteur/parties/*/w20.json')):
    nn=f.split('/')[-2]
    a=lire(S+nn+'/w20.json') if os.path.isfile(S+nn+'/w20.json') else {}
    b=lire(f)
    for k in set(a)|set(b):
        x,y=a.get(k),b.get(k)
        if x and y and all(x.get(c)==y.get(c) for c in C): continue
        if x is None: cat=('nouvelle',y.get('w20'),y['decision'])
        elif y is None: cat=('retiree',x.get('w20'),x['decision'])
        else:
            diff=tuple(c for c in C if x.get(c)!=y.get(c))
            cat=('changee',x.get('w20'),y.get('w20'),diff)
        tot[cat]+=1; ex[cat].append((nn,k,x and (x['decision'],x.get('cible') or x.get('cible_hors')),y and (y['decision'],y.get('cible') or y.get('cible_hors'))))
for k,v in tot.most_common(): print(v,k,ex[k][:3])
print('total',sum(tot.values()))
