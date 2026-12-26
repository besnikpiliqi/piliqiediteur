import json,sys,re
g=json.load(open('parties/_global.json'))
pat=re.compile(sys.argv[1],re.I)
lim=int(sys.argv[2]) if len(sys.argv)>2 else 25
n=0
for k,v in g.items():
    if pat.search(k+' '+v['titre']):
        print(k,'|',v['compte'][:45],'|',v['titre'][:90],'| W' if v['a_fenetre'] else ''); n+=1
        if n>=lim: break
