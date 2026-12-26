import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24b')
from commun import *
N='N14.1-ventes-et-achats-mois-par-mois'
t=open(AV+'images-module-14/'+N+'.html',encoding='utf-8').read()
nov=open(EC+'images-module-14/R14.1-mois-par-mois.html',encoding='utf-8').read()
mod=open(W+'W24b/modele-mois.html',encoding='utf-8').read()
k=t.rfind('<main'); j=t.index('</main>')
main=t[k:j]
a=main.index('<div class="tiles">')
assert main.endswith('</section></div></div>')
old=main[a:-len('</div></div>')]
tiles=re.findall(r'<div class="tl">([^<]*)</div><div class="tv">([^<]*)</div><div class="ts">([^<]*)</div>',old)
T={l:(v,s) for l,v,s in tiles}
assert list(T)==['Ventes HT','TVA collectée','Stock à la fin du mois','Marge à 20 %']
btn=re.search(r'<p><button type="button" class="b q">(Voir l’état du stock à une date)</button></p>',old).group(1)
rows=re.findall(r'<tr><td class="" data-l="Mois">([^<]*)</td>(.*?)</tr>',old,re.S)
assert len(rows)==11
def cents(s): return round(float(s.replace('\u202f','').replace('\u00a0','').replace(' ','').replace('€','').replace(',','.'))*100)
trs=''; verif=[]
for mois,cells in rows:
    d=dict(re.findall(r'<td class="(?:num)?" data-l="([^"]*)">([^<]*)</td>',cells))
    tds=f'<td data-l="Mois"><b style="font-weight:600">{mois}</b></td>'
    for c in ['Ventes HT','TVA collectée','Achats HT','Charges','Stock fin de mois']:
        tds+=f'<td class="r" data-l="{c}">{d[c]}</td>'
    v=d['À vérifier']
    if v=='—': tds+='<td data-l="À vérifier"><span class="gris14">—</span></td>'
    else: tds+=f'<td data-l="À vérifier"><span class="pastille pastille--attention"><span class="pastille__point"></span>{v}</span></td>'
    trs+=f'<tr>{tds}</tr>'
    if mois=='Novembre 2027': NOV=d
assert NOV['Ventes HT']==T['Ventes HT'][0] and NOV['TVA collectée']==T['TVA collectée'][0] and NOV['Stock fin de mois']==T['Stock à la fin du mois'][0]
ACH=NOV['Achats HT']
ths=''.join(f'<th{" class=\"r\"" if c else ""}>{n}</th>' for c,n in [(0,'Mois'),(1,'Ventes HT'),(1,'TVA collectée'),(1,'Achats HT'),(1,'Charges'),(1,'Stock fin de mois'),(0,'À vérifier')])
chart=svg_from(nov,'M3 13.125C3 12.504',20)
iconT=re.search(r'<section class="cpt-card"><div class="cpt-hd2"><h3>(<svg.*?</svg>)Mois par mois · exercice 2027',nov,re.S).group(1)
tab_title_icon=iconT
def kpi(lab,val,sub): return f'<div class="cpt-k"><span class="l">{lab}</span><span class="v">{val}</span><span class="s">{sub}</span></div>'
ks=('<section class="cpt-ks" aria-label="Le mois en bref">'
 +kpi('Ventes HT',T['Ventes HT'][0],T['Ventes HT'][1])
 +kpi('TVA collectée',T['TVA collectée'][0],T['TVA collectée'][1])
 +kpi('Achats HT',ACH,'novembre 2027')
 +kpi('Stock à la fin du mois',T['Stock à la fin du mois'][0],T['Stock à la fin du mois'][1])
 +kpi('Marge à 20 %',T['Marge à 20 %'][0],T['Marge à 20 %'][1])+'</section>')
def rb(lab,val): return f'<button type="button" class="cpt-r"><span class="l">{lab}</span><span class="v">{val}</span></button>'
mic=re.search(r'<span class="cpt-mic">(<svg.*?</svg>)</span>',nov,re.S).group(1)
blocs=(f'<div class="cpt-blk"><h4>{ico("receipt",16)}Ventes</h4>{rb("Ventes du mois",T["Ventes HT"][0]+" HT")}'
  f'<p class="cpt-tvl">TVA collectée : <span><b>{T["TVA collectée"][0]}</b></span></p></div>'
 f'<div class="cpt-blk"><h4>{ico("truck",16)}Achats</h4>{rb("Achats du mois",ACH+" HT")}</div>'
 f'<div class="cpt-blk cpt-verif ok"><h4>{ico("checkc",16)}Rien à vérifier</h4></div>')
carte=(f'<section class="cpt-card cpt-etab"><div class="cpt-mh"><span class="cpt-mic">{mic}</span><div><h3>Nantes · Talensac</h3><p>Nantes · NTE</p></div>'
 f'<span class="cpt-mt">{T["Ventes HT"][0]} <small>HT vendus</small></span></div><div class="cpt-blks">{blocs}</div></section>')
titre=(f'<div class="cpt-hd2"><h3>{chart}Novembre 2027, tel que la société le compte'
 +bulle('Les chiffres viennent des journaux de la société, sans brouillon : ce que vous lisez ici est ce que la déclaration de TVA reprendra.','les chiffres du mois',True)+'</h3></div>')
m1=re.search(r'<div class="barre-outils"><a class="bouton bouton--secondaire" href="#">(<svg.*?</svg>)Voir l’état du stock à une date</a>',nov,re.S)
bo=f'<div class="cpt-plus"><button type="button" class="fi-btn gray sm">{resize(m1.group(1),20)}{btn}</button></div>'
tableau=(f'<section class="cpt-card"><div class="cpt-hd2"><h3>{resize(tab_title_icon,20)}Mois par mois · exercice 2027</h3></div>'
 f'<div class="cpt-tw defile"><table class="cpt-t fiches"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div></section>')
frag=f'<div class="cpt-pg">{titre}{ks}<div class="cpt-etabs-g">{carte}</div>{bo}{tableau}</div>'
nt=t[:k]+main[:a]+frag+'</div></div>'+t[j:]
nt=ajoute_style(nt,css_commun()+'\n.cpt-plus{justify-content:flex-start}\n@media (min-width:641px){.cpt-ks{grid-template-columns:repeat(5,minmax(0,1fr))}}\n@media (max-width:640px){.cpt-ks .cpt-k:last-child{grid-column:1/-1}}')
nt=met_bande(nt,LI_VUE)
assert nt.rstrip().endswith('</html>')
ecrit(EC+'images-module-14/'+N+'.html',nt)
print('ok',len(t),len(nt),ACH)
