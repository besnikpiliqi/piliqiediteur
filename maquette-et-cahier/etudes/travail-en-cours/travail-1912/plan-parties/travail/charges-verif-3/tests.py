import re,os
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
AV=P+'/travail/charges-correction-2/avant-origine'
AP=P+'/sortie/societe'
N=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lire(d):
    return '\n'.join(open(os.path.join(d,n),encoding='utf-8').read() for n in N if os.path.exists(os.path.join(d,n)))
a,b=lire(AV),lire(AP)
def items(t):
    out=[]
    for m in re.finditer(r'^\s*- (Tests[^:]*|Permis[^:]*|Limites|Doublons|Isolation|Fonction|Concurrence[^:]*|Calculs[^:]*) ?:(.*)$',t,re.M):
        for x in re.split(r' ; ',m.group(2)):
            out.append(x.strip(' .'))
    for m in re.finditer(r'^- (P\d|Et) :(.*)$',t,re.M):
        out.append(m.group(2).strip())
    return out
ia=items(a); bn=re.sub(r'\s+',' ',b)
manq=[x for x in ia if re.sub(r'\s+',' ',x) not in bn]
print('éléments de tests avant',len(ia),'absents mot pour mot après',len(manq))
for x in manq: print(' -',x[:300])
# droits par colonne : table des droits identique ?
def droits(t):
    return re.findall(r'^\| (Voir|Déposer[^|]*|Valider[^|]*|Renvoyer|Corriger[^|]*|Supprimer[^|]*|Types[^|]*|Véhicules[^|]*|État des charges) \|.*$',t,re.M)
da=re.findall(r'^\| (?:Voir|Déposer|Valider|Renvoyer|Corriger|Supprimer|Types|Véhicules|État des charges).*$',a,re.M)
db=re.findall(r'^\| (?:Voir|Déposer|Valider|Renvoyer|Corriger|Supprimer|Types|Véhicules|État des charges).*$',b,re.M)
print('lignes de droits avant',len(da),'après',len(db),'manquantes',[x for x in da if x not in db])
