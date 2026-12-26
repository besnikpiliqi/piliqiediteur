"""Carte « TVA à payer » des tableaux de bord : titre, montant, « période · estimation » ; le calcul est dans la bulle « i ».
Usage : corrige_carte_tva.py --essai | --ecrit"""
import csv,glob,html,re,sys
from multiprocessing import Pool
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'
CSS='<style data-style="carte-tva">.bulle-calcul{display:grid;grid-template-columns:minmax(0,1fr) auto;row-gap:4px;margin:0;font-variant-numeric:tabular-nums}.bulle-calcul dt,.bulle-calcul dd{margin:0}.bulle-calcul dd{text-align:right;padding-left:16px;white-space:nowrap}.bulle-calcul .tot{font-weight:600;border-top:1px solid var(--ring);padding-top:4px}.bulle-i__texte .gris{color:var(--tx3)}.pg-ch .bulle-i{margin:-3px 0 -3px 4px}</style>'
M=r'-?−?\s?[\d\u202f\u00a0 ]*\d(?:,\d\d)?[\u202f\u00a0 ]€'
def bloc(b,i):
    n=0
    for x in re.finditer(r'<div\b|</div>',b[i:]):
        n+=1 if x[0]!='</div>' else -1
        if n==0: return i+x.end()
def cts(s): 
    s=re.sub(r'[\s€]','',s).replace('−','-'); a,_,c=s.partition(','); v=abs(int(a or 0))*100+int((c or '00').ljust(2,'0')); return -v if s.startswith('-') else v
def sans(p): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<svg.*?</svg>|<[^>]*>','',p,flags=re.S))).strip()
def corrige(t):
    d=t.find('<body'); b=t[d:]; notes=[]
    m=re.search(r'<div class="pg-ch[^"]*" data-chiffre="tva">',b)
    if m:
        f=bloc(b,m.start()); c=b[m.start():f]
        if 'bulle-i' not in c:
            l=re.search(r'<div class="l">(.*?)</div>',c,re.S)[1]; titre=sans(l)
            v=re.search(r'<div class="v"[^>]*>.*?</div>',c,re.S)[0]; reste=c[c.find(v)+len(v):-6]
            per='trimestre' if 'trimestre' in titre else 'mois'
            L=[]; txt=sans(re.sub(r'</div>','\n',reste)); P=[sans(x) for x in re.findall(r'<div class="p"[^>]*>(.*?)</div>',reste,re.S)]
            col=ded=tva=cre=est=None; nd=False
            for p in P:
                a=re.search('collectée ('+M+') − déductible ('+M+')',p)
                if a: col,ded=a[1],a[2]
                a=re.search('TVA du (?:mois|trimestre) ('+M+') − crédit reporté ('+M+')( \\(non déclaré\\))?',p)
                if a: tva,cre,nd=a[1],a[2],bool(a[3])
                a=re.search('estimation avec les charges à valider : (.*)',p)
                if a: est=a[1]
            badge=[sans(x) for x in re.findall(r'<span class="fi-badge[^"]*">(.*?)</span>',reste,re.S)]
            corps=''
            if col:
                mt=tva or sans(v)
                if cts(col)-cts(ded)!=cts(mt): notes.append(f'collectée {col} − déductible {ded} ≠ {mt}')
                corps+=f'<dt>TVA collectée</dt><dd>{col}</dd><dt>− TVA déductible</dt><dd>{ded}</dd>'
                if cre:
                    if cts(tva)-cts(cre)!=cts(sans(v)): notes.append(f'{tva} − {cre} ≠ {sans(v)}')
                    corps+=f'<dt class="tot">TVA du {per}</dt><dd class="tot">{tva}</dd><dt>− Crédit reporté</dt><dd>{cre}</dd>'
                corps+=f'<dt class="tot">= À payer</dt><dd class="tot">{sans(v)}</dd>'
                corps=f'<dl class="bulle-calcul">{corps}</dl>'
            ph=[]
            if any('à indiquer' in x for x in badge): ph.append('Crédit de départ : à indiquer.')
            if any('à vérifier' in x for x in badge): ph.append('Crédit de départ : à vérifier.')
            if est: ph.append(f'Avec les charges à valider : {est}.')
            ph.append('Estimation calculée depuis vos ventes, vos achats et vos charges validées.' if col else 'Estimation calculée comme la TVA de la période : livraisons au mois de leur livraison, services au mois de leurs encaissements.')
            corps+=''.join(f'<p{" class=\"gris\"" if k==len(ph)-1 else ""}{" style=\"margin-top:8px\"" if k==0 and col else ""}>{x}</p>' for k,x in enumerate(ph))
            if P and not col: notes.append('ligne non lue : '+' / '.join(P))
            t1=re.sub(r'\s*<span title=.*','',l,flags=re.S).rstrip()
            b=b[:m.start()]+re.match(r'<div[^>]*>',c)[0]+f'<div class="l">{t1} <details class="bulle-i"><summary class="bulle-i__bouton" aria-label="Calcul de la TVA à payer">i</summary><div class="bulle-i__texte" role="note">{corps}</div></details></div>{v}</div>'+b[f:]
    m=re.search(r'<div class="pg-ch[^"]*" data-chiffre="tva">',b)
    if m:
        f=bloc(b,m.start()); c=b[m.start():f]; n=c
        l=re.search(r'<div class="l">TVA à payer \(estimation\) · (.*?) (<details.*</details>)</div>(<div class="v"[^>]*>)(.*?)</div>',c,re.S)
        if l:
            cr=l[4].startswith('Crédit '); n=c[:l.start()]+f'<div class="l">{"Crédit de TVA" if cr else "TVA à payer"} {l[2]}</div>{l[3]}{l[4][7:] if cr else l[4]}</div><div class="p" data-tva="periode">{sans(l[1])} · estimation</div>'+c[l.end():]
            if cr: n=n.replace('Calcul de la TVA à payer','Calcul du crédit de TVA')
        b=b[:m.start()]+n+b[f:]
    if re.search(r'class="pg-ch[^"]*" data-chiffre="tva"',b):
        k=re.search(r'<div class="piliqi-credit__message[^"]*" data-message-de-la-tva=',b)
        if k: b=b[:k.start()]+b[bloc(b,k.start()):]; notes.append('bandeau retiré')
    h=t[:d]
    if re.search(r'data-chiffre="tva"',b): h=re.sub(r'<style data-style="carte-tva">.*?</style>','',h,flags=re.S).replace('</head>',CSS+'</head>',1)
    return h+b,notes
def traite(a):
    p,ecrit=a; t=open(p,encoding='utf-8').read(); n,notes=corrige(t)
    if n!=t and ecrit: open(p,'w',encoding='utf-8').write(n)
    c=''; b=n[n.find('<body'):]; m=re.search(r'<div class="pg-ch[^"]*" data-chiffre="tva">',b); reste=False
    if m: c=b[m.start():bloc(b,m.start())]; reste=bool(re.search(r'class="pa?"(?! data-tva="periode")|<button|title=',c)) or len(re.findall('data-tva="periode"',c))!=1
    return p,n!=t,notes,sans(c),reste
if __name__=='__main__':
    P=[r['chemin'].replace('en-cours/','') for r in csv.DictReader(open(R+'plan-parties/donnees/ecrans-presents.tsv',encoding='utf-8'),delimiter='\t')]
    P=[E+(p if p.endswith('.html') else p+'.html') for p in P]+glob.glob(R+'ecrans-manquants/ED*/pages/*.html')
    X=Pool(8).map(traite,[(p,'--ecrit' in sys.argv) for p in P],20)
    G=[x for x in X if x[1]]; print(len(G),'pages ;',sum(1 for x in X if x[3]),'cartes ; reste hors bulle :',sum(x[4] for x in X))
    f={}
    for p,_,n,c,_ in G: f.setdefault(re.sub(r'\d[\d\u202f\u00a0 ]*(,\d\d)?','N',c),[]).append((p[len(R):],c))
    for k,v in f.items(): print(len(v),v[0][0],'\n   ',v[0][1])
    for p,_,n,_,_ in X:
        if n: print('NOTE',p[len(E):] if p.startswith(E) else p[len(R):],n)
    if '--ecrit' in sys.argv: open('/dev/shm/ed/captures.txt','w').write(''.join(x[0][len(E):]+'\n' for x in G if x[0].startswith(E)))
