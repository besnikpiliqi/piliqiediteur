import re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25f')
from lib import *
DEP='images-module-25/N25.11-ouverte-cadre-rouge.html'
dep=rd(DEP)
D3='<li><b>D3</b> · chaque page lue s’inscrit, l’objet par son uuid ; au-delà de 50 pages lues en une heure, une alerte part à chaque administrateur de l’éditeur (administration-de-l-editeur.md l. 72).</li>'
# la bande de départ cite l. 69 pour D3 : on garde sa citation exacte
D3=re.search(r'<li><b>D3</b>.*?</li>',dep,flags=re.S).group(0)

EXTRA={'N25.11-cadre-rouge-charges':'.chx-et .piliqi-charges__etat{white-space:normal;align-items:flex-start}.chx-et .piliqi-charges__etat .piliqi-charges__case{flex:none}'}
def svg_of(s,pat):
    return None
def build(nom,titre,menu,model,transform,sous,nouveau,ajouts):
    s=dep
    # menu
    s=s.replace('class="ni on"','class="ni"')
    pat='<button class="ni" type="button">'
    m=re.search(r'<button class="ni" type="button">((?:(?!</button>).)*?<span class="nl">%s</span></button>)'%re.escape(menu),s,flags=re.S)
    assert m,menu
    s=s[:m.start()]+'<button class="ni on" type="button">'+m.group(1)+s[m.end():]
    mh=rd(model)
    a,b=main_of(mh)
    inner=mh[a:b]
    inner=re.sub(r'^<main[^>]*>','',inner); inner=inner[:-7]
    inner=unwrap_ajout(inner)
    inner=transform(inner)
    inner=clean_marks(inner)
    # sous-titre
    new_main='<main class="main" id="main"><div class="nouveau-ecran">'+inner+'</div></main>'
    # vérifications : aucun bouton d'écriture
    i,j=main_of(s)
    s=s[:i]+new_main+s[j:]
    s=set_title(s,titre+' · PILIQI')
    s=set_aside(s,['<li><b class="marque marque--nouveau">Nouvel écran</b> · '+nouveau+'</li>']+ajouts+[D3])
    css=css_manquant(dep,mh,new_main)+EXTRA.get(nom,'')
    s=add_css(s,css)
    if '.marque--nouveau' not in style_text(s): print('!! marque manquante')
    wr('images-module-25/'+nom+'.html',s)
    # contrôle
    bt=re.findall(r'<(?:button|a)\b[^>]*>(?:(?!</button>|</a>).)*',new_main,flags=re.S)
    print(nom,len(s),'css+',len(css),'boutons/liens:',len(bt))
    return new_main

# ---------------- Charges
def t_charges(h):
    h=h.replace('<header class="fi-hd"><div class="tt"><h1>Charges</h1></div></header>','<header class="fi-hd"><div class="tt"><h1>Charges</h1><p class="p21-sous">SAS Mobile Express · lecture seule</p></div></header>')
    # tuile « part non récupérable » : plus d'enveloppe
    h=h.replace('<div class="piliqi-charges__tuile" style="border:0;padding:0"><dt>Part non récupérable','<div class="piliqi-charges__tuile" data-total="non_recuperable"><dt>Part non récupérable')
    # téléchargement
    h=re.sub(r'<div class="pc-dl">.*?</div></div>','</div>',h,count=1,flags=re.S) if False else h
    k=h.index('<div class="pc-dl">'); e=h.index('</div>',h.index('</button>',k))+6
    h=h[:k]+h[e:]
    # gestes d'écriture
    k=h.index('<div class="pc-actions"'); e=h.index('</div>',h.index('data-a="chtydel"'))+6
    h=h[:k]+h[e:]
    # points qui ajoutent une charge
    def pt(m):
        lab=re.search(r'aria-label="([^"]*?) : rien de saisi[^"]*"',m.group(0)).group(1)
        return '<span aria-label="%s : rien de saisi" class="piliqi-charges__rien" role="img">·</span>'%lab
    h=re.sub(r'<button[^>]*piliqi-charges__rien--ajout[^>]*>·</button>',pt,h)
    h=h.replace(', sur un point pour en ajouter une à ce mois','')
    h=h.replace('Toutes les charges du mois, type par type, avec leurs gestes.','Toutes les charges du mois, type par type.')
    # colonne des gestes
    h=h.replace('<th class="chx-a"><span class="sr">Gestes</span></th>','')
    h=re.sub(r'<td class="chx-a"><span>.*?</span></td>','',h,flags=re.S)
    h=h.replace('<td class="chx-a"></td>','')
    # mot du comptable
    h=re.sub(r'<small class="chx-bad">Mot du comptable :.*?</small>','',h,flags=re.S)
    # prorata
    h=re.sub(r'<div style="padding-top:34px"><p class="pc-note" style="margin:0"><a class="lien" href="#">Prorata de déduction</a>','<div style="padding-top:34px"><p class="pc-note" style="margin:0">Prorata de déduction',h)
    return h
n1=build('N25.11-cadre-rouge-charges','Charges lues dans le cadre rouge','Charges','images-module-10/E10.1-charges-entete-et-tva-du-mois.html',t_charges,None,
 'Charges de SAS Mobile Express lues par Opérateur B dans le cadre rouge de l’ouverture : la page « Charges » de la société, en lecture seule (administration-de-l-editeur.md l. 42).',
 ['<li><b>Ajout</b> · la page « Charges » que voit le propriétaire (totaux de l’année, case par type et par mois, charges de novembre, « La TVA du mois »), sans « Ajouter une charge », « Types de charge », « Ajouter un type », « Supprimer un type », « Écrire les chiffres », « Supprimer », sans le point qui ajoute une charge, sans « Télécharger » : ni écriture, ni e-mail, ni téléchargement (administration-de-l-editeur.md l. 42).</li>',
  '<li><b>Ajout</b> · sans « Voir la pièce » ni le mot du comptable d’une charge renvoyée : les justificatifs déposés par la société et les messages entre la société et son cabinet ne se lisent jamais (administration-de-l-editeur.md l. 43).</li>'])

# ---------------- TVA
def t_tva(h):
    h=h.replace('<p class="sub">SAS Mobile Express · CA3 mensuelle, préparée par le cabinet, déposée après votre accord. Vous voyez le même écran que votre comptable.</p>','<p class="sub">SAS Mobile Express · CA3 mensuelle, préparée par le cabinet, déposée après l’accord de la société · lecture seule</p>')
    # message d'aide à la saisie du crédit
    h=re.sub(r'<div class="piliqi-credit__message piliqi-credit__message--info">.*?</p></div>','',h,count=1,flags=re.S)
    h=h.replace('<p class="piliqi-credit__titre">','<p class="piliqi-credit__titre">') 
    h=re.sub(r'<p class="pc-note">Un montant positif est refusé.*?</p>','',h,count=1,flags=re.S)
    h=h.replace('<p>Indiquez le crédit de TVA de l’une de vos déclarations déposées, du mois d’arrivée (janvier 2027) ou d’un mois suivant. PILIQI calcule votre TVA à partir du mois qui suit celui de la déclaration.</p>','<p>Le crédit de TVA de la déclaration déposée que la société a choisie. PILIQI calcule sa TVA à partir du mois qui suit celui de la déclaration.</p>')
    h=h.replace('<th>Gestes</th><th><span class="sr">Actions</span></th>','<th>Gestes</th>')
    h=re.sub(r'<td><div class="pc-acts">.*?</div></td>','',h,flags=re.S)
    return h
n2=build('N25.11-cadre-rouge-tva','TVA lue dans le cadre rouge','TVA','images-module-10/E10.3-tva-regularisation-et-retard.html',t_tva,None,
 'TVA de SAS Mobile Express lue par Opérateur B dans le cadre rouge de l’ouverture : la page « TVA » de la société, en lecture seule (administration-de-l-editeur.md l. 42).',
 ['<li><b>Ajout</b> · la page « TVA » que voit le propriétaire (déclaration CA3 du mois calculée depuis la comptabilité, cadre réservé à la correspondance, crédit de TVA, déclarations de l’année), sans « Modifier » du crédit de TVA : ni écriture, ni e-mail, ni téléchargement (administration-de-l-editeur.md l. 42).</li>'])

# ---------------- Paramètres fiscaux
def t_pf(h):
    def ro(lb,val,hp=''):
        return '<div class="fi-fld"><span class="lb">%s</span><div class="fi-ro">%s</div>%s</div>'%(lb,val,('<span class="hp">%s</span>'%hp) if hp else '')
    hp_reg='Il dit comment PILIQI calcule la TVA de la société et à quel rythme elle la déclare : trimestrielle tant que son chiffre d’affaires, majoré des acquisitions taxables, ne dépasse pas 1 000 000 € l’année précédente et 1 100 000 € l’année en cours, mensuelle au-delà ou sur option. Le régime donne aussi la cadence de l’e-reporting de tous les établissements.'
    hp_rythme='Il découle du régime de TVA et change avec lui, à la date du changement : le réel normal mensuel transmet les transactions par décade et les paiements chaque mois.'
    hp_deb='Ne concerne que les prestations de services normalement soumises à la TVA sur les encaissements. Activée, la mention « Option pour le paiement de la taxe d’après les débits » est imprimée sur les factures et avoirs.'
    hp_fin='Verrouillé depuis la première vente de l’un des établissements.'
    hp_au=re.search(r'<span class="hp">(PILIQI ne gère pas encore.*?)</span>',h,flags=re.S).group(1)
    body=('<header class="fi-hd"><div class="tt"><h1>Paramètres fiscaux de la société</h1><p class="p21-sous">SAS Mobile Express · lecture seule</p></div></header>'
      '<div class="fi-stack"><section class="fi-sec nohd"><div class="sb"><div class="fi-grid" style="--cols:1">'
      +ro('Régime de TVA','Réel normal, déclaration mensuelle (CA3)',hp_reg)
      +ro('Rythme de l’e-reporting','Par décade pour les transactions, chaque mois pour les paiements',hp_rythme)
      +ro('Option pour les débits','Non activée',hp_deb)
      +ro('Mois de fin d’exercice','Décembre',hp_fin)
      +ro('La société est membre d’un assujetti unique (groupe TVA, art. 256 C du CGI)','Non',hp_au)
      +'</div></div></section></div>')
    return body
n3=build('N25.11-cadre-rouge-parametres-fiscaux','Paramètres fiscaux lus dans le cadre rouge','Paramètres fiscaux','images-module-09/E9.9-parametres-fiscaux-rythme-de-l-e-reporting.html',t_pf,None,
 'Paramètres fiscaux de SAS Mobile Express lus par Opérateur B dans le cadre rouge de l’ouverture : la page « Paramètres fiscaux » de la société, en lecture seule (administration-de-l-editeur.md l. 42).',
 ['<li><b>Ajout</b> · la page « Paramètres fiscaux » que voit le propriétaire (régime de TVA, rythme de l’e-reporting, option pour les débits, mois de fin d’exercice, assujetti unique), chaque réglage en lecture, sans « Enregistrer » : ni écriture, ni e-mail, ni téléchargement (administration-de-l-editeur.md l. 42).</li>'])

# ---------------- Identité
def t_id(h):
    def ro(lb,val,full=False):
        return '<div class="fi-fld%s"><span class="lb">%s</span><div class="fi-ro">%s</div></div>'%(' full' if full else '',lb,val)
    lect=re.search(r'<section class="fi-sec"><div class="sh2"><div class="tt">Taille de l’entreprise</div></div>.*?</section>',h,flags=re.S).group(0)
    lect=re.sub(r'<p class="phrase-grise">.*?</p>','',lect,flags=re.S)
    body=('<header class="fi-hd"><div class="tt"><h1>Identité de la société</h1><p class="p21-sous">SAS Mobile Express · lecture seule</p></div></header><div class="fi-stack"><div class="fi-form pg-stack">'
     '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Identité légale</h3><p>Imprimée dans le pied des devis, factures, tickets et avoirs de tous les établissements.</p></div></div><div class="sb"><div class="fi-grid full" style="--cols:2">'
     +ro('SIREN','005569900')+ro('Type d’activité','Entreprise')+ro('Raison sociale','MOBILE EXPRESS')+ro('Forme juridique','SAS')
     +ro('Capital social','30 000 €')+ro('Capital variable','Non')+ro('Immatriculation','RCS Paris')+ro('N° TVA intracommunautaire','FR07005569900')
     +'</div></div></section>'+lect+
     '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Siège social</h3></div></div><div class="sb"><div class="fi-grid full" style="--cols:2">'
     +ro('Adresse','112 rue Oberkampf',True)+ro('Code postal','75011')+ro('Ville','Paris')
     +'</div></div></section>'
     '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Assurance professionnelle</h3></div></div><div class="sb"><div class="fi-grid full" style="--cols:2">'
     +ro('Assureur ou garant','Non renseigné',True)
     +'</div></div></section></div></div>')
    return body
n4=build('N25.11-cadre-rouge-identite','Identité lue dans le cadre rouge','Identité','images-module-09/E9.9-identite-taille-de-l-entreprise.html',t_id,None,
 'Identité de SAS Mobile Express lue par Opérateur B dans le cadre rouge de l’ouverture : la page « Identité » de la société, en lecture seule (administration-de-l-editeur.md l. 42).',
 ['<li><b>Ajout</b> · la page « Identité » que voit le propriétaire (identité légale, taille de l’entreprise, siège social, assurance professionnelle), chaque champ en lecture, sans « Enregistrer » : ni écriture, ni e-mail, ni téléchargement (administration-de-l-editeur.md l. 42).</li>'])
