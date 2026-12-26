import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g6d import *
SOC='images-module-17/F17.22-F15.6-098-poser-une-question'
JM='J. Morel, propriétaire de SAS Atelier Morel'
CSS20='''
.m22-q{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;align-items:center;padding:10px 0;border-top:1px solid var(--ln);font-size:14px;line-height:19px}
.m22-q:first-of-type{border-top:0}
.m22-q small{display:block;color:var(--tx2);font-size:12.5px;margin-top:2px}
.m22-q__d{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.m22-note{margin:0 0 12px;font-size:13.5px;line-height:20px;color:var(--tx2)}
.m22-rev .t td,.m22-rev .t th{white-space:normal}
'''
def tab_cycles(scen):
    rows=[('Trésorerie','512',14231840,9687015,'ok','Visée niveau 2','Niveau 1 : Inès B. · Niveau 2 : Paul R.'),
          ('Clients','411',10366200,9124000,'ok','Visée niveau 2','Niveau 1 : Inès B. · Niveau 2 : Paul R.'),
          ('Fournisseurs','401 · 404',3214800,3340000,'info','Visée niveau 1','Niveau 1 : Inès B.'),
          ('Immobilisations','21 · 28',18420000,16980000,'ok','Visée niveau 2','Niveau 1 : Inès B. · Niveau 2 : Paul R.'),
          ('Personnel','42 · 43 · 64',24375000,23665000,'attention','À revoir','Visas du 03/12/2027 : ne comptent plus'),
          ('Stocks et en-cours','3 · 71',None,None,'neutre','Sans objet','—')]
    if scen=='visee3':
        rows=[(a,b,c,d,('ok' if k!='neutre' else 'neutre'),('Visée niveau 2' if k!='neutre' else 'Sans objet'),('Niveau 1 : Inès B. · Niveau 2 : Paul R.' if k!='neutre' else '—')) for a,b,c,d,k,e,f in rows]
    tr=''
    for n,c,s1,s0,k,e,v in rows:
        if s1 is None: cs=('—','—')
        else:
            var=s1-s0; cs=(eur(s1),'%s (%s)'%(eur(var,True),pct(var/s0*100)))
        tr+='<tr><td data-l="Cycle"><b>%s</b> <span class="muted small">%s</span></td><td class="num" data-l="Solde 2027">%s</td><td class="num" data-l="Variation">%s</td><td data-l="État">%s</td><td data-l="Visas">%s</td></tr>'%(n,c,cs[0],cs[1],past(k,e),v)
    return '<div class="tw"><table class="t m22-rev"><thead><tr><th>Cycle</th><th class="num">Solde 2027</th><th class="num">Variation</th><th>État</th><th>Visas</th></tr></thead><tbody>'+tr+'</tbody></table></div>'
def tab_comptes():
    L=[('512000','Banque Exemple · compte courant',14231840,9687015,'À justifier','attention'),('511200','Chèques à encaisser',645000,312000,'À justifier','attention'),('512200','Banque Exemple · épargne',1240000,1240000,'Point en suspens','info'),('530000','Caisse',212000,198000,'Sous le seuil','neutre')]
    tr=''
    for c,i,s1,s0,e,k in L:
        var=s1-s0
        tr+='<tr><td data-l="Compte"><span class="mono13">%s</span></td><td data-l="Intitulé">%s</td><td class="num" data-l="Solde 2027">%s</td><td class="num" data-l="Solde 2026">%s</td><td class="num" data-l="Variation">%s (%s)</td><td data-l="État">%s</td></tr>'%(c,i,eur(s1),eur(s0),eur(var,True),pct(var/s0*100),past(k,e))
    return '<div class="tw"><table class="t m22-rev"><thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Solde 2027</th><th class="num">Solde 2026</th><th class="num">Variation</th><th>État</th></tr></thead><tbody>'+tr+'</tbody></table></div>'
def corps20(scen):
    if scen=='aucune':
        return '<section class="card"><div class="ch"><h3>Révision de l’exercice 2027</h3>'+past('neutre','Pas commencée')+'</div><p class="m22-vide" style="margin:0">Votre cabinet n’a pas encore commencé la révision de 2027.</p></section>'
    etat=past('ok','Visée au niveau 3') if scen=='visee3' else past('attention','En cours')
    haut=''
    if scen=='visee3': haut='<p class="m22-note" style="color:var(--tx)">Révision de l’exercice visée au niveau 3 par Claire D., signataire, le 03/12/2027.</p>'
    c1='<section class="card"><div class="ch"><h3>Révision de l’exercice 2027</h3>'+etat+'</div>'+haut+'<p class="m22-note">Votre cabinet relit vos comptes cycle par cycle. Vous lisez ses feuilles, leurs soldes, leurs variations, leurs états et leurs visas ; ses notes de travail restent au cabinet.</p>'+tab_cycles(scen)+'</section>'
    c2='<section class="card"><div class="ch"><h3>Feuille Trésorerie</h3>'+(past('ok','Visée niveau 2') if scen=='visee3' else past('attention','En cours'))+'</div>'+tab_comptes()+'</section>'
    if scen=='visee3':
        c2=c2.replace('À justifier','Justifiée').replace('pastille--attention','pastille--ok').replace('Point en suspens','Justifiée').replace('pastille--info','pastille--ok')
        q='<section class="card"><div class="ch"><h3>Questions du cabinet</h3></div><p class="m22-vide" style="margin:0">Aucune question ouverte.</p></section>'
    else:
        qs=[('Facture Scierie Durand SD-27-1184 comptabilisée deux fois','Posée le 01/12/2027 par Inès B., collaboratrice comptable'),('Virement de 12 400,00 € du compte épargne à confirmer','Posée le 01/12/2027 par Inès B., collaboratrice comptable')]
        q='<section class="card"><div class="ch"><h3>Questions du cabinet</h3>'+past('attention','2 en attente de votre réponse')+'</div>'+''.join('<div class="m22-q"><span>%s<small>%s</small></span><span class="m22-q__d">%s</span></div>'%(a,b,btn('Répondre','secondaire',True)) for a,b in qs)+'</section>'
    return c1+c2+q
def page20(scen,terminee=False):
    s=lire(SOC); j=s.rfind('</style>')
    w=s.index('<div class="pile-m__voile modal-m">',j); s=s[:w]+'</body></html>'
    j=s.rfind('</style>')
    a=s.index('<div class="tabp mir">',j); b=s.index('</main>',a)
    s=s[:a]+'<div class="tabp mir">'+('' if terminee else corps20(scen))+'</div>'+s[b:]
    # onglets : Contrôles actif
    s=rep1(s,'<button aria-current="page" class="tab on" data-a="go" data-r=\'{"v":"mir","t":"syn"}\'>Synthèse</button>','<button class="tab" data-a="go" data-r=\'{"v":"mir","t":"syn"}\'>Synthèse</button>',1)
    k=s.index('data-r=\'{"v":"mir","t":"ctrl"}\'>Contrôles')
    k0=s.rfind('<button',0,k)
    ctrl_btn=s[k0:s.index('</button>',k)+9]
    nb='' if scen=='aucune' or scen=='visee3' else '<span class="tn bad">2</span>'
    new='<button aria-current="page" class="tab on" data-a="go" data-r=\'{"v":"mir","t":"ctrl"}\'>Contrôles'+nb+'</button>'
    s=s.replace(ctrl_btn,new)
    s=rep1(s,'Les écrans de votre comptable, à l’identique. Vous lisez tout ; vous agissez seulement là où le cabinet attend une réponse.','Les écrans de votre comptable, en lecture. Vous agissez seulement là où le cabinet attend une réponse.',1)
    s=s.replace('Paul R. et Inès B..</span>','Paul R. et Inès B.</span>')
    return s
def mk20(nom,scen,tg,quoi,sorte='menu',extra=[]):
    s=page20(scen)
    s=finalise(s,tg+' · PILIQI',[nouv(tg,quoi,M+' l. 55 ; '+'cabinet-hors-des-etablissements.md l. 61'.replace('l. 61','')+'')]+[],CSS20) if False else finalise(s,tg+' · PILIQI',[nouv(tg,quoi,M+' l. 55'),
      ajt('la révision de l’exercice dans l’onglet « Contrôles » de « Le dossier vu par le cabinet » : les feuilles avec leurs comptes, leurs soldes, leurs variations, leurs états et leurs visas, et les questions du cabinet, avec « Répondre » pour le propriétaire seul ; jamais les justifications, les renvois, les diligences, les explications des contrôles, les conclusions, la note de synthèse ni le seuil de signification',M+' l. 55'),
      ]+extra+[donnees('les cycles, leurs soldes, leurs visas et les questions sont ceux de la révision de « Révision » du dossier 0427, inventés')],CSS20)
    s=set_desc(s,'%s : %s'%(tg,quoi)); s=haute(s)
    ecrit(D17,nom,s,{'id':'W22-20','titre':tg,'compte':JM,'sorte':sorte,'quoi':quoi,'regles':M+' l. 55'})
mk20('N17.17-revision-vue-par-la-societe','encours','Révision vue par la société','La révision 2027 en cours, lue par J. Morel : six feuilles avec leurs états et leurs visas, les comptes de la feuille Trésorerie et les deux questions du cabinet, avec « Répondre ».')
mk20('N17.17-revision-vue-par-la-societe-aucune-revision','aucune','Révision vue par la société · pas commencée','« Votre cabinet n’a pas encore commencé la révision de 2027. »')
mk20('N17.17-revision-vue-par-la-societe-visee-niveau-3','visee3','Révision vue par la société · visée au niveau 3','Révision visée au niveau 3 : toutes les feuilles visées au niveau 2 et aucune question ouverte.')
# lien terminé : la page ne s'ouvre plus
s=page20('encours',terminee=True)
a=s.index('<div class="dhead mirh">'); b=s.index('<div class="tabp mir">')
s=s[:a]+'<div class="dhead mirh"><div class="dtop"><div class="dtt"><h1>Page introuvable.</h1><p class="sub">Cette page n’existe pas ou n’est plus accessible.</p></div></div></div>'+s[b:]
i=s.index('<div class="ng">Mon cabinet</div>'); k=s.index('<button class="ni ni--version"',i)
s=s[:i]+s[k:]
tg='Révision vue par la société · lien terminé'
s=finalise(s,tg+' · PILIQI',[nouv(tg,'Le lien avec le cabinet a pris fin : la page de la révision ne s’ouvre plus et répond « Page introuvable. »',M+' l. 55'),ajt('à la fin du lien, « Mon cabinet » quitte le menu et la révision du cabinet ne se lit plus',M+' l. 55'),donnees('la société et le cabinet sont inventés')],CSS20)
s=set_desc(s,tg+' : la page répond « Page introuvable. »')
ecrit(D17,'N17.17-revision-vue-par-la-societe-lien-termine',s,{'id':'W22-20','titre':tg,'compte':JM,'sorte':'menu','quoi':'« Page introuvable. » : le lien avec le cabinet est terminé.','regles':M+' l. 55'})
print('g7 ok')
