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
pat=re.compile(r"formule(?!s? de calcul)|\bSimple\b|Essentielle|\bÉtendue\b|\bComplète\b|Stock et fidélité|Ce qu.il vous faut|quatre formules|3 comptes compris|2 comptes compris|79 €|79,00|45 €|25 €",re.I)
hits={}
for f in glob.glob(BASE+'/**/*.html',recursive=True):
    t=open(f,encoding='utf-8',errors='replace').read()
    t2=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S)
    t2=html.unescape(re.sub(r'<[^>]+>',' ',t2))
    ms=[m.group(0) for m in pat.finditer(t2)]
    # keep only strong words
    strong=[w for w in ms if re.match(r"(?i)formule|Simple|Essentielle|Étendue|Complète|Stock et fidélité|Ce qu.il vous faut|quatre formules",w)]
    if strong:
        hits[os.path.relpath(f,BASE)]=strong
print('pages avec mots des formules:',len(hits))
print('citees dans consignes:',len(cited),'relevé:',len(relpaths))
miss=[p for p in sorted(hits) if p not in cited and p not in relpaths]
print('absentes des consignes et du relevé:',len(miss))
for p in miss: print(p, sorted(set(w.lower() for w in hits[p]))[:6])
miss2=[p for p in sorted(hits) if p not in cited and p in relpaths]
print('dans relevé mais pas dans consignes:',len(miss2))
for p in miss2[:80]: print(' ',p, sorted(set(w.lower() for w in hits[p]))[:6])
