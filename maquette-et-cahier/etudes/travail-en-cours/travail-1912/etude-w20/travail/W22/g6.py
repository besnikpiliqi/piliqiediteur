import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib3 import *
def contenu_de(page):
    s=lire(page); j=s.rfind('</style>'); i=s.index('<p class="roles-ici13">',j); e=s.index('</p>',i)+4
    return s[e:s.rfind('</div></main>')]
PAUL='Paul R., chef de mission'; INES='Inès B., collaboratrice comptable'; CLAIRE='Claire D., signataire'; SARAH='Sarah V., assistante'
def eur(c,signe=False):
    neg=c<0; a=abs(c); e,cc=divmod(a,100)
    s='{:,}'.format(e).replace(',',' ')+',%02d €'%cc
    return ('−' if neg else ('+' if (signe and c!=0) else ''))+s
def pct(v):
    s=('%.1f'%abs(v)).replace('.',',')
    return ('−' if v<0 else ('+' if v>0 else ''))+s+' %'
# ---------------------------------------------------------------- données de la feuille Trésorerie 2027
LIG=[('512000','Banque Exemple · compte courant',14231840,9687015),('511200','Chèques à encaisser',645000,312000),('512200','Banque Exemple · épargne',1240000,1240000),('530000','Caisse',212000,198000)]
JUST={'512000':'Solde conforme au relevé de novembre ; rapprochement arrêté au 30/11/2027, écart nul.','511200':'Chèques remis en banque en novembre, crédités début décembre.','512200':'Virement vers l’épargne confirmé par le client le 02/12/2027.'}
PAST={'À justifier':'attention','Justifiée':'ok','Sous le seuil':'neutre','Point en suspens':'info'}
def lignes_tab(scen,lecture,lig=LIG,a1='2027',a0='2026'):
    etats={'cours':{'512000':'À justifier','511200':'À justifier','512200':'Point en suspens','530000':'Sous le seuil'}}
    st=etats['cours'] if scen in('cours','apres-justif') else {'512000':'Justifiée','511200':'Justifiée','512200':'Justifiée','530000':'Sous le seuil'}
    if scen=='apres-justif': st=dict(st); st['512000']='Justifiée'
    rows=[]
    for c,i,s1,s0 in lig:
        e=st[c]
        var=s1-s0; p=(var/s0*100) if s0 else 0
        if c=='512000' and scen=='revoir': s1=14111840; var=s1-s0; p=var/s0*100
        just='—'
        if e=='Justifiée' or (scen=='apres-justif' and c=='512000'): just='<span class="petit13" style="margin:0">%s</span>'%JUST.get(c,'—')
        g=''
        if not lecture:
            if e=='À justifier': g=btn('Justifier','secondaire',True)+btn('Poser une question','secondaire',True)
            elif e=='Point en suspens': g=btn('Voir la question','secondaire',True)
            elif e=='Justifiée': g=btn('Poser une question','secondaire',True)
            else: g=btn('Justifier','secondaire',True)
            g='<span class="m22-gestes" style="justify-content:flex-start">%s</span>'%g
        cells=[cell('Compte',mono(c)),cell('Intitulé',i),cell('Solde %s'%a1,'<span class="m22-num">%s</span>'%eur(s1),True),cell('Solde %s'%a0,'<span class="m22-num">%s</span>'%eur(s0),True),cell('Variation','<span class="m22-num">%s</span>'%eur(var,True),True),cell('%','<span class="m22-num">%s</span>'%pct(p),True),cell('État',past(PAST[e],e)),cell('Justification',just)]
        if not lecture: cells.append(cell('Gestes',g))
        rows.append(ligne(cells))
    tetes=['Compte','Intitulé','Solde %s'%a1,'Solde %s'%a0,'Variation','%','État','Justification']
    if lecture: cols='56px minmax(110px,1.1fr) 88px 88px 88px 58px 100px minmax(120px,1.3fr)'
    else:
        tetes.append('Gestes'); cols='52px minmax(80px,.9fr) 82px 82px 88px 52px 90px minmax(80px,.8fr) 150px'
    return table(cols,tetes,rows,'Lignes de la feuille Trésorerie',classe='tab13 tab15 m22-feuille'),st
def tout(scen):
    return scen
CSSF='''
.m22-feuille .tab13__tete,.m22-feuille .tab13__ligne{gap:6px 8px;padding-left:12px;padding-right:12px}
.m22-fiche .dd16{padding:6px 0}
.m22-sec{display:grid;gap:10px}
.m22-conc{padding:12px 14px;border-radius:12px;background:var(--m1-fond-doux);font-size:14px;line-height:21px;color:var(--tx)}
.m22-histo{color:var(--tx2);text-decoration:line-through}
@media (max-width:640px){.m22-gestes{justify-content:flex-start}}
'''
def feuille(scen,qui='paul',cycle='Trésorerie',code='5'):
    """scen : cours, apres-justif, prete, visee1, visee2, revoir, rouverte, sansobjet, clos, refus"""
    clos=(scen=='clos'); sansobj=(scen=='sansobjet')
    exo='2026' if clos else '2027'
    fil='<nav class="petit13" aria-label="Fil d’Ariane"><a class="lien-discret" href="#">Contrôles</a> › <a class="lien-discret" href="#">Révision %s</a> › %s</nav>'%(exo,cycle)
    h1='<header class="page-tete13"><h1>Feuille maîtresse · %s</h1></header>'%cycle
    if sansobj: cycle_nom='Stocks et en-cours'
    etat_p={'cours':('attention','En cours'),'apres-justif':('attention','En cours'),'prete':('info','Prête à viser'),'visee1':('info','Visée niveau 1'),'visee2':('ok','Visée niveau 2'),'revoir':('attention','À revoir'),'rouverte':('attention','En cours'),'sansobjet':('neutre','Sans objet'),'clos':('ok','Visée niveau 3 · exercice clos'),'refus':('info','Prête à viser')}[scen]
    seuil='4 500,00 € · fixé le 28/11/2027 par Paul R.'
    if clos: seuil='3 800,00 € · fixé le 15/12/2026 par Paul R.'
    fiche=('<div class="m22-fiche">'
      +'<div class="dd16"><span>Cycle</span><b>%s · comptes %s</b></div>'%(cycle,code)
      +'<div class="dd16"><span>Exercice</span><b>%s%s</b></div>'%(exo,' (clos)' if clos else ' (en cours)')
      +'<div class="dd16"><span>Seuil de signification</span><b>%s</b></div>'%seuil
      +'<div class="dd16"><span>Réglage suivi</span><b>Réglage de PILIQI du 20/12/2026</b></div>'
      +'<div class="dd16"><span>État</span><b>%s</b></div></div>'%past(*etat_p))
    haut=fil+h1
    # messages
    msg=''
    if scen=='visee2': msg=alerte('ok','Version du 03/12/2027, visée par Inès B. (niveau 1) et Paul R. (niveau 2).')
    if scen=='visee1': msg=alerte('ok','Version du 03/12/2027, visée par Inès B. (niveau 1). Le niveau 2 revient à Paul R.')
    if scen=='revoir': msg=alerte('attention','À revoir : les soldes ont changé depuis le visa du 03/12/2027 (512000 : 142 318,40 € → 141 118,40 €).')
    if scen=='refus': msg=alerte('danger','Votre rôle dans ce dossier ne permet pas de viser.')
    if scen=='clos': msg=alerte('info','Exercice clos : la révision se lit, sans aucun geste.')
    if scen=='rouverte': msg=alerte('ok','Feuille rouverte. Les visas restent à l’historique sans plus compter ; la révision perd son visa de niveau 3.')
    if scen=='apres-justif': msg=alerte('ok','Justification enregistrée.')
    if sansobj:
        corps=fiche+'<p class="m22-vide">Aucun compte de ce cycle n’a de solde : cette feuille ne se vise pas.</p>'
        return haut+'<section class="carte">'+fiche+'</section>'+'<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Lignes du cycle</h2></div><p class="m22-vide">Aucun compte de ce cycle n’a de solde : cette feuille ne se vise pas.</p></section>'+'<div class="barre17"><button type="button" class="bouton bouton--principal" disabled>%sViser au niveau 1</button></div>'%CHECK
    lecture=scen in('visee1','visee2','clos') or qui=='sarah'
    if scen=='clos':
        lig=[('512000','Banque Exemple · compte courant',9687015,7120000),('511200','Chèques à encaisser',312000,280000),('512200','Banque Exemple · épargne',1240000,1240000),('530000','Caisse',198000,185000)]
        tab,st=lignes_tab('visee2',True,lig,'2026','2025')
    else:
        tab,st=lignes_tab(scen if scen not in('rouverte','refus') else 'prete',lecture)
    if scen=='refus': 
        pass
    nb_aj=sum(1 for v in st.values() if v=='À justifier'); nb_ps=sum(1 for v in st.values() if v=='Point en suspens')
    if scen=='apres-justif': nb_aj=1
    sec_lignes='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Lignes du cycle</h2></div><p class="petit13" style="margin-bottom:10px">Un compte des classes 1 à 5 est « À justifier » quand son solde dépasse le seuil de signification de 4 500,00 € ; la justification, des pièces jointes et des renvois la rendent « Justifiée ».</p>'+tab+'</section>'
    if clos: sec_lignes=sec_lignes.replace('4 500,00 €','3 800,00 €')
    # contrôles
    exp_ok=scen not in('cours','apres-justif')
    ctrl=[('Écart du rapprochement bancaire','0,00 € au 30/11/2027','ok','Conforme',''),
          ('Opérations bancaires à affecter','9 opérations du relevé de novembre pas encore comptabilisées','attention' if not exp_ok else 'ok','Anomalie' if not exp_ok else 'Expliquée','' if not exp_ok else 'Opérations de novembre en attente des factures des fournisseurs ; elles s’affectent avant la clôture.'),
          ('Solde de caisse créditeur','Aucune caisse créditrice','ok','Conforme','')]
    lig_c=''
    mod=not(lecture)
    for t,d,k,e,ex in ctrl:
        droite=past(k,e)
        if e=='Anomalie' and mod and qui!='sarah': droite+=btn('Expliquer','secondaire',True)
        lig_c+='<div class="ligne17"><span>%s<small>%s · calculé le 03/12/2027 à 09:12%s</small></span><span class="ligne17__droite">%s</span></div>'%(t,d,('<br>Explication : '+ex) if ex else '',droite)
    sec_ctrl='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Contrôles du cycle</h2></div>'+lig_c+'</section>'
    # diligences
    if scen in('cours','apres-justif'): dil=[('Rapprocher chaque compte bancaire avec le dernier relevé','af',''),('Obtenir les confirmations de solde des banques','af',''),('Contrôler la caisse au 31/12','so','Sans objet : caisse sous le seuil de signification.')]
    else: dil=[('Rapprocher chaque compte bancaire avec le dernier relevé','fa','Faite par Inès B. le 02/12/2027.'),('Obtenir les confirmations de solde des banques','fa','Faite par Inès B. le 03/12/2027.'),('Contrôler la caisse au 31/12','so','Sans objet : caisse sous le seuil de signification.')]
    lig_d=''
    for t,k,n in dil:
        if k=='af':
            dr=past('attention','À faire')+(btn('Faite','secondaire',True)+btn('Sans objet','secondaire',True) if mod and qui!='sarah' else '')
        elif k=='fa': dr=past('ok','Faite')
        else: dr=past('neutre','Sans objet')
        lig_d+='<div class="ligne17"><span>%s%s</span><span class="ligne17__droite">%s</span></div>'%(t,('<small>%s</small>'%n) if n else '',dr)
    sec_dil='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Diligences du programme</h2></div>'+lig_d+'</section>'
    # points
    if scen in('cours','apres-justif'):
        pt='<div class="ligne17"><span>Virement de 12 400,00 € du compte épargne à confirmer<small>Question au client posée le 01/12/2027 par Inès B., sans réponse.</small></span><span class="ligne17__droite">%s%s</span></div>'%(past('info','En suspens'),btn('Voir la question','secondaire',True))
    else:
        pt='<div class="ligne17"><span>Virement de 12 400,00 € du compte épargne à confirmer<small>Question close le 02/12/2027, après la réponse du client.</small></span><span class="ligne17__droite">%s%s</span></div>'%(past('ok','Clos'),btn('Voir la question','secondaire',True))
    sec_pts='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Points en suspens</h2></div>'+pt+'</section>'
    # conclusion
    if scen in('cours','apres-justif'):
        concl=texte('Conclusion du cycle','conc','','Texte interne du cabinet, 2 000 caractères au plus · 0 / 2 000',rows=3)+'<div class="barre17" style="margin-top:0">'+btn('Enregistrer la conclusion','secondaire',True)+'</div>'
    else:
        concl='<p class="m22-conc">Les comptes de trésorerie sont rapprochés au 30/11/2027 ; les soldes supérieurs au seuil de signification sont justifiés et le point en suspens est clos.</p>'
        if not lecture and scen not in('refus',): concl+='<div class="barre17" style="margin-top:8px">'+btn('Changer la conclusion','secondaire',True)+'</div>'
    sec_conc='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Conclusion</h2></div>'+concl+'</section>'
    # visas
    gris=scen in('revoir','rouverte')
    def v(niv,nom,qui_,date):
        if gris: return '<div class="dd16"><span>Niveau %s · %s</span><b><span class="visa17">%s, %s · ne compte plus</span></b></div>'%(niv,qui_,nom,date)
        if nom: return '<div class="dd16"><span>Niveau %s · %s</span><b><span class="visa17 visa17--ok">%s, %s</span></b></div>'%(niv,qui_,nom,date)
        return '<div class="dd16"><span>Niveau %s · %s</span><b>Pas encore visé</b></div>'%(niv,qui_)
    vis=''
    if scen in('visee2','clos','revoir','rouverte'):
        vis+=v(1,'Inès B.','collaborateur comptable','03/12/2027')+v(2,'Paul R.','chef de mission','03/12/2027')
    elif scen=='visee1': vis+=v(1,'Inès B.','collaborateur comptable','03/12/2027')+v(2,'','chef de mission','')
    else: vis+=v(1,'','collaborateur comptable','')+v(2,'','chef de mission','')
    if scen=='clos': vis+='<div class="dd16"><span>Niveau 3 · signataire</span><b><span class="visa17 visa17--ok">Claire D., 12/03/2027</span></b></div>'
    ver=''
    if scen in('visee1','visee2','clos','revoir','rouverte'):
        ver='<div class="ligne17"><span>Version du 03/12/2027<small>Garde chaque ligne, les contrôles, les diligences, la conclusion, le seuil et le réglage suivi.</small></span><span class="ligne17__droite">%s</span></div>'%btn('Voir cette version','secondaire',True)
    else: ver='<p class="petit13" style="margin:6px 0 0">Aucune version : le premier visa fige la feuille.</p>'
    bar=''
    if scen=='cours' or scen=='apres-justif':
        n=(2 if scen=='cours' else 1)
        bar='<div class="barre17"><button type="button" class="bouton bouton--principal" disabled>%sViser au niveau 1</button></div><span class="m22-bulle">%sCette feuille ne se vise pas encore : %s à justifier, 1 point en suspens.</span>'%(CHECK,INFO.replace('width="20" height="20"','width="16" height="16"'),('2 lignes' if scen=='cours' else '1 ligne'))
    elif scen=='prete':
        bar='<div class="barre17">'+btn('Viser au niveau 1','principal',icone=CHECK)+'</div>'
    elif scen=='visee1' and qui=='ines':
        bar='<p class="petit13" style="margin:8px 0 0">Le niveau 2 revient à Paul R., chef de mission.</p>'
    elif scen=='visee1':
        bar='<div class="barre17">'+btn('Viser au niveau 2','principal',icone=CHECK)+'</div>'
    elif scen=='visee2':
        bar='<div class="barre17">'+btn('Rouvrir','secondaire')+'</div>'
    elif scen=='revoir':
        bar='<p class="petit13" style="margin:8px 0 0">La feuille se vise de nouveau depuis le niveau 1, par Inès B.</p>'
    elif scen=='rouverte':
        bar='<p class="petit13" style="margin:8px 0 0">La feuille se vise de nouveau depuis le niveau 1, par Inès B.</p>'
    elif scen=='refus':
        bar='<p class="petit13" style="margin:8px 0 0">Le visa de cette feuille revient au collaborateur comptable et au chef de mission.</p>'
    sec_vis='<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Visas et versions</h2></div>'+vis+ver+bar+'</section>'
    if qui=='ines' and scen=='prete': pass
    return haut+msg+'<section class="carte">'+fiche+'</section>'+sec_lignes+sec_ctrl+sec_dil+sec_pts+sec_conc+sec_vis
def reg13(extra=''):
    return M+' l. 42 à 47'+extra
def lis13(t,quoi,extra=[]):
    return [nouv(t,quoi,M+' l. 42 à 47'),
      ajt('la feuille maîtresse d’un cycle, ouverte depuis la révision de « Contrôles » : le fil d’Ariane, l’en-tête (cycle, exercice, seuil de signification, réglage suivi, état), une ligne par compte du cycle qui a un solde, avec ses deux soldes, sa variation en euros et en pourcentage, son état et sa justification, puis les contrôles, les diligences, les points en suspens, la conclusion et les visas',M+' l. 42 à 47')]+extra+[donnees('le cycle Trésorerie, ses comptes, ses soldes, ses contrôles, ses diligences et les noms sont inventés ; le seuil de 4 500,00 € et le réglage de PILIQI du 20/12/2026 sont ceux de « Révision » et des méthodes du cabinet')]
def mk13(nom,id_,tg,sorte,quoi,scen,qui='paul',cycle='Trésorerie',code='5',extra=[],fen_=None,css='',role=None,sans_ines=False,compte=None,regles=None):
    c=feuille(scen,qui,cycle,code)
    s=dossier(qui,'Contrôles',c,role=role,sans_ines=sans_ines)
    cp={'paul':PAUL,'ines':INES,'claire':CLAIRE,'sarah':SARAH}[qui]
    mkd(D17,nom,id_,tg,sorte,quoi,regles or M+' l. 42 à 53',s,lis13(tg,quoi,extra),compte or cp,css=CSSF+css,hautes=True,fenetre=fen_)
if __name__=='__main__':
    mk13('N17.13-feuille-maitresse-d-un-cycle','W22-13','Feuille maîtresse · Trésorerie','menu','La feuille maîtresse du cycle Trésorerie en cours de travail : deux lignes « À justifier », un point en suspens, le visa grisé.','cours',extra=[ajt('« Justifier » ouvre la fenêtre de la ligne, « Poser une question » celle des questions du dossier ; « Expliquer » et la conclusion s’écrivent dans la page, puis « Enregistrer » ; « Faite » et « Sans objet » (avec son motif) se marquent sur la diligence, chaque geste avec son jeton et à l’historique du dossier',M+' l. 46')])
    print('g6 ok')
