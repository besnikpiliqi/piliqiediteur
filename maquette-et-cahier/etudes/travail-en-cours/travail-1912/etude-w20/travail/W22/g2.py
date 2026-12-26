import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g1 import *
# ============================================================ écran 5 cycles
CYC=[('Trésorerie','5'),('Ventes et clients','41, 70'),('Achats et fournisseurs','40, 60, 61, 62'),('Stocks et en-cours','3, 603, 71'),('Immobilisations','2, 657, 6811, 72, 757'),('Personnel','42, 43, 64'),('État','44, 63, 69'),('Capitaux propres','10, 11, 12, 13, 14'),('Provisions','15'),('Emprunts et dettes financières','16, 17, 66, 76'),('Autres comptes','—')]
def seuils(etat='plein',date=None):
    if etat=='vide':
        a='<li><span class="petit13">Revue analytique</span><b>Non réglée</b></li><li><span class="petit13">Seuil de signification proposé</span><b>Aucune base cochée</b></li>'
    else:
        a='<li><span class="petit13">Revue analytique</span><b>15 %</b></li><li><span class="petit13">Seuil de signification proposé</span><b>1 % du chiffre d’affaires net, 2 % du total du bilan</b></li>'
        if date: a+='<li><span class="petit13">Date</span><b>Seuils du %s</b></li>'%date
    return ('<div class="m22-pile" style="gap:10px"><div class="m22-barre"><h3 style="margin:0;font-size:15px;line-height:21px">Seuils</h3>'+btn('Changer les seuils','secondaire',True)+'</div>'
       '<ul style="margin:0;padding:0;list-style:none;display:grid;gap:6px">'+a.replace('<li>','<li style="display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline">')+'</ul></div>')
def c5(etat):
    chap='<p class="plan-chapeau">Le réglage des cycles dit dans quel cycle de révision chaque compte tombe : un compte appartient au cycle de sa plus longue racine. Il vaut pour les révisions dont aucun cycle n’est encore visé.</p>'
    msg=''
    cyc=list(CYC); dil={n:0 for n,_ in cyc}; etats={}
    note='Réglage de PILIQI du 20/12/2026, que vous pouvez changer.'
    if etat=='caisse':
        cyc=[CYC[0],('Caisse','53')]+CYC[1:]
        dil={'Trésorerie':2,'Caisse':1}
        note='Réglage du cabinet · version du 03/12/2027.'
    if etat=='apres':
        etats={'Provisions':'03/12/2027'}
        msg=alerte('ok','Cycle désactivé : ses racines vont à « Autres comptes » pour les exercices dont la révision n’est pas encore fixée.')
        note='Réglage du cabinet · version du 03/12/2027.'
    lig=[]
    for i,(n,r) in enumerate(cyc):
        des=n in etats
        if des: e=past('neutre','Désactivé le %s'%etats[n]); g=btn('Changer','secondaire',True)+btn('Réactiver','secondaire',True)
        else:
            e=past('ok','Actif'); g=btn('Changer','secondaire',True)+('' if n=='Autres comptes' else btn('Désactiver','secondaire',True))
        rac=(r if not (n=='Autres comptes' and etat=='apres') else '—, puis 15')
        lig.append(ligne([cell('Rang','<span class="m22-num">%d</span>'%(i+1)),cell('Cycle','<b style="font-weight:600">%s</b>'%n),cell('Racines',mono(rac) if r!='—' else '—'),cell('Diligences','<span class="m22-num">%d</span>'%dil.get(n,0)),cell('État',e),cell('Gestes',g,True)],grise=des))
    tab=table('36px minmax(0,1.5fr) minmax(0,1.3fr) 90px minmax(0,1fr) 190px',['Rang','Cycle','Racines','Diligences','État','Gestes'],lig,'Cycles de révision')
    return ('<section class="carte">'+chap+msg+seuils('plein','03/12/2027' if etat=='apres7' else None)+'</section>'
      +carte('Cycles','<p class="petit13" style="margin-bottom:10px">%s</p><div class="barre-outils" style="margin-bottom:12px">%s</div>%s'%(note,btn('Nouveau cycle','secondaire',icone=PLUS),tab)))
def l5(t,quoi,extra=[]):
    return [nouv(t,quoi,M+' l. 33 à 36 ; '+EQ+' l. 52'),
      ajt('l’onglet « Cycles de révision » : le réglage du cabinet part de celui de PILIQI, onze cycles avec leurs racines ; chaque cycle a son rang, ses racines, ses diligences et son état ; « Autres comptes », sans racine, ne se désactive pas',M+' l. 33 et l. 34'),
      ajt('le bloc « Seuils » : le pourcentage de la revue analytique et les bases de la proposition du seuil de signification, que le propriétaire règle, datés, en ajout seul',M+' l. 36')]+extra+[donnees('les seuils (15 %%, 1 %% du chiffre d’affaires net, 2 %% du total du bilan) et les dates sont inventés ; PILIQI ne propose aucun seuil (%s l. 36)'%M)]
mk('N16.7-cycles-de-revision','W22-5','Méthodes · cycles de révision','menu','Les seuils du cabinet et les onze cycles du réglage de PILIQI, avec leurs gestes.',M+' l. 33 à 36','Cycles de révision',c5('depart'),l5('Cycles de révision','l’onglet « Cycles de révision » des méthodes du cabinet, vu par son propriétaire, au réglage de PILIQI du 20/12/2026'))
mk('N16.7-cycles-de-revision-avec-caisse','W22-5','Méthodes · cycles · cycle Caisse','menu','Un cycle « Caisse » (racine 53) séparé de la trésorerie.',M+' l. 34','Cycles de révision',c5('caisse'),l5('Cycles de révision · cycle Caisse','le réglage du cabinet avec un cycle « Caisse », racine 53, séparé de la trésorerie : un compte appartient au cycle de sa plus longue racine',[]))
mk('N16.7-cycles-de-revision-apres','W22-5','Méthodes · cycle désactivé','après','« Provisions » passe « Désactivé le 03/12/2027 » ; ses racines vont à « Autres comptes ».',M+' l. 18 et l. 34','Cycles de révision',c5('apres'),l5('Cycles de révision · cycle désactivé','la ligne « Provisions » passée « Désactivé le 03/12/2027 » avec « Réactiver » ; sa racine 15 va à « Autres comptes » pour les exercices dont la révision n’est pas encore fixée',[ajt('un cycle désactivé ne change aucune feuille déjà visée',M+' l. 19 et l. 37')]))
# ============================================================ écran 6 fenêtre cycle
def fen6(etat):
    haut=''
    if etat=='vide': nom,rac,dil,ctrl='','',[],'<p class="petit13">Aucun contrôle de PILIQI n’est rangé dans ce cycle.</p>'
    else:
        nom,rac='Trésorerie',['5']
        dil=['Rapprocher chaque compte bancaire de son relevé au dernier jour','Vérifier le solde de caisse avec le comptage']
        ctrl='<ul style="margin:0;padding-left:18px;display:grid;gap:3px;font-size:13.5px;line-height:19px;color:var(--tx)"><li>Compte 512 non rapproché</li></ul>'
    erreur=False
    if etat=='refus-racine':
        rac=['5','60']; erreur=True
        haut=alerte('danger','Cette racine est déjà au cycle « Achats et fournisseurs ».')
    if etat=='refus-version': haut=alerte('danger','Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    chips=''.join('<span class="pastille pastille--contour">%s</span>'%r for r in (rac if isinstance(rac,list) else []))
    corps=(haut+'<div class="m22-grille2">'+champ('Nom','c-nom',nom,'60 caractères au plus.')+champ('Racines','c-rac','60' if erreur else '','De 1 à 12 chiffres ; plusieurs racines possibles.',erreur=erreur,ph='Ajouter une racine')+'</div>'
      +('<div class="filtres" style="margin:0;padding:0;flex-wrap:wrap">'+chips+'</div>' if chips else '')
      +'<div class="m22-pile"><h3 style="margin:0;font-size:14px;line-height:20px;font-weight:650">Programme de travail</h3><p class="petit13">Des diligences de 300 caractères au plus, dans leur ordre.</p>'
      +''.join('<div class="m22-ligne" style="grid-template-columns:minmax(0,1fr) auto"><div>%s</div><div class="m22-ligne__fin" style="padding-top:20px">%s%s</div></div>'%(champ('Diligence %d'%(i+1),'d%d'%i,d),btn('Monter','secondaire',True) if i>0 else '',btn('Retirer','secondaire',True)) for i,d in enumerate(dil))
      +btn('Ajouter une diligence','secondaire',True,PLUS)+'</div>'
      +'<div class="m22-lecture"><h3>Contrôles de PILIQI rangés dans ce cycle</h3>'+ctrl+'<span class="petit13">En lecture : le cabinet n’en crée pas ; il les complète de diligences écrites.</span></div>')
    titre='Nouveau cycle de révision' if etat=='vide' else 'Cycle de révision · Trésorerie'
    return fen(titre,'Cycles de révision · Cabinet Exemple',corps,pied('Enregistrer le cycle'),grande=True)
def mk6(nom,etat,tg,quoi):
    mk(nom,'W22-6',tg,'fenêtre',quoi,M+' l. 34 et l. 35','Cycles de révision',c5('depart' if etat=='vide' else 'caisse'),[nouv(tg,quoi,M+' l. 34 et l. 35'),
      ajt('nom (60 caractères au plus), racines (de 1 à 12 chiffres) et programme de travail : des diligences de 300 caractères au plus, dans leur ordre, avec « Ajouter », « Monter » et « Retirer »',M+' l. 34'),
      ajt('la liste, en lecture, des contrôles de PILIQI rangés dans ce cycle, que le cabinet ne crée pas',M+' l. 35'),
      donnees('les deux diligences de « Trésorerie » sont inventées ; le contrôle « Compte 512 non rapproché » est celui de PILIQI')],fenetre=fen6(etat),hautes=True)
mk6('N16.7-fenetre-cycle-de-revision','rempli','Cycle de révision · changer','Fenêtre « Cycle de révision » ouverte par « Changer » sur « Trésorerie » : deux diligences et le contrôle « Compte 512 non rapproché ».')
mk6('N16.7-fenetre-cycle-de-revision-vide','vide','Cycle de révision · nouveau','Fenêtre « Nouveau cycle de révision » : champs vides.')
mk6('N16.7-fenetre-cycle-de-revision-refus-racine','refus-racine','Cycle de révision · racine refusée','Refus : « Cette racine est déjà au cycle « Achats et fournisseurs ». »')
mk6('N16.7-fenetre-cycle-de-revision-refus-version','refus-version','Cycle de révision · version changée','Refus : « Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »')
def c5_apres6():
    s=c5('caisse'); return s.replace('<p class="plan-chapeau">',alerte('ok','Cycle enregistré.')+'<p class="plan-chapeau">',1)
mk('N16.7-fenetre-cycle-de-revision-apres','W22-6','Cycle de révision · enregistré','après','Retour au tableau des cycles, avec « Cycle enregistré. ».',M+' l. 18 et l. 34','Cycles de révision',c5_apres6(),[nouv('Cycle de révision · enregistré','le tableau des cycles après « Enregistrer le cycle », avec « Cycle enregistré. »',M+' l. 18 et l. 34')])
# ============================================================ écran 7 fenêtre seuils
def fen7(etat):
    haut=''
    pct='15'; ca=True; ca_p='1,0'; bi=True; bi_p='2,0'; re_=False; re_p=''
    if etat=='vide': pct='';ca=bi=False;ca_p=bi_p=''
    if etat=='refus': pct='150'; haut=alerte('danger','Le pourcentage de la revue analytique est un nombre entier de 1 à 100.')
    def base(i,t,c,p): return '<div class="m22-grille2" style="align-items:end">'+case(i,t,c)+champ('Pourcentage',i+'-p',p,'',largeur='max-width:160px')+'</div>'
    corps=(haut+'<div class="m22-pile">'+champ('Pourcentage de la revue analytique','s-pct',pct,'Un nombre entier de 1 à 100 ; une variation au-delà de ce pourcentage met un compte de résultat « À justifier ».',erreur=(etat=='refus'),largeur='max-width:260px')+'</div>'
      +'<div class="m22-pile"><h3 style="margin:0;font-size:14px;line-height:20px;font-weight:650">Bases du seuil de signification</h3><p class="petit13">Cochez les bases ; PILIQI propose le plus petit des produits. Un pourcentage s’écrit au dixième.</p>'
      +base('b-ca','Chiffre d’affaires net',ca,ca_p)+base('b-bi','Total du bilan',bi,bi_p)+base('b-re','Résultat de l’exercice',re_,re_p)+'</div>'
      +'<p class="phrase-grise">Ces seuils valent pour les révisions qui ne sont pas encore fixées ; un seuil déjà fixé dans un dossier ne change pas.</p>')
    return fen('Seuils de la révision','Cycles de révision · Cabinet Exemple',corps,pied('Enregistrer les seuils'))
def mk7(nom,etat,tg,quoi):
    mk(nom,'W22-7',tg,'fenêtre',quoi,M+' l. 36','Cycles de révision',c5('depart' if etat=='vide' else 'caisse'),[nouv(tg,quoi,M+' l. 36'),
      ajt('le pourcentage de la revue analytique, entier de 1 à 100, et, pour la proposition du seuil de signification, un pourcentage au dixième de chaque base cochée parmi le chiffre d’affaires net, le total du bilan et le résultat de l’exercice ; PILIQI n’en propose aucun',M+' l. 36'),
      ajt('un seuil déjà fixé dans un dossier ne change pas',M+' l. 36 et l. 39')],fenetre=fen7(etat))
mk7('N16.7-fenetre-seuils-de-revision','rempli','Seuils de révision · changer','Fenêtre « Seuils de la révision » : 15 %, chiffre d’affaires net 1,0 % et total du bilan 2,0 % cochés.')
mk7('N16.7-fenetre-seuils-de-revision-vide','vide','Seuils de révision · à régler','Fenêtre « Seuils de la révision » : rien de coché, pourcentage vide.')
mk7('N16.7-fenetre-seuils-de-revision-refus','refus','Seuils de révision · pourcentage refusé','Refus : « Le pourcentage de la revue analytique est un nombre entier de 1 à 100. »')
mk('N16.7-fenetre-seuils-de-revision-apres','W22-7','Seuils de révision · enregistrés','après','Retour à « Cycles de révision » : « Seuils du 03/12/2027 ».',M+' l. 36','Cycles de révision',c5('apres7').replace('<p class="plan-chapeau">',alerte('ok','Seuils enregistrés.')+'<p class="plan-chapeau">',1),[nouv('Seuils de révision · enregistrés','l’onglet « Cycles de révision » après « Enregistrer les seuils » : le bloc « Seuils » dit « Seuils du 03/12/2027 »',M+' l. 36')])
# ============================================================ écran 8 lettres
LET=[('Présentation et paie','Présentation des comptes annuels · Paie et DSN',0,'01/12/2027'),('Tenue BNC','Tenue de la comptabilité',2,'12/10/2027')]
def c8(etat):
    chap='<p class="plan-chapeau">Un modèle donne les textes d’une lettre de mission ; PILIQI remplit ce que le dossier sait et n’écrit aucune clause. Une lettre déjà préparée ou signée ne change pas.</p>'
    msg=alerte('ok','Modèle désactivé.') if etat=='apres' else ''
    barre='<div class="barre-outils">'+btn('Nouveau modèle','secondaire',icone=PLUS)+'</div>'
    if etat=='vide': corps='<p class="m22-vide">Aucun modèle de lettre de mission : créez le premier.</p>'
    else:
        lig=[]
        for i,(n,m,v,d) in enumerate(LET):
            des=(etat=='apres' and i==1)
            e=past('neutre','Désactivé le 03/12/2027') if des else past('ok','Actif')
            g=btn('Ouvrir','secondaire',True)+btn('Réactiver' if des else 'Désactiver','secondaire',True)
            vide=('<span class="m22-num">%d</span>'%v)
            lig.append(ligne([cell('Nom','<b style="font-weight:600">%s</b>'%n),cell('Missions',m),cell('Rubriques vides',vide),cell('Version du','<span class="m22-num">%s</span>'%d),cell('État',e),cell('Gestes',g,True)],grise=des))
        corps=table('minmax(0,1.2fr) minmax(0,1.6fr) 110px 110px minmax(0,1.1fr) max-content',['Nom','Missions','Rubriques vides','Version du','État','Gestes'],lig,'Modèles de lettres de mission')
    return '<section class="carte">'+chap+msg+barre+corps+'</section>'
def l8(t,quoi):
    return [nouv(t,quoi,M+' l. 57 à 59 ; '+EQ+' l. 52'),
     ajt('l’onglet « Lettres de mission » : le cabinet a un ou plusieurs modèles de lettres ; chaque ligne dit les missions du modèle, ses rubriques vides, sa version et son état ; « Ouvrir » mène à la page du modèle',M+' l. 57 et l. 59'),
     donnees('les deux modèles, leurs missions et leurs dates sont inventés ; PILIQI n’en livre aucun texte (%s l. 59)'%M)]
mk('N16.7-modeles-de-lettres-de-mission','W22-8','Méthodes · lettres de mission','menu','Le tableau des modèles de lettres de mission : missions, rubriques vides, version et état.',M+' l. 57 à 59','Lettres de mission',c8('rempli'),l8('Lettres de mission','l’onglet « Lettres de mission » des méthodes du cabinet, vu par son propriétaire'))
mk('N16.7-modeles-de-lettres-de-mission-vide','W22-8','Méthodes · lettres de mission · aucun modèle','menu','« Aucun modèle de lettre de mission : créez le premier. »',M+' l. 57','Lettres de mission',c8('vide'),l8('Lettres de mission · aucun modèle','l’onglet sans aucun modèle : « Aucun modèle de lettre de mission : créez le premier. »'))
mk('N16.7-modeles-de-lettres-de-mission-apres','W22-8','Méthodes · modèle de lettre désactivé','après','Le modèle « Tenue BNC » passe « Désactivé le 03/12/2027 », avec « Réactiver ».',M+' l. 18 à 20','Lettres de mission',c8('apres'),l8('Lettres de mission · modèle désactivé','la ligne « Tenue BNC » passée « Désactivé le 03/12/2027 », avec « Réactiver » et « Modèle désactivé. »'))
print('g2 ok')
