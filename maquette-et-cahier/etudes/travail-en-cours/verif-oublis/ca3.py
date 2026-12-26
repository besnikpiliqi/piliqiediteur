"""Tableau des lignes de la CA3 : Société 614 (ajouté) et 611 (accordé à son calcul). Une fois."""
import sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='--ecrit' in sys.argv
def e(c): s=f'{abs(c)//100:,}'.replace(',','\u202f')+f',{abs(c)%100:02d}'; return s+'\u00a0€'
A1,A2,A3,B2,B4=8309693,40000,100000,252000,60000
coll,marge,ces,auto=1627800,34137,8000,82400
due=coll+marge+ces+auto; ded=339400+278680
def table(titre,credit,phrase):
    L=[('','A1','Ventes et prestations de services','Le total hors taxes de ce que la société a vendu sur la période, dont la marge des occasions.',A1,None),
    ('','A2','Autres opérations imposables','Un bien de la société vendu et des cadeaux.',A2,None),
    ('','A3','Services achetés hors de France','Vous en devez la TVA vous-même (autoliquidation).',A3,None),
    ('','B2','Achats dans l’Union européenne','Vous en devez la TVA vous-même (autoliquidation).',B2,None),
    ('','B4','Achats en France à un fournisseur établi ailleurs','Vous en devez la TVA vous-même (autoliquidation).',B4,None),
    ('','E2','Autres opérations non imposables','Occasions : la part du prix de vente qui n’est pas de la marge (le prix d’achat, ou tout le prix d’un objet vendu à perte).',292000,None),
    ('','08','Taux normal de 20 %','Dont la marge hors taxes des occasions : 1\u202f706,93\u00a0€.',A1+A2+A3+B2+B4,due),
    ('sub','16','Total de la TVA brute due','La TVA facturée aux clients (et autoliquidée) : elle appartient à l’État.',None,due),
    ('','17','Dont TVA des achats dans l’Union européenne','Comprise dans la ligne 16.',None,50400),
    ('','19','TVA déductible sur immobilisations','Aucun investissement sur la période.',None,0),
    ('','20','TVA déductible sur autres biens et services','La TVA payée sur les achats et les charges, règles de récupération appliquées.',None,ded),
    ('','22','Report du crédit de TVA de la période précédente','Part refusée en la forme d’une demande de remboursement.' if credit else 'Pas de crédit à reporter.',None,credit),
    ('sub','23','Total de la TVA déductible','',None,ded+credit),
    ('sub','28','TVA nette due','',None,due-ded-credit),
    ('tot','32','Total à payer',phrase,None,due-ded-credit)]
    h=f'<section class="card"><div class="ch"><h3>{titre}</h3></div><div class="tw"><table class="t ca3"><thead><tr><th>Ligne</th><th>Libellé, et ce qu’elle veut dire</th><th class="num">Base HT</th><th class="num">TVA</th></tr></thead><tbody>'
    for c,n,t,x,b,v in L:
        h+=f'<tr class="{c}"><td class="mono">{n}</td><td><b>{t}</b>'+(f'<small class="blk ex">{x}</small>' if x else '')+f'</td><td class="num">{e(b) if b is not None else ""}</td><td class="num">{e(v) if v is not None else ""}</td></tr>'
    return h+'</tbody></table></div></section>',due-ded-credit
p='images-module-1d/images-module-10-E10.3-tva-copiee-du-cabinet.html'; s=open(EC+p,encoding='utf-8').read()
i=s.index('<section class="card"><div class="ch"><h3>Déclaration CA3 · calculée'); j=s.index('</section>',i)+10
t,n=table('Déclaration CA3 · calculée en direct depuis la comptabilité',0,'Prélevé sur le compte de la société à l’échéance.'); assert n==1134257
s=s[:i]+t+s[j:]
if W: open(EC+p,'w',encoding='utf-8').write(s)
p='images-module-10/E10.3-tva-sans-cabinet.html'; s=open(EC+p,encoding='utf-8').read()
a='<div class="grid g2w"><div class="col"><section class="card"><div class="ch"><h3>Comment ce montant est calculé'
assert s.count(a)==1 and 'calculée en direct depuis vos pièces' not in s
t,n=table('Déclaration CA3 · calculée en direct depuis vos pièces validées',40000,'À recopier sur impots.gouv.fr, arrondi à l’euro, puis à payer par votre société.'); assert n==1094257
s=s.replace(a,'<div class="grid g2w">'+t+a[len('<div class="grid g2w">'):])
if W: open(EC+p,'w',encoding='utf-8').write(s)
print('ok')
