import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23b')
from commun import *
N='R14.1-mois-par-mois'
t=open(AV+N+'.html',encoding='utf-8').read()
# icônes et morceaux de la page
a=t.index('<section class="carte">',t.index('class="mois14"')); b=t.index('</div></main>')
old=t[a:b]
chart=svg_from(old,'M3 13.125C3 12.504',20)
secs=old.split('</section><section class="carte">')
assert len(secs)==2
s1,s2=secs
# chiffres de la page
ch=re.findall(r'chiffre__libelle">([^<]*)</span><span class="chiffre__valeur">([^<]*)</span><span class="chiffre__detail">([^<]*)</span>',s1)
D={l:(v,d) for l,v,d in ch}
assert list(D)==['Ventes HT','TVA collectée','Stock à la fin du mois','Marge à 20 %'],list(D)
phrase=re.search(r'<p class="petit13">(Les montants de ce mois[^<]*)</p>',s1).group(1)
bout=re.search(r'<div class="barre-outils" style="margin-top:12px">(.*?)</div>$',s1,re.S).group(1)
assert 'Voir l’état du stock à une date' in bout and 'Exporter' in bout
# tableau de l'exercice (tel quel, en table)
head=re.findall(r'<span role="columnheader"( class="r")?>([^<]*)</span>',s2)
assert [h[1] for h in head]==['Mois','Ventes HT','TVA collectée','Achats HT','Charges','Stock fin de mois','À vérifier']
lignes=s2.split('<div class="tab13__ligne" role="row">')[1:]
trs=''
for l in lignes:
    cells=re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)</div>(?=<div data-l=|</div>|$)',l,re.S)
    assert len(cells)==7,len(cells)
    tds=''
    for k,(lab,v) in enumerate(cells):
        if lab=='Mois': tds+=f'<td data-l="{lab}"><b style="font-weight:600">{re.search(r"<b[^>]*>([^<]*)</b>",v).group(1)}</b></td>'
        elif lab=='À vérifier':
            if 'pastille' in v: tds+=f'<td data-l="{lab}">{re.search(r"(<span class=.pastille.*?</span></span>)",v).group(1) if False else v}</td>'
            else: tds+=f'<td data-l="{lab}"><span class="gris14">—</span></td>'
        else: tds+=f'<td class="r" data-l="{lab}">{re.search(r"monnaie14.>([^<]*)<",v).group(1)}</td>'
    trs+=f'<tr>{tds}</tr>'
ths=''.join(f'<th{" class=\"r\"" if c else ""}>{n}</th>' for c,n in head)
# ---- chiffres ajoutés (en centimes), voir donnees-fixes
VENTES_HT=4129866; TVA_COL=784674; ACH_HT=2147530
fa_ht,tk_ht,av_ht=1784216,2380640,-34990
assert fa_ht+tk_ht+av_ht==VENTES_HT
t20,t55=627739,156935; assert t20+t55==TVA_COL
ach_f,ach_a=2165530,-18000; assert ach_f+ach_a==ACH_HT
d20,d55=417806,3218; TVA_DED=d20+d55; assert TVA_DED==421024
ECART=TVA_COL-TVA_DED; assert ECART==363650
ENC=4682010
modes=[('Carte bancaire',2811460),('Espèces',986230),('Virement',723120),('Chèque',161200)]
assert sum(m[1] for m in modes)==ENC
def kpi(lab,val,sub,bl=''):
    return f'<div class="cpt-k"><span class="l">{lab}{bl}</span><span class="v">{val}</span><span class="s">{sub}</span></div>'
ecart_b=bulle('Une indication seulement, sur les pièces des établissements : la déclaration se prépare dans l’onglet TVA, avec les autres charges.','Écart de TVA')
ks=('<section class="cpt-ks" aria-label="Le mois en bref">'
 +kpi('Ventes HT',D['Ventes HT'][0],'avoirs clients déduits')
 +kpi('TVA collectée',D['TVA collectée'][0],D['TVA collectée'][1])
 +kpi('Achats HT',eur(ACH_HT),'avoirs fournisseur déduits')
 +kpi('TVA déductible',eur(TVA_DED),f'20 %{NBSP}: {eur(d20)} · 5,5 %{NBSP}: {eur(d55)}')
 +kpi('Écart de TVA',eur(ECART),'collectée moins déductible',ecart_b)
 +kpi('Encaissé',eur(ENC),'tous modes')
 +kpi('Stock à la fin du mois',D['Stock à la fin du mois'][0],D['Stock à la fin du mois'][1])
 +kpi('Marge à 20 %',D['Marge à 20 %'][0],D['Marge à 20 %'][1])+'</section>')
assert D['Ventes HT'][0]==eur(VENTES_HT) and D['TVA collectée'][0]==eur(TVA_COL)
def rb(lab,val): return f'<button type="button" class="cpt-r"><span class="l">{lab}</span><span class="v">{val}</span></button>'
def tvl(lab,items): return f'<p class="cpt-tvl">{lab} : '+''.join(f'<span>{p} <b>{eur(v)}</b></span>' for p,v in items)+'</p>'
blocs=(f'<div class="cpt-blk"><h4>{ico("receipt",16)}Ventes</h4>{rb("89 factures",eur(fa_ht)+" HT")}{rb("69 tickets sur 26 journées",eur(tk_ht)+" HT")}{rb("5 avoirs clients",eur(av_ht)+" HT")}{tvl("TVA collectée",[("20 %",t20),("5,5 %",t55)])}</div>'
 f'<div class="cpt-blk"><h4>{ico("banknotes",16)}Encaissements</h4>'+''.join(rb(m,eur(v)) for m,v in modes)+'</div>'
 f'<div class="cpt-blk"><h4>{ico("calc",16)}Caisse</h4>{rb("26 clôtures sur 26 journées de vente","toutes par une personne")}</div>'
 f'<div class="cpt-blk"><h4>{ico("truck",16)}Achats</h4>{rb("13 factures d’achat",eur(ach_f)+" HT")}{rb("1 avoir fournisseur",eur(ach_a)+" HT")}{tvl("TVA déductible",[("20 %",d20),("5,5 %",d55)])}</div>'
 f'<div class="cpt-blk cpt-verif ok"><h4>{ico("checkc",16)}Rien à vérifier</h4></div>')
carte=(f'<section class="cpt-card cpt-etab"><div class="cpt-mh"><span class="cpt-mic">{ICO["store"]}</span><div><h3>Lyon 3e · Guillotière</h3><p>Lyon · LYN</p></div>'
 f'<span class="cpt-mt">{eur(VENTES_HT)} <small>HT vendus</small></span></div><div class="cpt-blks">{blocs}</div></section>')
titre=(f'<div class="cpt-hd2"><h3>{chart}Novembre 2027, tel que la société le compte'
 +bulle('Les chiffres viennent des journaux de la société, sans brouillon : ce que vous lisez ici est ce que la déclaration de TVA reprendra.','les chiffres du mois',True)
 +'</h3><div class="seg14" style="margin:0"><span class="on">Mois</span><span>Exercice</span></div></div>')
tableau=(f'<section class="cpt-card"><div class="cpt-hd2"><h3>{ico("calc",20) if False else ""}'
 f'<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+re.search(r'<svg class="i"[^>]*>(<path d="M3.375 19.5h17.25.*?</svg>)',s2,re.S).group(1)
 +f'Mois par mois · exercice 2027</h3></div><div class="cpt-tw"><table class="cpt-t fiches"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div></section>')
frag=(f'<div class="cpt-pg">{titre}{ks}<div class="cpt-etabs-g">{carte}</div><p class="petit13">{phrase}</p><div class="barre-outils">{bout}</div>{tableau}</div>')
nt=t[:a]+frag+t[b:]
nt=ajoute_style(nt,CSS_COMMUN)
nt=met_bande(nt,[],None)
# ligne « Données fixes » de la bande
fin='</ul></aside>'
assert nt.count(fin)==1
nt=nt.replace(fin,'<li><b>Données fixes</b> · chiffres ajoutés pour novembre 2027 de 0633 : TVA déductible, écart de TVA, encaissé et détail de l’établissement Lyon 3e · Guillotière (donnees-fixes-des-images.md, « W23b · Mois par mois de 0633, novembre 2027 »).</li>'+fin)
open(EC+'images-module-14/'+N+'.html','w',encoding='utf-8').write(nt)
print('ok',len(nt))
