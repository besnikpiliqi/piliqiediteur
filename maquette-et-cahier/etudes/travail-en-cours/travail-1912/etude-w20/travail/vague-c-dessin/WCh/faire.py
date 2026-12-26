# Lot WCh : reconstruit les 23 pages depuis les copies d'avant (dossier avant/, mêmes sous-dossiers).
# Usage : python3 -I faire.py  (relançable ; n'écrit que ce qui change)
import os, re
SC='/tmp/claude-0/s/776445562285/scratchpad/'; EC=SC+'maquette/maquette-et-cahier/en-cours/'
ICI=SC+'etude-w20/travail/vague-c-dessin/WCh/'; AV=ICI+'avant/'
M1='images-module-1d/'; M1C='images-module-1c/'; M9='images-module-09-exemples/'; M17='images-module-17/'

def lire(p): return open(AV+p,encoding='utf8').read()
ESPACE='[ \u00a0\u202f]'
def typo(s):   # espace insécable avant « € » et fine entre les milliers, dans le texte et les valeurs saisies
    def f(x): return re.sub(r'(?<=\d) (?=\d{3},\d\d)','\u202f',re.sub(r'(?<=\d) €','\u00a0€',x[0]))
    return re.sub(r'(?<=>)[^<>]*€[^<>]*(?=<)|value="[^"]*€[^"]*"',f,s)
def ecrire(p,s):
    s=typo(s)
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):   # une espace du motif accepte aussi l'espace insécable
    rx=ESPACE.join(re.escape(x) for x in a.split(' '))
    s,k=re.subn(rx,lambda m:b,s); assert k==n,(k,a[:90]); return s
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:90]); return s

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    assert 1<=len(lignes)<=5
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t): return sub1(r'<title>.*?</title>','<title>'+t+'</title>',s)
def style(s,css): return une(s,'</head>','<style id="wch">'+css+'</style></head>')
def ic(chemin,n=20): return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(n,n,chemin)
CROIX='<button type="button" class="bouton-fermer" aria-label="Fermer">'+ic('M6 18 18 6M6 6l12 12')+'</button>'
def voile(icone,t,sous,corps,pied):
    return ('<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>'
            '<p class="fenetre__sous-titre">%s</p></div>%s</div><div class="fenetre__corps" style="display:grid;gap:14px">%s</div>'
            '<div class="fenetre__pied">%s</div></section></div>')%(icone,t,sous,CROIX,corps,pied)
def fenetre(s,corps): return une(s,'</div></body>',corps+'</div></body>')
def remplacer_voile(s,v):
    i=s.index('<div class="voile voile--centre">'); j=s.index('</section></div>',i)+len('</section></div>')
    return s[:i]+v+s[j:]
def annuler(principal,desactive=False):
    return '<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">%s</a>'%principal
def champ(i,lib,val,aide=''):
    return ('<div class="champ"><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie" id="%s" type="text" value="%s">%s</div>'
            %(i,lib,i,val,('<p class="champ__aide">%s</p>'%aide) if aide else ''))
ECRITURE='M16.862 4.487l1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Z'
PLUS='M12 4.5v15m7.5-7.5h-15'

# ------------------------------------------------------------ honoraires à facturer
TETE_H='<header class="page-tete13"><h1>Honoraires à facturer</h1></header>'
def onglets(actif):
    return '<div class="bloc-onglets13"><div class="filtres">'+''.join('<button class="filtre%s">%s</button>'%(' filtre--actif' if x==actif else '',x) for x in ('À facturer','Mises de côté','Rentabilité'))+'</div></div>'
def tete(actif):
    return ('<header class="page-tete13 wch-tete"><h1>Honoraires à facturer</h1>'
            '<a class="bouton bouton--secondaire" href="#">'+ic(PLUS,18)+'Ajouter des honoraires</a></header>'+onglets(actif))
CSS_H='.wch-tete{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 16px}'
LIGNE='<div class="tab13__ligne" role="row">'
def par_ligne(s,code,f,n=1):
    morceaux=s.split(LIGNE); vus=0
    for k in range(1,len(morceaux)):
        m=morceaux[k]
        if m.startswith('<div data-l="Dossier" role="cell"><span class="code13">%s</span>'%code):
            vus+=1; morceaux[k]=f(m)
    assert vus>=n,(code,vus)
    return LIGNE.join(morceaux)
def provision(m):
    m=une(m,'<span class="code13">0388</span> Dr A. K.','<span class="code13">0655</span> Troc Multimédia')
    m=une(m,'>décembre 2027</div>','>exercice 2027</div>')
    m=une(m,'>Forfait mensuel</div>','>Provision · comptes annuels 2027</div>')
    return une(m,'220,00 €','600,00 €')
def preciser(m):
    return re.sub(r'(<a class="bouton bouton--principal" href="#"><svg(?:(?!</svg>).)*</svg>)Émettre</a>',lambda x:x[1]+'Préciser et émettre</a>',m,count=1,flags=re.S)
def honoraires(s,actif='À facturer'):
    s=une(s,TETE_H,tete(actif))
    s=style(s,CSS_H)
    if ' (production-comptable-du-cabinet.md l. 27)' in s:
        s=une(s,' (production-comptable-du-cabinet.md l. 27)','')
        s=une(s,'depuis chaque lettre de mission signée.','depuis chaque lettre de mission signée des deux côtés.')
    s=par_ligne(s,'0388',provision)
    k=s.count('Honoraires complémentaires · attestation de présentation'); assert k==1,k
    s=s.replace('Honoraires complémentaires · attestation de présentation','Travail en plus · attestation de présentation')
    s=par_ligne(s,'0641',preciser)
    if 'autorisé à y vendre' in s: s=une(s,'autorisé à y vendre','autorisé à y facturer')
    return s
B_LIGNES='Les lignes viennent des lettres de mission signées des deux côtés dans PILIQI, pour un dossier lié seulement (production-comptable-du-cabinet.md l. 28).'
B_AJOUT='« Ajouter des honoraires » sert au propriétaire, au signataire et au chef de mission du dossier (production-comptable-du-cabinet.md l. 28).'
B_TEMPS='La ligne au temps passé reste « À préciser » jusqu’à « Préciser et émettre » (production-comptable-du-cabinet.md l. 28).'
B_PROV='La provision se propose sur la version signée de la lettre et donne une facture ou un reçu d’acompte (documents-de-vente.md l. 109).'

def liste():
    for p in (M1+'images-module-17-N17.5-honoraires-a-facturer-liste.html',M17+'N17.5-honoraires-a-facturer-liste.html'):
        s=honoraires(lire(p))
        assert s.count('Préciser et émettre</a>')==1
        s=bande(s,[B_LIGNES,B_AJOUT,B_TEMPS,B_PROV]); ecrire(p,s)
def apres():
    p=M17+'N17.5-honoraires-facturer-apres-emission-cinq-factures.html'; s=honoraires(lire(p))
    s=bande(s,['Chaque facture d’honoraires est une facture ordinaire de l’établissement de facturation, dans sa série « FAC » (production-comptable-du-cabinet.md l. 29).',
      'Plusieurs factures prêtes s’émettent d’un geste, chacune avec son jeton (production-comptable-du-cabinet.md l. 28).',B_TEMPS])
    ecrire(p,s)
def mettre_de_cote():
    p=M17+'N17.5-honoraires-mettre-de-cote.html'; s=honoraires(lire(p))
    s=une(s,'La ligne quitte la liste des honoraires à facturer ; elle reste lisible, avec son motif.',
            'La ligne passe dans « Mises de côté », d’où « Remettre à facturer » la rend.')
    s=une(s,'Un motif est demandé.','Le motif est obligatoire.')
    s=bande(s,['« Mettre de côté » demande un motif ; la ligne passe dans « Mises de côté » (production-comptable-du-cabinet.md l. 28).',
      '« Remettre à facturer » la rend à la liste (production-comptable-du-cabinet.md l. 28).'])
    ecrire(p,s)
def emettre():
    saisies=''.join('<div class="ligne17"><span>%s<small>%s</small></span><span class="ligne17__droite">%s</span></div>'%x for x in
        (('08/11/2027','Paul R.','2 h 00'),('17/11/2027','Inès B.','2 h 30'),('26/11/2027','Claire D.','2 h 00')))
    corps=('<p class="fenetre__texte">Les heures sont lues dans les saisies de temps de novembre 2027, au taux de la lettre de mission.</p>'
      '<div>'+saisies+'<div class="ligne17"><span><b>Temps de la période</b></span><span class="ligne17__droite"><b>6 h 30, soit 6,5 h</b></span></div></div>'
      '<dl class="donnees13"><div><dt>Client</dt><dd>SAS Mobile Express</dd></div><div><dt>Établissement</dt><dd>Cabinet Exemple · Lyon 2e</dd></div>'
      '<div><dt>Ligne</dt><dd>Temps passé, novembre 2027 : 6,5 h à 92,00 €</dd></div><div><dt>Série</dt><dd>FAC</dd></div>'
      '<div><dt>Montant HT</dt><dd>598,00 €</dd></div><div><dt>TVA 20 %</dt><dd>119,60 €</dd></div><div><dt>Montant TTC</dt><dd>717,60 €</dd></div></dl>')
    pied=('<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'
          +ic('m4.5 12.75 6 6 9-13.5',18)+'Préciser et émettre</a>')
    for p in (M1+'images-module-17-N17.5-honoraires-emettre-une-facture.html',M17+'N17.5-honoraires-emettre-une-facture.html'):
        s=honoraires(lire(p))
        s=remplacer_voile(s,voile(ic(ECRITURE,22),'Préciser et émettre','0641 Mobile Express · novembre 2027',corps,pied))
        s=titre(s,'Préciser et émettre · honoraires au temps passé')
        s=bande(s,['« Préciser et émettre » confirme les heures lues dans les saisies de la période, au taux de la lettre (production-comptable-du-cabinet.md l. 28).',
          'La ligne est d’une unité : heures × taux horaire, arrondi une fois au centime, sa désignation disant les heures et le taux (production-comptable-du-cabinet.md l. 41).',
          'La facture s’émet dans l’établissement de facturation, jamais seule (production-comptable-du-cabinet.md l. 28).'])
        ecrire(p,s)
def lecture():
    for p in (M1+'images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html',M17+'N17.5-honoraires-lecture-sans-droit-de-vendre.html'):
        s=lire(p)
        # Paul R. ne facture pas : aucune ligne n'offre d'émettre
        s=une(s,'Votre rôle ne permet pas d’émettre une facture dans l’établissement de facturation.',
              'Vous n’êtes pas autorisé à facturer dans Cabinet Exemple · Lyon 2e : le propriétaire du cabinet vous le coche dans « Équipe de l’établissement ».')
        s=honoraires_lecture(s)
        s=bande(s,['Facturent le propriétaire et les membres à qui le propriétaire coche « Facturer » dans l’établissement (cabinets.md l. 25).',
          'Paul R., chef de mission, garde « Ajouter des honoraires » sur ses dossiers (production-comptable-du-cabinet.md l. 28).',B_LIGNES])
        ecrire(p,s)
def honoraires_lecture(s):
    s=une(s,TETE_H,tete('À facturer')); s=style(s,CSS_H)
    if ' (production-comptable-du-cabinet.md l. 27)' in s:
        s=une(s,' (production-comptable-du-cabinet.md l. 27)','')
        s=une(s,'depuis chaque lettre de mission signée.','depuis chaque lettre de mission signée des deux côtés.')
    s=par_ligne(s,'0388',provision)
    s=une(s,'Honoraires complémentaires · attestation de présentation','Travail en plus · attestation de présentation')
    if 'autorisé à y vendre' in s: s=une(s,'autorisé à y vendre','autorisé à y facturer')
    assert '>Émettre</a>' not in s and 'Préciser et émettre' not in s
    return s

# ------------------------------------------------------------ WC7 et WC8
BASE=M1+'images-module-17-N17.5-honoraires-a-facturer-liste.html'
def wc7():
    s=honoraires(lire(BASE))
    def liste(i,lib,val):
        return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><select class="champ__saisie" id="%s"><option>%s</option></select></div>'%(i,lib,i,val)
    corps=(liste('ah-d','Dossier lié','0427 · SAS Atelier Morel')+liste('ah-m','Mission','Présentation des comptes annuels')
      +champ('ah-p','Période','novembre 2027')
      +'<fieldset class="champ wch-groupe"><legend class="champ__libelle">Nature</legend>'
       '<label class="case13"><input type="radio" name="nature" checked><span>Travail en plus</span></label>'
       '<label class="case13"><input type="radio" name="nature" disabled><span>Honoraire complémentaire lié à un résultat'
       '<small>La loi interdit cet honoraire pour cette mission.</small></span></label></fieldset>'
      +champ('ah-ht','Montant HT','300,00 €')+champ('ah-date','Date de l’accord écrit','29/11/2027')
      +'<div class="champ"><span class="champ__libelle">Pièce de l’accord écrit</span><p class="champ__aide">accord-atelier-morel-2027-11-29.pdf · 96 Ko · en pièce jointe</p></div>'
      +'<p class="fenetre__texte">L’ajout s’inscrit au journal du dossier.</p>')
    s=fenetre(s,voile(ic(PLUS,22),'Ajouter des honoraires','Montants hors taxe',corps,annuler('Ajouter les honoraires')))
    s=style(s,'.wch-groupe{border:0;padding:0;margin:0;min-width:0;display:grid;gap:8px}.wch-groupe legend{padding:0;margin-bottom:6px}')
    s=titre(s,'Ajouter des honoraires · PILIQI')
    s=bande(s,['Le travail en plus et l’honoraire lié à un résultat se saisissent avec la date et la pièce de l’accord écrit, inscrits au journal du dossier (production-comptable-du-cabinet.md l. 28).',
      B_AJOUT,'L’honoraire lié à un résultat est fermé sur les missions que la loi exclut, dont l’attestation des comptes (production-comptable-du-cabinet.md l. 28).',
      'Les montants saisis sont hors taxe (production-comptable-du-cabinet.md l. 41).'])
    ecrire(M1+'WC7-ajouter-des-honoraires.html',s)

# dossier, nom, mission, honoraires HT facturés en 2027 (centimes), heures saisies (dixièmes)
RENTA=[('0427','Atelier Morel','Comptes annuels, paie et DSN, juridique',979000,1184),
       ('0512','Hôtel des Tilleuls','Tenue et comptes annuels',1320000,1680),
       ('0633','Lebrun Mobile','Tenue et déclarations',858000,965),
       ('0641','Mobile Express','Tenue, TVA, comptes annuels, juridique, paie',1255000,1515),
       ('0655','Troc Multimédia','Tenue, comptes annuels, paie',715000,780),
       ('0702','Maison Ferrand','Tenue, TVA, comptes annuels, juridique, paie',858000,1310)]
def euros(c): return '{:,}'.format(c//100).replace(',',' ')+',%02d €'%(c%100)
def wc8():
    s=lire(BASE)
    s=une(s,TETE_H,tete('Rentabilité')); s=style(s,CSS_H)
    lignes=''
    for code,nom,mission,ht,h10 in RENTA:
        par=(ht*10*2+h10)//(2*h10)   # centimes par heure, arrondi au plus proche
        cel=lambda lib,v,cl='':'<div data-l="%s" role="cell"%s>%s</div>'%(lib,cl,v)
        lignes+=(LIGNE+cel('Dossier','<span class="code13">%s</span> %s'%(code,nom))+cel('Mission',mission)+cel('Exercice','2027')
                 +cel('Honoraires HT facturés','<span class="monnaie14">%s</span>'%euros(ht),' class="r"')
                 +cel('Heures saisies','%s h'%('%d,%d'%divmod(h10,10)),' class="r"')
                 +cel('Par heure','<span class="monnaie14">%s HT par heure</span>'%euros(par),' class="r"')+'</div>')
    tete_t=''.join('<span role="columnheader"%s>%s</span>'%(cl,t) for t,cl in
        (('Dossier',''),('Mission',''),('Exercice',''),('Honoraires HT facturés',' class="r"'),('Heures saisies',' class="r"'),('Par heure',' class="r"')))
    i=s.index('<p class="petit13">',s.index('<main')); j=s.index('</main>')
    corps=('<p class="petit13">Honoraires HT facturés, factures moins avoirs, rapportés aux heures saisies, calculés à la lecture.</p>'
      '<div class="barre-outils"><span class="select13"><span>Exercice : 2027</span>'+ic('m6 9 6 6 6-6')+'</span></div>'
      '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">'+ic('M3 13.125C3 12.504 3.504 12 4.125 12h2.25c.621 0 1.125.504 1.125 1.125v6.75C7.5 20.496 6.996 21 6.375 21h-2.25A1.125 1.125 0 0 1 3 19.875v-6.75ZM9.75 8.625c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125v11.25c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V8.625ZM16.5 4.125c0-.621.504-1.125 1.125-1.125h2.25C20.496 3 21 3.504 21 4.125v15.75c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V4.125Z')
      +'Rentabilité des dossiers · exercice 2027</h2></div>'
      '<div class="tab13 tab14" style="--cols:minmax(0,1.3fr) minmax(0,1.9fr) 70px 120px 90px 170px" role="table"><div class="tab13__tete" role="row">'+tete_t+'</div>'
      +lignes+'</div></section><p class="petit13">50 lignes par page.</p></div>')
    s=s[:i]+corps+s[j:]
    s=style_r(s)
    s=titre(s,'Rentabilité des dossiers · PILIQI')
    s=bande(s,['La rentabilité d’un dossier, par mission et par exercice : honoraires HT facturés rapportés aux heures saisies, sans taux horaire ni salaire (equipe-du-cabinet.md l. 46).',
      'Le propriétaire la lit pour tout le cabinet, le signataire et le chef de mission pour leur dossier (equipe-du-cabinet.md l. 43).',
      '« Rentabilité » est un onglet d’« Honoraires à facturer » (production-comptable-du-cabinet.md l. 28).'])
    ecrire(M1+'WC8-rentabilite-des-dossiers.html',s)
def style_r(s):
    return une(s,CSS_H+'</style>',CSS_H+'@media (min-width:761px){.tab14 .tab13__ligne>.r{text-align:right}}</style>')

# ------------------------------------------------------------ mon temps
def mon_temps():
    for suf in ('','-apres'):
        p=M17+'R17.1-mon-temps-proprietaire-du-cabinet%s.html'%suf; s=lire(p)
        i=s.index('<main'); j=s.index('</main>'); m=s[i:j]
        assert m.count('Boulangerie des Quais')>=1
        m=m.replace('Boulangerie des Quais','Maison Ferrand')
        m=m.replace('Identification du client','Revue du dossier'); assert 'Boulangerie' not in m
        s=s[:i]+m+s[j:]
        s=bande(s,['Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier (equipe-du-cabinet.md l. 43).',
          'Chacun corrige ou retire ses seules saisies, en ajout seul ; un temps repris dans une facture émise ne change plus (equipe-du-cabinet.md l. 43).',
          'Le client ne lit jamais le temps passé (equipe-du-cabinet.md l. 45).'])
        ecrire(p,s)

# ------------------------------------------------------------ factures du cabinet lues par le client
def fournisseur():
    A='Honoraires complémentaires, novembre 2027'; B='Honoraires complémentaires de novembre 2027'
    def mots(s):
        assert A in s or B in s
        return s.replace(A,'Travail en plus, novembre 2027').replace(B,'Travail en plus de novembre 2027')
    p=M9+'X9.4-charge-honoraires.html'; s=mots(lire(p))
    s=bande(s,['La ligne de la facture dit la nature « travail en plus » et sa période (production-comptable-du-cabinet.md l. 29).'])
    ecrire(p,s)
    for p in (M1+'images-module-09-exemples-X9.4-facture-recue-honoraires.html',M9+'X9.4-facture-recue-honoraires.html'):
        s=mots(lire(p))
        assert 'Honoraires complémentaires' not in s
        s=sub1(r'(?<=>)À traiter(?=<)','Reçue, à traiter',s)
        s=bande(s,['La facture reçue du cabinet dit la nature « travail en plus » et sa période (production-comptable-du-cabinet.md l. 29).',
          'Les factures reçues se lisent dans l’onglet « Reçues » de « Factures d’achat » (facture-electronique.md l. 37).'])
        ecrire(p,s)

# ------------------------------------------------------------ ancienne lettre papier, dossier 0388
def ancienne_lettre():
    p=M17+'N17.6-lettre-de-mission-deposer-hors-de-piliqi.html'; s=lire(p)
    s=une(s,'<span class="pastille pastille--attention"><span class="pastille__point"></span>Demande reçue</span>',
            '<span class="pastille pastille--ok"><span class="pastille__point"></span>Lié depuis le 03/12/2027</span>')
    icone=re.search(r'<div class="bandeau bandeau--gris">(<svg.*?</svg>)',s,re.S)[1]
    s=sub1(r'<div class="bandeau bandeau--gris">.*?</p></div></div>','',s)
    i=s.index('<header class="page-tete13"><h1>Lettre de mission 2028</h1></header>'); j=s.index('</main>')
    carte_i=re.search(r'<h2 class="carte__titre">(<svg.*?</svg>)Lettre signée hors de PILIQI</h2>',s[i:j],re.S)[1]
    bouton_i=re.search(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)Déposer la lettre signée hors de PILIQI</a>',s[i:j],re.S)[1]
    corps=('<header class="page-tete13"><h1>Lettre de mission</h1></header>'
      '<div class="bandeau bandeau--gris">'+icone+'<div class="bandeau__corps"><p class="bandeau__titre">Lettre de mission non signée</p>'
      '<p class="bandeau__texte">La télétransmission et l’attestation attendent sa signature des deux côtés.</p></div></div>'
      '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">'+carte_i+'Ancienne lettre papier</h2></div>'
      '<div class="ligne17"><span>Lettre 2027 sur papier<small>Le client signe de nouveau dans « Mon expert-comptable » ; aucun honoraire ne se propose avant.</small></span>'
      '<span class="ligne17__droite"><span class="pastille pastille--attention"><span class="pastille__point"></span>À déposer</span></span></div>'
      '<div class="barre17"><a class="bouton bouton--principal" href="#">'+bouton_i+'Déposer une ancienne lettre papier</a></div></section></div>')
    s=s[:i]+corps+s[j:]
    v=voile(carte_i,'Déposer une ancienne lettre papier','Dr A. K. · dossier 0388',
      champ('ds','Date de signature','14/03/2027')
      +'<div class="champ"><span class="champ__libelle">Lettre signée (PDF)</span><p class="champ__aide">lettre-de-mission-2027-dr-ak.pdf · 214 Ko · en pièce jointe</p></div>'
      +'<p class="fenetre__texte">Cette pièce se garde au dossier. Elle ne vaut pas signature : la télétransmission et l’attestation attendent la lettre signée des deux côtés dans PILIQI.</p>',
      annuler('Déposer la lettre'))
    s=remplacer_voile(s,v)
    assert 'Client non lié' not in s and 'pas sur PILIQI' not in s
    s=titre(s,'Déposer une ancienne lettre papier · dossier 0388')
    s=bande(s,['L’ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature (equipe-du-cabinet.md l. 69).',
      'Aucun honoraire ne se propose avant la nouvelle signature dans « Mon expert-comptable » (equipe-du-cabinet.md l. 69).',
      'Sans lettre signée des deux côtés, le dossier le dit ; la saisie et la révision continuent (equipe-du-cabinet.md l. 70).',
      'Dr A. K. est un client lié : un cabinet ne travaille qu’avec ses clients liés (cabinets-suite.md l. 15).'])
    ecrire(p,s)

# ------------------------------------------------------------ la lettre vue par la société
def carte(t,corps,extra=''): return '<section class="card%s"><div class="ch"><h3>%s</h3></div>%s</section>'%(extra,t,corps)
def kv(l): return '<ul class="kv">'+''.join('<li><span>%s</span><span>%s</span></li>'%x for x in l)+'</ul>'
def page_societe(s,etat):
    """etat : 'signer' (le client n'a pas signé), 'lecture' (administrateur), 'signee' (des deux côtés)."""
    i=s.index('<main'); i=s.index('>',i)+1; j=s.index('</main>'); m=s[i:j]
    qui=re.search(r'<section class="card"><div class="ch"><h3>Qui fait quoi</h3></div>.*?</section>',m,re.S)[0]
    teletrans=re.search(r'<p[^>]*>(?:(?!</p>).)*Votre cabinet télétransmet(?:(?!</p>).)*</p>',m,re.S)
    lettre=re.search(r'<section class="card"><div class="ch"><h3>Votre lettre de mission</h3></div>(.*?)</section>',m,re.S)[1]
    sig=re.search(r'<section class="card"><div class="ch"><h3>Lettre de mission 2028</h3></div>(.*?)</section>',m,re.S)[1]
    lettre=une(lettre,'890 € HT par mois','890,00 € HT par mois')
    bouton=re.search(r'<button class="b p s".*?</button>',sig,re.S)
    bouton=bouton[0] if bouton else ''
    oeil=ic('M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z',16)
    telech=ic('M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3',16)
    bt=lambda ico,n:'<button class="b s" type="button">%s%s</button>'%(ico,n)
    liste=re.search(r'<ul class="sig">.*?</ul>',sig,re.S)[0]
    if etat=='signee':
        liste=une(liste,'<span>Cabinet Exemple (Claire D.)</span><small>Signée 02/12 à 16:20</small>',
          '<span>Claire D., expert-comptable, pour Cabinet Exemple</span><small>Signée le 02/12/2027 à 16:20</small>')
        liste=une(liste,'<small>Signée le 03/12/2027 à 10:41</small>','<small>Signée le 03/12/2027 à 10:41</small>')
        gestes='<div class="acts">'+bt(oeil,'Lire la lettre')+bt(telech,'Télécharger')+'</div>'
    elif etat=='lecture':
        gestes=('<p class="muted small wch-note">Seul le propriétaire de la société signe la lettre de mission.</p>'
                '<div class="acts">'+bt(oeil,'Lire la lettre')+bt(telech,'Télécharger')+'</div>')
    else:
        assert bouton
        gestes='<div class="acts">'+bouton+bt(telech,'Télécharger')+'</div>'
    reste=sig[sig.index(liste.split('<li')[0]):] if False else ''
    suite=re.sub(r'<ul class="sig">.*?</ul>|<div class="acts">.*?</div>','',sig,flags=re.S)
    cabinet=carte('Votre cabinet : Cabinet Exemple',kv([('SIREN','009 900 119 · Lyon'),
        ('Inscription à l’Ordre','n° 14-0042871'),
        ('Vérification','Vérifiée le 29/12/2026 par l’éditeur, sur l’annuaire de l’Ordre'),
        ('Lié depuis le','11/01/2027'),
        ('Signataire','Claire D., expert-comptable inscrite au tableau de l’Ordre, qualité vérifiée · n° d’inscription 14-0042871 · conseil régional Auvergne-Rhône-Alpes')]))
    bloc=carte('Votre lettre de mission',lettre+'<h4 class="wch-h4">Lettre de mission 2028</h4>'+liste+suite+gestes,' wch-lettre')
    neuf=('<header class="ph"><div class="pht"><h1>Mon expert-comptable</h1></div></header>'
          '<div class="grid g2"><div class="col">'+cabinet+bloc+'</div>'+qui+'</div>')
    s=s[:i]+neuf+s[j:]
    for x in ('Votre équipe','Vos factures d’honoraires','Mission et honoraires','Temps passé sur votre dossier'): assert x not in s[s.index('<main'):s.index('</main>')],x
    return style(s,'.wch-h4{margin:14px 0 6px;font-size:14px;font-weight:650}.wch-note{margin:10px 0 0}.wch-lettre .acts{flex-wrap:wrap}')
B_SIGNER='Le cabinet signe d’abord ; seul le propriétaire de la société signe ensuite, avec la double authentification, son nom et sa qualité (equipe-du-cabinet.md l. 69).'
B_JAMAIS='La société lit le signataire que nomme la lettre, jamais l’équipe du cabinet (isolation-cabinets.md l. 51).'
B_PAGE='La lettre de mission du cabinet lié se lit dans « Mon expert-comptable », sans outil interne du cabinet (ecrans.md l. 105).'
def client_signe():
    p=M17+'N17.7-lettre-de-mission-signature-du-client.html'
    s=page_societe(lire(p),'signer')
    s=une(s,'value="Gérant"','value="Président"')   # SAS : J. Morel en est le président
    s=bande(s,[B_PAGE,B_SIGNER,B_JAMAIS]); ecrire(p,s)
    p=M17+'N17.7-lecture-pdf-lettre-mission-version-2.html'
    s=page_societe(lire(p),'signer'); s=bande(s,[B_PAGE,B_SIGNER,B_JAMAIS]); ecrire(p,s)
def menu_admin(s):
    src=lire(M17+'N17.7-lettre-de-mission-signature-du-client.html')
    nav_src=re.search(r'<nav\b[^>]*id="side".*?</nav>',src,re.S)[0]
    boutons=re.findall(r'<button\b(?:(?!</button>).)*</button>',nav_src,re.S)
    def prendre(nom):
        x=[b for b in boutons if '<span class="nl">%s</span>'%nom in b]; assert len(x)==1,nom; return x[0]
    mec=prendre('Mon expert-comptable'); ech=prendre('Échanges')
    assert 'class="ni on"' in mec
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)[0]
    assert 'Mon expert-comptable' not in nav
    n=nav.replace('class="ni on"','class="ni"')
    tdb=[b for b in re.findall(r'<button\b(?:(?!</button>).)*</button>',n,re.S) if '<span class="nl">Tableau de bord</span>' in b]
    assert len(tdb)==1
    n=une(n,tdb[0],tdb[0]+mec+ech)
    return une(s,nav,n)
def admin():
    for p in (M1+'images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html',
              M1C+'images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html',
              M17+'N17.7-lettre-de-mission-lecture-par-un-administrateur.html'):
        s=lire(p)
        i=s.index('<div class="pile-m__voile modal-m">'); j=s.index('</section></div></div>',i)+len('</section></div></div>')
        s=s[:i]+s[j:]
        s=une(s,'<div class="pile-m__page" inert>','<div class="pile-m__page">')
        s=menu_admin(page_societe(s,'lecture'))
        s=titre(s,'Mon expert-comptable · lettre de mission lue par un administrateur')
        s=bande(s,['L’administrateur de tous les établissements lit « Mon expert-comptable », sans aucun geste (ecrans.md l. 105).',
          'Seul le propriétaire de la société signe la lettre de mission (equipe-du-cabinet.md l. 69).',B_JAMAIS])
        ecrire(p,s)
def signee():
    p=M1+'images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html'
    s=page_societe(lire(p),'signee')
    s=titre(s,'Mon expert-comptable · lettre de mission signée des deux côtés')
    s=bande(s,['Signée des deux côtés, la lettre se fige et se copie dans la société (equipe-du-cabinet.md l. 68).',
      'Le propriétaire a signé avec son nom et sa qualité, après le cabinet (equipe-du-cabinet.md l. 69).',B_JAMAIS,B_PAGE])
    ecrire(p,s)

# ------------------------------------------------------------ WC9 : répartir une provision
def wc9():
    s=lire(M1+'images-module-06-E6.3-fiche-facture-acomptes-deduits.html')
    ref=lire(M1+'REF-13-menu-proprietaire-panneau-du-cabinet.html')
    tete=re.search(r'<header class="top">.*?</header>',ref,re.S)[0]; assert 'Claire D.' in tete
    s=sub1(r'<header class="top">.*?</header>',tete,s)
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',ref,re.S)[0]
    nav=nav.replace('class="ni on"','class="ni"')
    fac=[b for b in re.findall(r'<button\b(?:(?!</button>).)*</button>',nav,re.S) if '<span class="nl">Factures</span>' in b]; assert len(fac)==1
    nav=une(nav,fac[0],fac[0].replace('class="ni"','class="ni on"',1))
    s=sub1(r'<nav\b[^>]*id="side".*?</nav>',nav,s)
    i=s.index('<main'); i=s.index('>',i)+1; j=s.index('</main>'); m=s[i:j]
    chevron=re.search(r'Factures</button>(<svg.*?</svg>)',m,re.S)[1]
    tel=re.search(r'data-a="pdf" type="button">(<svg.*?</svg>)',m,re.S)[1]
    env=re.search(r'data-a="fenv" data-id="f669" type="button">(<svg.*?</svg>)',m,re.S)[1]
    def sec(t,corps): return '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>%s</h3></div></div><div class="sb">%s</div></section>'%(t,corps)
    def il(l,n=2): return '<dl class="fi-il" style="--cols:%d">'%n+''.join('<div><dt>%s</dt><dd>%s</dd></div>'%x for x in l)+'</dl>'
    def tab(tetes,lignes,droite):
        return ('<div class="pg-tw"><table class="pg-t wch-t"><thead><tr>'+''.join('<th%s>%s</th>'%(' class="r"' if k in droite else '',t) for k,t in enumerate(tetes))+'</tr></thead><tbody>'
                +''.join('<tr>'+''.join('<td data-l="%s"%s>%s</td>'%(tetes[k],' class="r"' if k in droite else '',c) for k,c in enumerate(l))+'</tr>' for l in lignes)+'</tbody></table></div>')
    corps=('<header class="fi-hd"><div class="tt"><nav aria-label="Fil d’Ariane" class="fi-bc"><button type="button">Factures</button>'+chevron+'<span>FAC-CAB-2027-000190</span></nav>'
      '<h1>Facture d’acompte FAC-CAB-2027-000190</h1></div><div class="acts"><button class="fi-btn success" type="button">Répartir la provision</button>'
      '<button class="fi-btn gray" type="button">'+tel+'Télécharger le PDF</button><button class="fi-btn gray" type="button">'+env+'Envoyer par e-mail</button>'
      '<button class="fi-btn gray" type="button">Avoir</button></div></header><div class="fi-stack">'
      +sec('Facture',il([('Numéro','FAC-CAB-2027-000190'),('Statut','<span class="fi-badge success">Payée</span>'),('Client','SARL Café Rivoli'),
          ('Émise le','02/08/2027 à 10:12'),('Créée par','Claire D.'),('Lettre de mission','Lettre 2027, signée des deux côtés'),
          ('Nature','Provision sur honoraires'),('Reste non imputé','<b>240,00 €</b>')]))
      +sec('Lignes',tab(['Référence','Article','Quantité','PU HT','PU TTC','Remise','Taux TVA','Total HT','TVA','Total TTC'],
          [['<span class="pg-gris">Service</span>','Provision sur honoraires, présentation des comptes annuels 2027','1','200,00 €','240,00 €','—','20 %','200,00 €','40,00 €','240,00 €']],
          (2,3,4,5,6,7,8,9)))
      +sec('TVA par taux',tab(['Taux','Base HT','TVA'],[['20 %','200,00 €','40,00 €']],(1,2)))
      +sec('Totaux et règlement',il([('Total HT','200,00 €'),('Total TVA','40,00 €'),('Total TTC','<b>240,00 €</b>'),('Payé','240,00 €'),('Crédité par avoir','0,00 €'),('Restant dû','<b>0,00 €</b>')],3))
      +sec('Paiements reçus',tab(['Nature','Reçu le','Mode','Montant imputé','Référence','N° du reçu'],
          [['Paiement','02/08/2027','Virement','240,00 €','VIR 20270802-114','RP-CAB-2027-000151']],(3,)))
      +'</div>')
    s=s[:i]+corps+s[j:]
    v=voile(ic('M7.5 21 3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5',22),'Répartir la provision','SARL Café Rivoli · FAC-CAB-2027-000190',
      '<p class="fenetre__texte">Le lien avec SARL Café Rivoli a pris fin le 30/11/2027.</p>'
      '<div class="wch-reste"><span>Reste non imputé</span><b>240,00 €</b></div>'
      +champ('rp-r','Part rendue au client','180,00 €')+champ('rp-g','Part gardée pour des honoraires facturés hors de PILIQI','60,00 €')
      +'<div class="wch-reste"><span>Somme des deux parts, égale au reste</span><b>240,00 €</b></div>'
      '<p class="fenetre__texte">Cette note ne se fait qu’une fois ; la part rendue se constate par un avoir d’acompte.</p>',
      annuler('Noter la répartition'))
    s=fenetre(s,v)
    s=style(s,'.wch-reste{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:10px 0;border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);font-size:14px}.voile .champ__saisie{width:100%;box-sizing:border-box}'
      '@media (max-width:640px){.wch-t thead{display:none}.wch-t,.wch-t tbody,.wch-t tr{display:block;width:100%;min-width:0}'
      '.wch-t td{display:flex;justify-content:space-between;gap:12px;width:auto;white-space:normal;text-align:right}'
      '.wch-t td::before{content:attr(data-l);flex:none;text-align:left;color:var(--tx3)}}')
    s=titre(s,'Répartir la provision · Café Rivoli')
    s=bande(s,['Au lien terminé, la provision non imputée se répartit une seule fois, depuis sa facture ou son reçu d’acompte, entre la part rendue et la part gardée, dont la somme est le reste (production-comptable-du-cabinet.md l. 42).',
      'La note est permise au propriétaire du cabinet ou à un membre qui a « Facturer » dans l’établissement de l’acompte (production-comptable-du-cabinet.md l. 42).',
      'La part rendue se constate par un avoir d’acompte (production-comptable-du-cabinet.md l. 42).',
      'La répartition s’enregistre en ajout seul, une ligne par acompte (tables-de-la-base-suite.md l. 23).'])
    ecrire(M1+'WC9-repartir-une-provision-non-imputee.html',s)

for f in (liste,apres,mettre_de_cote,emettre,lecture,wc7,wc8,mon_temps,fournisseur,ancienne_lettre,client_signe,admin,signee,wc9):
    f()
