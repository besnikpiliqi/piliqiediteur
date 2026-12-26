import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g6 import *
R172='images-module-17/R17.2-revision-cycles-et-visas'
N171='images-module-17/N17.1-cloture-etape-4-revision-visee'
N176='images-module-17/N17.6-lettre-de-mission-modele-et-rubriques'
def rep1(s,a,b,n=None):
    c=s.count(a); assert c>=1,(a[:60]); 
    if n: assert c==n,(a[:60],c)
    return s.replace(a,b)
# ---------------------------------------------------------------- écran 17 : seuil de signification
def r172_debut(seuil=None):
    c=contenu_de(R172)
    c=rep1(c,'Visée niveau 2</span><span class="visa17 visa17--ok">Niveau 1 · Inès B.</span><span class="visa17 visa17--ok">Niveau 2 · Paul R.</span>','Visée niveau 1</span><span class="visa17 visa17--ok">Niveau 1 · Inès B.</span>')
    c=rep1(c,'pastille--ok"><span class="pastille__point"></span>Visée niveau 1','pastille--info"><span class="pastille__point"></span>Visée niveau 1')
    c=rep1(c,'Cycles relus par Paul R. : 6 sur 8 ; 2 restent à viser au niveau 2.','Cycles relus par Paul R. : 0 sur 8 ; aucun n’est encore visé au niveau 2.')
    if seuil:
        c=rep1(c,'4 500,00 €, fixé le 28/11/2027 par Paul R.',seuil,1)
    else:
        c=rep1(c,'4 500,00 €, fixé le 28/11/2027 par Paul R.','Aucun seuil fixé : sans seuil, aucune ligne n’est « Sous le seuil ».',1)
        c=rep1(c,' et du seuil de signification de 4 500,00 €','')
    return c
def corps17(etat):
    haut=''; bases=''; mt='4 500,00'; motif=''
    if etat=='sans-reglage':
        haut=alerte('info','Votre cabinet ne propose aucune base : saisissez le seuil et son motif.'); mt=''
        bases=''
        prop=''
    else:
        lig=[ligne([cell('Base','Chiffre d’affaires net'),cell('Valeur lue en 2027','<span class="m22-num">1 500 000,00 €</span>',True),cell('Pourcentage','<span class="m22-num">0,3 %</span>',True),cell('Produit','<span class="m22-num">4 500,00 €</span>',True)]),
             ligne([cell('Base','Total du bilan'),cell('Valeur lue en 2027','<span class="m22-num">980 000,00 €</span>',True),cell('Pourcentage','<span class="m22-num">0,5 %</span>',True),cell('Produit','<span class="m22-num">4 900,00 €</span>',True)])]
        bases=('<p class="petit13">Les bases cochées par votre cabinet, lues dans les comptes de 2027.</p>'+table('minmax(0,1.5fr) 150px 96px 120px',['Base','Valeur lue en 2027','Pourcentage','Produit'],lig,'Bases du seuil de signification','tab13 tab15 m22-seuil'))
        prop='<div class="m22-total"><span>Proposition : <b>4 500,00 €</b> <span style="color:var(--tx2)">(le plus petit des produits)</span></span></div>'
    if etat=='refus': haut=alerte('danger','Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d’abord.')
    if etat=='autre': mt='4 800,00'; motif='Activité en croissance : le seuil de l’exercice précédent, relevé de 6 %, est retenu.'
    champs=('<div class="m22-grille2">'+champ('Montant retenu (en euros et centimes)','s-mt',mt,'Le plus petit des produits est proposé.' if etat!='sans-reglage' else 'À saisir : aucune base n’est proposée.',ph='0,00')+'<div></div></div>'
           +texte('Motif%s'%(' (exigé : le montant diffère de la proposition)' if etat in('autre','sans-reglage') else ' (exigé si le montant diffère de la proposition)'),'s-motif',motif,'Texte gardé avec le seuil · %d / 2 000'%len(motif),rows=3))
    return haut+bases+prop+champs
def mk17(nom,etat,tg,quoi,fond,sorte='fenêtre'):
    c=r172_debut() if fond=='debut' else contenu_de(R172)
    s=dossier('paul','Contrôles',c)
    f=fen('Seuil de signification de l’exercice 2027','Révision · Contrôles',corps17(etat),pied('Fixer le seuil'),grande=True)
    mkd(D17,nom,'W22-17',tg,sorte,quoi,M+' l. 39 et l. 40',s,[nouv(tg,quoi,M+' l. 39 et l. 40'),
      ajt('chaque base cochée par le cabinet, avec sa valeur lue dans les comptes de 2027, son pourcentage et son produit ; la proposition, le plus petit des produits ; le montant retenu, en euros et centimes ; le motif, exigé quand le montant diffère de la proposition',M+' l. 39'),
      ajt('« Fixer le seuil » écrit avec son jeton, daté, en ajout seul, avec sa base et son calcul ; le seuil ne change plus dès qu’une feuille est visée au niveau 2 : « Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d’abord. »',M+' l. 39 et l. 40'),
      donnees('les bases, leurs valeurs et leurs pourcentages sont inventés')],PAUL,css=CSSF+'.m22-seuil .tab13__tete,.m22-seuil .tab13__ligne{gap:6px 10px;padding-left:12px;padding-right:12px}',hautes=True,fenetre=f)
mk17('N17.14-fenetre-seuil-de-signification','rempli','Seuil de signification · proposition','Fenêtre « Seuil de signification de l’exercice 2027 » ouverte par « Fixer le seuil » : les bases cochées par le cabinet, la proposition de 4 500,00 € et le montant retenu.','debut')
mk17('N17.14-fenetre-seuil-de-signification-sans-reglage','sans-reglage','Seuil de signification · sans réglage du cabinet','« Votre cabinet ne propose aucune base : saisissez le seuil et son motif. »','debut')
mk17('N17.14-fenetre-seuil-de-signification-autre-montant','autre','Seuil de signification · autre montant','Montant de 4 800,00 € différent de la proposition, avec son motif écrit.','debut')
mk17('N17.14-fenetre-seuil-de-signification-refus','refus','Seuil de signification · refus','Refus : « Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d’abord. »','reel')
s=dossier('paul','Contrôles',r172_debut('4 500,00 €, fixé le 03/12/2027 par Paul R.').replace('Aucun seuil','Aucun seuil'))
# après : texte d'origine des revues analytiques (avec le seuil)
c=r172_debut('4 500,00 €, fixé le 03/12/2027 par Paul R.')
c=rep1(c,'au-delà de 15 % (réglage du cabinet) : ','au-delà de 15 % (réglage du cabinet) : ') if False else c
c=alerte('ok','Seuil de signification fixé.')+c
s=dossier('paul','Contrôles',c)
mkd(D17,'N17.14-fenetre-seuil-de-signification-apres','W22-17','Révision · seuil fixé','après','Retour à la révision : « Seuil de signification : 4 500,00 €, fixé le 03/12/2027 par Paul R. », avec « Seuil de signification fixé. ».',M+' l. 39',s,[nouv('Révision · seuil fixé','la révision après « Fixer le seuil » : « Seuil de signification : 4 500,00 €, fixé le 03/12/2027 par Paul R. »',M+' l. 39'),ajt('le seuil se montre avec sa date et son auteur ; les lignes de la revue analytique citent le réglage du cabinet et ce seuil',M+' l. 39 et l. 44'),donnees('le seuil de 4 500,00 € et les soldes sont inventés')],PAUL,css=CSSF,hautes=True)
# ---------------------------------------------------------------- écran 18 : viser la révision au niveau 3
CYC=[('Trésorerie','ok','Visée niveau 2','Inès B., Paul R. · 03/12/2027'),('Clients','ok','Visée niveau 2','Inès B., Paul R. · 02/12/2027'),('Fournisseurs','ok','Visée niveau 2','Inès B., Paul R. · 03/12/2027'),('Immobilisations','ok','Visée niveau 2','Inès B., Paul R. · 02/12/2027'),('Personnel','ok','Visée niveau 2','Inès B., Paul R. · 03/12/2027'),('Stocks et en-cours','neutre','Sans objet','Aucun compte n’a de solde'),('État','ok','Visée niveau 2','Inès B., Paul R. · 01/12/2027'),('Capitaux propres','ok','Visée niveau 2','Inès B., Paul R. · 01/12/2027')]
def corps18(etat):
    cyc=[list(x) for x in CYC]
    if etat=='refus':
        cyc[2]=['Fournisseurs','info','Visée niveau 1','Inès B. · 03/12/2027 ; le niveau 2 reste à donner']
        cyc[4]=['Personnel','attention','À revoir','Les soldes ont changé depuis le visa du 03/12/2027']
    haut=''
    note='Les comptes de l’exercice 2027 ont été revus cycle par cycle ; chaque feuille est visée au niveau 2, le seuil de signification est de 4 500,00 € et la trésorerie, les clients et les immobilisations ont été justifiés. Aucun point ne reste ouvert avec le client.'
    if etat=='refus': haut=alerte('danger','2 feuilles ne sont pas visées au niveau 2 : Fournisseurs, Personnel.')
    if etat=='sans-signataire': haut=alerte('danger','Dossier 0427 Atelier Morel n’a pas de signataire valable : désignez-en un.')
    lig=''.join('<div class="ligne17" style="padding:6px 0"><span>%s<small style="display:inline;margin-left:10px">%s</small></span><span class="ligne17__droite">%s</span></div>'%(n,d,past(k,e)) for n,k,e,d in cyc)
    t=texte('Note de synthèse (exigée)','n-note',note,'Texte interne du cabinet, 8 000 caractères au plus · %d / 8 000'%len(note),rows=3)
    return haut+'<div class="m22-sec"><p class="petit13">Chaque feuille qui n’est pas « Sans objet » doit être visée au niveau 2 ; seul le signataire vise la révision au niveau 3.</p>'+lig+'</div>'+t
def n171_prete():
    s=lire(N171); j=s.rfind('</style>')
    a=s.index('<ul class="liste13">',j); b=s.index('</ul>',a)
    ul=s[a:b]
    items=ul.split('<li>')[1:]
    ok_icon=items[0][:items[0].index('</span><span class="liste13__texte">')]  # icône ok
    ok_icon=ok_icon
    i0=items[0].replace('6 cycles sur 8 visés par Inès B. et Paul R.','8 cycles sur 8 : 7 visés au niveau 2 par Inès B. et Paul R., 1 sans objet').replace('pastille--attention"><span class="pastille__point"></span>2 à viser','pastille--ok"><span class="pastille__point"></span>Tous visés')
    i2=items[2]
    new='<ul class="liste13"><li>'+i0+'<li>'+i2
    return s[:a]+new+s[b:]
def n171_apres():
    s=lire(N171); j=s.rfind('</style>')
    a=s.index('<ul class="liste13">',j); b=s.index('</ul>',a)
    ul=s[a:b]; items=ul.split('<li>')[1:]
    i0=items[0].replace('6 cycles sur 8 visés par Inès B. et Paul R.','8 cycles sur 8 : 7 visés au niveau 2 par Inès B. et Paul R., 1 sans objet').replace('pastille--attention"><span class="pastille__point"></span>2 à viser','pastille--ok"><span class="pastille__point"></span>Tous visés')
    i2=items[2]
    i2=i2.replace('liste13__icone--attention','liste13__icone--ok').replace('<small>Le signataire vise la révision une fois les cycles visés au niveau 2, et les comptes arrêtés.</small>','<small>Visée par Claire D. le 03/12/2027, avec sa note de synthèse.</small>')
    i2=rep1(i2,'pastille--attention"><span class="pastille__point"></span>À faire','pastille--ok"><span class="pastille__point"></span>Faite')
    k=i2.index('<a class="bouton bouton--principal"'); k2=i2.index('</a>',k)+4
    i2=i2[:k]+i2[k2:]
    s=s[:a]+'<ul class="liste13"><li>'+i0+'<li>'+i2+s[b:]
    s=rep1(s,'<li class="encours"><span class="n17">4</span><b>Révision visée</b><small>En cours</small></li>','<li class="fait"><span class="n17">4</span><b>Révision visée</b><small>Fait</small></li>')
    s=rep1(s,'<li class=""><span class="n17">5</span><b>Comptes arrêtés</b></li>','<li class="encours"><span class="n17">5</span><b>Comptes arrêtés</b><small>En cours</small></li>')
    k=s.index('<ul class="liste13">',j); 
    k0=s.rfind('<section class="carte">',0,k)
    s=s[:k0]+alerte('ok','Révision de l’exercice visée au niveau 3.')+s[k0:]
    return s
def n171_sans_pastille(s): return s
def mk18(nom,etat,tg,quoi,sorte='fenêtre'):
    base=n171_prete() if etat=='prete' else lire(N171)
    f=fen('Viser la révision de l’exercice 2027 au niveau 3','Dossier 0427 SAS Atelier Morel',corps18(etat),pied('Viser la révision au niveau 3'),grande=True)
    mkd(D17,nom,'W22-18',tg,sorte,quoi,M+' l. 49 et l. 54 ; '+EQ+' l. 28',base,[nouv(tg,quoi,M+' l. 49 et l. 54 ; '+EQ+' l. 28'),
      ajt('la liste des feuilles, chacune avec son état et ses visas de niveau 2 ; la note de synthèse, exigée, 8 000 caractères au plus ; seul le signataire vise le niveau 3, quand chaque feuille qui n’est pas « Sans objet » est visée au niveau 2',M+' l. 49 et '+EQ+' l. 28'),
      ajt('« Viser la révision au niveau 3 » écrit avec son jeton, au journal d’audit du cabinet et à l’historique du dossier ; sans signataire valable, le geste est refusé',M+' l. 51 et '+EQ+' l. 33'),
      donnees('les cycles, leurs visas, leurs dates et la note de synthèse sont inventés')],CLAIRE,css=CSSF,hautes=True,fenetre=f)
mk18('N17.15-fenetre-viser-la-revision-niveau-3','prete','Viser la révision · niveau 3','Fenêtre « Viser la révision de l’exercice 2027 au niveau 3 » : les huit feuilles, toutes visées au niveau 2 ou sans objet, et la note de synthèse écrite.')
mk18('N17.15-fenetre-viser-la-revision-niveau-3-refus-feuilles','refus','Viser la révision · feuilles non visées','Refus : « 2 feuilles ne sont pas visées au niveau 2 : Fournisseurs, Personnel. »')
mk18('N17.15-fenetre-viser-la-revision-niveau-3-refus-signataire','sans-signataire','Viser la révision · sans signataire valable','Refus : « Dossier 0427 Atelier Morel n’a pas de signataire valable : désignez-en un. »')
mkd(D17,'N17.15-fenetre-viser-la-revision-niveau-3-apres','W22-18','Clôture · révision visée','après','Retour à l’étape 4 de la clôture : « Révision visée » faite, « Visée par Claire D. le 03/12/2027 », l’étape 5 en cours.',M+' l. 49',n171_apres(),[nouv('Clôture · révision visée','l’étape 4 « Révision visée » après le visa de niveau 3 : étape faite, « Visée par Claire D. le 03/12/2027 », étape 5 en cours',M+' l. 49 et '+EQ+' l. 28'),donnees('les dates et les noms sont inventés')],CLAIRE,css=CSSF,hautes=True)
c=contenu_de(R172)
c=rep1(c,'<span>Révision de l’exercice : niveau 3<small>Le signataire la vise une fois chaque feuille visée au niveau 2.</small></span>','<span>Révision de l’exercice : niveau 3 · Claire D. · 03/12/2027<small>Visée avec sa note de synthèse.</small></span>',1)
j=c.index('Révision de l’exercice : niveau 3'); k=c.index('À faire</span>',j)
seg=c[j:k+len('À faire</span>')]
seg2=seg.replace('pastille--attention','pastille--ok').replace('À faire</span>','Visée</span>')
c=c[:j]+seg2+c[k+len('À faire</span>'):]
s=dossier('claire','Contrôles',c)
mkd(D17,'N17.15-revision-de-l-exercice-visee-niveau-3','W22-18','Révision · niveau 3 visé','après','Retour à la révision : « Révision de l’exercice : niveau 3 · Claire D. · 03/12/2027 », pastille « Visée ».',M+' l. 49',s,[nouv('Révision · niveau 3 visé','la révision de « Contrôles » après le visa de niveau 3 : la ligne « Révision de l’exercice : niveau 3 · Claire D. · 03/12/2027 »',M+' l. 49'),donnees('les noms, les dates et les soldes sont inventés')],CLAIRE,css=CSSF,hautes=True)
print('g6c ok')
