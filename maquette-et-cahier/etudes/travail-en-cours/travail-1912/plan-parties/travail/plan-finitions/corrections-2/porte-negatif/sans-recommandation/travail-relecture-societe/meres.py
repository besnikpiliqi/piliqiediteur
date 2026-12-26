import json,csv,re,sys
F=json.load(open('travail-relecture-societe/final.json'))['L']
rows=list(csv.DictReader(open('donnees/lignes-regles.tsv'),delimiter='\t'))
byfile={}
for r in rows: byfile.setdefault(r['fichier'],[]).append(r)
def ind(t):
    m=re.match(r'^( *)- ',t)
    return len(m.group(1)) if m else None
n=0
for f,rs in byfile.items():
    rs.sort(key=lambda r:int(r['ligne']))
    stack=[]
    for r in rs:
        t=r['texte']; i=ind(t)
        if i is None:
            stack=[]; continue
        while stack and stack[-1][0]>=i: stack.pop()
        if stack:
            mid=stack[-1][1]
            a=F.get(r['id']); b=F.get(mid)
            if (a or b) and a!=b and (a and a.startswith('societe/') or b and b.startswith('societe/')):
                n+=1; print(r['id'],a,'| mere',mid,b,'|',t.strip()[:70])
        stack.append((i,r['id']))
print(n)
print('--- nouvelles coupures (meme partie_etude avant, destinations differentes)')
lig={r['id']:r for r in rows}
for f,rs in byfile.items():
    stack=[]
    for r in rs:
        t=r['texte']; i=ind(t)
        if i is None: stack=[]; continue
        while stack and stack[-1][0]>=i: stack.pop()
        if stack:
            mid=stack[-1][1]
            if lig[mid]['partie_etude']==r['partie_etude']:
                a=F.get(r['id']); b=F.get(mid)
                if a!=b and ((a or '').startswith('societe/') or (b or '').startswith('societe/')):
                    print(r['id'],r['partie_etude'],'->',a,'| mere',mid,'->',b,'|',t.strip()[:60])
        stack.append((i,r['id']))
