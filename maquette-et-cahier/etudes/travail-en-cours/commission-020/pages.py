"""Commission à 0,20 € TTC dans les écrans : texte visible seulement, jamais un style, un script ni une police."""
import re,os,sys,html
from decimal import Decimal as D, ROUND_HALF_UP
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ECRIT='--ecrit' in sys.argv
COUPE=re.compile(r'(<style[\s\S]*?</style>|<script[\s\S]*?</script>|data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+)')
def fr(c): return '%d,%02d'%divmod(c,100)
def rd(x): return int(x.quantize(D(1),rounding=ROUND_HALF_UP))
def ht(R,t):
    B=R
    while B+rd(D(B)*t)>R: B-=1
    return B
def cote(motif): return re.compile(r'(?<![0-9,.\u202f\u00a0])'+re.escape(motif)+r'(?![0-9])')
# totaux et versements : le net versé ne change pas, les frais de Stripe d'exemple le gardent
FIXES={
 'N25.16-commissions-totaux-du-mois':[('18,04','16,40'),('12,54','11,40'),('5,50','5,00')],
 'N25.16-vue-du-mois':[('12,54','11,40'),('5,50','5,00')],
 'N25.18-statistiques-jour':[('18,04','16,40')],
 'N25.16-avoir-d-une-commission-remboursee':[('0,18','0,17'),('0,04','0,03')],
 'N24.6-avoir-d-une-commission-remboursee':[('0,18','0,17'),('0,04','0,03'),('0,183333','0,166667')],
 'N24.6-facture-complementaire-des-commissions':[('0,18','0,17'),('0,04','0,03'),('0,183333','0,166667')],
 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du':[('0,18','0,17'),('0,04','0,03'),('12,54','11,40'),('10,83','9,84')],
 'N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres':[('3,08','2,80')],
 'N24.1-fenetre-resilier-abonnement-cabinet-exemple':[('3,08','2,80')],
 'N24.1-onglet-factures-piliqi-cabinet-exemple':[('3,08','2,80')],
 'N24.1-abonnement-cabinet-espace-du-cabinet':[('3,08','2,80')],
 'WC13-reactivation-refusee-depart-en-cours':[('3,08','2,80')],
 'E23.7-':[('27,28','27,40'),('1,32','1,20'),('14,96','15,00'),('0,44','0,40')],
 'N23.10-':[('27,28','27,40'),('1,32','1,20'),('14,96','15,00'),('0,44','0,40'),('22,87','22,93'),('0,66','0,60')],
 'N23.7-banque-societe-apres-affectation':[('27,28','27,40'),('1,32','1,20'),('14,96','15,00'),('0,44','0,40')],
 'R23.2-banque-versement':[('27,50','27,60'),('1,10','1,00')],
}
def facture(s):
    """N24.6, facture des commissions : 57 lignes, montants par différence de cumuls."""
    par={'20 %':['0,166667',42,ht(840,D('0.2')),0,0],'8,5 %':['0,184332',10,ht(200,D('0.085')),0,0]}
    anc={'0,183333':'20 %','0,202765':'8,5 %'}
    n=[0]
    def ligne(m):
        l=m.group(0)
        for a,t in anc.items():
            if a in l:
                p=par[t]; p[3]+=1; v=rd(D(p[2]*p[3])/p[1]); mont=v-p[4]; p[4]=v
                l=l.replace(a,p[0]); l,k=re.subn(r'0,(18|19|20|21)(?=[\s\u00a0\u202f]|&nbsp;)','0,%02d'%mont,l)
                assert k==1,(k,re.sub('<[^>]+>','|',l)); n[0]+=1
        return l
    s=s.replace('0,220000','0,200000')
    for a,b in [('12,54','11,40'),('10,83','9,84'),('7,70','7,00'),('1,54','1,40'),('9,24','8,40'),('2,03','1,84'),('0,17','0,16'),('2,20','2,00'),('1,10','1,00'),('1,71','1,56')]:
        s,k=cote(a).subn('\x00'+b,s); assert k,a; print('   ',a,'->',b,k,';')
    s=re.sub(r'<tr[\s>][\s\S]*?</tr>',ligne,s)
    assert n[0]==52 and par['20 %'][3]==42 and par['8,5 %'][3]==10,(n,par)
    assert par['20 %'][4]==700 and par['8,5 %'][4]==184
    s=re.sub(r'(−|-)0,18(?!\d)',r'\g<1>0,17',s)
    return s.replace('\x00','')
tot=0;pages=[]
for r,ds,fs in os.walk(EC):
    if 'essai-factures-recues' in r: continue
    for f in sorted(fs):
        if not f.endswith('.html') or f.startswith('depart-'): continue
        p=os.path.join(r,f); s=open(p,encoding='utf-8',errors='surrogateescape',newline='').read()
        fx=[v for k,v in FIXES.items() if k in f]; fact='N24.6-facture-des-commissions' in f
        if '0,22' not in s and not fx: continue
        m=COUPE.split(s); av=s; c=0
        for i in range(0,len(m),2):
            t=m[i]
            if fact:
                continue
            for a,b in (fx[0] if fx else []):
                t,k=cote(a).subn(b,t); c+=k
            t,k=cote('0,22').subn('0,20',t); c+=k
            m[i]=t
        if fact:
            corps='\x01'.join(m[0::2]); 
            corps=facture(corps); corps,k=cote('0,22').subn('0,20',corps); c=k+99
            m[0::2]=corps.split('\x01')
        s2=''.join(m)
        if '0,22' in ''.join(x for x in COUPE.split(s2)[1::2] if x.startswith('<script')): print('SCRIPT',f)
        if s2!=av:
            tot+=1; pages.append(p[len(EC):]); print(p[len(EC):],c)
            if ECRIT: open(p,'w',encoding='utf-8',errors='surrogateescape',newline='').write(s2)
open('pages.txt','w').write('\n'.join(pages)+'\n'); print(tot,'pages', 'écrites' if ECRIT else '(essai)')
