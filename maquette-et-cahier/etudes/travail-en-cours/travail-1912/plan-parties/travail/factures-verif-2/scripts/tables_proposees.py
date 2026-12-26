import json,csv,re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
d=json.load(open(P+'/sortie/etablissement/factures.tables-proposees.json',encoding='utf-8'))
L={}
for l in open(P+'/donnees/lignes-regles.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>=6: L[c[0]]=c[5]
ids=set(json.load(open(P+'/donnees/parties.json',encoding='utf-8'))['parties'])
known={}
for l in open(P+'/donnees/tables-par-partie.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t'); known[c[0]]=c[1]
def n(x): return re.sub(r'\s+',' ',x).strip()
pb=0
for e in d:
    t=e.get('table'); keys=sorted(e.keys())
    regs=e.get('regle'); regs=regs if isinstance(regs,list) else [regs]
    ex=e.get('extrait'); exs=ex if isinstance(ex,list) else [ex]
    ok_reg=all(r in L for r in regs)
    found=any(all(n(x) in n(L.get(r,'')) for x in exs) for r in regs) if len(regs)==1 else all(any(n(x) in n(L.get(r,'')) for r in regs) for x in exs)
    own=e.get('partie_proprietaire'); oko=own in ids
    sorte=e.get('sorte') or e.get('type') or ''
    dup = t in known
    print(f"{t:40} {own:35} regle={regs} reg_ok={ok_reg} extrait_ok={found} prop_ok={oko} connue={'%s(%s)'%(dup,known.get(t,'')) } keys={keys if 'colonne' in ' '.join(keys) or 'sorte' in keys else ''} {sorte}")
    if not (ok_reg and found and oko): pb+=1
print('problemes',pb)
