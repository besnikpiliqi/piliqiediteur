import json,os,re,collections
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte')
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('releve-ecrans.json'))
md=open('releve-ecrans.md').read()
def chemins(x):
    if isinstance(x,str):
        for m in re.findall(r'(?:images-module-[\w-]+|site-public)/[^\s`;,()\'"«»|]+?\.html',x): yield m
    elif isinstance(x,list):
        for i in x: yield from chemins(i)
    elif isinstance(x,dict):
        for v in x.values(): yield from chemins(v)
allj=set(chemins(d)); allm=set(chemins(md))
prevus=lambda x:'…' in x or 'N24.15-validation' in x
print('json',len(allj),'manquants',sorted(x for x in allj if not os.path.exists(M+x) and not prevus(x))[:10])
print('md',len(allm),'manquants',sorted(x for x in allm if not os.path.exists(M+x) and not prevus(x))[:10])
paths=[e['chemin'] for e in d['ecrans']]
c=collections.Counter(e['action'] for e in d['ecrans'])
assert len(paths)==len(set(paths))==d['comptes']['ecrans_releves']
assert c['modifier']==d['comptes']['a_modifier'] and c['attend W28']==d['comptes']['attendent_W28_cabinet'] and c['aucun changement']==d['comptes']['sans_changement_d_image']
assert all('`'+x+'`' in md for x in paths)
assert f"{len(paths)}, dont {c['modifier']} à modifier" in md
ids=[q['id'] for q in d['questions']]
print(ids, sorted(set(re.findall(r'(?<![/\w])Q\d+b?\b(?!\.\d)',md)),key=lambda x:int(re.sub(r'\D','',x))))
print([ (e['chemin'],e['action']) for e in d['ecrans'] if re.search(r'SP[129]-',e['chemin'])])
print(d['comptes'])
