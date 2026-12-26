import re,sys
D='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-23/'
PAGES=['N23.8-compte-de-la-societe-branche','N23.8-compte-de-la-societe-non-branche','N23.8-compte-de-la-societe-poste-reconnu','N23.8-fenetre-brancher-le-compte-de-la-societe','N23.8-fenetre-couper-le-compte-de-la-societe','N23.8-fenetre-double-authentification','N23.12-compte-d-un-etablissement']
DNR={'N23.8-compte-de-la-societe-branche','N23.8-fenetre-couper-le-compte-de-la-societe','N23.12-compte-d-un-etablissement'}
L_ONG="<li><b>Retiré</b> · les onglets « Compte », « Notifications » et « Versements » au-dessus de la carte : aucune règle ne demande d’écran des notifications ni des versements sur la page d’un compte ; « Intégrations » montre l’état des comptes et les paiements pas encore versés, les versements se lisent et s’affectent dans « Banque » (integrations-et-paiement-en-ligne.md l. 67 ; integrations-et-paiement-en-ligne.md l. 66 ; integrations-et-paiement-en-ligne.md l. 68).</li>"
L_DNR="<li><b>Retiré</b> · « Dernière notification reçue » de la carte : aucune règle ne la demande ; une notification de Stripe ne se garde que réduite, dans le journal des interfaces, qui n’est pas un écran de la société (emails-audit-fichiers.md l. 46).</li>"
TABS='<div class="cx-tabs p21-t" role="tablist"><button aria-selected="true" class="on" role="tab" type="button">Compte</button><button aria-selected="false" class="" role="tab" type="button">Notifications</button><button aria-selected="false" class="" role="tab" type="button">Versements</button></div>'
for p in PAGES:
    raw=open(D+p+'.html','rb').read().decode('utf-8')
    s=raw
    assert s.count(TABS)==1,p
    s=s.replace(TABS,'',1)
    add=L_ONG
    if p in DNR:
        m=re.findall(r'<div><span>Dernière notification reçue</span><b>[^<]*</b></div>',s)
        assert len(m)==1,(p,m)
        s=s.replace(m[0],'',1)
        add+=L_DNR
    # bande: end of annotation list
    a=s.index('<ul class="annotation__liste">')
    e=s.index('</ul></aside>',a)
    assert s.count('<ul class="annotation__liste">')==1
    s=s[:e]+add+s[e:]
    open(D+p+'.html','wb').write(s.encode('utf-8'))
    print(p,'ok',len(raw),len(s))
