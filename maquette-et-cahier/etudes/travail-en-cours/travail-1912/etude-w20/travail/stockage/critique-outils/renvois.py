import json, sys, os, re
base='/home/user/piliqiediteur'
rules=os.path.join(base,'.claude/rules')
props=json.load(open(sys.argv[1]))
def path(f):
    f=f.replace('.claude/rules/','')
    return os.path.join(base,'CLAUDE.md') if f=='CLAUDE.md' else os.path.join(rules,f)
texts={}
for f in os.listdir(rules):
    if f.endswith('.md'): texts[f]=open(os.path.join(rules,f),encoding='utf-8').read().split('\n')
texts['CLAUDE.md']=open(os.path.join(base,'CLAUDE.md'),encoding='utf-8').read().split('\n')
for p in props:
    f=p['fichier'].replace('.claude/rules/','')
    if p['ligne']!='fin':
        texts[f][p['ligne']-1]=p['nouveau']
for p in props:
    f=p['fichier'].replace('.claude/rules/','')
    if p['ligne']=='fin':
        L=texts[f]
        while L and L[-1]=='': L.pop()
        L.append(p['nouveau'])
titles={}
for f,L in texts.items():
    for l in L:
        if l.startswith('# '): titles[l[2:].strip()]=f; break
def starts(f,s):
    res=[]
    for i,l in enumerate(texts[f]):
        t=l.lstrip()
        if t.startswith('- '): t=t[2:]
        if t.startswith(s): res.append(i+1)
    return res
for idx,p in enumerate(props):
    f=p['fichier'].replace('.claude/rules/','')
    t=p['nouveau']
    # find line no of this text in applied file
    try: ln=texts[f].index(t)+1
    except ValueError: ln=None
    for m in re.finditer(r'voir « ([^»]+) »(?:, « ([^»]+) »)?', t):
        T,S=m.group(1),m.group(2)
        if T not in titles:
            # maybe it's a same-file anchor
            print(idx,f,'TITRE INCONNU:',T, '| S=',S); continue
        tf=titles[T]
        if S:
            r=starts(tf,S)
            if not r: print(idx,f,'ANCRE ABSENTE:',T,'/',S)
    for m in re.finditer(r'(ci-dessus|ci-dessous), « ([^»]+) »', t):
        d,S=m.group(1),m.group(2)
        r=starts(f,S)
        if not r: print(idx,f,'ANCRE LOCALE ABSENTE:',d,S); continue
        if ln:
            if d=='ci-dessus' and not any(x<ln for x in r): print(idx,f,'PAS AU-DESSUS:',S,r,ln)
            if d=='ci-dessous' and not any(x>ln for x in r): print(idx,f,'PAS AU-DESSOUS:',S,r,ln)
print('fin')
