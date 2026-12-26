import json,sys,re
g=json.load(open('../_global.json'))
pat=re.compile(sys.argv[1],re.I)
excl=sys.argv[2:] 
for k,v in g.items():
    if pat.search(v['titre']+' '+k):
        print(k,'|',v['titre'][:80],'|',v['compte'][:35],'|',v['menu_actif'])
