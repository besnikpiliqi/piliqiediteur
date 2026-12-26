import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
from lib import *
D='images-module-11'
MIN='<main class="main" id="main">'
def get_main(p):
    s=load(p); return s[s.index('<main'):s.index('</main>')+7]
def inner(m): return m[len(MIN):-7]
EM='emails-audit-fichiers.md'

def row(num_,type_,etab,numero,date,tiers,ttc):
    return '<tr><td><input aria-label="Choisir %s" data-c="dlsel" type="checkbox" value="%s"/></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="r">%s</td></tr>' % (numero,num_,type_,etab,numero,date,tiers,ttc)

def dl_page(depart,name,title,etab_label,etab_code,docs,band,micro=False,compta=False,reste_lien=None):
    m=get_main(D+'/E11.4-telecharger-les-documents-de-la-societe.html')
    # types : ni état du stock ni taxe de séjour (aucune de ces activités)
    m,n=re.subn(r'<div class="ajout" data-etiquette="Ajout"><label class="fi-chk n"><input data-c="dltype" type="checkbox" value="stock"/>.*?</label></div>','',m,flags=re.S); assert n==1
    m,n=re.subn(r'<div class="ajout" data-etiquette="Ajout"><label class="fi-chk n"><input data-c="dltype" type="checkbox" value="sejour"/>.*?</label></div>','',m,flags=re.S); assert n==1
    # établissements
    i=m.index('<legend>Établissements</legend>'); j=m.index('</fieldset>',i)
    m=m[:i]+'<legend>Établissements</legend><div class="pg-cols2"><label class="fi-chk n"><input checked="" data-c="dlsoc" type="checkbox"/><span>Toute la société (charges sans établissement)</span></label><label class="fi-chk n"><input checked="" data-c="dletab" type="checkbox" value="%s"/><span>%s (%s)</span></label></div>'%(etab_code,etab_label,etab_code)+m[j:]
    # documents trouvés
    m=re.sub(r'<h3>Documents trouvés : \d+</h3>','<h3>Documents trouvés : %d</h3>'%len(docs),m)
    i=m.index('<tbody>')+7; j=m.index('</tbody>')
    m=m[:i]+''.join(docs)+m[j:]
    m=rep(m,'Page 1 sur 60','Page 1 sur 1')
    m=rep(m,'<button class="fi-btn gray sm" data-a="dlpage" data-p="2" type="button">Page suivante</button>','<button class="fi-btn gray sm" data-a="dlpage" data-p="2" disabled="" type="button">Page suivante</button>')
    if not compta:
        m,n=re.subn(r'<div class="ajout" data-etiquette="Ajout"><section class="fi-sec"><div class="sh2"><div class="tt">Comptabilité</div>.*?</section></div>','',m,flags=re.S); assert n==1
    if micro:
        livres=('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Livres du micro-entrepreneur</h3></div></div><div class="sb">'
          '<p class="pg-gris">PILIQI produit lui-même ces deux livres, pour la période choisie ci-dessus, tant que l’entreprise est au régime micro : ils s’arrêtent la veille du régime réel.</p>'
          '<div class="pg-row"><b>Livre des recettes</b><button class="fi-btn gray" type="button">Télécharger (PDF)</button><button class="fi-btn gray" type="button">Télécharger (tableur)</button></div>'
          '<div class="pg-row pg-mt"><b>Registre des achats</b><button class="fi-btn gray" type="button">Télécharger (PDF)</button><button class="fi-btn gray" type="button">Télécharger (tableur)</button></div></div></section>')
        k=m.index('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Vos téléchargements')
        m=m[:k]+livres+m[k:]
    s=load(depart)
    s=set_title(s,title+' · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Télécharger les documents'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,band)
    write(D,name,s)
    # liens : tout ce qui est de l'affichage, puis les gestes qui ouvrent un écran
    for l in ('Ce mois','Mois dernier','Trimestre en cours','Trimestre dernier','Exercice en cours','Exercice précédent','Tout sélectionner','Tout désélectionner','Page précédente','Page suivante','Du','Au','Télécharger'):
        lien(name,l,'affichage')
    for t in re.findall(r'<label class="fi-chk n"><input[^>]*/><span>([^<]*)',m): lien(name,t,'affichage')
    if micro:
        lien(name,'Télécharger (PDF)','11:N11.13-apercu-pdf-livre-recettes-micro-entrepreneur')
        lien(name,'Télécharger (PDF)','11:N11.13-apercu-pdf-registre-achats-micro-entrepreneur')
        lien(name,'Télécharger (tableur)','affichage'); lien(name,'Télécharger (tableur)','affichage')
    if compta:
        lien(name,'Fichier des écritures','11:N11.12-fec-exercice-en-cours'); lien(name,'Description de la comptabilité (PDF)','affichage')
    return s

def e069():
    d=[row('v1','Vente','Atelier Lemoine · Lyon 3e','FAC-ATL-2027-000041','02/11/2027','Mme Aubry','89,00 €')]
    for k,mt in enumerate(['12,50','38,00','25,00','19,90','45,10','29,00','45,00']):
        d.append(row('t%d'%k,'Vente','Atelier Lemoine · Lyon 3e','TK-ATL-2027-%06d'%(112+k),'02/11/2027','Client comptoir',mt+' €'))
    d+=[row('a1','Facture d’achat (Saisie manuelle)','Atelier Lemoine · Lyon 3e','ACH-ATL-2027-000031','03/11/2027','Pièces Mobiles France','186,40 €'),
        row('v2','Vente','Atelier Lemoine · Lyon 3e','FAC-ATL-2027-000042','05/11/2027','Garage du Parc','252,00 €'),
        row('a2','Facture d’achat (Saisie manuelle)','Atelier Lemoine · Lyon 3e','ACH-ATL-2027-000032','08/11/2027','Écrans Distribution','325,00 €'),
        row('v3','Vente','Atelier Lemoine · Lyon 3e','FAC-ATL-2027-000043','09/11/2027','M. Bensaïd','65,00 €'),
        row('av1','Avoir des clients','Atelier Lemoine · Lyon 3e','AV-ATL-2027-000004','12/11/2027','Mme Aubry','24,00 €'),
        row('af1','Avoir fournisseur','Atelier Lemoine · Lyon 3e','AVF-ATL-2027-000002','15/11/2027','Pièces Mobiles France','24,00 €')]
    for k,mt in enumerate(['24,80','31,00','19,00','39,00','30,00']):
        d.append(row('u%d'%k,'Vente','Atelier Lemoine · Lyon 3e','TK-ATL-2027-%06d'%(119+k),'16/11/2027','Client comptoir',mt+' €'))
    d+=[row('v4','Vente','Atelier Lemoine · Lyon 3e','FAC-ATL-2027-000044','19/11/2027','Café des Sports','156,00 €'),
        row('a3','Facture d’achat (Saisie manuelle)','Atelier Lemoine · Lyon 3e','ACH-ATL-2027-000033','22/11/2027','Grossiste Accessoires Est','98,80 €'),
        row('c1','Charge','Atelier Lemoine · Lyon 3e','CHG-2027-00018','25/11/2027','Papeterie du Centre','34,65 €'),
        row('v5','Vente','Atelier Lemoine · Lyon 3e','FAC-ATL-2027-000045','26/11/2027','Mme Vidal','139,00 €')]
    band=[nouveau('Télécharger les documents','les documents de novembre 2027 d’EI Atelier Lemoine, entreprise individuelle au régime micro, vus par R. Lemoine, propriétaire : période, types, établissement, documents trouvés, format, et les deux livres du micro-entrepreneur',EM+' l. 63'),
      ajout('pour une entreprise individuelle au régime micro, PILIQI produit de lui-même son livre des recettes et son registre des achats, par période, en PDF et en tableur',EM+' l. 63'),
      ajout('pas de carte « Comptabilité », de fichier des écritures ni de FEC : au régime micro, les écritures générées ne se montrent ni ne s’exportent','comptabilite.md l. 38'),
      ajout('un calendrier et des cases par type ; le fichier se prépare en arrière-plan, son lien vaut sept jours, pour le seul demandeur ; chaque téléchargement s’inscrit au journal d’audit',EM+' l. 55')]
    dl_page(D+'/N11.1-tenue-sortie-du-micro.html','N11.1-telecharger-documents-societe-micro-entrepreneur','Télécharger les documents · micro-entrepreneur','Atelier Lemoine · Lyon 3e','ATL',d,band,micro=True)

def e194():
    d=[row('v1','Vente','Studio Marchal','FAC-STU-2027-000029','03/11/2027','Éditions du Phare','1 200,00 €'),
       row('c1','Charge','Studio Marchal','CHG-2027-00012','08/11/2027','Imprimerie Lenoir','86,40 €'),
       row('v2','Vente','Studio Marchal','FAC-STU-2027-000030','15/11/2027','Mme Caradec','450,00 €'),
       row('k1','Clôture du jour (ticket Z)','Studio Marchal','TZ-STU-2027-000019','20/11/2027','Ventes en espèces','120,00 €'),
       row('c2','Charge','Studio Marchal','CHG-2027-00013','28/11/2027','Adobe Systems','71,99 €')]
    band=[nouveau('Télécharger les documents','les documents de novembre 2027 d’EI Studio Marchal vus par A. Marchal, propriétaire : période, types, établissement, documents trouvés, format, et la carte « Comptabilité »',EM+' l. 55'),
      ajout('les types sont les ventes, les avoirs des clients, les factures d’achat et avoirs fournisseurs, les clôtures du jour, le relevé des encaissements et les charges et leurs pièces ; le FEC n’y passe pas',EM+' l. 57 ; '+EM+' l. 60'),
      ajout('le fichier des écritures et la description de la comptabilité se téléchargent depuis la carte « Comptabilité », l’exercice étant « Tenue dans PILIQI »','comptabilite.md l. 72'),
      ajout('l’autorisation « télécharger les documents par période » appartient d’office au propriétaire',EM+' l. 69')]
    dl_page(D+'/N11.16-livre-journal-des-recettes-et-des-depenses.html','N11.16-page-telecharger-documents-menu-entrepreneur-ind','Télécharger les documents · entrepreneur individuel au BNC','Studio Marchal','STU',d,band,compta=True)

def e265():
    E='Atelier Colin · Tours'
    d=[row('v1','Vente',E,'FAC-TOU-2027-000212','03/11/2027','Menuiserie Bertin','1 842,00 €'),
       row('a1','Facture d’achat (Saisie manuelle)',E,'ACH-TOU-2027-000141','05/11/2027','Bois et Panneaux du Centre','2 316,40 €'),
       row('v2','Vente',E,'FAC-TOU-2027-000213','12/11/2027','Mme Roussel','960,00 €'),
       row('c1','Charge',E,'LOY-11-TOU','15/11/2027','SCI Les Tanneurs','1 150,00 €'),
       row('v3','Vente',E,'FAC-TOU-2027-000214','23/11/2027','M. Leclerc','2 480,00 €'),
       row('a2','Facture d’achat (Saisie manuelle)',E,'ACH-TOU-2027-000142','26/11/2027','Quincaillerie Ligérienne','187,25 €')]
    band=[nouveau('Télécharger les documents','les documents de novembre 2027 d’EI Atelier Colin vus par P. Colin, propriétaire : période, types, établissement, documents trouvés, format et carte « Comptabilité »',EM+' l. 55'),
      ajout('un calendrier et des cases par type ; les documents se choisissent un à un ou tous d’un bouton, puis se téléchargent en PDF dans un ZIP ou en récapitulatif CSV',EM+' l. 55'),
      ajout('le fichier des écritures et la description de la comptabilité se téléchargent depuis la carte « Comptabilité » ; le FEC n’entre pas dans les documents de la période',EM+' l. 60'),
      ajout('l’autorisation « télécharger les documents par période » appartient d’office au propriétaire',EM+' l. 69')]
    dl_page(D+'/N11.11-entrepreneur-individuel.html','N11.11-page-telecharger-documents-societe-entrepreneur','Télécharger les documents · entrepreneur individuel',E,'TOU',d,band,compta=True)

# ------------------------------------------------------------------- E192 tableau de bord de M. Rey
def chart():
    mois=['Janv.','Févr.','Mars','Avr.','Mai','Juin','Juil.','Août','Sept.','Oct.','Nov.','Déc.']
    v=[31200.00,30450.00,33100.00,34000.00,35800.00,36200.00,37400.00,29900.00,38600.00,36900.00,39100.00,4482.50]
    mx=40000.0
    h='<svg aria-label="Chiffre d’affaires HT par mois" class="pg-svg" role="img" viewbox="0 0 640 220">'
    for y,lab in ((192,'0 €'),(102,'20 000 €'),(12,'40 000 €')):
        h+='<line class="gl" x1="64" x2="632" y1="%d" y2="%d"></line><text class="ax" text-anchor="end" x="56" y="%d">%s</text>'%(y,y,y+4,lab)
    for k,(mo,val) in enumerate(zip(mois,v)):
        x=73.67+47.33*k; hh=val/mx*176
        h+='<path class="b0" d="M%.2f,192 v-%.2f q0,-4 4,-4 h20 q4,0 4,4 v%.2f z"><title>%s · CA HT : %s €</title></path>'%(x,hh,hh,mo,num(val))
    for k,mo in enumerate(mois):
        h+='<text class="ax" text-anchor="middle" x="%.2f" y="212">%s</text>'%(87.67+47.33*k,mo)
    return h+'</svg>'
def e192():
    m=get_main('images-module-07/E7.9-tableau-de-bord-de-la-societe-a-faire.html')
    # tête
    m=rep(m,'<h1>MOBILE EXPRESS</h1>','<h1>ATELIER REY</h1>')
    m,n=re.subn(r'<span class="av av-soc" title="[^"]*">SH</span><div class="t"><h2>Bonjour S. Haddad</h2><p>Propriétaire de MOBILE EXPRESS</p></div><button class="fi-btn gray" data-a="umout" type="button"><svg.*?</svg>Déconnexion</button>',
      '<span class="av av-soc" title="M. Rey · Propriétaire · SARL Atelier Rey">MR</span><div class="t"><h2>Bonjour M. Rey</h2><p>Propriétaire de ATELIER REY</p></div>',m,count=1,flags=re.S); assert n==1
    # À faire : rien
    i=m.index('<ul class="pg-afaire">'); j=m.index('</ul>',i)+5
    m=m[:i]+'<p class="pg-gris">Rien à faire pour le moment.</p>'+m[j:]
    # démonstration : retirée
    i=m.index('<div id="ma-demonstration">'); j=m.index('<div class="piliqi-credit__message')
    m=m[:i]+m[j:]
    # crédit de TVA : retiré avec son bouton
    i=m.index('<div class="piliqi-credit__message'); j=m.index('<div class="pg-graph">')
    m=m[:i]+m[j:]
    # chiffres clés
    i=m.index('<div aria-label="Chiffres clés du mois"'); j=m.index('<div class="pg-filtres">')
    chs=('<div aria-label="Chiffres clés du mois" class="pg-chs">'
      '<div class="pg-ch" data-chiffre="ca"><div class="l">CA HT du mois</div><div class="v">4 482,50 €</div><div class="p">+3,2 % sur un an</div></div>'
      '<div class="pg-ch" data-chiffre="achats"><div class="l">Achats HT du mois</div><div class="v">1 903,20 €</div><div class="p">-1,8 % sur un an</div></div>'
      '<div class="pg-ch" data-chiffre="tva"><div class="l">TVA à payer (estimation) · Décembre 2027</div><div class="v" data-tva="reelle">515,86 €</div><div class="p">collectée 896,50 € − déductible 380,64 €</div></div>'
      '<div class="pg-ch" data-chiffre="restant_du"><div class="l">Restant dû des clients</div><div class="v">18 744,60 €</div><div class="p">dont 2 210,00 € en retard</div></div></div>')
    m=m[:i]+chs+m[j:]
    # filtres : retirés (un seul établissement, un seul graphique) ; une carte de graphique
    i=m.index('<div class="pg-filtres">'); j=m.index('<div class="pg-cartes">')
    m=m[:i]+m[j:]
    i=m.index('<div class="pg-cartes">')
    k=m.index('<section class="pg-carte">',i)
    sel='<span class="fi-in"><select aria-label="Type du graphique"><option selected="">Barres</option><option>Lignes</option><option>Aires</option></select></span>'
    carte=('<section class="pg-carte"><div class="hd"><h3>Chiffre d’affaires HT par mois</h3><div class="acts">'+sel+'</div></div>'
       '<p class="pg-gris">Les ventes HT émises, moins les avoirs émis, mois par mois.</p>'+chart()+'<button class="fi-lk" data-a="grvoir" data-k="ca_mois">Voir les chiffres</button></section>')
    end=m.index('</div></div><section class="fi-sec"><div class="sh2"><div class="tt"><h3><svg',i)
    m=m[:i]+'<div class="pg-cartes">'+carte+m[end:]
    # vérification
    m=rep(m,'Votre société est validée depuis le 08/01/2027.','Votre société est validée depuis le 14/02/2027.')
    m=rep(m,'SIREN : 005569900','SIREN : 005123450')
    # cabinet : retiré
    i=m.index('<section class="fi-sec"><div class="sh2"><div class="tt"><h3><svg',m.index('Vérification de la société')+10)
    j=m.index('</section>',i)+10
    assert 'Cabinet comptable' in m[i:j]
    m=m[:i]+m[j:]
    # établissements : un seul
    i=m.index('<tbody>',m.index('Vos établissements'))+7; j=m.index('</tbody>',i)
    m=m[:i]+('<tr><td><b>Atelier Rey · Rouen</b> (ROU)</td><td>00512345000016 · établissement vérifié</td><td>ouvert</td><td class="r">6</td><td class="r">18 744,60 €</td><td class="r pg-retard">2 · 2 210,00 €</td><td>–</td></tr>')+m[j:]
    s=load(D+'/N11.11-societe-micro-entreprise.html')
    s=set_title(s,'Tableau de bord · SARL Atelier Rey · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Tableau de bord'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Tableau de bord de la société','le tableau de bord de SARL Atelier Rey vu par M. Rey, propriétaire : « Bonjour » avec son rôle, l’« À faire », les quatre chiffres clés, un graphique, la vérification de la société et son établissement','tableau-de-bord.md l. 16'),
      ajout('le tableau de bord dit le rôle de la personne après « Bonjour », puis réunit, calculé à chaque affichage, tout ce qui reste en attente ; sans rien à faire, il le dit','tableau-de-bord.md l. 16'),
      ajout('les graphiques se montrent au propriétaire dans l’espace de la société ; le chiffre d’affaires y est net des avoirs, en HT','tableau-de-bord.md l. 84 ; tableau-de-bord.md l. 14'),
      ajout('aucun menu n’affiche de nombre : ce qui reste à faire ne se rassemble que dans le tableau de bord','tableau-de-bord.md l. 32')])
    n='N11.11-page-tableau-bord-societe-micro-entrepreneur-sar'
    write(D,n,s)
    lien(n,'Type du graphique','affichage'); lien(n,'Voir les chiffres','affichage')

def build():
    e069(); e194(); e265(); e192()
