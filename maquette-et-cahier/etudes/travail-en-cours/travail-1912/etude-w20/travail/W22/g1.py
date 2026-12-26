import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib2 import *
D16='images-module-16/'
COMPTE='Claire D., propriétaire du cabinet'
def mk(nom,id_,titre_gal,sorte,quoi,regles,actif,contenu,lis,fenetre=None,compte=COMPTE,css='',desc=None,titre_html=None,hautes=False,avant=''):
    s=cab_page(actif,contenu,avant)
    if fenetre: s=avec_fenetre(s,fenetre)
    s=finalise(s,(titre_html or titre_gal)+' · PILIQI',lis,css)
    s=set_desc(s,desc or ('%s : %s'%(titre_gal,quoi)))
    if hautes: s=haute(s)
    ecrit(D16,nom,s,{'id':id_,'titre':titre_gal,'compte':compte,'sorte':sorte,'quoi':quoi,'regles':regles})
    # liens des onglets (page de l'état dans le fichier des états, sauf les pages du lot)
    return s
# ============================================================ écran 1
MODELES=[('Loyer mensuel','OD',3,'01/12/2027',True),('Échéance d’emprunt','OD',4,'15/10/2027',True),('Salaires du mois','OD',5,'02/09/2027',False)]
def c1(etat):
    chap='<p class="plan-chapeau">Un modèle prépare un brouillard dans un dossier ; il ne valide rien et ne change aucune écriture déjà créée.</p>'
    msg=''
    mod=[list(m) for m in MODELES]
    if etat=='apres':
        mod[1]=['Échéance d’emprunt','OD',4,'15/10/2027',False,'03/12/2027']
        msg=alerte('ok','Modèle désactivé.')
    barre='<div class="barre-outils">'+btn('Nouveau modèle','secondaire',icone=PLUS)+'</div>'
    if etat=='vide':
        corps='<p class="m22-vide">Aucun modèle d’écriture : créez le premier.</p>'
    else:
        lig=[]
        for m in mod:
            actif=m[4]
            if actif: etatp=past('ok','Actif'); g=btn('Changer','secondaire',True)+btn('Désactiver','secondaire',True)
            else:
                dd=m[5] if len(m)>5 else '15/11/2027'
                etatp=past('neutre','Désactivé le %s'%dd); g=btn('Changer','secondaire',True)+btn('Réactiver','secondaire',True)
            lig.append(ligne([cell('Nom','<b style="font-weight:600">%s</b>'%m[0]),cell('Journal',mono(m[1])),cell('Lignes','<span class="m22-num">%d</span>'%m[2]),cell('Version du','<span class="m22-num">%s</span>'%m[3]),cell('État',etatp),cell('Gestes',g,True)],grise=not actif))
        corps=table('minmax(0,1.5fr) 80px 80px 120px minmax(0,1.3fr) max-content',['Nom','Journal','Lignes','Version du','État','Gestes'],lig,'Modèles d’écritures')
    return '<section class="carte">'+chap+msg+barre+corps+'</section>'
def l1(titre_c,quoi,extra=[]):
    return [nouv(titre_c,quoi,M+' l. 17 et l. 22 à 25 ; '+EQ+' l. 52'),
      ajt('l’onglet « Modèles d’écritures » de la page « Méthodes du cabinet », que le propriétaire du cabinet règle seul ; le tableau dit le nom, le journal proposé, le nombre de lignes, la version et l’état de chaque modèle',M+' l. 17 et l. 23'),
      ajt('« Désactiver » retire le modèle des choix et « Réactiver » l’y remet, sans fenêtre, chacun avec son jeton ; un modèle ne se supprime pas, et un modèle changé ne touche aucune écriture déjà créée',M+' l. 18 à 20')]+extra+[donnees('les trois modèles, leurs journaux, leurs nombres de lignes et leurs dates sont inventés ; PILIQI n’en livre aucun (%s l. 23)'%M)]
mk('N16.7-modeles-d-ecritures','W22-1','Méthodes · modèles d’écritures','menu','Le tableau des modèles d’écritures du cabinet : nom, journal, lignes, version et état, avec les gestes.',M+' l. 17, l. 22 à 25','Modèles d’écritures',c1('rempli'),l1('Modèles d’écritures','l’onglet « Modèles d’écritures » des méthodes du cabinet, vu par son propriétaire'))
mk('N16.7-modeles-d-ecritures-vide','W22-1','Méthodes · modèles d’écritures · aucun modèle','menu','Aucun modèle d’écriture : « Aucun modèle d’écriture : créez le premier. ».',M+' l. 17 et l. 23','Modèles d’écritures',c1('vide'),l1('Modèles d’écritures · aucun modèle','l’onglet sans aucun modèle : « Aucun modèle d’écriture : créez le premier. »'))
mk('N16.7-modeles-d-ecritures-apres','W22-1','Méthodes · modèle désactivé','après','Le modèle « Échéance d’emprunt » passe « Désactivé le 03/12/2027 », avec « Réactiver » et le message « Modèle désactivé. ».',M+' l. 18 à 20','Modèles d’écritures',c1('apres'),l1('Modèles d’écritures · modèle désactivé','la ligne « Échéance d’emprunt » passée « Désactivé le 03/12/2027 », avec « Réactiver » et le message « Modèle désactivé. »'))
# ============================================================ écran 2 : fenêtre modèle d'écriture
def ligne_mod(compte,intitule,sens,lib,mtype,mont,idx,err=False):
    c=champ('Compte','mc%d'%idx,compte,aide=('<span class="petit13" style="display:inline">%s</span>'%intitule) if intitule else '',ph='Compte du plan standard' if not compte else '')
    sensd=select('Sens','ms%d'%idx,['Débit','Crédit'],sens) if sens else select('Sens','ms%d'%idx,['Débit','Crédit'],'Débit')
    li=champ('Libellé (facultatif)','ml%d'%idx,lib)
    mt=select('Montant','mt%d'%idx,['Fixe','À saisir','Équilibre'],mtype)
    if mtype=='Fixe':
        mt='<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px">'+mt+champ('Montant fixe','mm%d'%idx,mont)+'</div>'
    return '<div class="m22-ligne">'+c+sensd+li+'<div class="m22-pile" style="gap:0">'+mt+'</div><div class="m22-ligne__fin">'+btn('Retirer','secondaire',True)+'</div></div>'
def fen2(etat):
    if etat=='vide':
        nom,lib,jr='','',' OD'.strip()
        lignes=[ligne_mod('','','','','À saisir','',1),ligne_mod('','','','','À saisir','',2)]
        tot='Aucun montant fixe.'
        titre='Nouveau modèle d’écriture'
    elif etat=='refus-montants':
        nom,lib='Loyer mensuel','Loyer du mois'
        lignes=[ligne_mod('613200','Loyers immobiliers','Débit','Loyer','Fixe','2 600,00',1),ligne_mod('445660','TVA déductible sur autres biens et services','Débit','TVA sur loyer','Fixe','520,00',2),ligne_mod('401000','Fournisseurs','Crédit','Loyer à payer','Fixe','3 000,00',3)]
        tot='<b>Montants fixes · Débit 3 120,00 € · Crédit 3 000,00 €.</b>'
        titre='Modèle d’écriture · Loyer mensuel'
    else:
        nom,lib='Loyer mensuel','Loyer du mois'
        lignes=[ligne_mod('613200','Loyers immobiliers','Débit','Loyer','À saisir','',1),ligne_mod('445660','TVA déductible sur autres biens et services','Débit','TVA sur loyer','À saisir','',2),ligne_mod('401000','Fournisseurs','Crédit','Loyer à payer','Équilibre','',3)]
        tot='<b>Montants fixes · Débit 0,00 € · Crédit 0,00 €.</b> La ligne « Équilibre » prend la différence à l’application du modèle.'
        titre='Modèle d’écriture · Loyer mensuel'
    haut=''
    if etat=='refus-montants': haut=alerte('danger','Les montants fixes ne s’équilibrent pas : il manque 120,00 € au crédit.')
    if etat=='refus-version': haut=alerte('danger','Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    corps=(haut+'<p class="petit13">Le modèle prépare un brouillard : aucune écriture ne naît seule, et un modèle changé ne touche aucune écriture déjà créée.</p>'
      +'<div class="m22-grille2">'+champ('Nom','m-nom',nom,'100 caractères au plus.')+champ('Libellé de l’écriture','m-lib',lib,'100 caractères au plus.')+select('Journal proposé','m-jr',['OD','IN'],'OD')+'</div>'
      +'<div class="m22-pile">'+''.join(lignes)+'<div class="m22-barre">'+btn('Ajouter une ligne','secondaire',True,PLUS)+'<span class="petit13">De deux à cinquante lignes ; une ligne « Équilibre » au plus.</span></div></div>'
      )
    pg='<div class="m22-total" style="margin-right:auto;padding:6px 12px"><span>'+tot+'</span></div>'
    return fen(titre,'Modèles d’écritures · Cabinet Exemple',corps,pg+pied('Enregistrer le modèle'),grande=True)
def base_c1_for(etat): return c1('vide' if etat=='vide' else 'rempli')
def l2(etat,quoi,tg_='Modèle d’écriture'):
    L=[nouv(tg_,quoi,M+' l. 20 et l. 23'),
     ajt('nom, libellé de l’écriture, journal proposé (OD ou IN) et de deux à cinquante lignes : compte du plan standard, sens, libellé facultatif et montant fixe, à saisir ou équilibre ; les totaux des montants fixes se calculent dans la page, sans appel au serveur',M+' l. 23'),
     ajt('« Enregistrer le modèle » écrit avec son jeton unique ; la fenêtre envoie la version qu’elle a lue, et une version changée depuis fait refuser sans rien écrire',M+' l. 20'),
     donnees('Loyer mensuel, ses trois lignes (613200, 445660, 401000) et les montants 2 600,00 €, 520,00 € et 3 000,00 € sont inventés')]
    return L
def mk2(nom,etat,titre_gal,quoi,sorte='fenêtre'):
    mk(nom,'W22-2',titre_gal,sorte,quoi,M+' l. 20 et l. 23','Modèles d’écritures',base_c1_for(etat),l2(etat,quoi,titre_gal),fenetre=fen2(etat),hautes=True)
mk2('N16.7-fenetre-modele-d-ecriture','rempli','Modèle d’écriture · changer','Fenêtre « Modèle d’écriture » ouverte par « Changer » sur « Loyer mensuel » : trois lignes, 613200 et 445660 « À saisir », 401000 « Équilibre ».')
mk2('N16.7-fenetre-modele-d-ecriture-vide','vide','Modèle d’écriture · nouveau','Fenêtre « Nouveau modèle d’écriture » : champs vides et deux lignes vides.')
mk2('N16.7-fenetre-modele-d-ecriture-refus-montants','refus-montants','Modèle d’écriture · montants fixes refusés','Refus : « Les montants fixes ne s’équilibrent pas : il manque 120,00 € au crédit. »')
mk2('N16.7-fenetre-modele-d-ecriture-refus-version','refus-version','Modèle d’écriture · version changée','Refus : « Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »')
def c1_apres2():
    s=c1('rempli')
    s=s.replace('<b style="font-weight:600">Loyer mensuel</b></div><div data-l="Journal" role="cell"><span class="mono13">OD</span></div><div data-l="Lignes" role="cell"><span class="m22-num">3</span></div><div data-l="Version du" role="cell"><span class="m22-num">01/12/2027</span>','<b style="font-weight:600">Loyer mensuel</b></div><div data-l="Journal" role="cell"><span class="mono13">OD</span></div><div data-l="Lignes" role="cell"><span class="m22-num">3</span></div><div data-l="Version du" role="cell"><span class="m22-num">03/12/2027</span>')
    assert '03/12/2027' in s
    return s.replace('<div class="barre-outils">',alerte('ok','Modèle enregistré.')+'<div class="barre-outils">',1)
mk('N16.7-fenetre-modele-d-ecriture-apres','W22-2','Modèle d’écriture · enregistré','après','Retour au tableau : « Loyer mensuel » dit « Version du 03/12/2027 » ; message « Modèle enregistré. ».',M+' l. 18 et l. 20','Modèles d’écritures',c1_apres2(),[nouv('Modèle d’écriture · enregistré','le tableau des modèles après « Enregistrer le modèle » : « Loyer mensuel » dit « Version du 03/12/2027 » et le message « Modèle enregistré. » s’affiche',M+' l. 18 et l. 20'),ajt('chaque changement crée une version datée, en ajout seul ; la précédente reste lisible',M+' l. 18')])
# ============================================================ écran 3
REG=[('Frais bancaires','Débit','FRAIS','entre 1,00 € et 60,00 €','627000 Services bancaires',True),('URSSAF','Débit','URSSAF','—','431000 Sécurité sociale',True),('DGFIP TVA','Débit','DGFIP · TVA','—','445510 TVA à décaisser',True)]
REGD=[('Loyer SCI Les Charpentiers','Débit','SCI LES CHARPENTIERS','—','613200 Loyers immobiliers'),('Abonnement téléphone','Débit','ORANGE','—','626000 Frais postaux et de télécommunications')]
def tab_regles(regs,gestes=True,aria='Règles'):
    lig=[]
    n=len(regs)
    for i,r in enumerate(regs):
        g=''
        if gestes:
            if i>0: g+=btn('Monter','secondaire',True)
            if i<n-1: g+=btn('Descendre','secondaire',True)
            g+=btn('Changer','secondaire',True)+btn('Désactiver' if r[5] else 'Réactiver','secondaire',True)
        cs=[cell('Rang','<span class="m22-num">%d</span>'%(i+1)),cell('Nom','<b style="font-weight:600">%s</b>'%r[0]),cell('Sens',r[1]),cell('Le libellé contient','<span class="mono13">%s</span>'%r[2]),cell('Montant',r[3]),cell('Compte proposé','<span class="mono13">%s</span>'%r[4].split(' ')[0]+' '+' '.join(r[4].split(' ')[1:])),cell('État',past('ok','Active') if (len(r)<6 or r[5]) else past('neutre','Désactivée'))]
        if gestes: cs.append(cell('Gestes',g,True))
        lig.append(ligne(cs))
    tetes=['Rang','Nom','Sens','Le libellé contient','Montant','Compte proposé','État']+(['Gestes'] if gestes else [])
    cols='34px minmax(92px,1fr) 54px minmax(86px,1fr) minmax(92px,.9fr) minmax(116px,1.2fr) 76px'+(' 184px' if gestes else '')
    return table(cols,tetes,lig,aria)
def c3(etat):
    chap='<p class="plan-chapeau">Une règle propose un compte pour une opération bancaire sans document de PILIQI ; elle ne crée rien et ne propose jamais de TVA. Les règles d’un dossier, réglées par son chef de mission et son signataire, passent avant celles du cabinet.</p>'
    msg=alerte('ok','Ordre des règles enregistré.') if etat=='apres' else ''
    barre='<div class="barre-outils">'+btn('Nouvelle règle','secondaire',icone=PLUS)+'</div>'
    regs=list(REG)
    if etat=='apres': regs=[REG[1],REG[0],REG[2]]
    if etat=='vide':
        b1='<p class="m22-vide">Aucune règle d’affectation : créez la première.</p>'
        b2='<p class="m22-vide">Aucune règle n’est réglée dans les dossiers.</p>'
    else:
        b1=tab_regles(regs,True,'Règles du cabinet')
        b2=('<p class="petit13" style="margin-bottom:6px"><b style="font-weight:600;color:var(--tx)">0427 SAS Atelier Morel</b> · chef de mission : Paul R.</p>'+tab_regles(REGD,False,'Règles du dossier 0427'))
    return ('<section class="carte">'+chap+msg+barre+'</section>'
      +carte('Règles du cabinet',b1)
      +carte('Règles des dossiers','<p class="petit13" style="margin-bottom:10px">En lecture : chaque dossier règle les siennes, qui passent avant celles du cabinet.</p>'+b2))
def l3(t,quoi,extra=[]):
    return [nouv(t,quoi,M+' l. 27 à 31 ; '+EQ+' l. 52'),
     ajt('l’onglet « Règles d’affectation » : les règles du cabinet rangées, réglées par le propriétaire seul, avec « Monter », « Descendre », « Changer » et « Désactiver » ou « Réactiver » ; une règle porte un nom, ses conditions et son compte proposé',M+' l. 27'),
     ajt('le bloc « Règles des dossiers », en lecture et sans geste, rangé par dossier avec son chef de mission : le chef de mission et le signataire d’un dossier règlent les règles de leur dossier, qui passent avant celles du cabinet ; le propriétaire les lit',M+' l. 31')]+extra+[donnees('les règles, leurs libellés, leurs comptes et le dossier 0427 sont inventés ; PILIQI n’en livre aucune (%s l. 27)'%M)]
mk('N16.7-regles-d-affectation','W22-3','Méthodes · règles d’affectation','menu','Les règles du cabinet rangées, avec leurs gestes, et en lecture les règles des dossiers.',M+' l. 27 à 31','Règles d’affectation',c3('rempli'),l3('Règles d’affectation','l’onglet « Règles d’affectation » des méthodes du cabinet, vu par son propriétaire'))
mk('N16.7-regles-d-affectation-vide','W22-3','Méthodes · règles d’affectation · aucune règle','menu','« Aucune règle d’affectation : créez la première. »',M+' l. 27','Règles d’affectation',c3('vide'),l3('Règles d’affectation · aucune règle','l’onglet sans aucune règle : « Aucune règle d’affectation : créez la première. »'))
mk('N16.7-regles-d-affectation-apres','W22-3','Méthodes · règles · ordre changé','après','Après « Monter » sur « URSSAF » : le nouvel ordre, avec « Ordre des règles enregistré. ».',M+' l. 20 et l. 29','Règles d’affectation',c3('apres'),l3('Règles d’affectation · ordre changé','le nouvel ordre après « Monter » sur « URSSAF », avec le message « Ordre des règles enregistré. »',[ajt('la proposition prend le compte de la première règle active qui convient, dans l’ordre des rangs, les règles du dossier avant celles du cabinet',M+' l. 29')]))
# ============================================================ écran 4 fenêtre règle
def fen4(etat):
    haut=''
    nom,sens,t1,t2,t3,mtype,m1,m2,compte,libe='', 'Débit','','','','Aucun','','','',''
    if etat!='vide':
        nom,sens,t1,mtype,m1,m2,compte,libe='Frais bancaires','Débit','FRAIS','Entre… et…','1,00','60,00','627000','Frais bancaires'
    if etat=='refus-tiers':
        nom,sens,t1,t2,mtype,m1,m2,compte,libe='Loyer SCI','Débit','SCI LES','CHARPENTIERS','Aucun','','','401000',''
        haut=alerte('danger','Une règle du cabinet ne propose pas un compte de tiers : choisissez un compte de charge, de produit ou de trésorerie.')
    if etat=='refus-version': haut=alerte('danger','Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    montant=select('Montant','r-mt',['Aucun','Égal à','Entre… et…'],mtype)
    if mtype=='Entre… et…': mm='<div class="m22-grille2">'+champ('De','r-m1',m1,'Comparé au montant de l’opération, sans son signe.')+champ('À','r-m2',m2)+'</div>'
    else: mm=''
    err=(etat=='refus-tiers')
    corps=(haut+'<p class="petit13">Toutes les conditions sont requises. La règle ne crée rien et ne propose jamais de TVA.</p>'
      +'<div class="m22-grille2">'+champ('Nom','r-nom',nom,'100 caractères au plus.')+select('Sens','r-sens',['Débit','Crédit'],sens)+'</div>'
      +'<div class="m22-pile"><span class="champ__libelle">Le libellé de l’opération contient</span><div class="m22-grille2">'+champ('Texte 1','r-t1',t1,'De 2 à 60 caractères ; sans tenir compte des majuscules ni des accents.')+champ('Texte 2 (facultatif)','r-t2',t2)+champ('Texte 3 (facultatif)','r-t3',t3)+'</div></div>'
      +'<div class="m22-pile">'+montant+mm+'</div>'
      +'<div class="m22-grille2">'+champ('Compte proposé','r-compte',compte,'Un compte du plan standard du cabinet : charge, produit ou trésorerie, jamais un compte de tiers.',erreur=err,ph='Rechercher un compte')+champ('Libellé de l’écriture (facultatif)','r-lib',libe,'Celui de l’opération, sinon.')+'</div>')
    titre='Nouvelle règle d’affectation' if etat=='vide' else 'Règle d’affectation · '+nom
    return fen(titre,'Règles d’affectation · Cabinet Exemple',corps,pied('Enregistrer la règle'),grande=True)
def mk4(nom,etat,tg,quoi):
    mk(nom,'W22-4',tg,'fenêtre',quoi,M+' l. 20, l. 27 et l. 28','Règles d’affectation',c3('vide' if etat=='vide' else 'rempli'),[nouv(tg,quoi,M+' l. 20, l. 27 et l. 28'),
      ajt('nom, sens (débit ou crédit), un à trois textes que le libellé contient, montant facultatif (égal à ou compris entre deux), compte proposé du plan standard, jamais un compte de tiers dans une règle du cabinet, et libellé facultatif',M+' l. 27'),
      ajt('« Enregistrer la règle » écrit avec son jeton ; la fenêtre envoie la version qu’elle a lue',M+' l. 20'),
      donnees('la règle « Frais bancaires », son texte « FRAIS », ses montants de 1,00 € à 60,00 € et le compte 627000 sont inventés')],fenetre=fen4(etat),hautes=True)
mk4('N16.7-fenetre-regle-d-affectation','rempli','Règle d’affectation · changer','Fenêtre « Règle d’affectation » ouverte par « Changer » sur « Frais bancaires ».')
mk4('N16.7-fenetre-regle-d-affectation-vide','vide','Règle d’affectation · nouvelle','Fenêtre « Nouvelle règle d’affectation » : champs vides.')
mk4('N16.7-fenetre-regle-d-affectation-refus-tiers','refus-tiers','Règle d’affectation · compte de tiers refusé','Refus : « Une règle du cabinet ne propose pas un compte de tiers : choisissez un compte de charge, de produit ou de trésorerie. »')
mk4('N16.7-fenetre-regle-d-affectation-refus-version','refus-version','Règle d’affectation · version changée','Refus : « Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »')
def c3_apres4():
    s=c3('rempli')
    return s.replace('<div class="barre-outils">',alerte('ok','Règle enregistrée.')+'<div class="barre-outils">',1)
mk('N16.7-fenetre-regle-d-affectation-apres','W22-4','Règle d’affectation · enregistrée','après','Retour à la liste des règles, avec « Règle enregistrée. ».',M+' l. 18 et l. 20','Règles d’affectation',c3_apres4(),[nouv('Règle d’affectation · enregistrée','la liste des règles du cabinet après « Enregistrer la règle », avec le message « Règle enregistrée. »',M+' l. 18 et l. 20'),ajt('chaque changement crée une version datée, en ajout seul',M+' l. 18')])
print('g1a ok')
