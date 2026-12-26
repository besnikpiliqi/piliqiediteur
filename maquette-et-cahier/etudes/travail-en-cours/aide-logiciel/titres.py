import json,re,unicodedata,collections
S='/tmp/claude-0/s/776445562285/scratchpad/'
V={x['id']:x for x in json.load(open(S+'site-bleu/questions/titres.json'))['questions']}; P=json.load(open('parties.json'))
def slug(q,vus):
    s=unicodedata.normalize('NFD',q.lower()).encode('ascii','ignore').decode(); s=re.sub(r"[^a-z0-9]+",'-',s.replace('’','-')).strip('-').split('-')
    s=[w for w in s if w not in ('a','de','du','des','le','la','les','l','d','un','une','et','ou','je','mon','ma','mes','que','qu','est','ce','il','en','y','m','n','s','t','c','pour','comment','quoi','sert','faire','faut','puis','dois','dans','sur','au','aux','son','sa','ses','si','se','me','qui')] or s
    k='-'.join(s[:5]); b=k; i=2
    while k in vus: k=f'{b}-{i}'; i+=1
    return k
o=[]; ou=pa=None; vus=set(V)
for l in open('liste.txt',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    if l.startswith('@@'): ou=l[3:]
    elif l.startswith('##'): pa=l[3:]; assert pa in P,pa
    elif l.startswith('= '): i=l[2:]; assert i in V,i; o.append({'id':i,'ou':ou,'partie':pa,'q':V[i]['q'],'reprise':True})
    else: k=slug(l,vus); vus.add(k); o.append({'id':k,'ou':ou,'partie':pa,'q':l})
q=collections.Counter(x['q'] for x in o); print('doublons',[k for k,v in q.items() if v>1],[k for k,v in collections.Counter(x['id'] for x in o).items() if v>1])
print(len(o),'questions,',sum('reprise' in x for x in o),'reprises',collections.Counter(x['ou'] for x in o)); print('parties sans question',[p for p in P if p not in {x['partie'] for x in o}]); print('anciennes non reprises',[i for i in V if i not in {x['id'] for x in o}])
json.dump(o,open('titres.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
