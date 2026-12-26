import re, os, glob, json, html
BASE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
cons=open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/consignes-ecrans.md',encoding='utf-8').read()
cited=set(re.findall(r'`([^`]+\.html)`',cons))
rel=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/releve-ecrans.json'))
items = rel if isinstance(rel,list) else (rel.get('ecrans') or list(rel.values())[0])
relpaths=set()
for x in items:
    p=x.get('fichier') or x.get('page') or x.get('chemin') or ''
    relpaths.add(os.path.relpath(p,BASE) if p.startswith('/') else p)
pat=re.compile(r"(?:la|de la|à la|dans la|hors de la) Complète|l.Étendue|l.Essentielle|(?:la|dans la) Simple\b|formule (?:Simple|Essentielle|Étendue|Complète|propre|active|proposée|choisie|en vigueur)|(?:votre|sa|leur|la|de|une|chaque|toute|aucune|quatre) formules?\b(?! d.arrondi| à prix| de calcul| hébergement| petit)|Changer votre formule|Stock et fidélité|Ce qu.il vous faut|Hors de votre formule|dans votre formule|selon (?:sa|votre) formule",re.I)
ex=re.compile(r"formule (?:d.arrondi|à prix|de calcul|petit|hébergement)|formule de \d|une formule (?:à|de|d')|la formule (?:à|de|d'|du prix|donn)",re.I)
hits={}
for f in glob.glob(BASE+'/**/*.html',recursive=True):
    t=open(f,encoding='utf-8',errors='replace').read()
    t2=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S)
    t2=html.unescape(re.sub(r'<[^>]+>',' ',t2))
    t2=re.sub(r'\s+',' ',t2)
    ctx=[]
    for m in pat.finditer(t2):
        c=t2[max(0,m.start()-50):m.end()+50]
        if ex.search(c[40:80]): continue
        ctx.append(c)
    if ctx: hits[os.path.relpath(f,BASE)]=ctx
skip=re.compile(r'(index\.html|page-de-revue|/revue-|depart-|avant-)')
print('pages:',len(hits))
miss=[p for p in sorted(hits) if p not in cited and p not in relpaths]
print('absentes des consignes et du relevé:',len(miss))
for p in miss: print('*',p,'|',hits[p][0][:160])
miss2=[p for p in sorted(hits) if p not in cited and p in relpaths]
print('\ndans relevé mais non citées dans consignes:',len(miss2))
for p in miss2: print('-',p,'|',hits[p][0][:140])
