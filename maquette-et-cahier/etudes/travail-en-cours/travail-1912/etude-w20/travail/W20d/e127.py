import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
ref=main_de(nettoyer(lire('images-module-11/N11.15-a-faire-passage-au-reel-formule.html')))
i=ref.index('<section class="fi-sec pg-sec-ic">'); j=ref.index('<div class="liste-cartes">',i)
ENTETE_FAIRE=ref[i:j]
def accueil(nom_ei,av,nom,role_societe,courte):
    bienv=('<section class="fi-sec nohd"><div class="sb"><div class="pg-bienvenue"><span class="av av-soc" title="%s · Propriétaire · EI %s">%s</span><div class="t"><h2>Bonjour %s</h2><p>Propriétaire de %s</p></div></div></div></section>'
           %(nom,courte,av,nom,nom_ei))
    faire=ENTETE_FAIRE+'<div class="sb"><p class="phrase-grise">Rien à faire pour le moment.</p></div></section>'
    return '<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>%s</h1></div></header><div class="fi-stack">%s%s</div></main>'%(nom_ei,bienv,faire)

def fabrique(depart,P,titre_page,nom_ei,av,nom,courte,eid,cpt,regime):
    a=verifier_marque(nettoyer(lire(depart)))
    a=titre(a,titre_page)
    a=nav_on(a,'Tableau de bord')
    a=remplacer_main(a,accueil(nom_ei,av,nom,'',courte))
    a=bande(a,[
     li_nouveau('Tableau de bord · %s'%courte,'la page « Tableau de bord » de %s, propriétaire de l’entreprise individuelle %s : « Bonjour %s », le rôle de la personne, puis son « À faire » (rien en attente)'%(nom,courte,nom),'tableau-de-bord.md l. 15'),
     li_ajout('« À faire » : ce que la personne peut faire elle-même, avec le bouton du geste ; ici rien n’attend, la phrase « Rien à faire pour le moment. » le dit (tableau-de-bord.md l. 16).'),
     li_ajout('%s'%regime),
     li_ajout('page dessinée au plus simple : sans l’« À surveiller », ni chiffre clé, ni graphique, que la règle prévoit dans l’établissement et que cette entreprise, sans nom d’établissement ni vente à la caisse dessinée, ne montre pas ici (tableau-de-bord.md l. 17).'),
    ])
    ecrire(DOS,P,a)
    return a

P1='N11.16-page-tableau-bord-menu-entrepreneur-individuel-b'
fabrique('images-module-11/N11.16-livre-journal-des-recettes-et-des-depenses.html',P1,'Tableau de bord · EI au BNC','STUDIO MARCHAL','AM','A. Marchal','Studio Marchal','E127','',
 'le menu garde toutes les entrées de la comptabilité tenue dans PILIQI (Complète, BNC à la déclaration contrôlée depuis le 01/01/2027) ; « Tableau de bord » est l’entrée allumée (comptabilite.md l. 98).')
enreg('E127',DOS,P1,'Tableau de bord · EI au BNC','AM A. Marchal Propriétaire · EI Studio Marchal','menu','La page « Tableau de bord » de A. Marchal, propriétaire de STUDIO MARCHAL : « Bonjour A. Marchal » et un « À faire » vide.','tableau-de-bord.md l. 15 ; tableau-de-bord.md l. 16 ; comptabilite.md l. 98')
P2='N11.11-page-tableau-bord-societe-entrepreneur-individue'
fabrique('images-module-11/N11.11-entrepreneur-individuel.html',P2,'Tableau de bord · entrepreneur individuel','ATELIER COLIN','PC','P. Colin','Atelier Colin','E193','',
 'le menu de P. Colin est celui de la page de départ ; « Tableau de bord » est l’entrée allumée, « Clôture de l’exercice » est éteinte (tableau-de-bord.md l. 16).')
enreg('E193',DOS,P2,'Tableau de bord · entrepreneur individuel','PC P. Colin Propriétaire · EI Atelier Colin','menu','La page « Tableau de bord » de P. Colin, propriétaire de ATELIER COLIN : « Bonjour P. Colin » et un « À faire » vide.','tableau-de-bord.md l. 15 ; tableau-de-bord.md l. 16')
enregistrer_liens(); enregistrer_crees()
