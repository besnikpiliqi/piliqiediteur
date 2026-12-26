import json,sys,re,unicodedata
g=json.load(open('moteur/parties/_global.json'))
def n(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
q=[n(x) for x in sys.argv[1:]]
for k,v in g.items():
    t=n(v['titre']+' '+k)
    if all(x in t for x in q): print(k,'|',v['titre'],'|',v['compte'][:35])
