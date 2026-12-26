import json,re,html,glob,os
P='/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC='maquette-et-cahier/en-cours/'
allret=set()
def walk(x):
    if isinstance(x,dict):
        for k,v in x.items():
            if k=='pages_a_retirer':
                for r in v if isinstance(v,list) else []:
                    c=r.get('chemin') if isinstance(r,dict) else r
                    if isinstance(c,str): allret.add(os.path.basename(c))
            else: walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob(P+'/lots/W29*.json'):
    walk(json.load(open(f)))
print('pages retirees:',len(allret))
d=json.load(open(P+'/lots/W29i.json'))
for e in d['pages_a_corriger']:
    s=open(EC+e['chemin'],encoding='utf-8').read()
    t=html.unescape(s).replace('\xa0',' ').replace('\u202f',' ')
    hors=re.sub(r'<aside\b.*?</aside>','',t,flags=re.S)
    pb=[]
    if re.search(r'(vends|facture) moi-même ici',t): pb.append('moi-meme ici')
    if re.search(r'magasin',t,re.I): pb.append('magasin')
    m=re.search(r'[\w.+-]+@[\w-]+\.(fr|com|net|org)\b',hors)
    if m: pb.append('adresse: '+m.group(0))
    for n in allret:
        if re.search(r'href="(?:[^"]*/)?'+re.escape(n)+r'"',s): pb.append('lien vers retiree '+n)
    if pb: print(e['id'],pb)
want={l.strip() for l in open(P+'/travail/W29-proprietaire-vend/W29i-a-commiter.txt',encoding='utf-8')}
st=[l[3:].rstrip('\n').strip('"') for l in open(P+'/travail/W29-proprietaire-vend/W29i-git-apres.txt',encoding='utf-8')]
autres=[p for p in st if p not in want and re.search(r'images-module-(23/|22/N22\.3)|\.png$|/depart-|m01\.js|piliqi-demo',p)]
print('hors lot suspects:',autres[:20])
