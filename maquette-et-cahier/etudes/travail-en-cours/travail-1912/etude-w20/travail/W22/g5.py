import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g4 import *
PAUL='Paul R., chef de mission'; INES='Inès B., collaboratrice comptable'
RD1=[('Loyer SCI Les Charpentiers','Débit','SCI LES CHARPENTIERS','—','613200 Loyers immobiliers',True),('Abonnement téléphone','Débit','ORANGE','—','626000 Frais postaux et de télécommunications',True)]
RD2=[RD1[0],('Fournisseur Quincaillerie Martel','Débit','MARTEL','—','401000 Fournisseurs · Quincaillerie Martel',True),RD1[1]]
def c11(etat,qui='paul'):
    chap='<p class="plan-chapeau">Ces règles passent avant celles du cabinet. Le chef de mission et le signataire du dossier les règlent.</p>'
    fil='<nav class="m22-fil" aria-label="Fil d’Ariane"><a class="lien-discret" href="#">Banque</a> › Règles du dossier</nav>'
    msg=''
    if etat=='apres': msg=alerte('ok','Règle enregistrée : elle propose désormais son compte dans ce dossier.')
    if etat=='refus': msg=alerte('danger','Votre rôle dans ce dossier ne permet pas de régler une règle d’affectation.')
    barre=('<div class="barre-outils">'+btn('Nouvelle règle','secondaire',icone=PLUS)+'</div>') if qui=='paul' else ''
    regs=RD2 if etat=='apres' else RD1
    if etat=='vide': b1='<p class="m22-vide">Aucune règle pour ce dossier.</p>'
    else: b1=tab_regles(regs,qui=='paul','Règles du dossier 0427')
    cab=carte('Règles du cabinet','<p class="petit13" style="margin-bottom:10px">Réglées par le propriétaire du cabinet ; elles s’appliquent après celles du dossier.</p>'+tab_regles([r+(True,) if len(r)<6 else r for r in REG],False,'Règles du cabinet'))
    return fil+'<section class="carte">'+chap+msg+barre+'</section>'+carte('Règles du dossier',b1)+cab
def l11(t,quoi,extra=[]):
    return [nouv(t,quoi,M+' l. 29 et l. 31'),
     ajt('« Règles du dossier » dans « Banque » : le chef de mission et le signataire règlent les règles de leur dossier, avec les mêmes conditions et les mêmes gestes qu’une règle du cabinet ; elles passent avant celles du cabinet ; le reste de l’équipe les lit',M+' l. 31'),
     ajt('la liste, en lecture, des règles actives du cabinet, « Réglées par le propriétaire du cabinet »',M+' l. 31')]+extra+[donnees('les règles « Loyer SCI Les Charpentiers » et « Abonnement téléphone » et leurs comptes sont inventés ; les règles du cabinet sont celles de « Méthodes du cabinet »')]
def mk11(nom,etat,qui,tg,quoi,sorte='menu',extra=[]):
    s=dossier(qui,'Banque',c11(etat,qui))
    mkd(D16,nom,'W22-11',tg,sorte,quoi,M+' l. 29 et l. 31',s,l11(tg,quoi,extra),PAUL if qui=='paul' else INES,hautes=True)
mk11('N16.12-regles-du-dossier','rempli','paul','Règles du dossier','« Loyer SCI Les Charpentiers » et « Abonnement téléphone », avec leurs gestes ; en lecture, les règles du cabinet.')
mk11('N16.12-regles-du-dossier-vide','vide','paul','Règles du dossier · aucune règle','« Aucune règle pour ce dossier. »')
mk11('N16.12-regles-du-dossier-vue-par-ines','rempli','ines','Règles du dossier · vue par la collaboratrice comptable','Les mêmes tableaux sans « Nouvelle règle » ni gestes, vus par Inès B.',extra=[ajt('une collaboratrice comptable lit les règles du dossier ; elle ne les règle pas',M+' l. 31')])
mk11('N16.12-regles-du-dossier-refus','refus','ines','Règles du dossier · demande refusée','Refus : « Votre rôle dans ce dossier ne permet pas de régler une règle d’affectation. »',extra=[ajt('une demande d’un autre rôle est refusée par le serveur',M+' l. 31')])
# ====================================================== écran 12
def fen12(etat):
    haut=''
    nom,sens,t1,t2,compte,aux,libe='','Débit','','','','',''
    if etat=='prerempli':
        nom,sens,t1,t2,libe='Loyer SCI Les Charpentiers','Débit','SCI LES CHARPENTIERS','','Loyer'
    if etat=='refus-version': haut=alerte('danger','Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    corps=(haut+('<p class="petit13">Préremplie du sens et du libellé de l’opération « PRLV SEPA SCI LES CHARPENTIERS LOYER DEC ».</p>' if etat=='prerempli' else '')
      +'<p class="petit13">Elle vaut pour ce dossier et passe avant les règles du cabinet. Toutes les conditions sont requises ; elle ne crée rien et ne propose jamais de TVA.</p>'
      +'<div class="m22-grille2">'+champ('Nom','rd-nom',nom,'100 caractères au plus.')+select('Sens','rd-sens',['Débit','Crédit'],sens)+'</div>'
      +'<div class="m22-pile"><span class="champ__libelle">Le libellé de l’opération contient</span><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px">'+champ('Texte 1','rd-t1',t1,'De 2 à 60 caractères.')+champ('Texte 2 (facultatif)','rd-t2',t2)+champ('Texte 3 (facultatif)','rd-t3','')+'</div></div>'
      +select('Montant','rd-mt',['Aucun','Égal à','Entre… et…'],'Aucun')
      +'<div class="m22-grille2">'+champ('Compte proposé','rd-compte',compte,'Un compte du plan du dossier ; un compte de tiers est permis dans une règle du dossier.',ph='Rechercher un compte')+champ('Compte auxiliaire','rd-aux',aux,'Pour un compte de tiers seulement.',ph='Compte de tiers')+'</div>'
      +champ('Libellé de l’écriture (facultatif)','rd-lib',libe,'Celui de l’opération, sinon.',largeur='max-width:420px'))
    return fen('Nouvelle règle du dossier 0427 SAS Atelier Morel','Règles du dossier · Banque',corps,pied('Enregistrer la règle'),grande=True)
def mk12(nom,etat,tg,quoi,fond='regles'):
    s=dossier('paul','Banque',c11('vide' if etat=='vide' else 'rempli'))
    mkd(D16,nom,'W22-12',tg,'fenêtre',quoi,M+' l. 20, l. 27 et l. 31',s,[nouv(tg,quoi,M+' l. 27, l. 28 et l. 31'),
      ajt('les champs de la règle du cabinet, avec le compte de tiers permis et son compte auxiliaire : une règle du dossier peut proposer un compte de tiers',M+' l. 31'),
      ajt('« Enregistrer la règle » écrit avec son jeton, s’inscrit au journal d’audit du cabinet et à l’historique du dossier ; la fenêtre envoie la version qu’elle a lue',M+' l. 20 et l. 31'),
      donnees('le nom et les textes de la règle sont inventés')],PAUL,fenetre=fen12(etat),hautes=True)
mk12('N16.12-fenetre-regle-du-dossier','vide','Règle du dossier · nouvelle','Fenêtre « Nouvelle règle du dossier 0427 SAS Atelier Morel », ouverte depuis « Règles du dossier » : champs vides.')
mk12('N16.12-fenetre-regle-du-dossier-refus-version','refus-version','Règle du dossier · version changée','Refus : « Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »')
s=dossier('paul','Banque',c11('apres'))
mkd(D16,'N16.12-fenetre-regle-du-dossier-apres','W22-12','Règle du dossier · enregistrée','après','Retour à « Règles du dossier » : la règle s’ajoute au rang choisi, avec « Règle enregistrée : elle propose désormais son compte dans ce dossier. ».',M+' l. 31',s,l11('Règle du dossier · enregistrée','« Règles du dossier » après « Enregistrer la règle » : la règle « Fournisseur Quincaillerie Martel » s’ajoute au rang 2, avec le message « Règle enregistrée : elle propose désormais son compte dans ce dossier. »'),PAUL,hautes=True)
# depuis une opération : Banque de Paul R.
def c_banque(avec_regle):
    c=contenu_de('images-module-16/R16.4-banque-tenue-par-mon-cabinet')
    k=c.index('PRLV SEPA SCI LES CHARPENTIERS LOYER DEC'); a=c.rfind('<li>',0,k); b=c.index('</li>',k)+5
    li=c[a:b]
    if not avec_regle:
        li=li.replace('Règle du dossier « Loyer SCI Les Charpentiers » → 613200 Loyers immobiliers','Aucune règle ne propose de compte pour cette opération')
        va=li.index('<a class="bouton bouton--principal"'); vb=li.index('</a>',va)+4
        li=li[:va]+'<a class="bouton bouton--secondaire" href="#">Créer une règle</a>'+li[vb:]
        li=li.replace('liste13__icone liste13__icone--ok','liste13__icone')
    c=c[:a]+li+c[b:]
    return c
def mkbq(nom,id_,tg,quoi,avec_regle,fen_=None,sorte='fenêtre',msg=''):
    c=c_banque(avec_regle)
    if msg: c=msg+c
    s=dossier('paul','Banque',c)
    mkd(D16,nom,id_,tg,sorte,quoi,M+' l. 29 et l. 31',s,[nouv(tg,quoi,M+' l. 29 et l. 31'),
      ajt('sur une opération à affecter qu’aucune règle ne propose, « Créer une règle », offert au chef de mission et au signataire seulement, ouvre la fenêtre préremplie du sens et du libellé de l’opération',M+' l. 31'),
      ajt('la proposition d’une règle du dossier dit « Règle du dossier « [nom] » → [compte] [intitulé] » ; « Valider » crée l’écriture avec « Proposée par la règle « [nom] », validée par [nom] »',M+' l. 29 et l. 30')],PAUL,fenetre=fen_,hautes=True)
mkbq('N16.12-fenetre-regle-du-dossier-depuis-une-operation','W22-12','Règle du dossier · depuis une opération','Fenêtre préremplie du sens, « Débit », et du libellé de l’opération « PRLV SEPA SCI LES CHARPENTIERS LOYER DEC », ouverte par « Créer une règle » dans « Banque ».',False,fen12('prerempli'))
mkbq('N16.12-banque-regle-du-dossier-creee','W22-12','Banque · règle du dossier créée','Retour à « Banque » : l’opération montre « Règle du dossier « Loyer SCI Les Charpentiers » → 613200 Loyers immobiliers » et « Valider ».',True,None,'après',alerte('ok','Règle enregistrée : elle propose désormais son compte dans ce dossier.'))
print('g5 ok')
