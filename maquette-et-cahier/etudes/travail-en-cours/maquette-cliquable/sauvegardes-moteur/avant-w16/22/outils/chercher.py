import json,re,sys
g=json.load(open('parties/_global.json'))
for pat in sys.argv[1:]:
    print('==',pat)
    r=re.compile(pat,re.I)
    for k,v in g.items():
        if r.search(v['titre']) or r.search(k):
            print(' ',k,'|',v['titre'][:75],'|',v['compte'][:45],'|',v['menu_actif'][:2],'|fen' if v['a_fenetre'] else '')
