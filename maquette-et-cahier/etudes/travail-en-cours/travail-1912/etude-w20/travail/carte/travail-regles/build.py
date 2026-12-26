import json,re,unicodedata,sys
R='/home/user/piliqiediteur'
CAHIER='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier'
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte'
def path(a):
    if a=='CLAUDE.md': return R+'/CLAUDE.md'
    if a=='feuille-de-route.md': return R+'/.claude/feuille-de-route.md'
    if a.startswith(('1-','5-','2-','9-')): return CAHIER+'/'+a
    return R+'/.claude/rules/'+a
exec(open('e1.py').read())
n1=len(E)
fix=[]
for a,n,anc,ch in E:
    if a=='abonnements-formules.md':
        if n in (14,16): n-=1
        elif 20<=n<=40: n-=1
        elif n>=45: n-=3
    fix.append((a,n,anc,ch))
E=fix
exec(open('e2.py').read())
exec(open('e3.py').read())
exec(open('e4.py').read())
# caisse : reprise de l'etude W27
W=OUT.replace('/carte','/W27')
d=json.load(open(W+'/etude-regles.json'))
prev=''
PROP={}
for x in json.load(open(W+'/propositions-regles.json')):
    if x.get('ligne'): PROP[(x['fichier'].split('/')[-1],x['ligne'])]=x['nouveau']
W27={'activites-et-limites.md':37,}
for x in d:
    a=x['fichier'].split('/')[-1]; n=x['ligne']; old=x['actuel']; new=x['nouveau']; why=x['raison']
    if not old or 'fin de fichier' in why or 'mise en page' in why: continue
    if why.startswith('Même raison'): why=prev.rstrip('.')+' ; '+why[len('Même raison'):].lstrip(' ,.') if why.strip()!='Même raison.' else prev
    else: prev=why
    L=open(path(a),encoding='utf-8').read().split('\n')
    if L[n-1]!=old:
        idx=[i for i,l in enumerate(L) if l[:80]==old[:80]]
        if len(idx)!=1: print('W27 introuvable',a,n); continue
        n=idx[0]+1
    line=L[n-1]
    k=0
    while k<min(len(line),len(new)) and line[k]==new[k]: k+=1
    why=why.replace('Même raison.','').strip().replace('question Q2','question Q2 de W27')
    nw=PROP.get((a,n),new)
    z=0
    while z<min(len(line),len(nw))-k and line[-1-z]==nw[-1-z]: z+=1
    kk=0
    while kk<min(len(line),len(nw)) and line[kk]==nw[kk]: kk+=1
    seg=nw[kk:len(nw)-z].strip()
    deb=kk
    while deb>0 and nw[deb-1] not in ' ': deb-=1
    fin=len(nw)-z
    while fin<len(nw) and nw[fin] not in ' ': fin+=1
    seg=nw[deb:fin].strip()
    if a=='abonnements-formules.md' and n==33:
        ch='ajouter aux options « la caisse au comptoir de chaque établissement où elle est active, 20 € HT par mois, aucune n’étant comprise, hors du plafond de 79 € » ; « au même prix dans chaque formule » disparaît.'
        why='Nouvelle option demandée par l’éditeur.'
    elif 0<len(seg)<=320: ch='texte proposé à cet endroit : « '+seg+' »'
    else: ch='texte proposé : etude-w20/travail/W27/propositions-regles.json, même ligne'
    E.append((a,n,('@',k),'Caisse (plus comprise d’office ; option 20 € HT par établissement, W27) : '+why.rstrip('.')+'. À écrire : '+ch+('' if ch.endswith('.') else '.')))
def norm(s): return s.replace('’',"'").replace('\u00a0',' ').replace('\u202f',' ')
out=[];bad=[]
cache={}
for a,n,anc,ch in E:
    p=path(a)
    if p not in cache: cache[p]=open(p,encoding='utf-8').read().split('\n')
    L=cache[p]
    if n is None or n<1 or n>len(L): bad.append((a,n,anc)); continue
    line=L[n-1]
    if isinstance(anc,tuple):
        i=anc[1]; alen=40
    else:
        i=norm(line).find(norm(anc)); alen=len(anc)
        if i<0: bad.append((a,n,anc)); continue
        if alen>185: bad.append((a,n,'LONG '+anc)); continue
    start=max(0,i-min(60,max(0,190-alen)))
    if start>0:
        sp=line.find(' ',start)
        if 0<=sp<i: start=sp+1
    ext=line[start:start+200]
    out.append({'fichier':p,'ligne':n,'extrait':ext,'changement':ch,'_pos':i})
print('entries',len(out),'bad',len(bad))
for b in bad: print(b)
json.dump(out,open('out_tmp.json','w'),ensure_ascii=False)
