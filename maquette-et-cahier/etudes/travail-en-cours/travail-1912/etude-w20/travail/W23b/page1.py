import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23b')
from commun import *
N='R14.1-journal-ventes'
t=open(AV+N+'.html',encoding='utf-8').read()
# --- lignes de l'ancien tableau
a=t.index('<div class="tab13__ligne"'); b=t.index('</div><div class="total14">')
rows=re.findall(r'<div class="tab13__ligne" role="row">(.*?)</div></div>(?=<div class="tab13__ligne"|$)',t[a:b+6],re.S) if False else None
blocks=t[a:b+6].split('<div class="tab13__ligne" role="row">')[1:]
L=[]
for blk in blocks:
    cells=re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)</div>(?=<div data-l=|</div>$|$)',blk,re.S)
    d=dict(cells)
    g=lambda k:d[k]
    date=g('Date')
    pm=re.search(r'class="mono13"[^>]*>([^<]*)</span><span class="petit13">([^<]*)</span>',g('Pièce'))
    piece,etab=pm.group(1),pm.group(2)
    code=re.search(r'class="code13"[^>]*>([^<]*)<',g('Journal')).group(1)
    lm=re.search(r'<b[^>]*>([^<]*)</b>(?:<span class="petit13">([^<]*)</span>)?',g('Libellé'))
    lib=lm.group(1)+(('<span class="petit13">'+lm.group(2)+'</span>') if lm.group(2) else '')
    nm=re.search(r'<span class="gris14">([^<]*)</span>',g('Nom sur la pièce'))
    nom,gris=(nm.group(1),True) if nm else (re.search(r'<b[^>]*>([^<]*)</b>',g('Nom sur la pièce')).group(1),False)
    ht,tva,ttc=[re.search(r'monnaie14">([^<]*)<',g(k)).group(1) for k in ('HT','TVA','TTC')]
    L.append((date,piece,etab,code,lib,nom,gris,ht,tva,ttc))
assert len(L)==10,len(L)
tot=re.search(r'<div class="total14"><b>(Total · 60 lignes)</b><span>HT ([^<]*)</span><span>TVA ([^<]*)</span><span>TTC ([^<]*)</span></div>',t)
pager=re.search(r'Afficher les 40 lignes suivantes de la page</a><span class="petit13">(Page 1 sur 2)</span>',t)
assert tot and pager
# --- onglets journaux (nombres de la page)
jx=re.search(r'<div class="jx14" role="tablist">(.*?)</div>',t).group(1)
onglets=re.findall(r'<span( class="on")?>([^<]*)<small>(\d+)</small></span>',jx)
assert [o[1] for o in onglets]==['Ventes','Achats','Encaissements','Clôtures de caisse'],onglets
icn={'Ventes':'receipt','Achats':'truck','Encaissements':'banknotes','Clôtures de caisse':'calc'}
segs=''.join(f'<button type="button" class="{"on" if on else ""}" aria-pressed="{"true" if on else "false"}">{ico(icn[n],16)}{n}<span class="n">{k}</span></button>' for on,n,k in onglets)
# --- taux et territoires de la page
tx=t[t.index('TVA collectée par taux et par territoire'):]
terr=re.findall(r'<p class="terr14">([^<]*)</p><div class="taxes14">(.*?)</div></section>|<p class="terr14">([^<]*)</p><div class="taxes14">(.*?)</div>(?=<p class="terr14">|</section>)',tx,re.S)
parts=re.split(r'<p class="terr14">',tx)[1:]
T=[]
for p in parts:
    nom=p[:p.index('</p>')]
    chips=re.findall(r'<div><b>([^<]*)</b><span>base ([^<]*)</span><span>TVA ([^<]*)</span></div>',p)
    T.append((nom,chips))
assert len(T)==2 and len(T[0][1])==3 and len(T[1][1])==2
# --- icônes de la page
zip_ico=svg_from(t,'m20.25 7.5-.625 10.632',20); dl_ico=svg_from(t,'M3 16.5v2.25A2.25',20); chev=svg_from(t,'m6 9 6 6 6-6',20)
# --- fragment
trs=''
for (date,piece,etab,code,lib,nom,gris,ht,tva,ttc) in L:
    trs+=(f'<tr><td data-l="Date">{date}</td><td data-l="Pièce"><button type="button" class="cpt-num">{piece}</button></td>'
          f'<td class="e" data-l="Établissement">{etab}</td><td data-l="Journal"><span class="code13">{code}</span></td>'
          f'<td class="l" data-l="Libellé"><span>{lib}</span></td><td class="w" data-l="Nom sur la pièce">{"<span class=\"gris14\">"+nom+"</span>" if gris else nom}</td>'
          f'<td class="r" data-l="HT">{ht}</td><td class="r" data-l="TVA">{tva}</td><td class="r" data-l="TTC"><b>{ttc}</b></td></tr>')
cols=['Date','Pièce','Établissement','Journal','Libellé','Nom sur la pièce','HT','TVA','TTC']
thead=''.join(f'<th{" class=\"r\"" if c in ("HT","TVA","TTC") else ""}>{c}</th>' for c in cols)
tfoot=(f'<tr><td colspan="6" class="t0"><b>Total</b> · 60 lignes</td><td class="r" data-l="HT"><b>{tot.group(2)}</b></td>'
       f'<td class="r" data-l="TVA"><b>{tot.group(3)}</b></td><td class="r" data-l="TTC"><b>{tot.group(4)}</b></td></tr>')
aide='Les factures, les tickets regroupés par journée avec la clôture de caisse qui les arrête, et les avoirs des clients.'
taux=f'<div class="cpt-tauxs"><div class="cpt-taux"><span class="l">TVA collectée par taux et par territoire{bulle("Chaque taux se lit à part pour chaque territoire : ils ne vont pas sur la même ligne de la CA3.","la TVA par territoire")}</span></div>'
for nom,chips in T:
    taux+=f'<div class="cpt-taux"><span class="terr">{nom}</span>'+''.join(f'<span class="cpt-tx"><b>{p}</b> base {bs} · TVA {tv}</span>' for p,bs,tv in chips)+'</div>'
taux+='</div>'
frag=(f'<section class="cpt-card" data-journal="ventes"><div class="cpt-hd"><div class="cx-seg cpt-j" role="group" aria-label="Journal">{segs}</div></div>'
 f'<div class="cpt-hd2"><h3>{ico("receipt",20)}Ventes · novembre 2027{bulle(aide,"ce journal")}<span class="code13">VT</span></h3>'
 f'<div class="cpt-act"><button type="button" class="fi-btn gray sm">{zip_ico}Préparer le ZIP du mois</button><button type="button" class="fi-btn gray sm">{dl_ico}Exporter</button></div></div>'
 f'<div class="cpt-tw"><table class="cpt-t fiches" data-journal="ventes"><thead><tr>{thead}</tr></thead><tbody>{trs}</tbody><tfoot>{tfoot}</tfoot></table></div>'
 f'<div class="cpt-plus"><button type="button" class="fi-btn gray sm">{chev}Afficher les 40 lignes suivantes de la page</button><span>{pager.group(1)}</span></div>'
 f'{taux}</section>')
i=t.index('<div class="jx14"'); j=t.index('</div></main>')
nt=t[:i]+frag+t[j:]
nt=ajoute_style(nt,CSS_COMMUN)
nt=met_bande(nt,[
 ('la colonne d’établissement devient une ligne sous le numéro de la pièce, avec le code du journal (VT-LYO, VT-FDF) en colonne à part.',
  'la colonne d’établissement reprend sa place entre la pièce et le journal, puisque le lien en ouvre plusieurs, avec le code du journal (VT-LYO, VT-FDF) en colonne à part.'),
 ('journaux en onglets à puces de nombre, tableau qui devient des fiches au téléphone.','journaux en onglets à puces de nombre, dans une seule carte avec leur tableau, qui devient des fiches au téléphone.'),
],None)
open(EC+'images-module-14/'+N+'.html','w',encoding='utf-8').write(nt)
print('ok',len(nt))
