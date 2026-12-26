from decimal import Decimal as D, ROUND_HALF_UP
def r(x): return D(x).quantize(D('0.01'),ROUND_HALF_UP)
def pr(prix,j,n): return r(D(prix)*j/n)
TX={'20':D('0.20'),'8.5':D('0.085'),'0':D(0)}
def fact(nom,lignes):
    base={}
    for lib,m,t in lignes: base[t]=base.get(t,D(0))+m
    tva={t:r(b*TX[t]) for t,b in base.items()}
    ht=sum(base.values()); tv=sum(tva.values())
    print(f"{nom}: HT {ht} | bases {dict((k,str(v)) for k,v in base.items())} | TVA {dict((k,str(v)) for k,v in tva.items())} = {tv} | TTC {ht+tv}")
    return ht,tv
# Mobile Express novembre (000012) avant / après
nov=[('Complète PAR',D(79),'20'),('MTR',D(20),'20'),('VIN',D(20),'20'),('CRS',D(20),'20'),('SDE',pr(20,19,30),'8.5'),('CAY',pr(20,29,30),'0'),('comptes',D(50),'20'),('factures en plus',D(36),'20'),('au-delà',D('4.20'),'20')]
fact('ME nov avant',nov)
cn=[('caisse PAR',D(20),'20'),('caisse MTR',D(20),'20'),('caisse VIN',D(20),'20'),('caisse CRS',D(20),'20'),('caisse SDE',pr(20,19,30),'8.5'),('caisse CAY',pr(20,29,30),'0')]
fact('ME nov après',nov+cn)
oct_=[('Complète',D(79),'20'),('MTR',D(20),'20'),('VIN',D(20),'20'),('CRS',D(20),'20'),('CRS bis',D(20),'20'),('comptes',D(50),'20'),('fact',D(36),'20')]
fact('ME oct avant',oct_); fact('ME oct après',oct_+[('caisses 4',D(80),'20')])
fact('ME juin-sept après',[('avant',D(196),'20'),('caisses 4',D(80),'20')])
dec=[('Complète',D(79),'20'),('MTR',D(20),'20'),('VIN',D(20),'20'),('SDE',D(20),'8.5'),('CAY',D(20),'0'),('comptes',D(50),'20'),('fact',D(36),'20')]
fact('ME déc prévu avant',dec)
cd=[('c PAR',D(20),'20'),('c MTR',D(20),'20'),('c VIN',D(20),'20'),('c SDE',D(20),'8.5'),('c CAY',D(20),'0')]
fact('ME déc prévu après',dec+cd)
bai=[x for x in dec if x[0]!='fact']+[('fact130',D(26),'20')]
fact('ME baisse avant',bai); fact('ME baisse après',bai+cd)
pa=[('Complète84',D(84),'20')]+[x for x in dec if x[0]!='Complète']
fact('ME prix annoncé avant',pa); fact('ME prix annoncé après',pa+cd)
# année : chaque ligne x12 puis -15 %
def an(lignes):
    l2=[(a,r(m*12*D('0.85')),t) for a,m,t in lignes]; return l2
fact('ME année avant',an(dec)); fact('ME année après',an(dec+cd))
print('année sans remise après', sum(m for a,m,t in dec+cd)*12)
# Boulangerie des Quais : Étendue + Villeurbanne, 06/12 au 31/12
b=[('Étendue',pr(45,26,31),'20'),('VIL',pr(20,26,31),'20')]
fact('BQ 1re facture avant',b); fact('BQ 1re facture après 2 caisses',b+[('c LY2',pr(20,26,31),'20'),('c VIL',pr(20,26,31),'20')])
bc=[('Complète',pr(79,26,31),'20'),('VIL',pr(20,26,31),'20')]
fact('BQ Complète 1re facture avant',bc); fact('BQ Complète 1re facture après',bc+[('c',pr(20,26,31),'20'),('c',pr(20,26,31),'20')])
for nom,m in [('BQ Étendue mois avant',65),('BQ Étendue mois après',105),('BQ Complète mois avant',99),('BQ Complète mois après',139),('Brasserie Complète+PQU+2 caisses',139)]:
    fact(nom,[('x',D(m),'20')])
# Brasserie du Quai : validée 06/12, Complète + PQU + caisses BRA, PQU
br=[('Complète',pr(79,26,31),'20'),('PQU',pr(20,26,31),'20'),('c BRA',pr(20,26,31),'20'),('c PQU',pr(20,26,31),'20')]
fact('Brasserie 1re facture',br)
# Atelier Morel : Complète + 1 compte = 84 ; + caisse ATM
fact('AM mois avant',[('x',D(84),'20')]); fact('AM mois après',[('x',D(84),'20'),('c',D(20),'20')])
fact('AM 01-13/11 avant',[('Complète',pr(79,13,30),'20'),('compte',pr(5,13,30),'20')])
fact('AM 01-13/11 après',[('Complète',pr(79,13,30),'20'),('compte',pr(5,13,30),'20'),('c ATM',pr(20,13,30),'20')])
# Maison Ferrand nov : + caisses LYO (20 %), FDF (8,5 %)
print('MF +', r(20*D('1.2'))+r(20*D('1.085')))
