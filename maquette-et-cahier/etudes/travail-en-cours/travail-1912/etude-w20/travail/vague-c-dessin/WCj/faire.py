# Lot WCj : reconstruit les 28 pages depuis le commit 406e1970. Relançable.
import re, subprocess
SC='/tmp/claude-0/s/776445562285/scratchpad/'; MQ=SC+'maquette/'; EC=MQ+'maquette-et-cahier/en-cours/'; REF='406e1970'
M2='images-module-2d/'
def lire(p): return subprocess.run(['git','-C',MQ,'show',REF+':maquette-et-cahier/en-cours/'+p],capture_output=True,check=True).stdout.decode('utf8')
def ecrire(p,s):                                   # n'écrit que si la page change : ses images restent à jour
    if open(EC+p,encoding='utf8').read()!=s: open(EC+p,'w',encoding='utf8').write(s)
def une(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90])
    return s.replace(a,b)

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    assert '<aside class="annotation"' not in s and 1<=len(lignes)<=5
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def icone(d):
    return '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%d

# ---------------------------------------------------------------- menu
NAV=re.compile(r'<nav\b[^>]*id="side".*?</nav>',re.S)
DOSSIER=re.compile(r'<button class="ni"><span aria-hidden="true" class="dsq c-[a-z]"></span>.*?</button>',re.S)
def dans_le_menu(s,f):
    m=NAV.search(s); return s[:m.start()]+f(m[0])+s[m.end():]
def sans_dossier(s):
    def f(n):
        n,k=re.subn(r'<div class="ng">(?:Dossiers|Mes dossiers)</div>','',n); assert k==1
        n,k=DOSSIER.subn('',n); assert k==8,k
        return n
    return dans_le_menu(s,f)
def liens_termines(s):
    def f(n):
        a='<span class="ld on" title="Lié"></span>'; assert n.count(a)==7,n.count(a)
        return n.replace(a,'<span class="ld" title="Lien terminé"></span>')
    return dans_le_menu(s,f)

# ---------------------------------------------------------------- lignes de bande
AVANT='Avant sa première vérification, le cabinet n’a ni dossier ni client lié : le menu ne liste aucun dossier (cabinets.md l. 31).'
CONDITIONS='Le cabinet invite et lie ses clients une fois validé, contrôlé 69.20Y ou 69.20Z, vérifié à l’Ordre et actif (cabinets.md l. 31).'
LECTURE='Tout membre du cabinet lit la page ; ses gestes sont au propriétaire seul (inscription-et-verification.md l. 41).'
ORDRE='Le propriétaire déclare son inscription à l’Ordre, que l’éditeur vérifie ; l’écran dit la voie réelle (cabinets.md l. 22).'
REVERIF='Chaque année, l’éditeur revérifie l’inscription et PILIQI relit le code d’activité (cabinets.md l. 23).'
CODE30='Le code du courrier est à usage unique et vaut 30 jours (inscription-et-verification.md l. 29).'
FACTURE='Les gestes sur une facture déjà émise restent permis (cabinets-suite.md l. 23).'

# ---------------------------------------------------------------- sortes de pages
def page_verifiee(p,lignes):                       # cabinet vérifié : menu entier, rien d'autre
    ecrire(p,bande(lire(p),lignes))
def page_avant_verification(p,lignes):             # menu sans aucun dossier
    ecrire(p,bande(sans_dossier(lire(p)),[AVANT]+lignes))
def facture_emise(s):                              # seconde ligne sous « En attendant »
    m=re.search(r'<p class="verif-ligne">(<svg\b.*?</svg>)<span>En attendant, préparez votre équipe, vos méthodes et vos modèles\.</span></p>',s,re.S)
    assert m
    return s[:m.end()]+'<p class="verif-ligne">'+m[1]+'<span>Une facture déjà émise garde son avoir, son paiement noté et sa relance.</span></p>'+s[m.end():]
def page_siren_corrige(p):
    ecrire(p,bande(facture_emise(lire(p)),[
        'SIREN corrigé par l’éditeur : code d’activité et inscription à l’Ordre sont à refaire ; d’ici là, les liens restent, sans aucun accès (cabinets.md l. 33).',
        FACTURE]))
def page_radiee(p):
    ecrire(p,bande(facture_emise(liens_termines(lire(p))),[
        'Radiation de l’Ordre constatée par l’éditeur : tous les liens prennent fin, et le menu montre les dossiers au lien terminé (cabinets.md l. 34).',
        FACTURE]))
def page_revoque(p):
    s=lire(p); assert 'Vos liens ont pris fin.' in s
    ecrire(p,bande(liens_termines(s),[
        'Cabinet révoqué : tous ses liens ont pris fin, et le menu montre les dossiers au lien terminé (cabinets.md l. 34).',
        CONDITIONS]))
def page_suspendu(p):
    s=lire(p); assert 'Vos liens restent, sans aucun accès.' in s
    ecrire(p,bande(s,[
        'La suspension suspend seulement l’accès : les liens restent (cabinets.md l. 34).',
        'Tant qu’il est suspendu, aucun client n’accepte son invitation ni sa demande de lien, qu’il peut seulement refuser (cabinets.md l. 32).']))

def page_parti(p):
    s=liens_termines(lire(p))
    s,n=re.subn(r'<title>.*?</title>','<title>Vérification du cabinet · parti</title>',s,count=1,flags=re.S); assert n==1
    s=une(s,'Résilié le 02/12/2027</span></div></header>','Résiliée · conservation légale</span></div></header>')
    s=une(s,'<p class="bandeau__titre">Votre cabinet est résilié</p><p class="bandeau__texte">Vos liens restent, sans aucun accès.</p>',
            '<p class="bandeau__titre">Votre cabinet a quitté PILIQI le 02/12/2027.</p><p class="bandeau__texte">Vos liens ont pris fin.</p>')
    s=une(s,'<span class="pastille__point"></span>Résilié</span><span class="verif-etape__nom">Cabinet actif</span>',
            '<span class="pastille__point"></span>Parti</span><span class="verif-etape__nom">Cabinet actif</span>')
    BAS='M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3'
    TOUR='M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99'
    BOITE='m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z'
    COCHE='m4.5 12.75 6 6 9-13.5'
    def tete(d,t): return '<div class="carte__tete"><h2 class="carte__titre">'+icone(d)+t+'</h2></div>'
    def choix(nom,detail,coche=False):
        return ('<label class="choix"><input type="radio" name="apres-depart"%s><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">%s</span><span class="choix__detail">%s</span></span></label>'
                %(' checked' if coche else '',nom,detail))
    cartes=('<div class="cartes-deux">'
        '<section class="carte">'+tete(BAS,'Export complet')+
        '<ul class="verif-lignes"><li>'+icone(COCHE)+'<span>Il porte la vigilance de chaque dossier, avec ses dates : gardez-la vous-même cinq ans après la fin de la relation.</span></li></ul>'
        '<div class="verif-actions"><a class="bouton bouton--principal" href="#">'+icone(BAS)+'Télécharger l’export complet</a></div></section>'
        '<section class="carte">'+tete(TOUR,'Réactiver votre cabinet')+
        '<ul class="verif-lignes"><li>'+icone(TOUR)+'<span>Un cabinet réactivé ne retrouve aucun lien.</span></li></ul>'
        '<div class="verif-actions"><a class="bouton bouton--secondaire" href="#">'+icone(TOUR)+'Réactiver</a></div></section>'
        '</div>'
        '<section class="carte">'+tete(BOITE,'Après votre départ')+
        '<fieldset class="choix-groupe"><legend class="choix-groupe__legende">Choisissez ce que devient votre cabinet dans PILIQI.</legend>'+
        choix('Garder jusqu’aux délais légaux','Choix par défaut : chaque donnée reste jusqu’au terme que la loi lui donne.',True)+
        choix('Effacer maintenant','Votre instruction écrite, avec la double authentification et le nom du cabinet retapé : les données de votre activité s’effacent aussitôt ; il ne reste que la ligne du cabinet et de ses établissements (SIREN, SIRET, codes, dates d’inscription, de résiliation et d’effacement), les pièces propres de PILIQI et les preuves de la vérification. La vigilance de chaque dossier reste à garder par vous-même cinq ans après la fin de la relation.')+
        '</fieldset><div class="verif-actions"><a class="bouton bouton--secondaire" href="#">'+icone(COCHE)+'Enregistrer mon choix</a></div></section>')
    a='<section class="carte"><div class="carte__tete verif-tete-carte">'
    s=une(s,a,cartes+a)
    ecrire(p,bande(s,[
        'Cabinet parti par « Quitter PILIQI » : ses liens ont pris fin, sa société est en lecture seule (cabinets-suite.md l. 53).',
        'L’export complet porte la vigilance de chaque dossier, que le cabinet garde lui-même cinq ans (cabinets-suite.md l. 51).',
        'Le propriétaire choisit « Effacer maintenant » ou « Garder jusqu’aux délais légaux », le choix par défaut (donnees-personnelles.md l. 49).',
        'Réactivé, le cabinet ne retrouve aucun lien (cabinets-suite.md l. 53).']))

def pages_membre(noms,lignes,verifie):             # la page et ses deux variantes, le même HTML
    s=lire(noms[0])
    assert all(lire(q)==s for q in noms[1:])
    if not verifie: s=sans_dossier(s)
    s=bande(s,lignes)
    for q in noms: ecrire(q,s)

# ---------------------------------------------------------------- les pages
page_verifiee(M2+'VC1-verification-cabinet-v2.html',[CONDITIONS,ORDRE,LECTURE])
page_verifiee(M2+'VC2-bulle-inscription.html',[
    'La bulle « i » de l’inscription à l’Ordre est ouverte : déclaration du propriétaire, vérification par l’éditeur (cabinets.md l. 22).',
    CONDITIONS,REVERIF])
page_verifiee(M2+'VC2-verification-cabinet-69-20Y-attestation.html',[
    'Code 69.20Y ; l’inscription est vérifiée sur l’attestation du conseil régional, la voie réelle écrite (cabinets.md l. 22).',
    CONDITIONS])
page_verifiee(M2+'VC2-verification-cabinet-verifiee.html',[CONDITIONS,REVERIF,LECTURE])

page_avant_verification(M2+'VC3-code-expire-bientot.html',[
    'Sans code au bout de 30 jours, l’inscription est close et le SIREN libéré (inscription-et-verification.md l. 48).',
    'Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier (inscription-et-verification.md l. 33).'])
page_avant_verification(M2+'VC3-courrier-attente.html',[
    'La lettre recommandée part au représentant légal, à l’adresse officielle du siège, remise contre signature (inscription-et-verification.md l. 25).',
    CODE30])
page_avant_verification(M2+'VC3-courrier-epuise.html',[
    'Le seul nouveau courrier est parti ; l’éditeur traite ensuite le cas sur pièces (inscription-et-verification.md l. 33).',
    CODE30])
page_avant_verification(M2+'VC3-depot-de-pieces.html',[
    'Fenêtre du dépôt : extrait Kbis ou du registre national des entreprises et pièce d’identité du représentant légal, chiffrés (inscription-et-verification.md l. 33).',
    'Les pièces ne valident jamais le cabinet : après leur examen, l’éditeur fait partir un courrier ou refuse (inscription-et-verification.md l. 33).'])
page_avant_verification(M2+'VC3-nouveau-courrier.html',[
    'Fenêtre de confirmation : un seul nouveau courrier, avec un nouveau code, le premier ne valant plus (inscription-et-verification.md l. 33).',
    'Il part au représentant légal, à l’adresse officielle du siège (inscription-et-verification.md l. 25).'])
page_avant_verification(M2+'VC3-piece-deposee.html',[
    'Les pièces s’effacent dès la décision de l’éditeur, au plus tard 30 jours après leur dépôt (inscription-et-verification.md l. 33).',
    'La file de l’éditeur rappelle chaque dépôt au 20ᵉ jour (inscription-et-verification.md l. 34).'])

page_avant_verification(M2+'VC4-attestation.html',[
    'Fenêtre du dépôt de l’attestation du conseil régional, que l’éditeur contrôle sans correspondance certaine dans l’annuaire (cabinets.md l. 22).',
    LECTURE])
page_avant_verification(M2+'VC4-declarer.html',[
    'Fenêtre de la déclaration : n° d’inscription, conseil régional et attestation facultative, gestes du propriétaire seul (cabinets.md l. 22).'])
page_avant_verification(M2+'VC4-modifier.html',[
    'La déclaration en attente de l’éditeur se modifie, par le propriétaire seul (cabinets.md l. 22).'])
page_avant_verification(M2+'VC4-ordre-a-declarer.html',[ORDRE,LECTURE])
page_avant_verification(M2+'VC4-ordre-en-attente.html',[
    'Déclaration en attente : l’éditeur cherche le cabinet dans l’annuaire officiel de l’Ordre (cabinets.md l. 22).'])
page_avant_verification(M2+'VC4-ordre-introuvable.html',[
    'Sans correspondance certaine, la décision de l’éditeur s’affiche ; la déclaration se corrige ou l’attestation se dépose (cabinets.md l. 22).'])
page_avant_verification(M2+'VC5-code-en-attente.html',[
    'Un code d’activité absent ou d’une autre nomenclature est contrôlé par l’éditeur, avant tout courrier (cabinets.md l. 20).'])

page_siren_corrige(M2+'VC4-ordre-a-reverifier.html')
page_radiee(M2+'VC4-ordre-radiee.html')
page_parti(M2+'VC6-cabinet-resilie.html')
page_revoque(M2+'VC6-cabinet-revoque.html')
page_suspendu(M2+'VC6-cabinet-suspendu.html')

def trois(n): return ['images-module-1d/images-module-2d-'+n+'.html','images-module-1c/images-module-2d-'+n+'.html',M2+n+'.html']
pages_membre(trois('VC7-membre-a-declarer'),[
    'Un membre lit la vérification sans aucun geste, réservé au propriétaire (inscription-et-verification.md l. 41).',
    AVANT,
    'Menu d’un membre, sans les pages de gestion du propriétaire (ecrans.md l. 100).'],False)
pages_membre(trois('VC7-membre-verifiee'),[
    'Un membre lit la vérification sans aucun geste, réservé au propriétaire (inscription-et-verification.md l. 41).',
    CONDITIONS,
    'Menu d’un membre, sans les pages de gestion du propriétaire (ecrans.md l. 100).'],True)
print('fait')
