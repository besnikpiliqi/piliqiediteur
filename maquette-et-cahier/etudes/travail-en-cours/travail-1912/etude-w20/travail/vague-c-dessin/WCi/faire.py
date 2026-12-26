# Lot WCi : refait les pages depuis les originaux gardés dans avant/. Relançable ; n'écrit que ce qui change.
# Usage : python3 -I faire.py
import os, re
SC='/tmp/claude-0/s/776445562285/scratchpad/'
EC=SC+'maquette/maquette-et-cahier/en-cours/'
AV=SC+'etude-w20/travail/vague-c-dessin/WCi/avant/'
M1='images-module-1d/'; M2='images-module-2/'; M2B='images-module-2b/'; M13='images-module-13/'; M24='images-module-24/'

def avant(p): return open(AV+p,encoding='utf8').read()
def ecrire(p,s):
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100])
    return s.replace(a,b)
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:90]); return s

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
CSS_BANDE=('.annotation{margin:0;padding:12px 24px 14px;box-sizing:border-box;background:var(--m1-inf-fond);color:var(--m1-inf-texte);box-shadow:inset 0 -2px 0 0 var(--m1-inf-point);font-size:13.5px;line-height:20px}'
  '.annotation__titre{display:flex;align-items:center;gap:8px;margin:0 0 4px;font-size:12px;line-height:16px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}'
  '.annotation__liste{display:grid;gap:3px;margin:0;padding:0 0 0 18px}.annotation__liste li{margin:0}.annotation b{font-weight:700}'
  '@media(max-width:640px){.annotation{padding:12px 16px 14px}}')
def style(s,css):
    return une(s,'</head>','<style id="wci">'+css+'</style></head>')
def bande(s,lignes):
    assert 1<=len(lignes)<=5
    a=('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p>'
       '<ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>')
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); s=s[:m.end()]+a+s[m.end():]
    if '.annotation__liste{' not in s: s=style(s,CSS_BANDE)
    return s
def titre(s,t,desc):
    s,n=re.subn(r'<title>.*?</title>',lambda m:'<title>'+t+'</title>',s,count=1,flags=re.S); assert n==1
    s,n=re.subn(r'<meta\b[^>]*name="description"[^>]*>',lambda m:'<meta content="'+desc+'" name="description"/>',s,count=1); assert n<=1
    return s
def main_de(s): return re.search(r'<main\b[^>]*>.*?</main>',s,re.S)[0]
def poser_main(s,m):
    s,n=re.subn(r'<main\b[^>]*>.*?</main>',lambda x:m,s,count=1,flags=re.S); assert n==1; return s
def styles_de(s): return re.findall(r'<style\b[^>]*>.*?</style>',s,re.S)

# ====================================================================== abonnement du cabinet
ABO=M1+'images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html'
ABO_V=M24+'N24.1-abonnement-cabinet-espace-du-cabinet.html'
FAC=M24+'N24.1-onglet-factures-piliqi-cabinet-exemple.html'
RES=M24+'N24.1-fenetre-resilier-abonnement-cabinet-exemple.html'
RES_AP=M24+'N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html'
GRATUIT=('PILIQI est gratuit pour un cabinet d’expertise comptable, sans limite de membres ni de place. '
         'Une commission de 0,22 € TTC se prend sur chaque paiement en ligne de vos factures.')
CSS_CAB=('.wci-phrase{margin:0;font-size:16px;line-height:25px;color:var(--tx);max-width:70ch}'
         '.wci-place{margin:0;font-size:15px;line-height:22px;color:var(--tx);font-weight:650}'
         '.wci-pied{display:flex;justify-content:flex-start;flex-wrap:wrap;gap:10px}.wci-fac b,.wci-fac small{display:block}')
def ico(s,titre_h2):
    m=re.search(r'<span class="p24-ico">((?:(?!</span>).)*)</span><div><h2>'+re.escape(titre_h2)+'</h2>',s,re.S); assert m,titre_h2
    return m[1]
def onglets(actif):
    return ('<div class="cx-tabs p21-t" role="tablist">'+''.join(
        '<button aria-selected="%s" class="%s" role="tab" type="button">%s</button>'%('true' if n==actif else 'false','on' if n==actif else '',n)
        for n in ('Abonnement','Factures de PILIQI'))+'</div>')
def table_commissions(emise_et_depot):
    tete='<th>Facture</th><th>Émise le</th><th>État</th>'+('<th>Transmission</th>' if emise_et_depot else '')
    lig=('<tr><td data-l="Facture"><div class="wci-fac"><b>C9M4XQ7R2TLH5WBD-000001</b><small>Commissions de novembre 2027 · 14 paiements · 3,08 € TTC</small>'
         '<small><a class="lien" href="#">Télécharger le PDF</a></small></div></td><td data-l="Émise le">01/12/2027</td>'
         '<td data-l="État"><span class="pastille pastille--ok"><span class="pastille__point"></span>Payée, retenue par Stripe</span></td>'
         +('<td data-l="Transmission">Déposée sur la plateforme le 01/12/2027</td>' if emise_et_depot else '')+'</tr>')
    return '<div class="p24-tw"><table class="p24-tab"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(tete,lig)
def carte(nom,icone,h2,corps,sous=''):
    return ('<section aria-label="%s" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id"><span class="p24-ico">%s</span><div><h2>%s</h2>%s</div></div></div>%s</section>'
            )%(nom,icone,h2,'<p class="p24-sous">%s</p>'%sous if sous else '',corps)
def entete(h1):
    return '<div class="nouveau-ecran"><header class="fi-hd"><div class="tt"><h1>%s</h1><p class="p21-sous">Cabinet Exemple</p></div><div class="acts"></div></header>'%h1

def main_abonnement(etat):   # 'actif', 'depart' (confirmé, pas encore pris effet) ou 'parti'
    src=avant(ABO)
    ic_abo=ico(src,'Votre abonnement'); ic_fac=ico(src,'Votre contrat')
    ic_info=re.search(r'<svg[^>]*>.*?</svg>',re.search(r'<div class="p24-bandeau"[^>]*>.*?</div>',avant(RES_AP),re.S)[0],re.S)[0]
    bandeau=''
    if etat=='depart':
        bandeau=('<div class="p24-bandeau" role="status">'+ic_info+'<div><b>Votre cabinet quitte PILIQI le 31/12/2027.</b> Vos clients en sont prévenus.</div>'
                 '<div class="p24-btns"><a class="bouton bouton--secondaire" href="#">Annuler le départ</a></div></div>')
    if etat=='parti':
        bandeau=('<div class="p24-bandeau" role="status">'+ic_info+'<div><b>Votre cabinet a quitté PILIQI le 31/12/2027.</b> La société reste en lecture seule ; vos documents se conservent dix ans et se téléchargent.</div>'
                 '<div class="p24-btns"><a class="bouton bouton--principal" href="#">Réactiver l’abonnement</a></div></div>')
    c1=carte('Votre abonnement',ic_abo,'Votre abonnement','<p class="wci-phrase">%s</p><p class="wci-place">Place utilisée : 1,8 Go</p>'%GRATUIT)
    c2=carte('Factures des commissions',ic_fac,'Factures des commissions',
             table_commissions(False)+'<div class="p24-btns"><a class="bouton bouton--secondaire" href="#">Voir les factures de PILIQI</a></div>')
    quitter='<div class="wci-pied"><a class="bouton bouton--danger" href="#">Quitter PILIQI</a></div>' if etat=='actif' else ''
    return ('<main class="main" id="main">'+entete('Abonnement')+'<div class="fi-stack"><div class="lx-page"><div class="p24-sec">'+onglets('Abonnement')
            +bandeau+c1+c2+quitter+'</div></div></div></div></main>')

B_ABO=['Le cabinet a PILIQI gratuit, sans limite de membres ni de place : son abonnement est une ligne sans prix ni moyen de paiement (abonnements-formules.md l. 27).',
 'Sa page ne montre que ses factures des commissions et sa place utilisée, sans limite (abonnements.md l. 38).',
 'La commission se dit TTC, au prix lu au moment de l’affichage (commission-paiement-en-ligne.md l. 28).',
 '« Quitter PILIQI » remplace « Résilier » pour un cabinet ; son propriétaire seul (cabinets-suite.md l. 47).']
def page_abonnement():
    s=poser_main(avant(ABO),main_abonnement('actif'))
    s=titre(s,'Abonnement du cabinet · PILIQI','PILIQI · page « Abonnement » d’un cabinet.')
    s=style(bande(s,B_ABO),CSS_CAB)
    ecrire(ABO,s); ecrire(ABO_V,s)

def page_factures():
    s=avant(FAC)
    ic=re.search(r'<span class="p24-ico">.*?</span>',main_de(s),re.S)[0][len('<span class="p24-ico">'):-len('</span>')]
    m=('<main class="main" id="main">'+entete('Factures de PILIQI')+'<div class="fi-stack"><div class="lx-page"><div class="p24-sec">'+onglets('Factures de PILIQI')
       +'<div aria-label="Filtrer les factures" class="filtres" role="group"><button class="filtre filtre--actif" type="button">Toutes</button><button class="filtre" type="button">Avoirs</button></div>'
       +carte('Factures et avoirs de PILIQI',ic,'Factures et avoirs de PILIQI',table_commissions(True),'25 par page · chaque facture se télécharge en PDF.')
       +'</div></div></div></div></main>')
    s=poser_main(s,m)
    s=bande(s,['Une facture des commissions par mois, émise le 1er du mois suivant, à part de tout abonnement (commission-paiement-en-ligne.md l. 23).',
      'Stripe a retenu la somme sur chaque paiement : la facture est déjà payée, sans échéance ni prélèvement (commission-paiement-en-ligne.md l. 23).',
      'Elle se dépose sur la plateforme agréée de l’éditeur le jour de son émission (abonnements.md l. 53).'])
    s=style(s,CSS_CAB)
    ecrire(FAC,s)

# ---------------------------------------------------------------------- « Quitter PILIQI »
CSS_QUITTER=('.wci-reste{list-style:none;margin:0;padding:0;border:1px solid var(--m1-trait);border-radius:12px}'
 '.wci-reste li{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:9px 14px;border-top:1px solid var(--m1-trait);font-size:14.5px;line-height:21px;color:var(--tx)}'
 '.wci-reste li:first-child{border-top:0}.wci-reste small{display:block;font-size:13px;line-height:18px;color:var(--tx2)}'
 '.wci-reste b{font-variant-numeric:tabular-nums;white-space:nowrap}'
 '.wci-titre{margin:0;font-size:14.5px;line-height:21px;font-weight:700;color:var(--tx)}')
def reste():
    li=lambda t,d,v:'<li><span>%s<small>%s</small></span><b>%s</b></li>'%(t,d,v)
    return ('<p class="wci-titre">Ce qui reste à régler</p><ul class="wci-reste">'
      +li('Provisions non imputées','SARL Café Rivoli','240,00 €')
      +li('Crédits de clients','SAS Lebrun Mobile','90,00 €')
      +li('Factures encore dues','7 factures','6 516,00 €')
      +li('Invitations et demandes ouvertes','3 invitations · 1 demande de rattachement','4')+'</ul>')
def fenetre_de(s):
    i=s.index('<div class="voile'); j=s.index('</section></div>',i)+len('</section></div>'); return i,j
def poser_fenetre(s,f):
    i,j=fenetre_de(s); return s[:i]+f+s[j:]

def page_quitter():
    s=avant(RES)
    i,j=fenetre_de(s); f=s[i:j]
    f=une(f,'>Résilier l’abonnement</h2>','>Quitter PILIQI</h2>')
    note=re.search(r'<div class="p24-note">.*?</div></div>',f,re.S)[0]
    ic_note=re.search(r'<svg.*?</svg>',note,re.S)[0]
    conf=f[f.index('<div class="confirmation">'):f.index('<div class="fenetre__pied">')]
    conf=conf[:conf.rindex('</div></div>')]   # ferme « p21-bloc » et « fenetre__corps »
    bloc=('<div class="fenetre__corps"><div class="p21-bloc">'+reste()
      +'<p class="p24-sous">Après la date d’effet, le paiement d’une facture encore due ne se note plus dans PILIQI : notez-le et déclarez son encaissement hors de PILIQI.</p>'
      +'<p class="wci-titre">Date d’effet</p>'
      +'<label class="p24-radio"><input name="m" type="radio"/> <span><b>Aujourd’hui, 03/12/2027</b><small>Le départ prend effet ce soir.</small></span></label>'
      +'<label class="p24-radio p24-radio--on"><input checked="" name="m" type="radio"/> <span><b>À une autre date : 31/12/2027</b><small>Le départ s’annule jusqu’à cette date.</small></span></label>'
      +'<div class="p24-note">'+ic_note+'<div>Vos liens prendront fin ce jour-là ; chaque client en est prévenu.</div></div>'
      +'<p class="p24-sous">La réception des factures électroniques reste obligatoire : PILIQI continue de les recevoir jusqu’à ce que vous ayez désigné une autre plateforme agréée, au plus un an.</p>'
      +'<div class="champ"><label class="champ__libelle" for="nm">Retapez le nom du cabinet</label><input class="champ__saisie" id="nm" value="Cabinet Exemple"/></div>'
      +conf+'</div></div>')
    a=f.index('<div class="fenetre__corps">'); b=f.index('<div class="fenetre__pied">')
    f=f[:a]+bloc+f[b:]
    f=une(f,'>Résilier</a>','>Quitter PILIQI</a>')
    s=poser_fenetre(s,f)
    s=poser_main(s,main_abonnement('actif'))
    s=titre(s,'Quitter PILIQI · PILIQI','PILIQI · fenêtre « Quitter PILIQI » d’un cabinet.')
    s=bande(s,['Le propriétaire seul, la double authentification redemandée, le nom du cabinet retapé (cabinets-suite.md l. 47).',
      'La liste de ce qui reste à régler ne bloque pas le départ (cabinets-suite.md l. 49).',
      'Jusqu’à la date d’effet, les liens durent et le cabinet règle par les gestes ordinaires (cabinets-suite.md l. 50).',
      'La réception des factures électroniques continue après le départ, au plus un an (abonnements.md l. 80).'])
    s=style(s,CSS_CAB+CSS_QUITTER)
    ecrire(RES,s)

def page_apres():
    s=poser_main(avant(RES_AP),main_abonnement('depart'))
    s=titre(s,'Départ du cabinet confirmé · PILIQI','PILIQI · page « Abonnement » d’un cabinet dont le départ est confirmé.')
    s=bande(s,['Le départ prend effet à la fin du jour choisi et s’annule jusque-là (cabinets-suite.md l. 47).',
      'Dès la confirmation, le propriétaire de chaque client lié est prévenu dans son « À faire » et par e-mail (cabinets-suite.md l. 52).',
      'Jusqu’à la date d’effet, les liens durent (cabinets-suite.md l. 50).'])
    s=style(s,CSS_CAB)
    ecrire(RES_AP,s)

# ====================================================================== conditions générales
CGU=M1+'images-module-24-E24.9-conditions-generales-abonnement.html'
CGU_PDF=M24+'N24.9-apercu-pdf-version-conditions-generales.html'
CHG=M1+'images-module-24-E24.9-conditions-changent-prix.html'
CHG_PDF=M2B+'N24.9-apercu-pdf-conditions-generales-version-03-12-20.html'
CHG_ACC=M2B+'N24.9-apercu-pdf-version-acceptee-conditions-generales.html'

def articles():
    src=avant(CGU)
    sec=re.search(r'id="abonnement">.*?</section>',src,re.S)[0]
    anciens={}
    for p in re.findall(r'<p><b>\d+\..*?</p>',sec,re.S):
        n=int(re.match(r'<p><b>(\d+)\.',p)[1]); anciens[n]=re.sub(r'^<p><b>\d+\. ','',p)[:-4]
    assert len(anciens)==10
    A=[
     'Le forfait et les fonctions.</b> Votre société a le forfait, 13 € HT par mois, avec 1 établissement, 1 compte en plus de celui du propriétaire, 20 factures par mois et 1 Go de documents déposés compris. Vous y ajoutez, une à une, les fonctions qu’il vous faut, chacune à son prix HT par mois : « TVA en temps réel », 8 € ; « Charges », 8 € ; « Chiffres clés », 5 € ; « Trésorerie », 5 € ; « Stockage », 5 € ; « Devis en ligne », 8 € ; « Comptabilité », 15 € ; « Votre comptable », 15 €. « Charges » s’ajoute d’elle-même avec « TVA en temps réel » ou « Comptabilité ».',
     'Le plafond et les options.</b> Le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois. Les options, hors du plafond : 20 € HT par établissement en plus, 5 € HT par compte en plus, des factures en plus par dizaines, de 30 à 480 par mois, à 0,20 € HT la facture ; chaque facture au-delà du nombre du mois coûte 0,30 € HT, comptée à la fin du mois ; au-delà de 500 factures par mois, sur devis. Les prix s’entendent hors taxes, hors celui de la commission, dit TTC : PILIQI ne s’adresse qu’aux professionnels. Le prix en vigueur est sur la page « Abonnements ».',
     'La commission de chaque paiement en ligne.</b> Sur chaque paiement d’une facture réussi par un lien, PILIQI prend 0,22 € TTC, le même dans tous les territoires, TVA comprise, retenu par Stripe sur le paiement, en plus des frais de Stripe. Sa facture du mois vous est adressée déjà payée. La commission reste due sur un paiement remboursé ou contesté.',
     'Le cabinet d’expertise comptable.</b> Un cabinet d’expertise comptable utilise PILIQI gratuitement, hors la commission de chacun de ses paiements en ligne ; il ne travaille et ne facture qu’avec ses clients liés. Il l’a sans condition ni limite de membres ni de place ; ce qu’il dépose chez un client compte dans la place de ce client, hors ce qui ne compte jamais, sans jamais s’y refuser.',
     'La place des documents.</b> Au-delà de la place comprise, sans « Stockage », un dépôt de votre société est refusé, jamais un dépôt de votre cabinet lié ou de votre expert-comptable déclaré ; rien ne s’efface.',
     'Le début, la durée et le paiement à l’année.</b> Rien n’est facturé avant la validation de votre société. L’abonnement commence le jour de la validation et dure sans terme fixé. Payé chaque mois, il se résilie à tout moment. Payé à l’année, il coûte 15 % de moins sur tout, hors la commission, se paie d’avance pour douze mois, n’est jamais remboursé et se renouvelle de lui-même, sauf si vous revenez au mois ou résiliez avant la fin de l’année payée ; nous vous le rappelons un mois au moins avant.',
     'Les ajouts et les retraits.</b> Une fonction ou des factures en plus que vous ajoutez prennent effet le jour même ; celles que vous retirez, le 1er du mois suivant, ou, à l’année, à la fin de l’année payée.',
     'Les jours comptés.</b> Le forfait, les fonctions et les options comptent chaque jour où votre société n’est ni suspendue ni résiliée et où un de ses établissements est ouvert ; chaque établissement en plus compte pour les jours où il est ouvert, au calendrier de son territoire : un établissement fermé n’est plus compté dès le lendemain de sa fermeture ; rouvert, il l’est de nouveau dès le jour de sa réouverture. À l’année, un établissement fermé reste payé jusqu’à la fin de l’année payée.',
     anciens[4], anciens[5], anciens[6], anciens[7],
     'Le changement de prix.</b> Un nouveau prix, commission comprise, vous est annoncé par e-mail trois mois avant son entrée en vigueur ; jusque-là, vous pouvez résilier sans frais. Pendant les douze mois qui suivent la validation de votre société, le forfait, chaque fonction, le plafond, chaque option et la commission gardent le prix du jour de la validation ; une année payée garde ses prix jusqu’à sa fin.',
     anciens[9], anciens[10]]
    assert all('formule' not in a.lower() for a in A),[a[:60] for a in A if 'formule' in a.lower()]
    return ['<p><b>%d. %s</p>'%(i+1,a) for i,a in enumerate(A)]

def cgu_publique(s):
    a=s.index('<section class="legal__bloc" id="abonnement">'); b=s.index('</section>',a)+len('</section>')
    sec='<section class="legal__bloc" id="abonnement"><h2 class="legal__bloc-titre">L’abonnement</h2>'+''.join(articles())+'</section>'
    s=s[:a]+sec+s[b:]
    s=s.replace('<div class="ajout ajout--sans-marge">'+sec+'</div>',sec)
    s=re.sub(r'<li class="ajout ajout--inline">Abonnement</li>|<li>Abonnement</li>','<li><a href="#abonnement">Abonnement</a></li>',s)
    assert '<li><a href="#abonnement">Abonnement</a></li>' in s
    # page publique : aucune société n'y est nommée
    s=une(s,'<span class="versions__detail">Acceptée par Maison Ferrand le 12/10/2027</span>','<span class="versions__detail">Remplace la version du 15/03/2027</span>')
    return s
B_CGU=['La partie « Abonnement » dit le forfait, chaque fonction et son prix, le plafond, les options, la place, l’année, les dates d’effet et la commission TTC (abonnements-formules.md l. 53).',
 'Pour un cabinet : PILIQI gratuit hors la commission, et ses seuls clients liés (abonnements-formules.md l. 53, cabinets.md l. 97).',
 'Page publique, lue hors connexion : les conditions se lisent et se téléchargent en PDF (comptes-et-equipe.md l. 22).']
def page_cgu():
    s=cgu_publique(avant(CGU))
    s=titre(s,'Conditions générales : la partie « Abonnement »','PILIQI · conditions générales d’utilisation, partie « Abonnement ».')
    ecrire(CGU,bande(s,B_CGU))
    s=cgu_publique(avant(CGU_PDF))
    a=s.index('<h3>L’abonnement</h3>'); b=s.index('<div class="pied">',a)
    s=s[:a]+'<h3>L’abonnement</h3>'+''.join(articles()[:4])+s[b:]
    s=titre(s,'Aperçu du PDF des conditions générales · PILIQI','PILIQI · aperçu du PDF des conditions générales du 03/12/2027.')
    s=bande(s,['« Télécharger (PDF) » montre la version du 03/12/2027 par-dessus la page (comptes-et-equipe.md l. 22).',
      'Le PDF dit dans « Abonnement » le même texte que la page : forfait, fonctions, plafond, commission et cabinet (abonnements-formules.md l. 53).'])
    # à 390, la fenêtre se capture au-dessus de la page : ses blocs, masqués par le voile, ne se redéroulent pas dessous
    s=style(s,'@media(max-width:640px){main.pub-centre--legal .legal__bloc{display:none}}')
    ecrire(CGU_PDF,s)

PHRASE_PRIX='Le prix du forfait passe à <span class="a-remplir">[prix]</span> HT par mois le <b>01/04/2028</b> ; vos fonctions ne changent pas.'
def ce_qui_change(s):
    rx=r'Le (?:plafond du forfait et des fonctions|prix de la formule Complète) passe à .*?jusque-là\.(?: <span class="p24-fictif">Prix fictif</span>)?'
    s=sub1(rx,PHRASE_PRIX+' Vous pouvez résilier sans frais jusque-là.',s)
    if '.a-remplir{' not in s: s=style(s,'.a-remplir{background:#fff3c4;color:#5c4400;padding:0 4px;border-radius:4px;font-weight:700}')
    return s
B_CHG=['Un nouveau prix s’annonce trois mois avant sa date ; jusque-là, la résiliation est sans frais (abonnements.md l. 82).',
 'La nouvelle version se montre à chaque connexion jusqu’à son acceptation ; d’ici là, la précédente s’applique (comptes-et-equipe.md l. 24).']
def pages_changent():
    s=ce_qui_change(avant(CHG))
    ecrire(CHG,bande(s,B_CHG))
    s=ce_qui_change(avant(CHG_PDF))
    a=s.index('<h3>Les versions</h3>')
    s=s[:a]+'<h3>L’abonnement</h3>'+''.join(articles())+s[a:]
    s=bande(s,['« Télécharger (PDF) » montre la version du 03/12/2027, avec la même partie « Abonnement » que la page des conditions (abonnements-formules.md l. 53).',
      'Chaque version s’enregistre avec son PDF, qui ne change plus (comptes-et-equipe.md l. 23).']+B_CHG[:1])
    ecrire(CHG_PDF,s)
    s=ce_qui_change(avant(CHG_ACC))
    s=bande(s,['« Version acceptée (PDF) » montre la version du 01/09/2027, telle que la société l’a acceptée (comptes-et-equipe.md l. 23).']+B_CHG)
    ecrire(CHG_ACC,s)

# ====================================================================== inscription : frise à cinq étapes
CSS_FRISE=('.parcours__liste{grid-template-columns:repeat(5,minmax(0,1fr))}.parcours__temps{grid-template-columns:minmax(0,3fr) minmax(0,2fr)}'
 '.parcours-court__barre{grid-template-columns:repeat(5,1fr)}.wci-gratuit{display:block;margin-top:6px;color:var(--tx);font-weight:600}')
B_F5='Cinq étapes : « Activité », « Entreprise », « Propriétaire », « Établissements », « Confirmation » ; aucune ne montre ce qui ne sert pas à un cabinet (cabinets.md l. 99).'
B_GRAT=['Le cabinet a PILIQI gratuit, hors la commission de ses paiements en ligne (cabinets.md l. 97).',
 'La commission se dit au même endroit que la gratuité, TTC, au prix lu à l’affichage (commission-paiement-en-ligne.md l. 28).']
B_MENU='Le type d’activité se choisit sans valeur par défaut (inscription-et-verification.md l. 64).'
B_CODE='Le code d’activité 69.20Y ou 69.20Z est exigé d’un cabinet (inscription-et-verification.md l. 67).'
FRISE={'A1-inscription-type':[B_F5]+B_GRAT+[B_MENU],
 'A1-inscription-type-choisi':[B_F5]+B_GRAT+[B_MENU],
 'A1-inscription-type-refus':['Sans type choisi, le formulaire refuse (inscription-et-verification.md l. 64).',B_F5]+B_GRAT,
 'A2-cabinet-code':[B_CODE,B_F5],
 'A2-inscription-cabinet':[B_CODE,B_F5],
 'A3-inscription-proprietaire':[B_F5,'La demande du lien porte l’acceptation des conditions, à lire avant (comptes-et-equipe.md l. 20).']}
def pages_frise():
    for n,b in FRISE.items():
        p=M2+n+'.html'; s=avant(p)
        s=une(s,'<li class="parcours__etape"><span class="parcours__rond">5</span><span class="parcours__nom">Votre vente</span></li>','')
        s=sub1(r'(?<=<span class="parcours__rond">)6(?=</span><span class="parcours__nom">Confirmation)','5',s)
        s,k=re.subn(r'Étape (\d) sur 6',r'Étape \1 sur 5',s); assert k==1,(p,k)
        s=une(s,'<span class="parcours-court__trait"></span></div>','</div>')
        if n.startswith('A1-'):
            s=une(s,'où il facture ses honoraires.</span>','où il facture ses honoraires.</span><span class="choix__detail wci-gratuit">PILIQI est gratuit pour un cabinet, hors une commission de 0,22 € TTC par paiement en ligne.</span>')
        s=style(bande(s,b),CSS_FRISE)
        ecrire(p,s)

# ====================================================================== WC10 : e-mail du départ
AVIS_CONF='Votre cabinet Cabinet Exemple quitte PILIQI le 31/12/2027 : votre lien avec lui prendra fin ce jour-là.'
def wc10():
    s=avant(M24+'EM24.11-email-le-prix-change.html')
    m=('<main class="main" id="main" style="padding:16px"><div class="p21-mail__enc">E-mail envoyé le 03/12/2027, à la confirmation du départ, au propriétaire</div>'
       '<article aria-label="E-mail" class="p21-mail"><div class="p21-mail__ent"><span>De : <b>PILIQI</b> &lt;ne-pas-repondre@piliqi.example&gt;</span>'
       '<span>À : <b>S. Haddad</b> &lt;s.haddad@mobile-express.example&gt;</span><span>Objet : <b>Votre cabinet quitte PILIQI le 31/12/2027</b></span></div>'
       '<div class="p21-mail__corps"><p>Bonjour S. Haddad,</p><p>'+AVIS_CONF+'</p></div>'
       '<div class="p21-mail__pied">Cet e-mail est envoyé par PILIQI au propriétaire de votre société ; il ne contient aucun lien de suivi.</div></article></main>')
    s=poser_main(s,m)
    s=titre(s,'E-mail : votre cabinet quitte PILIQI','PILIQI · e-mail au client d’un cabinet qui quitte PILIQI.')
    s=bande(s,['Dès la confirmation du départ, le propriétaire de chaque client lié est prévenu par e-mail et dans son « À faire » (cabinets-suite.md l. 52).',
      'Au jour d’effet, chaque lien finit et un second e-mail le dit (cabinets-suite.md l. 52).'])
    ecrire(M1+'WC10-email-depart-du-cabinet.html',s)

# ====================================================================== WC11 : quatre avis dans l'« À faire »
REF1=M1+'REF-1-menu-proprietaire-espace-de-la-societe.html'
def wc11():
    s=avant(M24+'N24.14-a-faire-cabinet-attend-votre-lien.html')
    r=avant(REF1)
    top=re.search(r'<header class="top".*?</header>',r,re.S)[0]
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',r,re.S)[0]
    b=[x for x in re.findall(r'<button\b[^>]*>(?:(?!</button>).)*</button>',nav,re.S) if '<span class="nl">Tableau de bord</span>' in x]; assert len(b)==1
    if 'aria-current="page"' not in b[0]:
        nav=une(nav,b[0],b[0].replace('class="ni"','class="ni on" aria-current="page"',1))
    s=sub1(r'<header class="top".*?</header>',top,s)
    s=sub1(r'<nav\b[^>]*id="side".*?</nav>',nav,s)
    deja=styles_de(s)
    plus=[x for x in styles_de(r) if x not in deja]
    s=une(s,'</head>',''.join(plus)+'</head>')
    m=main_de(s)
    carte=re.search(r'<section class="carte-afaire">.*?</section>',m,re.S)[0]
    ic=re.search(r'<span class="carte-afaire__icone[^"]*">.*?</span>',carte,re.S)[0]
    def c(quand,texte,classe,pill):
        return ('<p class="wci-quand">%s</p><section class="carte-afaire">%s<div class="carte-afaire__corps"><div class="carte-afaire__tete">'
                '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span></div>'
                '<p class="carte-afaire__texte"><b>Mon expert-comptable</b> · %s</p></div></section>')%(quand,ic,classe,pill,texte)
    liste=('<div class="liste-cartes">'
      +c('Le 03/12/2027, à la confirmation du départ',AVIS_CONF,'attention','Pour information')
      +c('Si le départ s’annule','Votre cabinet Cabinet Exemple ne quitte plus PILIQI : votre lien continue.','info','Pour information')
      +c('Le 31/12/2027, au jour d’effet','Votre cabinet Cabinet Exemple a quitté PILIQI : votre lien avec lui a pris fin le 31/12/2027. Vous gardez tout ce qu’il a fait pour vous dans PILIQI ; ce qu’il ne vous a pas encore remis se règle avec lui hors de PILIQI.','attention','Pour information')
      +c('À la naissance d’un lien, entre la confirmation et le jour d’effet',AVIS_CONF,'attention','Pour information')
      +'</div>')
    m=sub1(r'<div class="liste-cartes">.*?</section></div>',liste,m)
    m=une(m,'<h1>BOULANGERIE DES QUAIS</h1>','<h1>MOBILE EXPRESS</h1>')
    m=sub1(r'<span class="av av-soc" title="E\. Collin[^"]*">EC</span>','<span class="av av-soc" title="S. Haddad · Propriétaire · SAS Mobile Express">SH</span>',m)
    m=une(m,'<h2>Bonjour E. Collin</h2><p>Propriétaire de BOULANGERIE DES QUAIS</p>','<h2>Bonjour S. Haddad</h2><p>Propriétaire de MOBILE EXPRESS</p>')
    s=poser_main(s,m)
    s=style(s,'.wci-quand{margin:8px 0 -4px;padding:0 16px;font-size:13px;line-height:18px;font-weight:700;color:var(--tx2)}.wci-quand:first-child{margin-top:0}')
    s=titre(s,'À faire : le départ du cabinet','PILIQI · les avis du départ d’un cabinet dans l’« À faire » de son client.')
    s=bande(s,['Quatre moments distincts, montrés ensemble : confirmation, annulation, jour d’effet et lien né entre la confirmation et l’effet (cabinets-suite.md l. 52).',
      'Ces avis vont au propriétaire de chaque client lié, dans son « À faire » et par e-mail (cabinets-suite.md l. 52).',
      'Au jour d’effet, chaque lien finit avec les effets d’une fin décidée du côté du cabinet (cabinets-suite.md l. 52).'])
    ecrire(M1+'WC11-avis-du-depart-chez-le-client.html',s)

# ====================================================================== WC12 : la date du départ là où un lien naîtrait
CSS_12=('.wci-nom{margin:10px 0 -6px;font-size:13px;line-height:18px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--tx2)}'
 '.wci-extrait{display:grid;gap:14px}.pub-centre--parcours .pub-carte.wci-extrait{padding:22px 24px}'
 '.wci-extrait h2{margin:0;font-size:19px;line-height:26px;color:var(--tx)}.wci-extrait p{margin:0;font-size:14.5px;line-height:22px;color:var(--tx2)}'
 '.wci-extrait .alerte__texte p{color:inherit}.wci-gestes{display:flex;flex-wrap:wrap;gap:10px;justify-content:flex-end}'
 '.wci-gestes .bouton{height:auto;min-height:40px;white-space:normal}'
 '.wci-choix{display:flex;flex-wrap:wrap;gap:8px 20px;border:0;margin:0;padding:0}.wci-choix legend{font-size:14px;font-weight:600;color:var(--tx);margin-bottom:6px;padding:0}'
 '.wci-choix label{display:flex;gap:8px;align-items:center;font-size:14.5px;color:var(--tx);white-space:nowrap}.wci-choix input{width:auto;min-width:0;height:auto;flex:none;margin:0;padding:0}'
 '@media(max-width:640px){.pub-centre--parcours .pub-carte.wci-extrait{padding:18px 16px}.wci-gestes .bouton{flex:1 1 100%;justify-content:center}}')
def wc12():
    s=avant(M13+'N13.5-invitation-du-cabinet.html')
    ic=re.search(r'<svg.*?</svg>',re.search(r'<div class="p24-note">.*?</svg>',s,re.S)[0],re.S)[0]
    al=lambda t:'<div class="alerte alerte--attention" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'%(ic,t)
    AUTRE='Cabinet Exemple quitte PILIQI le 31/12/2027 : un lien avec lui prendrait fin ce jour-là.'
    ID='SIREN 009 900 119 · Lyon · inscrit à l’Ordre sous le n° 14-0042871'
    def bouton(t,k='secondaire'): return '<a class="bouton bouton--%s" href="#">%s</a>'%(k,t)
    def extrait(nom,h2,corps,texte,gestes):
        return ('<p class="wci-nom">%s</p><section class="pub-carte wci-extrait"><h2>%s</h2>%s%s<div class="wci-gestes">%s</div></section>')%(nom,h2,corps,al(texte),gestes)
    radio=lambda v:'<label><input type="radio" name="etab"/> Cabinet Exemple · %s</label>'%v
    blocs=[
      extrait('Page de l’invitation','Cabinet Exemple vous invite sur PILIQI','<p>Cabinet Exemple, votre cabinet d’expertise comptable, vous invite à inscrire SARL Boulangerie des Quais sur PILIQI.</p>',AUTRE,
        bouton('Refuser l’invitation')+bouton('Continuer','principal')),
      extrait('Page de rattachement','Cabinet Exemple vous demande de rattacher votre société','<p>'+ID+'</p>',AUTRE,
        bouton('Refuser')+bouton('Accepter en ajustant')+bouton('Accepter','principal')),
      extrait('Fenêtre d’ajout de « Votre comptable »','Ajouter « Votre comptable »','<p>SARL Boulangerie des Quais · 15,00 € HT par mois</p>',AUTRE,
        bouton('Annuler')+bouton('Ajouter « Votre comptable »','principal')),
      extrait('Fiche du cabinet choisi par la société','Cabinet Exemple','<p>'+ID+'</p>',AUTRE,
        bouton('Annuler')+bouton('Désigner ce cabinet','principal')),
      extrait('Fenêtre où le cabinet accepte une demande','Accepter la demande du Dr A. K.',
        '<p>Dr A. K., médecin · Lyon · SIREN 003 344 553 · reçue le 01/12/2027</p><fieldset class="wci-choix"><legend>Établissement de facturation</legend>'+radio('Lyon 2e')+radio('Lyon 7e')+'</fieldset>',
        'Votre cabinet quitte PILIQI le 31/12/2027 : ce lien prendrait fin ce jour-là.',bouton('Annuler')+bouton('Accepter','principal'))]
    m='<main class="pub-centre pub-centre--parcours" id="main">'+''.join(blocs)+'</main>'
    s=poser_main(s,m)
    s=titre(s,'La date du départ du cabinet','PILIQI · la date du départ d’un cabinet aux cinq endroits où un lien naîtrait.')
    s=bande(s,['Cinq extraits de cinq écrans, montrés ensemble : la date du départ se dit partout où un lien naîtrait avant qu’il prenne effet (cabinets-suite.md l. 52).',
      'La confirmation du départ ne ferme aucune invitation ni demande (cabinets-suite.md l. 52).',
      'La page de rattachement montre le cabinet : accepter, accepter en ajustant ou refuser (cabinets.md l. 53).'])
    s=style(s,CSS_12)
    ecrire(M1+'WC12-date-du-depart-la-ou-un-lien-naitrait.html',s)

# ====================================================================== WC13 : réactivation refusée
def wc13():
    s=avant(RES)
    s=poser_main(s,main_abonnement('parti'))
    ref=avant(M24+'N24.5-reactiver-refus-societe-revoquee.html')
    i,j=fenetre_de(ref); f=ref[i:j]
    f=une(f,'>SAS Atelier Morel</p>','>Cabinet Exemple</p>')
    f=une(f,'Une société révoquée ne se réactive pas.','Le départ de votre cabinet se termine encore : réessayez dans quelques minutes.')
    s=poser_fenetre(s,f)
    deja=styles_de(s); plus=[x for x in styles_de(ref) if x not in deja and '.alerte' in x and '.alerte' not in ''.join(deja)]
    s=une(s,'</head>',''.join(plus)+'</head>')
    # au jour d'effet, chaque lien a fini
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)[0]
    n2=nav.replace('<span class="ld on" title="Lié"></span>','<span class="ld" title="Lien terminé"></span>')
    s=une(s,nav,n2)
    s=titre(s,'Réactiver : départ en cours','PILIQI · réactivation d’un cabinet refusée, son départ se terminant encore.')
    s=bande(s,['La réactivation d’un cabinet est refusée tant que la tâche de son départ n’est pas finie (cabinets-suite.md l. 53).',
      'Après l’effet du départ, la société du cabinet est en lecture seule et ne retrouve aucun lien (cabinets-suite.md l. 53).'])
    s=style(s,CSS_CAB)
    ecrire(M1+'WC13-reactivation-refusee-depart-en-cours.html',s)

for f in (page_abonnement,page_factures,page_quitter,page_apres,page_cgu,pages_changent,pages_frise,wc10,wc11,wc12,wc13):
    f()
