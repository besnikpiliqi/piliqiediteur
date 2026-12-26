import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24a')
from commun import *
NB='\u202f'; NBSP='\u00a0'
def val(s):
    s=s.replace(NB,'').replace(NBSP,'').replace(' ','').replace('−','-').replace('€','').replace(',','.')
    return round(float(s)*100)
def fmt(c):
    neg=c<0; c=abs(c); e,ct=divmod(c,100)
    s=f'{e:,}'.replace(',',NB)+f',{ct:02d}'+NBSP+'€'
    return ('−'+s) if neg else s
ICN={'Ventes':'receipt','Achats':'truck','Encaissements':'banknotes','Clôtures de caisse':'calc'}
AIDE={
 'Achats':'Les factures d’achat, les rachats, les factures du dépôt-vente et les avoirs des fournisseurs.',
 'Encaissements':'Les paiements reçus, que l’on filtre par mode de paiement ; chaque ligne dit sa caisse (CA-…).',
 'Clôtures de caisse':'Les clôtures de caisse (tickets Z) : une par journée de vente, par une personne ou automatiquement à minuit.',
 'Ventes':'Les factures, les tickets regroupés par journée avec la clôture de caisse qui les arrête, et les avoirs des clients.'}
RIGHT={'HT','TVA','TTC','Montant','Espèces','Carte bancaire','Paiement en ligne','Total'}
BOLD={'TTC','Montant','Total'}
def strip_svg(s): return re.sub(r'<svg.*?</svg>','',s,flags=re.S)
def parse_tabs(v):
    jx=re.search(r'<div class="jx14" role="tablist">(.*?)</div>(?=<div class="chips14"|<section|$)',v,re.S).group(1)
    out=[]
    for attrs,inner in re.findall(r'<span([^>]*)>(.*?)</span>(?=<span|$)',jx,re.S):
        small=re.search(r'<small>(.*?)</small>',inner).group(1)
        name=strip_svg(re.sub(r'<small>.*?</small>','',inner))
        out.append(dict(on='class="on"' in attrs,ferme='ferme' in attrs,name=name,n=small))
    assert [o['name'] for o in out]==['Ventes','Achats','Encaissements','Clôtures de caisse'],out
    return out
def tabs_html(tabs,client=None):
    s=''
    for o in tabs:
        ic=ico(ICN[o['name']],16)
        if o['ferme']:
            ti=f' title="Non accordé par {client}."' if client else ''
            s+=f'<button type="button" class="ferme" aria-disabled="true"{ti}>{ic}{o["name"]}<span class="n">{o["n"]}</span></button>'
        else:
            s+=f'<button type="button" class="{"on" if o["on"] else ""}" aria-pressed="{"true" if o["on"] else "false"}">{ic}{o["name"]}<span class="n">{o["n"]}</span></button>'
    return f'<div class="cx-seg cpt-j" role="group" aria-label="Journal">{s}</div>'
def parse_table(v):
    a=v.index('<div class="tab13 tab14"')
    tab=v[a:]
    heads=re.findall(r'<span (?:class="r" )?role="columnheader"(?: class="r")?[^>]*>([^<]*)</span>',tab[:tab.index('<div class="tab13__ligne')])
    rows=[]
    for blk in re.split(r'<div class="tab13__ligne[^"]*" role="row">',tab)[1:]:
        d=dict(re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)</div>',blk,re.S))
        rows.append(d)
    return heads,rows
def cell(name,h,etab_col):
    cls=[]; 
    if name=='Pièce':
        m=re.search(r'class="mono13"[^>]*>([^<]*)</span><span class="petit13">([^<]*)</span>',h)
        num,et=m.group(1),m.group(2)
        if etab_col: return f'<td data-l="Pièce"><button type="button" class="cpt-num">{num}</button></td>',et
        return f'<td data-l="Pièce"><span class="cpt-pc"><button type="button" class="cpt-num">{num}</button><span class="petit13">{et}</span></span></td>',et
    if name=='Journal':
        c=re.search(r'class="code13"[^>]*>([^<]*)<',h).group(1)
        return f'<td data-l="Journal"><span class="code13">{c}</span></td>',None
    if name=='Libellé':
        x=re.sub(r'<b style="font-weight:600">(.*?)</b>',r'\1',h)
        return f'<td class="l" data-l="Libellé">{x}</td>',None
    if name=='Nom sur la pièce':
        x=re.sub(r'<b style="font-weight:600">(.*?)</b>',r'\1',h); x=re.sub(r'^<span>(.*)</span>$',r'\1',x)
        return f'<td class="w" data-l="Nom sur la pièce">{x}</td>',None
    if name in RIGHT:
        m=re.search(r'monnaie14">([^<]*)<',h)
        x=m.group(1) if m else h
        x=f'<b>{x}</b>' if (name in BOLD and m) else x
        return f'<td class="r" data-l="{name}">{x}</td>',None
    return f'<td data-l="{name}">{h}</td>',None
def build_card(v,tabs,client,ferme_msg=None):
    """v : vue ancienne à partir de <div class="jx14"."""
    plusieurs='select13' in v_bar
    on=[o for o in tabs if o['on']]
    # corps
    out=f'<section class="cpt-card">'+f'<div class="cpt-hd">{tabs_html(tabs,client if ferme_msg else None)}</div>'
    if ferme_msg is not None:
        return out+ferme_msg+'</section>'
    j=on[0]['name']
    h2=re.search(r'<h2 class="carte__titre">(<svg.*?</svg>)(.*?) <span class="code13">([^<]*)</span></h2>',v,re.S)
    titre,code=h2.group(2),h2.group(3)
    assert titre.startswith(j),(titre,j)
    zip_ico=svg_from(v,'m20.25 7.5-.625 10.632',20); dl_ico=svg_from(v,'M3 16.5v2.25A2.25',20)
    out+=(f'<div class="cpt-hd2"><h3>{ico(ICN[j],20)}{titre}{bulle(AIDE[j],"ce journal")}<span class="code13">{code}</span></h3>'
          f'<div class="cpt-act"><button type="button" class="fi-btn gray sm">{zip_ico}Préparer le ZIP du mois</button><button type="button" class="fi-btn gray sm">{dl_ico}Exporter</button></div></div>')
    ch=re.search(r'<div class="chips14">(.*?)</div>',v,re.S)
    if ch:
        pills=''.join(f'<button type="button" class="cpt-ty{" on" if "on" in a else ""}" aria-pressed="{"true" if "on" in a else "false"}">{x}</button>' for a,x in re.findall(r'<span([^>]*)>([^<]*)</span>',ch.group(1)))
        out+=f'<div class="cpt-tys" role="group" aria-label="Mode de paiement">{pills}</div>'
    heads,rows=parse_table(v)
    cols=list(heads)
    if plusieurs: cols.insert(1+cols.index('Pièce'),'Établissement')
    thead=''.join(f'<th{" class=\"r\"" if c in RIGHT else ""}>{c}</th>' for c in cols)
    trs=''
    for d in rows:
        tds=''
        for c in cols:
            if c=='Établissement': continue
            td,et=cell(c,d[c],plusieurs); tds+=td
            if c=='Pièce' and plusieurs: tds+=f'<td class="e" data-l="Établissement">{et}</td>'
        trs+=f'<tr>{tds}</tr>'
    tot=re.search(r'<div class="total14">(.*?)</div>',v,re.S)
    tfoot=''
    if tot:
        lab=re.search(r'<b>(.*?)</b>',tot.group(1)).group(1)
        spans=[re.sub(r'^(HT|TVA|TTC) ','',x) for x in re.findall(r'<span>(.*?)</span>',tot.group(1))]
        l1,l2=lab.split(' · ',1)
        if 'HT' in cols:
            k=cols.index('HT'); vals=spans; assert len(vals)==3
            tfoot=f'<tr><td colspan="{k}" class="t0"><b>{l1}</b> · {l2}</td>'+''.join(f'<td class="r" data-l="{n}"><b>{x}</b></td>' for n,x in zip(['HT','TVA','TTC'],vals))+'</tr>'
        else:
            k=cols.index('Montant'); x=spans[-1]
            tfoot=f'<tr><td colspan="{k}" class="t0"><b>{l1}</b> · {l2}</td><td class="r" data-l="Montant"><b>{x}</b></td></tr>'
        tfoot=f'<tfoot>{tfoot}</tfoot>'
    out+=f'<div class="cpt-tw"><table class="cpt-t fiches" data-journal="{j.lower()}"><thead><tr>{thead}</tr></thead><tbody>{trs}</tbody>{tfoot}</table></div>'
    bo=re.search(r'<div class="barre-outils"[^>]*>(<a class="bouton bouton--secondaire" href="#">(<svg.*?</svg>)([^<]*)</a>)<span class="petit13">([^<]*)</span></div>',v,re.S)
    if bo:
        out+=f'<div class="cpt-plus"><button type="button" class="fi-btn gray sm">{resize(bo.group(2),20)}{bo.group(3)}</button><span>{bo.group(4)}</span></div>'
    nj=re.search(r'<div class="ajout ajout--sans-marge" data-etiquette="Ajout">(<p class="petit13">.*?</p>)</div>',v,re.S)
    if nj: out+=nj.group(1)
    # note après le total (achats)
    mp=re.search(r'</div><p class="petit13">(Le paiement d’un rachat[^<]*)</p></section>',v)
    if mp: out+=f'<p class="petit13">{mp.group(1)}</p>'
    # TVA déductible par taux (achats), calculée sur les lignes de la page
    if j=='Achats':
        g={}
        for d in rows:
            ht=val(re.search(r'monnaie14">([^<]*)<',d['HT']).group(1))
            m=re.search(r'monnaie14">([^<]*)<',d['TVA'])
            if not m: continue
            tv=val(m.group(1)); taux=round(tv*1000/ht)/10
            b=g.setdefault(taux,[0,0]); b[0]+=ht; b[1]+=tv
        chips=''.join(f'<span class="cpt-tx"><b>{str(p).replace(".0","").replace(".",",")}{NBSP}%</b> base {fmt(b)} · TVA {fmt(t)}</span>' for p,(b,t) in sorted(g.items(),reverse=True))
        out+=f'<div class="cpt-tauxs"><div class="cpt-taux"><span class="l">TVA déductible par taux</span>{chips}</div></div>'
        globals()['TAUX']=g
    # sous14 : tickets d'une clôture
    s14=re.search(r'<div class="sous14"><p class="petit13">(.*?)</p><ul class="liens14">(.*?)</ul><p class="petit13">(.*?)</p></div>',v,re.S)
    if s14:
        lis=''.join(f'<li><button type="button" class="cpt-num">{a}</button><span>{b}</span><span class="m">{c}</span><span class="petit13">{d}</span></li>' for a,b,c,d in re.findall(r'<li><span class="mono13">([^<]*)</span><span>([^<]*)</span><span class="monnaie14">([^<]*)</span><span class="petit13">([^<]*)</span></li>',s14.group(2)))
        out+=f'<div class="cpt-tks"><p class="petit13">{s14.group(1)}</p><ul class="cpt-tkl">{lis}</ul><p class="petit13">{s14.group(3)}</p></div>'
    return out+'</section>'
def vide_html(v):
    m=re.search(r'<div class="vide14">(<svg.*?</svg>)<b>(.*?)</b><span>(.*?)</span></div>',v,re.S)
    return f'<div class="cpt-vide">{resize(m.group(1),20)}<div class="cpt-vt"><b>{m.group(2)}</b><span>{m.group(3)}</span></div></div>'
def vue_nouvelle(t,client=None,ferme=False,suivant=''):
    global v_bar
    i0=t.index('<div class="bar14">'); i=t.index('<div class="jx14"'); j=t.index('</div></main>')
    v_bar=t[i0:i]
    v=t[i:j]
    tabs=parse_tabs(v)
    if ferme:
        card=build_card(v,tabs,client,ferme_msg=vide_html(v)+(suivant or ''))
    else:
        card=build_card(v,tabs,client)
    return i,j,card
