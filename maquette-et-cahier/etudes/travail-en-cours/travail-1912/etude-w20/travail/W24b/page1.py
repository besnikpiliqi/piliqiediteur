import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24b')
from commun import *
N='R14.1-mois-par-mois-exercice'
t=open(AV+'images-module-14/'+N+'.html',encoding='utf-8').read()
nov=open(EC+'images-module-14/R14.1-mois-par-mois.html',encoding='utf-8').read()
mod=open(W+'W24b/modele-mois.html',encoding='utf-8').read()
i=t.index('<div class="bar14">'); j=t.index('</main>')
v=t[i:j]
a=v.index('<section class="carte">')
head=v[:a]                       # bar14 + mois14 : inchangés
old=v[a:]
assert old.endswith('</section></div>')
# chiffres de la page
ch=re.findall(r'chiffre__libelle">([^<]*)</span><span class="chiffre__valeur">([^<]*)</span><span class="chiffre__detail">([^<]*)</span>',old)
D={l:(x,d) for l,x,d in ch}
assert list(D)==['Ventes HT de l’exercice','TVA collectée','Stock au 03/12/2027','Marge à 20 %'],list(D)
gris=re.search(r'<p class="ligne-grise" style="margin-top:12px">(<svg.*?</svg>)(.*?)</p>',old,re.S)
# mois : ventes, tva, achats, charges, à vérifier lus dans le tableau de la page
rows=re.findall(r'<b style="font-weight:600">([^<]*)</b></div>((?:<div data-l=.*?</div>)+?)</div>',old,re.S)
def cents(s): return round(float(s.replace('\u202f','').replace('\u00a0','').replace(' ','').replace('€','').replace(',','.'))*100)
vent=tva=ach=0; verif=[]
for mois,cells in re.findall(r'<div class="tab13__ligne" role="row"><div data-l="Mois" role="cell"><b style="font-weight:600">([^<]*)</b></div>(.*?)</div></div>(?=<div class="tab13__ligne"|</div></section>)',old,re.S):
    d=dict(re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)</div>',cells+'</div>',re.S))
    g=lambda k:cents(re.search(r'monnaie14">([^<]*)<',d[k]).group(1))
    vent+=g('Ventes HT'); tva+=g('TVA collectée'); ach+=g('Achats HT')
    m=re.search(r'(\d+) à vérifier',d['À vérifier'])
    if m: verif.append((mois,int(m.group(1))))
assert vent==cents(D['Ventes HT de l’exercice'][0]),vent
assert tva==cents(D['TVA collectée'][0]),tva
print('achats',eur(ach),verif)
NV=sum(n for _,n in verif); assert NV==8
def kpi(lab,val,sub): return f'<div class="cpt-k"><span class="l">{lab}</span><span class="v">{val}</span><span class="s">{sub}</span></div>'
ks=('<section class="cpt-ks cpt-ks5" aria-label="L’exercice en bref">'
 +kpi('Ventes HT de l’exercice',D['Ventes HT de l’exercice'][0],D['Ventes HT de l’exercice'][1])
 +kpi('TVA collectée',D['TVA collectée'][0],D['TVA collectée'][1])
 +kpi('Achats HT',eur(ach),'11 mois lus')
 +kpi('Stock au 03/12/2027',D['Stock au 03/12/2027'][0],D['Stock au 03/12/2027'][1])
 +kpi('Marge à 20 %',D['Marge à 20 %'][0],D['Marge à 20 %'][1])+'</section>')
def rb(lab,val): return f'<button type="button" class="cpt-r"><span class="l">{lab}</span><span class="v">{val}</span></button>'
warn=re.search(r'<div class="cpt-blk cpt-verif w"><h4>(<svg.*?</svg>)',mod,re.S).group(1)
mic=re.search(r'<span class="cpt-mic">(<svg.*?</svg>)</span>',nov,re.S).group(1)
store=mic
blocs=(f'<div class="cpt-blk"><h4>{ico("receipt",16)}Ventes</h4>{rb("11 mois lus",D["Ventes HT de l’exercice"][0]+" HT")}'
  f'<p class="cpt-tvl">TVA collectée : <span><b>{D["TVA collectée"][0]}</b></span></p></div>'
 f'<div class="cpt-blk"><h4>{ico("truck",16)}Achats</h4>{rb("11 mois lus",eur(ach)+" HT")}</div>'
 f'<div class="cpt-blk cpt-verif w"><h4>{warn}À vérifier</h4><ul>'+''.join(f'<li>{m} : {n} à vérifier</li>' for m,n in verif)+'</ul></div>')
carte=(f'<section class="cpt-card cpt-etab"><div class="cpt-mh"><span class="cpt-mic">{mic}</span><div><h3>Lyon 3e · Guillotière</h3><p>Lyon · LYN</p></div>'
 f'<span class="cpt-mt">{D["Ventes HT de l’exercice"][0]} <small>HT vendus</small></span></div><div class="cpt-blks">{blocs}</div></section>')
chart=re.search(r'<h2 class="carte__titre">(<svg.*?</svg>)Exercice 2027, tel que',old,re.S).group(1)
titre=(f'<div class="cpt-hd2"><h3>{resize(chart,20)}Exercice 2027, tel que la société le compte'
 +bulle('Les chiffres viennent des journaux de la société, sans brouillon : ce que vous lisez ici est ce que la déclaration de TVA reprendra.','les chiffres de l’exercice',True)
 +'</h3><div class="seg14" style="margin:0"><span>Mois</span><span class="on">Exercice</span></div></div>')
gl=f'<p class="ligne-grise">{gris.group(1)}{gris.group(2)}</p>'
# boutons et tableau : repris tels quels de la vue « Mois » (même tableau, mêmes boutons)
bo=re.search(r'<div class="barre-outils">.*?</div>(?=<section class="cpt-card"><div class="cpt-hd2"><h3>[^<]*<svg)',nov,re.S)
bo=re.search(r'<div class="barre-outils"><a class="bouton bouton--secondaire" href="#">.*?Exporter</a></div>',nov,re.S).group(0)
ta=nov.rfind('<section class="cpt-card"><div class="cpt-hd2"><h3>'); tb=nov.index('</section>',ta)+len('</section>')
tableau=nov[ta:tb]
assert 'Mois par mois · exercice 2027' in tableau
frag=f'<div class="cpt-pg">{titre}{ks}<div class="cpt-etabs-g">{carte}</div>{gl}{bo}{tableau}</div>'
nt=t[:i]+head+frag+t[j:]
css=re.search(r'<style id="w23b">\n(.*?)\n</style>',nov,re.S).group(1)
css=css.replace('@media (min-width:641px){.cpt-ks{grid-template-columns:repeat(4,minmax(0,1fr))}}','@media (min-width:641px){.cpt-ks{grid-template-columns:repeat(4,minmax(0,1fr))}.cpt-ks5{grid-template-columns:repeat(5,minmax(0,1fr))}}')
assert 'cpt-ks5' in css
css+='\n.cpt-ks5 .v{font-size:clamp(18px,2vw,22px)}\n@media (max-width:640px){.cpt-ks5 .cpt-k:last-child{grid-column:1/-1}}'
nt=ajoute_style(nt,css)
nt=met_bande(nt,LI_VUE,[('<li><b>Note</b> · même tableau que la page précédente ; seul le haut change.</li>','<li><b>Note</b> · même tableau que la page précédente ; seuls les chiffres du haut et la carte de l’établissement changent.</li>')])
assert nt.rstrip().endswith('</html>')
ecrit(EC+'images-module-14/'+N+'.html',nt)
print('ok',len(t),len(nt))
