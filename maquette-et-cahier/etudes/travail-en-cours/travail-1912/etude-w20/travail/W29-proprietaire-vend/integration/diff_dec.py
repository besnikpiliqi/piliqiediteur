import json,os,glob,collections,sys
R='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
S=R+'sauvegardes-moteur/vague-a/apres-reindex/'
tot=0
for f in sorted(glob.glob(R+'moteur/parties/*/decisions.json')):
    nn=f.split('/')[-2]
    base=S+nn+'/decisions.json'
    if not os.path.isfile(base): base=R+'sauvegardes-moteur/vague-a/moteur/parties/%s/decisions.json'%nn
    a=json.load(open(base)); b=json.load(open(f))
    ea={(x['page'],x['index']):x for x in a.get('elements',[])}; eb={(x['page'],x['index']):x for x in b.get('elements',[])}
    C=('decision','cible','cible_hors','candidats_hors','ecran','libelle')
    d=[(k,ea.get(k),eb.get(k)) for k in set(ea)|set(eb) if not (k in ea and k in eb and all(ea[k].get(c)==eb[k].get(c) for c in C))]
    ra=[json.dumps(x,sort_keys=True,ensure_ascii=False) for x in a.get('regles',[])]; rb=[json.dumps(x,sort_keys=True,ensure_ascii=False) for x in b.get('regles',[])]
    dr=(set(ra)-set(rb), set(rb)-set(ra))
    if d or dr[0] or dr[1]:
        print('==',nn,len(d),'éléments',len(dr[0]),'règles ôtées',len(dr[1]),'ajoutées')
        for k,x,y in d[:8]: print('   ',k, x and (x['decision'],x.get('cible') or x.get('cible_hors'),x.get('w20')), '->', y and (y['decision'],y.get('cible') or y.get('cible_hors'),y.get('w20')))
        tot+=len(d)
print('total éléments différents',tot)
