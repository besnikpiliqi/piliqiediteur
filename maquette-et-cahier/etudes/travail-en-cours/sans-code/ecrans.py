import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ecrire='--ecrit' in sys.argv
T=open('/dev/shm/pages-tsv.txt').read().split()
ch=[]
def r(p,a,b,n=None):
    s=open(EC+p,encoding='utf-8').read(); c=s.count(a)
    if c==0 or (n and c!=n): print('MANQUE',p,c,a[:60]); return
    if b in s: print('déjà',p); return
    s=s.replace(a,b)
    if ecrire: open(EC+p,'w',encoding='utf-8').write(s)
    ch.append(p); print('ok',c,p)
A="l’inscription est close et le SIREN libéré. Demandez un nouveau courrier maintenant si le premier n’est pas arrivé."
B="l’inscription est close et le SIREN libéré, sans remboursement. Le courrier n’est pas arrivé ? Demandez-en un nouveau maintenant, ou écrivez à l’éditeur."
for p in T:
    if re.search(r'V5-nouveau-courrier|V4-verification-expire|VS1-verification-administrateur-expire',p): r(p,A,B)
L="</ul>"
for p in T:
    if re.search(r'X1-inscription-close(-menu-du-compte|-telecharger-mes-donnees)?\.html$',p):
        s=open(EC+p,encoding='utf-8').read(); m=re.search(r'<ul class="consequences">([\s\S]*?)</ul>',s)
        li=re.findall(r'<li>[\s\S]*?</li>',m.group(1)); print(re.sub('<[^>]+>','|',m.group(1)))
        new=re.sub(r'(</svg>)[\s\S]*?</li>',r'\1<span>Ce que vous avez payé n’est pas remboursé. Une question ? Écrivez à l’éditeur.</span></li>' if '<span>' in li[-1] else r'\1Ce que vous avez payé n’est pas remboursé. Une question ? Écrivez à l’éditeur.</li>',li[-1])
        print(li[-1][-160:]); r(p,m.group(0),m.group(0).replace('</ul>',new+'</ul>'))
r('images-module-2b/EM07-inscription-close.html','est close depuis le 05/12/2027 et le SIREN est libéré.</p>','est close depuis le 05/12/2027 et le SIREN est libéré.</p><p>Ce que vous avez payé n’est pas remboursé. Pour toute question, écrivez à l’éditeur.</p>')
r('images-module-25/EM25.10-email-inscription-close.html','Le SIREN est libéré. Votre adresse','Le SIREN est libéré. Ce que vous avez payé n’est pas remboursé ; pour toute question, écrivez à l’éditeur. Votre adresse')
C1="l’inscription est close, le SIREN libéré et votre premier paiement rendu en entier."
C2="l’inscription est close et le SIREN libéré. Sans abonnement"
D="l’inscription est close et le SIREN libéré ; ce que vous avez payé n’est pas remboursé. Si le courrier n’arrive pas, vous en demandez un nouveau à partir du quinzième jour, puis vous écrivez à l’éditeur, qui suit votre courrier avec vous. Si PILIQI refuse lui-même votre inscription, il vous rend ce paiement en entier."
for p in T:
    if re.search(r'N11-conditions|N24\.9-apercu|E24\.9-conditions',p):
        s=open(EC+p,encoding='utf-8').read()
        if C1 in s: r(p,C1,D)
        elif C2 in s: r(p,C2,D+" Sans abonnement")
        else: print('sans phrase',p)
r('images-module-2b/N2b-apercu-pdf-version-conditions-generales.html',C1,D)
for p in T:
    if 'N24.11-s-abonner' in p:
        s=open(EC+p,encoding='utf-8').read(); i=s.find('voile--cen'); j=s.find('le jour où vous saisissez le code.',i)
        if j<0: print('sans phrase fenêtre',p,s.count('saisissez le code')); continue
        k=j+len('le jour où vous saisissez le code.')
        if ecrire: open(EC+p,'w',encoding='utf-8').write(s[:k]+' Sans code, il n’est pas remboursé.'+s[k:])
        ch.append(p); print('ok fenêtre',p, re.sub('<[^>]+>','|',s[j-60:k]))
r('images-module-1d/images-module-2-EM-abonnement-courrier-parti.html','le jour où vous saisissez le code.','le jour où vous saisissez le code ; sans code, il n’est pas remboursé. Sans courrier dans quinze jours, demandez-en un nouveau dans « Vérification », ou écrivez à l’éditeur.')
r('images-module-25/N25.4-fiche-societe-close.html','<b>Société créée</b><span class="t">02/10/2027</span>','<b>Société créée</b><span class="t">19/09/2027</span>')
r('images-module-25/N25.4-fiche-societe-close.html','faute de code au bout de 30 jours','sans abonnement 30 jours après la fin de l’essai')
if ecrire: open('/tmp/claude-0/s/776445562285/scratchpad/sans-code/pages.txt','w').write('\n'.join(sorted(set(ch)))+'\n')
print(len(set(ch)))
