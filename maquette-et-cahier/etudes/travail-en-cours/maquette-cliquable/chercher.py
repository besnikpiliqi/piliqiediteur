import json,sys,re,unicodedata
def n(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
for q in sys.argv[1:]:
    print('==',q)
    c=0
    for k,v in g.items():
        if n(q) in n(v['titre']+' '+k):
            print(k,'|',v['titre'],'|',v['compte']); c+=1
            if c>14: break
