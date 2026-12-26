"""Écrans du livre de police et de « La société » mis d'accord avec LDP22, LDP16, FEL42, INS33 et TEX74. python3 -I ecrans_livre.py [--ecrit]"""
import csv,re,sys,collections
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; W='--ecrit' in sys.argv
L=[r for r in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t')]
T=[('Le responsable, les vendeurs et le cabinet les lisent.','Le responsable et les vendeurs les lisent.'),
 ('Le cabinet rapproche chaque mois le livre du registre des objets et des achats comptabilisés.','Votre cabinet reçoit chaque rachat comme une pièce d’achat, avec le bon signé, sans le numéro de la pièce ; il ne voit pas le livre.'),
 ('Le cabinet contrôle ces registres chaque mois.','Le cabinet ne voit pas ces registres : il lit chaque rachat sous « Factures d’achat », avec son bon de rachat signé.'),
 ('Données personnelles : visibles par la société et son cabinet, conservées dix ans après l’inscription, puis effacées.','Données personnelles gardées dix ans après l’inscription, puis effacées ; votre cabinet ne les voit pas.'),
 ('Données visibles par la société et son cabinet, conservées dix ans, puis effacées.','Données gardées dix ans après l’inscription, puis effacées ; votre cabinet ne les voit pas.'),
 ('(« Ouvrir un livre »)','(« Ouvrir le livre »)'),
 ('seul le propriétaire de la société les change.','le propriétaire de la société, ou un administrateur qu’il y autorise, les change.'),
 ('Elle valide la société, sur pièces','Un nouveau courrier part, ou l’inscription est refusée')]
X=[re.compile(r'<div(?: class="p26-l")?><dt>Contrôle</dt><dd>(?:(?!</dd>).)*</dd></div>',re.S),re.compile(r'<th\b[^>]*>Contrôle</th>'),re.compile(r'<td\b[^>]*data-l="Contrôle"[^>]*>(?:(?!</td>).)*</td>',re.S),re.compile(r'<button\b[^>]*data-v="ctl"[^>]*>(?:(?!</button>).)*</button>',re.S)]
f=[];c=collections.Counter()
for r in L:
    if r['dossier']=='comptable': continue
    p=r['chemin']; t=s=open(E+p,encoding='utf8',newline='').read()
    for a,b in T: c[a[:40]]+=s.count(a); s=s.replace(a,b)
    if 'Contrôlé par le cabinet' in s or 'data-v="ctl"' in s:
        n=[]
        for x in X: s,k=x.subn('',s); n.append(k); c[x.pattern[:30]]+=k
        if 'Contrôlé par le cabinet' in s or not (n[0] or n[1] and n[2]): print('à voir',r['dossier'],r['numero'],p,n,s.count('par le cabinet'))
    if s!=t: f.append((r['dossier'],int(r['numero']),p)); W and open(E+p,'w',encoding='utf8',newline='').write(s)
print(len(f)); [print(v,k) for k,v in c.items()]
for d in ('etablissement','societe','connexion'): print(d,sorted(n for a,n,_ in f if a==d))
