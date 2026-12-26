import pickle,sys,json,re,unicodedata
t=pickle.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/23/outils/_txt.pkl','rb'))
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
def n(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
terms=[n(x) for x in sys.argv[1:] if not x.startswith('-')]
for k,x in t.items():
    nx=n(x+' '+g[k]['titre'])
    if all(w in nx for w in terms): print(k,'|',g[k]['titre'][:80],'|',(g[k]['compte'] or '')[:28])
