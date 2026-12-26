import re,sys,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
AV=W+'W24a2/avant/'
NBSP='\u00a0'; NB='\u202f'
def lire(p): return open(p,encoding='utf-8').read()
def ecrire(p,t): open(p,'w',encoding='utf-8').write(t)
mod=lire(W+'W24a/modele-achats.html')
PJ={}
for cls,svg,txt in re.findall(r'<span class="cpt-pj([^"]*)"[^>]*>(<svg.*?</svg>)([^<]*)</span>',mod,re.S):
    PJ[txt]=svg
assert set(PJ)=={'Électronique','Manquante','Jointe'},PJ.keys()
CSS='''
.cpt-t td .mono{font-size:12px}
.cpt-t td .cpt-pj svg{flex:none}
.cpt-t td.v{padding:0}
@media (min-width:641px){
.cpt-t.fiches{font-size:13px}
.cpt-t.fiches th,.cpt-t.fiches td{padding-left:6px;padding-right:6px}
.cpt-t.fiches th{white-space:normal;vertical-align:bottom;line-height:1.25;font-size:12px}
.cpt-t.fiches td.l{min-width:0;max-width:150px}
.cpt-t.fiches td.w{min-width:0;max-width:110px}
.cpt-t.fiches td.e{min-width:0;max-width:96px}
.cpt-t.fiches td.f{white-space:normal;min-width:0;max-width:96px;line-height:1.3}
.cpt-t.fiches td.c{white-space:normal;min-width:0;max-width:92px;line-height:1.3;font-size:12.5px}
.cpt-t.fiches td.k{white-space:normal;min-width:0;max-width:60px;line-height:1.3}
.cpt-t.fiches td.l .pastille{border-radius:10px;font-size:11px;line-height:1.3;padding:3px 8px;align-items:flex-start}
.cpt-t.fiches .cpt-num{font-size:12px}
.cpt-t.fiches .code13{padding:0 5px;font-size:11px}
.cpt-t.fiches .cpt-pj{font-size:12.5px;gap:3px}
.cpt-t.fiches .chip.s{white-space:normal;font-size:11px;padding:1px 6px}
.cpt-t.fiches[data-journal^="cl"]{font-size:12px}
.cpt-t.fiches[data-journal^="cl"] th{font-size:11.5px}
.cpt-t.fiches[data-journal^="cl"] th,.cpt-t.fiches[data-journal^="cl"] td{padding-left:5px;padding-right:5px}
.cpt-t.fiches[data-journal^="cl"] td.e{max-width:84px}
.cpt-t.fiches[data-journal^="cl"] td.c{max-width:78px;font-size:11.5px}
.cpt-t.fiches[data-journal^="cl"] .chip.s{display:inline-block;font-size:10px;padding:1px 3px;text-align:left;line-height:1.3}
.cpt-t.fiches[data-journal^="cl"] .cpt-num{font-size:11px}
.cpt-t.fiches[data-journal^="cl"] .code13{padding:0 4px;font-size:10.5px}
}
@media (max-width:640px){.cpt-t.fiches td.v{display:none}}
'''
def met_style(t):
    assert 'id="w24a2"' not in t
    t=t.replace('<div class="cpt-tw">','<div class="cpt-tw defile">')
    i=t.index('</head>')
    return t[:i]+'<style id="w24a2">'+CSS+'</style>'+t[i:]
def met_bande(t,li):
    k='<ul class="annotation__liste">'
    assert t.count(k)==1
    a=t.index(k)+len(k)
    return t[:a]+li+t[a:]
def parse(table):
    heads=re.findall(r'<th[^>]*>([^<]*)</th>',table)
    tb=re.search(r'<tbody>(.*?)</tbody>',table,re.S).group(1)
    rows=[]
    for tr in re.findall(r'<tr>(.*?)</tr>',tb,re.S):
        rows.append({m.group(2):m.group(3) for m in re.finditer(r'<td([^>]*)data-l="([^"]*)">(.*?)</td>',tr,re.S)})
    return heads,rows
def val(s):
    s=re.sub(r'<[^>]+>','',s)
    neg='−' in s or s.strip().startswith('-')
    s=re.sub(r'[^\d,]','',s).replace(',','.')
    c=round(float(s)*100)
    return -c if neg else c
def fmt(c):
    neg=c<0; c=abs(c); e,ct=divmod(c,100)
    s=f'{e:,}'.replace(',',NB)+f',{ct:02d}'+NBSP+'€'
    return ('−'+s) if neg else s
def th(c,r=False): return f'<th class="r">{c}</th>' if r else f'<th>{c}</th>'
def table_re(t):
    return re.search(r'<table class="cpt-t fiches" data-journal="[^"]*">.*?</table>',t,re.S)
FOURN={'RB-NTE-2027-0412':None,'F-2027-0988':'DEO-2111-5524','RB-NTE-2027-0413':None,'RB-NTE-2027-0415':None,
 'DV-NTE-2027-0031':None,'DV-NTE-2027-0032':None,'AV-2027-0044':'DEO-AV-2111-0147','F-2027-1011':'CC-2111-0387'}
PJV={'RB-NTE-2027-0412':'Jointe','F-2027-0988':'Électronique','RB-NTE-2027-0413':'Jointe','RB-NTE-2027-0415':'Manquante',
 'DV-NTE-2027-0031':'Jointe','DV-NTE-2027-0032':'Manquante','AV-2027-0044':'Jointe','F-2027-1011':'Manquante'}
def pj_html(v):
    if v=='Électronique': return f'<span class="cpt-pj" title="Facture électronique reçue par la plateforme">{PJ[v]}{v}</span>'
    if v=='Manquante': return f'<span class="cpt-pj manque">{PJ[v]}{v}</span>'
    return f'<span class="cpt-pj">{PJ[v]}{v}</span>'
def achats(t):
    m=table_re(t); tab=m.group(0)
    heads,rows=parse(tab)
    assert heads==['Date','Pièce','Journal','Libellé','Nom sur la pièce','HT','TVA','TTC'],heads
    cols=['Date','Pièce','Journal','Libellé','Nom sur la pièce','N° du fournisseur','HT','TVA','TTC','Pièce jointe']
    thead=''.join(th(c,c in('HT','TVA','TTC')) for c in cols)
    tb=''
    for d in rows:
        num=re.search(r'cpt-num">([^<]*)<',d['Pièce']).group(1)
        manque='manquant' in d['Libellé']
        assert (PJV[num]=='Manquante')==(manque or num=='F-2027-1011'),num
        cls={'Date':'','Pièce':'','Journal':'','Libellé':' class="l"','Nom sur la pièce':' class="w"','HT':' class="r"','TVA':' class="r"','TTC':' class="r"'}
        tds=''
        for c in cols:
            if c=='N° du fournisseur':
                f=FOURN[num]; x=f'<span class="mono">{f}</span>' if f else '<span class="gris14">—</span>'
                tds+=f'<td class="f" data-l="{c}">{x}</td>'
            elif c=='Pièce jointe':
                tds+=f'<td data-l="{c}">{pj_html(PJV[num])}</td>'
            else:
                tds+=f'<td{cls[c]} data-l="{c}">{d[c]}</td>'
        tb+=f'<tr>{tds}</tr>'
    ft=re.search(r'<tfoot>(.*?)</tfoot>',tab,re.S).group(1)
    ft=ft.replace('colspan="5"','colspan="6"')
    assert ft.endswith('</td></tr>')
    ft=ft[:-len('</tr>')]+'<td class="v"></td></tr>'
    new=f'<table class="cpt-t fiches" data-journal="achats"><thead><tr>{thead}</tr></thead><tbody>{tb}</tbody><tfoot>{ft}</tfoot></table>'
    return t[:m.start()]+new+t[m.end():]
def encaissements(t,total_paiements,total_contre):
    m=table_re(t); tab=m.group(0)
    heads,rows=parse(tab)
    assert heads==['Date','Pièce','Journal','Mode','Libellé','Montant'],heads
    groupes=[]; idx={}
    for d in rows:
        k=(d['Date'],d['Mode'])
        contre=d['Libellé'].startswith('Contre-passation')
        code=re.search(r'code13">([^<]*)<',d['Journal']).group(1)
        if k not in idx:
            idx[k]=len(groupes); groupes.append(dict(date=d['Date'],mode=d['Mode'],journal=code,p=0,c=0,mt=0,txt=[]))
        g=groupes[idx[k]]
        if contre: g['c']+=1
        else: g['p']+=1
        g['mt']+=val(d['Montant']); g['txt'].append(re.sub(r'<[^>]+>','',d['Montant']))
        assert code==g['journal']
    cols=['Date','Journal','Mode de paiement','Paiements','Contre-passations','Montant']
    thead=''.join(th(c,c in('Paiements','Contre-passations','Montant')) for c in cols)+'<th aria-label="Ouvrir la fenêtre des encaissements"></th>'
    tb=''
    ph=lambda n: f'<span class="gris14">{n}</span>' if n==0 else str(n)
    for g in groupes:
        mt=g['txt'][0] if len(g['txt'])==1 else fmt(g['mt'])
        assert val(mt)==g['mt']
        tb+=(f'<tr><td data-l="Date">{g["date"]}</td><td data-l="Journal"><span class="code13">{g["journal"]}</span></td>'
             f'<td data-l="Mode de paiement">{g["mode"]}</td><td class="r" data-l="Paiements">{ph(g["p"])}</td>'
             f'<td class="r" data-l="Contre-passations">{ph(g["c"])}</td><td class="r" data-l="Montant"><b>{mt}</b></td>'
             f'<td data-l="Détail"><button type="button" class="cpt-num">Voir</button></td></tr>')
    ft=re.search(r'<tfoot>(.*?)</tfoot>',tab,re.S).group(1)
    lab=re.search(r'<td colspan="5" class="t0">(.*?)</td>',ft).group(1)
    mont=re.search(r'<td class="r" data-l="Montant">(.*?)</td>',ft).group(1)
    ftn=(f'<tr><td colspan="3" class="t0">{lab}</td><td class="r" data-l="Paiements"><b>{total_paiements}</b></td>'
         f'<td class="r" data-l="Contre-passations"><b>{total_contre}</b></td><td class="r" data-l="Montant">{mont}</td><td class="v"></td></tr>')
    new=f'<table class="cpt-t fiches" data-journal="encaissements"><thead><tr>{thead}</tr></thead><tbody>{tb}</tbody><tfoot>{ftn}</tfoot></table>'
    return t[:m.start()]+new+t[m.end():],groupes
AUTEUR={('Paris 11e · Oberkampf','02/11/2027'):'A. Morin',('Montreuil · Croix-de-Chavaux','02/11/2027'):'R. Diallo',
        ('Vincennes · Château','02/11/2027'):'T. Girard',('Paris 11e · Oberkampf','03/11/2027'):None}
def clotures(t):
    m=table_re(t); tab=m.group(0)
    heads,rows=parse(tab)
    pel='Paiement en ligne' in heads
    base=['Date','Pièce','Établissement','Journal','Tickets','Espèces','Carte bancaire']+(['Paiement en ligne'] if pel else [])+['Total']
    assert heads==base,heads
    modes=['Espèces','Carte bancaire']+(['Paiement en ligne'] if pel else [])
    cols=['Date','Pièce','Établissement','Journal','Tickets','Ventes nettes TTC']+modes+['Encaissé','Clôture']
    R={'Ventes nettes TTC','Espèces','Carte bancaire','Paiement en ligne','Encaissé'}
    thead=''.join(th(c,c in R) for c in cols)
    tb=''; sums={c:0 for c in R if pel or c!='Paiement en ligne'}
    for d in rows:
        enc=sum(val(d[x]) for x in modes); assert enc==val(d['Total']),d
        et=re.sub(r'<[^>]+>','',d['Établissement']); dt=re.sub(r'<[^>]+>','',d['Date'])
        a=AUTEUR[(et,dt)]
        cl=f'Clôturée par {a}' if a else '<span class="chip s">Automatique, à minuit</span>'
        tds=''
        for c in cols:
            if c=='Ventes nettes TTC': tds+=f'<td class="r" data-l="{c}"><b>{fmt(enc)}</b></td>'; sums[c]+=enc
            elif c=='Encaissé': tds+=f'<td class="r" data-l="{c}">{fmt(enc)}</td>'; sums[c]+=enc
            elif c=='Clôture': tds+=f'<td class="c" data-l="{c}">{cl}</td>'
            elif c in modes: tds+=f'<td class="r" data-l="{c}">{d[c]}</td>'; sums[c]+=val(d[c])
            else:
                cls=' class="e"' if c=='Établissement' else (' class="k"' if c=='Tickets' else '')
                tds+=f'<td{cls} data-l="{c}">{d[c]}</td>'
        tb+=f'<tr>{tds}</tr>'
    n=len(rows)
    fts=''.join(f'<td class="r" data-l="{c}"><b>{fmt(sums[c])}</b></td>' for c in ['Ventes nettes TTC']+modes+['Encaissé'])
    ft=f'<tr><td colspan="5" class="t0"><b>Total</b> · {n} clôtures</td>{fts}<td class="v"></td></tr>'
    new=f'<table class="cpt-t fiches" data-journal="clôtures de caisse"><thead><tr>{thead}</tr></thead><tbody>{tb}</tbody><tfoot>{ft}</tfoot></table>'
    return t[:m.start()]+new+t[m.end():],n,sums
LI_PRINC=lambda cols:f'<li><b>Corrigé le 21/12/2026</b> · colonnes de l’écran d’origine ajoutées ({cols}), en plus de celles de l’écran modernisé (cabinet-hors-des-etablissements.md l. 23).</li>'
LI_FOND='<li><b>Corrigé le 21/12/2026</b> · le fond reprend le journal refait avec les colonnes de l’écran d’origine ; la fenêtre ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>'
def vue(t): return t[t.index('<div class="bar14">'):t.index('</main>')]
def main():
    sel=sys.argv[1:]
    ok=lambda n: not sel or n in sel
    n='R14.1-journal-achats'
    if ok(n):
        t=lire(AV+'images-module-14/'+n+'.html'); t=achats(t); t=met_style(t)
        t=met_bande(t,LI_PRINC('« N° du fournisseur » et « Pièce jointe »'))
        ecrire(EC+'images-module-14/'+n+'.html',t); print('ok',n)
    for dos,n,tp,tc in [('images-module-14','R14.1-journal-encaissements',158,0),('images-module-23','R23.1-ventes-et-achats-encaissements-paiement-en-ligne',160,1)]:
        if ok(n):
            t=lire(AV+dos+'/'+n+'.html'); t,g=encaissements(t,tp,tc); t=met_style(t)
            t=met_bande(t,LI_PRINC('une ligne par journée et par mode, avec « Paiements », « Contre-passations » et le lien « Voir »'))
            ecrire(EC+dos+'/'+n+'.html',t); print('ok',n,len(g),'lignes')
    for dos,n in [('images-module-14','R14.1-journal-clotures'),('images-module-23','R23.1-ventes-et-achats-clotures-paiement-en-ligne')]:
        if ok(n):
            t=lire(AV+dos+'/'+n+'.html'); t,nn,s=clotures(t); t=met_style(t)
            t=met_bande(t,LI_PRINC('« Ventes nettes TTC », « Encaissé » et « Clôture », avec la ligne de total'))
            ecrire(EC+dos+'/'+n+'.html',t); print('ok',n,nn,{k:fmt(v) for k,v in s.items()})
    for n,base in [('R14.1-fenetre-facture-d-achat','R14.1-journal-achats'),('R14.1-fenetre-facture-d-achat-piece-manquante','R14.1-journal-achats'),('R14.1-fenetre-rachat','R14.1-journal-achats'),('R14.1-fenetre-piece-en-question','R14.1-journal-achats'),('R14.1-fenetre-encaissements','R14.1-journal-encaissements')]:
        if ok(n):
            t=lire(AV+'images-module-14/'+n+'.html')
            nb=lire(EC+'images-module-14/'+base+'.html')
            i=t.index('<div class="bar14">'); j=t.index('</main>')
            t=t[:i]+vue(nb)+t[j:]
            t=met_style(t); t=met_bande(t,LI_FOND)
            ecrire(EC+'images-module-14/'+n+'.html',t); print('ok',n)
main()
