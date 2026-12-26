import re,glob,sys,os
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ec='--ecrit' in sys.argv
T={}
for l in open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>7 and c[1].isdigit(): T[(c[0],int(c[1]))]=c[7]
S='(?:[ \u00a0\u202f]|&nbsp;)'
def rx(t): return re.sub(r'(\\ )',lambda m:S,re.escape(t))
CH={}
def lire(p): return CH.get(p) or open(E+p,encoding='utf-8').read()
def decoupe(s): return re.split(r'(<style[\s\S]*?</style>|<script[\s\S]*?</script>)',s)
def sub(p,a,b,n=None,brut=False,flags=0):
    s=lire(p); P=decoupe(s); k=0
    for i in range(0,len(P),2):
        P[i],c=re.subn(a if brut else rx(a),(lambda m:b) if not callable(b) else b,P[i],flags=flags); k+=c
    if n is not None and k!=n: raise SystemExit(f'{p}: {a[:60]} trouvé {k}, attendu {n}')
    if k: CH[p]=''.join(P)
    return k
s_=lambda n:T[('societe',n)]
# 1. DSN : au plus tard le ; espèces ; 4e acompte
for p in sorted(glob.glob(E+'images-module-*/*.html')):
    r=p[len(E):]; b=os.path.basename(p)
    if b.startswith('depart'): continue
    t=open(p,encoding='utf-8').read()
    if 'DSN' in t:
        sub(r,'(DSN(?:(?!avant'+S+'le)[\\s\\S]){0,260}?)avant'+S+'le(?='+S+r'(?:15|05|5)[/ ])',lambda m:m.group(1)+'au plus tard le',brut=True)
    if 'Bureau' in t: sub(r,'CB Fournitures Bureau Express','Retrait d’espèces · fonds de caisse')
    if 'n°4' in t: sub(r,'(sociétés n°4(?:(?!</li>|</tr>)[\\s\\S]){0,500}?)3'+S+'470(?=(?:,00)?'+S+'€)',lambda m:m.group(1)+'800',brut=True)
sub(T[('comptable',374)],'3 470,00 €','800,00 €',1)
# 2. comptes
sub(s_(866),'value="613"','value="6511"',1); 
sub(s_(738),'>651<','>6511<',1)
sub(s_(833),'Décision de l’associé unique du 03/12/2027','Décision du gérant du 03/12/2027',1)
sub(s_(834),'décision de l’associé unique','décision du gérant',1)
sub(s_(834),'value="Décision de l’associé unique"','value="Décision du gérant"')
sub(s_(834),'decision-associe-unique-2027-12-03.pdf','decision-du-gerant-2027-12-03.pdf',1)
sub(s_(835),'Payé le 15/12/2027 · 10 000,00 €','Payé le 15/12/2027 · 10 000,00 € brut',1)
sub(s_(673),'avis-taxe-salaires-2027.pdf','declaration-2502-2027.pdf',1)
for n in range(803,812): sub(s_(n),'Agencement de l’établissement de Vincennes','Comptoirs et mobilier de Vincennes')
for n in (807,811): sub(s_(n),'<option>2154 · Matériel industriel</option>','<option>2154 · Matériel industriel</option><option>2181 · Agencements et installations</option><option>2182 · Matériel de transport</option><option>205 · Logiciels et licences</option>',1)
for n in (852,856):
    sub(s_(n),'2050 · bilan passif','2051 · bilan passif'); sub(s_(n),r'2058-A · résultat fiscal(</td><td[^>]*>Déficits)',lambda m:'2058-B · déficits'+m.group(1),brut=True)
# 3. CA3 à l'euro : le tableau des lignes seulement
def euro(p):
    s=lire(p)
    def tab(m):
        t=m.group(0)
        if 'class="mono">16<' not in t: return t
        def r(k):
            x=int(re.sub(r'\D','',k.group(1))); y=(x+50)//100
            return f'{y:,}'.replace(',','\u202f')+'\u00a0€'
        lig=re.split(r'(?=<tr)',t); o=[]
        for l in lig:
            l=re.sub(r'(?<=class="num">)(\d[\d \u00a0\u202f]*,\d\d)'+S+'€',r,l); o.append(l)
        return ''.join(o)
    P=decoupe(s)
    for i in range(0,len(P),2): P[i]=re.sub(r'<table[\s\S]*?</table>',tab,P[i])
    if ''.join(P)!=s: CH[p]=''.join(P); return 1
for n in (614,646): print('CA3',n,euro(s_(n)))
# 4. impôt sur les sociétés dans les travaux et les comptes annuels
for n in range(858,868):
    p=s_(n); s=lire(p); i=s.find('Dotations aux amortissements de 2027'); j=s.rfind('<tr',0,i); k=s.find('</tr>',i)+5; L=s[j:k]
    N=L.replace('Dotations aux amortissements de 2027','Impôt sur les sociétés de 2027').replace('Comptes 681 · Tableau des immobilisations de 2027','Comptes 695, 444 · Votre estimation de 2027 ; à valider en dernier')
    N=re.sub('11'+S+'162,42','40\u202f025,00',N); assert N.count('40\u202f025,00')==1 and '695, 444' in N
    f=s.find('</tbody>',k); CH[p]=s[:f]+N+s[f:]
for n in (849,850,854,855,857):
    p=s_(n)
    a=sub(p,'177 097,92','137\u202f072,92'); b=sub(p,'36 248,55','76\u202f273,55')
    s=lire(p); i=s.find('Charges financières'); j=s.rfind('<tr',0,i); k=s.find('</tr>',i)+5; L=s[j:k]
    N=re.sub('1'+S+'881,41','40\u202f025,00',L.replace('Charges financières','Impôt sur les bénéfices')); assert '40\u202f025,00' in N
    CH[p]=s[:k]+N+s[k:]; print('comptes',n,a,b)
# 5. banque : vers un compte
p=s_(787); sub(p,'value="4711 · Opérations bancaires à classer"','value="530 · Caisse"',1)
sub(p,r'Aucun document ne correspond : l’opération va au compte 4711[^<]*','Aucun document ne correspond : l’opération se classe sur un compte. Espèces : 530 ; remise de chèques : 5112 ; virement entre deux comptes de la société : 58. Un doute ? Choisissez « Mettre en attente ».',brut=True) or print('787 texte ?')
sub(s_(795),'Facture du fournisseur attendue, demandée au client le 02/12.','Caisse qui a reçu ces espèces à confirmer, demandé au responsable le 02/12.') or print('795 ?')
# 6. charges : immobilisation, trajet du propriétaire
CHP='<label class="fi-fld"><span class="lb">Compte du bien</span><span class="fi-in"><select><option>2183 · Matériel de bureau et informatique</option><option>2184 · Mobilier</option><option selected="">2154 · Matériel industriel</option><option>2181 · Agencements et installations</option><option>2182 · Matériel de transport</option><option>205 · Logiciels et licences</option></select></span></label><label class="fi-fld"><span class="lb">Date de mise en service</span><span class="fi-in"><input type="date" value="2027-11-24"/></span></label><label class="fi-fld"><span class="lb">Durée d’amortissement (années)</span><span class="fi-in"><input inputmode="numeric" type="text" value="5"/></span></label>'
for n in (475,485):
    p=s_(n); s=lire(p); m=list(re.finditer(r'<div class="fi-fld"><label class="fi-chk"><input checked="" type="checkbox"\s*/?><span>Immobilisation[\s\S]*?</span></div>',s)); assert len(m)==1,(n,len(m))
    e=m[0].end(); CH[p]=s[:e]+CHP+s[e:]
for n in (495,496,497):
    p=s_(n); s=lire(p); i=s.find('Ajouter une charge</button>'); assert i>0; j=s.rfind('<button',0,i); k=i+len('Ajouter une charge</button>')
    B=s[j:k].replace('Ajouter une charge','Ajouter un trajet').replace('data-a="chadd"','data-a="trajet"').replace('class="fi-btn"','class="fi-btn gray"')
    CH[p]=s[:k]+B+s[k:]
# 7. livre-journal du BNC, bilan d'ouverture
p=s_(723); s=lire(p); i=s.find('Télécharger le livre-journal</a>'); assert i>0; j=s.rfind('<a ',0,i)
A=s[j:i]+'Livre-journal des recettes et des dépenses</a>'
CH[p]=s[:j]+re.sub(r'<path d="[^"]*"/>','<path d="M8.25 6.75h12M8.25 12h12m-12 5.25h12M3.75 6.75h.007v.008H3.75V6.75Zm0 5.25h.007v.008H3.75V12Zm0 5.25h.007v.008H3.75v-.008Z"/>',A)+s[j:]
p=s_(687); s=lire(p); i=s.find('Changer la tenue</a>'); k=i+len('Changer la tenue</a>'); j=s.rfind('<a ',0,i)
A=re.sub(r'<path d="[^"]*"/>','<path d="M8.25 6.75h12M8.25 12h12m-12 5.25h12M3.75 6.75h.007v.008H3.75V6.75Zm0 5.25h.007v.008H3.75V12Zm0 5.25h.007v.008H3.75v-.008Z"/>',s[j:i])+'Bilan d’ouverture</a>'
CH[p]=s[:k]+A+s[k:]
inv={}
for (d,n),p in T.items(): inv.setdefault(p,[]).append((d,n))
G={}
for p in CH:
    for d,n in inv.get(p,[('hors',0)]): G.setdefault(d,[]).append(n)
print(len(CH),{d:sorted(v) for d,v in G.items()})
if ec:
    for p,s in CH.items(): open(E+p,'w',encoding='utf-8').write(s)
    open('/tmp/claude-0/s/776445562285/scratchpad/aide-compta/ecrans.txt','w').write('\n'.join(CH))
