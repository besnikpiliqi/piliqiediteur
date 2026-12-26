# Lot WCe : reconstruit les 25 pages depuis le commit 406e1970 (WC5 : copie depart-wc5.html).
# Usage : python3 -I faire.py  (relançable ; n'écrit que ce qui change)
import os, re, subprocess
SC='/tmp/claude-0/s/776445562285/scratchpad/'; MQ=SC+'maquette/'; EC=MQ+'maquette-et-cahier/en-cours/'; REF='406e1970'
ICI=SC+'etude-w20/travail/vague-c-dessin/WCe/'
M1='images-module-1d/'; M9='images-module-09/'; M13='images-module-13/'; M17='images-module-17/'; M18='images-module-18/'; M26='images-module-26b/'

def lire(p): return subprocess.run(['git','-C',MQ,'show',REF+':maquette-et-cahier/en-cours/'+p],capture_output=True,check=True).stdout.decode('utf8')
def ecrire(p,s):
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90])
    return s.replace(a,b)
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:90]); return s

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    assert 1<=len(lignes)<=5
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t,desc=None):
    s=sub1(r'<title>.*?</title>','<title>'+t+'</title>',s)
    if desc:
        s=sub1(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>','<meta content="'+desc+'" name="description"/>',s)
    return s
def style(s,css): return une(s,'</head>','<style id="wce">'+css+'</style></head>')
def fenetre(s,corps): # la fenêtre reste dans « app »
    return une(s,'</div></body>',corps+'</div></body>')
CROIX='<button type="button" class="bouton-fermer" aria-label="Fermer"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg></button>'
def voile(icone,t,sous,corps,pied,role='dialog'):
    return ('<div class="voile voile--centre"><section class="fenetre" role="%s" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>'
            '<p class="fenetre__sous-titre">%s</p></div>%s</div><div class="fenetre__corps" style="display:grid;gap:14px">%s</div>'
            '<div class="fenetre__pied">%s</div></section></div>')%(role,icone,t,sous,CROIX,corps,pied)
def ic(chemin,n=20): return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(n,n,chemin)

def onglets(noms,actif):
    return '<div class="bloc-onglets13"><div class="filtres">'+''.join('<button class="filtre%s">%s</button>'%(' filtre--actif' if x==actif else '',x) for x in noms)+'</div></div>'
BLOC=r'<div class="bloc-onglets13"><div class="filtres">.*?</div></div>'
BNC=['Synthèse','Fiche','Recettes et dépenses','Déclaration 2035','Contrôles','Mission','Échanges']
FINI=['Fiche','Contrôles','Mission','Échanges']
BANDEAU_FIN='Le lien avec SARL Café Rivoli (SIREN 009 663 345) a pris fin le 30/11/2027. Le dossier se lit ; rien d’autre de la société ne se lit plus.'
ROLE_SIG='<p class="roles-ici13"><span>Votre rôle dans ce dossier :</span><span class="role13 role13--sig">Signataire</span></p>'

# ------------------------------------------------------------ naissance d'un dossier
def naissance():
    p=M13+'N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien.html'; s=lire(p)
    s=une(s,'<p>Demande de lien acceptée : le dossier 0388','<p>Demande acceptée : le dossier 0388')
    s=une(s,'<p class="bandeau__titre">Ce dossier n’a pas encore d’équipe</p>','<p class="bandeau__titre">Composez l’équipe de ce dossier.</p>')
    s=une(s,'</header><div class="bandeau bandeau--danger">','</header>'+onglets(BNC,'Synthèse')+'<div class="bandeau bandeau--danger">')
    s=bande(s,['Le dossier du Dr A. K. naît avec le lien, sans équipe (equipe-du-cabinet.md l. 61).',
      'Aucun rôle ne se donne d’office : l’équipe proposée ne vaut qu’une fois validée par le propriétaire (equipe-du-cabinet.md l. 62).',
      'L’établissement de facturation est celui choisi à l’acceptation de la demande (equipe-du-cabinet.md l. 63).',
      'Dossier à la déclaration contrôlée : barre d’onglets des bénéfices non commerciaux (missions-du-cabinet.md l. 15).'])
    ecrire(p,s)

# ------------------------------------------------------------ 0719, né de l'invitation acceptée
def commun_0719(s,faites):
    s=une(s,'· invitation envoyée le 28/11/2027</p>','· lié depuis le 03/12/2027</p>')
    s=une(s,'<span class="chip warn">Invitation envoyée</span>','<span class="chip ok">Lié depuis le 03/12/2027</span>')
    s=une(s,'Mise en place · %d/6</span>'%faites,'Mise en place · %d/5</span>'%faites)
    if 'class="onbm"' in s and 'sur 6</b>' in s:
        s=une(s,'<b>%d sur 6</b>'%faites,'<b>%d sur 5</b>'%faites)
        if faites: s=une(s,'aria-valuenow="17"','aria-valuenow="20"'); s=une(s,'width:17%','width:20%')
    if '<b>Espace Piliqi du client</b>' in s:
        i=s.index('<li class=""><span class="obn">5</span>'); j=s.index('<li class=""><span class="obn">6</span>')
        assert 'Inviter le client' in s[i:j]
        s=s[:i]+s[j:].replace('<span class="obn">6</span>','<span class="obn">5</span>',1)
        s=sub1(r'(?<=</svg>) Après la liaison</span>',' En attente du partage par le client</span>',s)
    return s
B_0719='Le dossier 0719 est né de l’invitation acceptée, lié depuis le 03/12/2027 ; la mise en place n’a pas d’étape d’invitation (equipe-du-cabinet.md l. 61).'
CSS_BILAN=('@media (max-width:640px){.tw table.t thead{display:none}.tw table.t,.tw table.t tbody,.tw table.t tfoot{display:block;width:100%;min-width:0}'
 '.tw table.t tr{display:flex;flex-wrap:wrap;gap:2px 10px;padding:8px 0;border-top:1px solid var(--ln)}'
 '.tw table.t td{display:block;padding:0;border:0;white-space:normal}'
 '.tw table.t tbody td:nth-child(1){flex:0 0 52px;font-weight:600}.tw table.t tbody td:nth-child(2){flex:1 1 calc(100% - 62px)}'
 '.tw table.t tbody td:nth-child(3){flex:1 0 100%;padding-left:62px;color:var(--tx3)}'
 '.tw table.t tbody td:nth-child(4),.tw table.t tbody td:nth-child(5){flex:1 1 40%;text-align:right}'
 '.tw table.t tbody td:nth-child(4)::before,.tw table.t tfoot td:nth-child(2)::before{content:"Débit ";color:var(--tx3)}'
 '.tw table.t tbody td:nth-child(5)::before,.tw table.t tfoot td:nth-child(3)::before{content:"Crédit ";color:var(--tx3)}'
 '.tw table.t tfoot td:first-child{flex:1 0 100%}.tw table.t tfoot td:not(:first-child){flex:1 1 40%;text-align:right}}')
def teinte_0731(s): return une(s,'</head>','<style>.c-i{background:#475569}</style></head>')
def mise_en_place():
    p=M9+'F9.4-dossier-du-cabinet-date-de-l-obligation.html'; s=teinte_0731(commun_0719(lire(p),0))
    s=bande(s,[B_0719,'La lettre de mission ne se signe qu’une fois l’identification et le niveau de risque enregistrés (equipe-du-cabinet.md l. 30).',
      'La CA3 se télétransmet après l’accord du client (equipe-du-cabinet.md l. 31).'])
    ecrire(p,s)
    for suf,fait in (('',0),('-apres',1)):
        p=M9+'R9.4-bilan-d-ouverture-du-dossier%s.html'%suf; s=teinte_0731(commun_0719(lire(p),fait))
        s=bande(s,[B_0719,'Le premier exercice tenu dans PILIQI s’ouvre par un bilan d’ouverture égal au bilan de clôture précédent (comptabilite-cloture-banque-et-tresorerie.md l. 24).',
          'Validé, il donne l’écriture d’à-nouveaux au journal AN (comptabilite-cloture-banque-et-tresorerie.md l. 26).'])
        s=style(s,CSS_BILAN)
        ecrire(p,s)

B_VIG=['La vigilance du premier contact s’enregistre dans le dossier avec sa date réelle, l’enregistrement noté à part (equipe-du-cabinet.md l. 30).',
 'Le niveau de risque se choisit sans valeur précochée ; la vigilance qui en suit s’affiche sans choix (equipe-du-cabinet.md l. 30).',
 'Client lié : le signataire reprend l’identité légale d’un geste, avec source et date ; le bénéficiaire effectif se saisit (equipe-du-cabinet.md l. 50).',
 'La vigilance ne se lit que par le signataire, le responsable du dispositif et le propriétaire (equipe-du-cabinet.md l. 49).']
def vigilance():
    p=M9+'R9.4-identification-du-client-vigilance.html'; s=teinte_0731(commun_0719(lire(p),0))
    s=une(s,'<p class="champ__aide">Le client n’est pas encore lié au cabinet : l’identité se saisit.</p>',
      '<p class="champ__aide">Reprise du registre national des entreprises et du répertoire Sirene, lue le 03/12/2027.</p>'
      '<div><a class="bouton bouton--secondaire bouton--petit" href="#">Reprendre l’identité légale</a></div>')
    s=une(s,'<div class="champ"><span class="champ__libelle">Pièce d’identité du dirigeant</span>',
      '<div class="champ"><label class="champ__libelle" for="dri">Date réelle de l’identification</label>'
      '<input class="champ__saisie" id="dri" type="text" inputmode="numeric" value="22/11/2027">'
      '<p class="champ__aide">Premier contact, avant l’invitation. La date de l’enregistrement, 03/12/2027, est notée à part.</p></div>'
      '<div class="champ"><span class="champ__libelle">Pièce d’identité du dirigeant</span>')
    s=une(s,'<option>Faible</option><option selected>Moyen</option>','<option value="" selected disabled>Choisir un niveau</option><option>Faible</option><option>Moyen</option>')
    s=sub1(r'(?<=<span class="champ__libelle">Vigilance qui en suit</span>)<span><span class="pastille pastille--info"><span class="pastille__point"></span>Vigilance standard</span></span>',
      '<span class="muted">Elle suit le niveau choisi.</span>',s)
    s=bande(s,B_VIG); ecrire(p,s)
    p=M9+'R9.4-identification-du-client-vigilance-apres.html'; s=teinte_0731(commun_0719(lire(p),1))
    s=une(s,'<p>Dossier 0719 : niveau de risque « Moyen », vigilance standard, mission acceptée.</p>',
      '<p>Dossier 0719 : identification du 22/11/2027, enregistrée le 03/12/2027. Niveau de risque « Moyen », vigilance standard, mission acceptée.</p>')
    s=sub1(r'(?<=</svg>) Identification enregistrée : niveau de risque « Moyen », vigilance standard, mission acceptée\.',
      ' Identification du 22/11/2027, enregistrée le 03/12/2027 : niveau « Moyen », vigilance standard, mission acceptée.',s)
    s=bande(s,[B_VIG[0],'La lettre de mission ne se signe qu’une fois l’identification et le niveau de risque enregistrés (equipe-du-cabinet.md l. 30).',B_VIG[3]])
    ecrire(p,s)

# ------------------------------------------------------------ équipes des dossiers
def menu_sans_0719(s):
    n=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)[0]
    x=[b for b in re.findall(r'<button\b(?:(?!</button>).)*</button>',n,re.S) if re.search(r'class="nd"[^>]*>0719<',b)]
    assert len(x)==1,len(x); return une(s,n,une(n,x[0],''))
def sans_0719(s):
    s=menu_sans_0719(s)
    L=[x for x in re.findall(r'<tr class="[^"]*">(?:(?!</tr>).)*</tr>',s,re.S) if 'title="SARL Boulangerie des Quais">0719<' in x or '>0719</span>' in x]
    assert len(L)==1,len(L); s=une(s,L[0],'')
    s=une(s,'<small class="blk">Demande de lien reçue</small>','<small class="blk">Dossier lié</small>')
    s=une(s,'Équipes des dossiers<span class="filtre__nombre">9</span>','Équipes des dossiers<span class="filtre__nombre">8</span>')
    return s
def equipes():
    gest=['Le propriétaire seul compose l’équipe de chaque dossier, né d’un lien (equipe-du-cabinet.md l. 16).',
      'Huit dossiers : sept liés et un au lien terminé ; il n’y a pas d’autre état (equipe-du-cabinet.md l. 61).']
    for p,plus in ((M13+'N13.2-equipe-du-dossier-deja-un-signataire.html','Un seul signataire par dossier (equipe-du-cabinet.md l. 26).'),
                   (M13+'N13.2-equipe-du-dossier-qualite-perdue.html','Seul signe un membre dont la qualité est vérifiée et en cours (equipe-du-cabinet.md l. 26).'),
                   (M26+'F26.22-N13.2-equipe-du-dossier.html','Cinq rôles, un par personne, plus la paie et le juridique (equipe-du-cabinet.md l. 25).')):
        s=sans_0719(lire(p)); s=bande(s,gest+[plus]); ecrire(p,s)
    p=M26+'F26.22-R13.4-equipes-des-dossiers.html'; s=sans_0719(lire(p))
    s=une(s,'<span>Le client lit l’identité de votre cabinet et le signataire que nomme la lettre de mission. Il ne voit jamais votre équipe, vos rôles ni le temps passé.</span>',
            '<span>Le client ne lit jamais l’équipe du cabinet : il lit le signataire que nomment sa lettre de mission et son mandat.</span>')
    s=bande(s,gest+['Le client ne lit que le signataire que nomment sa lettre de mission et son mandat (isolation-cabinets.md l. 51).']); ecrire(p,s)

# ------------------------------------------------------------ foyer fiscal
PHRASE='Il suit le lien de ce dossier et passe en lecture seule à sa fin.'
FOYER=['N18.7-apercu-piece-foyer-fiscal-avis-declaration-ifu','N18.7-fenetre-noter-echeance-foyer-fiscal','N18.7-fenetre-noter-echeance-foyer-fiscal-apres',
 'N18.7-foyer-fiscal-deposer-une-piece','N18.7-foyer-fiscal-echeances-et-notes','N18.7-foyer-fiscal-fiche','N18.7-foyer-fiscal-pieces',
 'N18.7-notes-foyer-fiscal-cours-modification','N18.7-notes-foyer-fiscal-cours-modification-apres']
B_FOYER=['Le foyer fiscal de J. Masson est rattaché au dossier d’un client lié et en suit le lien (missions-du-cabinet.md l. 46).',
 'Il se lit par son équipe et par le propriétaire du cabinet, chaque consultation inscrite au journal d’audit (missions-du-cabinet.md l. 46).',
 'Il ne tient que des pièces, des notes et des échéances ; PILIQI n’y calcule aucun impôt (missions-du-cabinet.md l. 47).']
BOUTON_RATT='<div class="gestes13" style="margin-top:12px"><a class="bouton bouton--secondaire" href="#">Rattacher à un autre dossier</a></div>'
def foyer_page(q):
    s=lire(M18+q+'.html')
    s=une(s,'<div class="fiche13__lign">Dirigeant de Troc Multimédia · sans SIREN · dossier tenu à part des dossiers par SIREN</div>',
      '<div class="fiche13__ligne"><span>Dirigeant de Troc Multimédia · sans SIREN · rattaché au dossier 0655 Troc Multimédia</span></div>'
      '<div class="fiche13__ligne"><span>'+PHRASE+'</span></div>')
    if q.endswith('foyer-fiscal-fiche'):
        s=sub1(r'<p class="note17">Le foyer n’a pas de lettre de mission propre dans cette maquette.*?</p>',
          '<p class="note17">Sa lettre de mission et ses honoraires se tiennent hors de PILIQI ; un calcul ou une télétransmission demanderait une lettre de mission propre.</p>'+BOUTON_RATT,s)
    return s
def foyer():
    for q in FOYER:
        b=B_FOYER
        if q.endswith('foyer-fiscal-fiche'):
            b=B_FOYER+['Seul le propriétaire du cabinet le rattache à un autre dossier lié (missions-du-cabinet.md l. 46).']
        ecrire(M18+q+'.html',bande(foyer_page(q),b))
    # « Page introuvable. » : rien du foyer ne s'y écrit, la bande seule
    p=M18+'N18.7-foyer-fiscal-hors-equipe.html'
    ecrire(p,bande(lire(p),['Marc L., hors de l’équipe du foyer, n’en lit rien : ni son nom, ni le dossier auquel il est rattaché (missions-du-cabinet.md l. 46).',
      'Un dossier où un membre n’a aucun rôle reste « Page introuvable. » (equipe-du-cabinet.md l. 48).']))

def wc6():
    s=foyer_page('N18.7-foyer-fiscal-fiche')
    corps=('<p class="champ__aide">Seuls les dossiers liés dont le dirigeant est J. Masson se choisissent.</p>'
      '<fieldset class="champ wce-groupe"><legend class="champ__libelle">Dossier de rattachement</legend>'
      '<label class="case13"><input type="radio" name="ratt" checked="" disabled=""/><span><b>0655 · SARL Troc Multimédia</b><small>Rattachement actuel · J. Masson, gérant · lié</small></span></label></fieldset>'
      '<p class="fenetre__texte">Aucun autre dossier lié n’a J. Masson pour dirigeant.</p>'
      '<p class="fenetre__texte">Son équipe ne change pas.</p>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><button class="bouton bouton--principal" type="button" disabled="">Rattacher</button>'
    s=fenetre(s,voile(ic('M13.19 8.688a4.5 4.5 0 0 1 1.242 7.244l-4.5 4.5a4.5 4.5 0 0 1-6.364-6.364l1.757-1.757m13.35-.622 1.757-1.757a4.5 4.5 0 0 0-6.364-6.364l-4.5 4.5a4.5 4.5 0 0 0 1.242 7.244'),
      'Rattacher à un autre dossier','Foyer fiscal de J. Masson',corps,pied))
    s=style(s,'.wce-groupe{border:0;padding:0;margin:0;min-width:0}.wce-groupe legend{padding:0;margin-bottom:6px}')
    s=titre(s,'Rattacher à un autre dossier · foyer fiscal de J. Masson','PILIQI · fenêtre du changement du dossier de rattachement d’un foyer fiscal.')
    s=bande(s,['Seul le propriétaire du cabinet rattache le foyer à un autre dossier lié (missions-du-cabinet.md l. 46).',
      'Seuls les dossiers liés dont le dirigeant est celui du foyer se choisissent (missions-du-cabinet.md l. 46).',
      'L’équipe du foyer ne change pas : le rattachement ne l’élargit pas (missions-du-cabinet.md l. 46).'])
    ecrire(M1+'WC6-foyer-fiscal-changer-le-dossier-de-rattachement.html',s)

# ------------------------------------------------------------ lien terminé
GRIS='<p class="petit13" style="margin-top:8px">Ce dossier est au lien terminé.</p>'
def gris(*noms):
    return '<div class="gestes13" style="margin-top:12px">'+''.join('<button class="bouton bouton--secondaire" type="button" disabled="">%s</button>'%n for n in noms)+'</div>'+GRIS
def carte(t,corps): return '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s</h2></div>%s</section>'%(t,corps)
def lien_termine():
    p=M18+'R18.1-onglets-lien-termine-paie-0731-claire-d.html'; s=lire(p)
    i=s.index('<main'); j=s.index('</main>'); m=s[i:j]
    tete=m[:m.index('<div class="bloc-onglets13">')]
    icone=re.search(r'<div class="bandeau bandeau--gris">(<svg.*?</svg>)',m,re.S)[1]
    doc=ic('M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z')
    def livrable(nom,detail):
        return ('<li><span class="liste13__icone">%s</span><span class="liste13__texte"><span><b>%s</b></span><small>%s</small></span>'
                '<span class="liste13__gestes"><a class="bouton bouton--secondaire" href="#">Télécharger</a></span></li>')%(doc,nom,detail)
    n=(tete+onglets(FINI,'Contrôles')
      +'<div class="bandeau bandeau--gris">'+icone+'<div class="bandeau__corps"><p class="bandeau__titre">'+BANDEAU_FIN+'</p></div></div>'
      +ROLE_SIG+'<div class="pile-cartes13">'
      +carte('Fin de la relation avec le client','<p class="petit13">La date de fin de la relation n’est pas notée. La vigilance du dossier se garde cinq ans après cette date.</p>'
             '<div class="gestes13" style="margin-top:12px"><a class="bouton bouton--principal" href="#">Noter la fin de la relation</a></div>')
      +carte('Révision de l’exercice 2027','<div class="ligne17"><span>Dernier mois figé</span><span class="ligne17__droite">Octobre 2027</span></div>'
             '<div class="ligne17"><span>Visa de la révision</span><span class="ligne17__droite">Aucun</span></div>'+gris('Viser la révision'))
      +carte('Livrables remis','<ul class="liste13">'+livrable('Comptes annuels 2026','Remis le 05/03/2027 par Paul R., Cabinet Exemple')
             +livrable('Attestation de présentation 2026','Remise le 05/03/2027 par Claire D., Cabinet Exemple')+'</ul>'+gris('Composer la plaquette','Remettre au client'))
      +'</div></div>')
    s=s[:i]+n+s[j:]
    css=[x for x in re.findall(r'<style\b[^>]*>.*?</style>',lire(M18+'N18.7-foyer-fiscal-fiche.html'),re.S) if x.startswith('<style id="module-18"') and x not in s]
    if '.ligne17{' not in s: s=une(s,'</head>',''.join(css)+'</head>')
    assert '.ligne17{' in s
    s=titre(s,'Dossier au lien terminé · 0731 · PILIQI','PILIQI · dossier 0731 au lien terminé.')
    s=bande(s,['Au lien terminé, le dossier se lit : révision, livrables remis, échanges du lien et téléchargements, jamais plus rien d’autre de la société (equipe-du-cabinet.md l. 72).',
      'Le dossier se lit sous quatre onglets : « Fiche », « Contrôles », « Mission » et « Échanges » (equipe-du-cabinet.md l. 72) (décision de Claude, option recommandée).',
      'Les gestes de révision et de remise sont refusés ; la note de la fin de la relation reste permise (equipe-du-cabinet.md l. 72).',
      'La vigilance se garde cinq ans après la fin de la relation notée (equipe-du-cabinet.md l. 76).'])
    ecrire(p,s)
    p=M26+'F26.22-R15.1-echanges-lien-termine.html'; s=lire(p)
    s=sub1(BLOC,onglets(FINI,'Échanges'),s)
    s=sub1(r'<p class="roles-ici13">.*?</p>',ROLE_SIG,s)
    s=une(s,'<p class="bandeau__titre">Lien terminé le 30/11/2027</p><p class="bandeau__texte">Les échanges restent lisibles par l’équipe du dossier ; rien ne part plus au client.</p>',
      '<p class="bandeau__titre">'+BANDEAU_FIN+'</p><p class="bandeau__texte">Les échanges de ce lien restent lisibles par l’équipe du dossier ; rien ne part plus au client.</p>')
    s=bande(s,['L’équipe d’un dossier au lien terminé lit encore les échanges de son lien, en lecture seule (equipe-du-cabinet.md l. 75).',
      'Aucune question, demande ni dépôt ne part après la fin du lien (equipe-du-cabinet.md l. 72).',
      'Les mêmes quatre onglets que tout dossier au lien terminé (equipe-du-cabinet.md l. 72) (décision de Claude, option recommandée).'])
    ecrire(p,s)

# ------------------------------------------------------------ refus d'un onglet
def refus_onglet():
    p=M18+'R18.1-onglets-role-sans-acces-paie-0633-ines-b.html'; s=lire(p)
    for x in ('<button class="filtre">Stock et occasions</button>','<button class="filtre filtre--actif">Paie et DSN</button>','<button class="filtre">Juridique</button>'):
        s=une(s,x,'')
    # Inès B. est collaboratrice comptable du 0731, au lien terminé : il reste dans « Mes dossiers »
    bloc=re.search(r'<button class="ni">(?:(?!</button>).)*?>0731</span>.*?</button>',lire(M18+'N18.7-foyer-fiscal-pieces.html'),re.S)[0]
    assert '>0731<' not in s and '.c-i{background:#475569}' in s
    avant=re.search(r'<button class="ni">(?:(?!</button>).)*?>0702</span>.*?</button>',s,re.S)[0]
    s=une(s,avant,avant+bloc)
    s=bande(s,['Page de refus gardée en exemple : Inès B., collaboratrice comptable, n’a ni « Paie et DSN » ni « Juridique » (missions-du-cabinet.md l. 15).',
      'L’adresse d’un onglet tapée à la main ouvre seulement « Cette page n’est pas ouverte à votre compte. », sans rien lire du client (missions-du-cabinet.md l. 15).'])
    ecrire(p,s)

# ------------------------------------------------------------ WC5 : refus de la mission
def wc5():
    s=open(ICI+'depart-wc5.html',encoding='utf8').read()
    src=lire(M17+'N17.3-livrables-remis-et-remplaces.html')
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',src,re.S)[0]
    assert 'Invitations et demandes' in nav and '>0719<' not in nav
    s=sub1(r'<nav\b[^>]*id="side".*?</nav>',nav,s)
    who=re.search(r'<button class="who".*?</button>',src,re.S)[0]; assert 'Claire D.' in who
    s=sub1(r'<button class="who".*?</button>',who,s)
    s=une(s,'<button class="filtre">Contrôles</button>','<button class="filtre">Contrôles</button><button class="filtre">Paie et DSN</button><button class="filtre">Juridique</button>')
    s=sub1(r'<p class="roles-ici13">.*?</p>','<p class="roles-ici13"><span>Votre rôle dans ce dossier :</span><span class="role13 role13--sig">Signataire</span><span>arrête les comptes et clôture l’exercice</span></p>',s)
    s=une(s,'<span class="chip s">Juridique : non partagé</span></div></section>',
      '<span class="chip s">Juridique : non partagé</span></div><div class="gestes13"><a class="bouton bouton--secondaire" href="#">Mettre fin au lien</a>'
      '<a class="bouton bouton--secondaire" href="#">Refuser la mission</a></div></section>')
    corps=('<div class="champ"><label class="champ__libelle" for="rf-date">Date du refus</label><input class="champ__saisie" id="rf-date" type="text" inputmode="numeric" value="03/12/2027"/></div>'
      '<div class="champ"><label class="champ__libelle" for="rf-motif">Motif</label><textarea class="champ__saisie" id="rf-motif" rows="3"></textarea><p class="champ__aide">Gardé au cabinet.</p></div>'
      '<div class="champ"><label class="champ__libelle" for="rf-code">Code de double authentification</label><input class="champ__saisie" id="rf-code" type="text" inputmode="numeric" autocomplete="one-time-code" placeholder="6 chiffres"/></div>'
      '<p class="fenetre__texte">Le lien prend fin aujourd’hui. La vigilance se garde cinq ans à compter de cette date. Votre client ne lit jamais le motif.</p>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Refuser la mission</a>'
    s=fenetre(s,voile(ic('M18.364 18.364A9 9 0 0 0 5.636 5.636m12.728 12.728A9 9 0 0 1 5.636 5.636m12.728 12.728L5.636 5.636'),
      'Refuser la mission','SAS Atelier Morel · dossier 0427',corps,pied,'alertdialog'))
    s=titre(s,'Refuser la mission · dossier 0427','PILIQI · fenêtre de la note du refus de la mission, sur la fiche d’un dossier lié.')
    s=bande(s,['Le refus se note par le propriétaire du cabinet ou le signataire du dossier ; il met fin au lien (cabinets-suite.md l. 37).',
      'La société n’en lit que la fin du lien, jamais le motif (cabinets-suite.md l. 37).',
      'Les cinq ans de la vigilance partent de la date du refus (equipe-du-cabinet.md l. 76).'])
    ecrire(M1+'WC5-noter-le-refus-de-la-mission.html',s)

for f in (naissance,mise_en_place,vigilance,equipes,foyer,lien_termine,refus_onglet,wc5,wc6):
    f()
