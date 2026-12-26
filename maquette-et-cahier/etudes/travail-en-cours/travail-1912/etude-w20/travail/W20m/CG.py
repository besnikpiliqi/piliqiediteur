import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
RC='comptes-et-equipe.md l. 22 et l. 23'
MOD=lire('images-module-08/N8.8-apercu-pdf-contrat-location.html')
def papier(version,droite,avec_versions):
    t=('<article class="w20-papier" aria-label="Conditions générales d’utilisation, version du %s">'
     '<div class="ent"><div><b>PILIQI</b>Conditions générales d’utilisation</div><div style="text-align:right"><b>Version du %s</b>%s</div></div>'
     '<h2>Conditions générales d’utilisation</h2>'
     '<h3>Les étapes du contrat</h3><ol>'
     '<li>vous choisissez le type d’activité de la société, saisissez son SIREN, votre adresse e-mail et votre mot de passe, et acceptez ces conditions ;</li>'
     '<li>un lien, valable 24 heures, arrive à votre adresse ;</li>'
     '<li>sur la page de ce lien, vous choisissez vos établissements, puis revoyez chaque donnée sur un récapitulatif où vous pouvez la corriger ;</li>'
     '<li>vous confirmez : la société est créée, un e-mail en accuse réception, et un courrier recommandé part à son représentant légal, à l’adresse officielle du siège ;</li>'
     '<li>la saisie du code de ce courrier, valable 30 jours, valide la société.</li></ol>'
     '<p>Avant la création de la société, le récapitulatif vous permet de revoir et de corriger chaque donnée. Le contrat est conclu en français. PILIQI garde la version de ces conditions que votre société a acceptée, avec la date, l’heure et la personne qui l’a acceptée ; l’espace de votre société la montre et permet de la télécharger.</p>'
     '<p>Avant la validation par le code du courrier, aucune opération commerciale réelle n’est possible : ni ticket, ni facture, ni avoir, ni paiement, ni devis numéroté, ni PDF d’un document, ni e-mail à un client, ni transmission. Votre société se configure.</p>'
     '<h3>Les comptes de l’équipe</h3>'
     '<p>Chaque personne a son propre compte et garde son mot de passe pour elle. Le premier mot de passe d’un compte créé par la société est son identifiant, remis en main propre : il ne sert que depuis un poste reconnu de l’établissement, jusqu’à ce que la personne choisisse le sien. L’expert-comptable de la société choisit le sien par un lien envoyé à son adresse professionnelle.</p>')%(version,version,droite)
    if avec_versions:
        t+=('<h3>Les versions</h3><p>Une nouvelle version de ces conditions est présentée au propriétaire à sa connexion ; tant qu’il ne l’a pas acceptée, la version précédente s’applique.</p>')
    t+='<div class="pied">PILIQI · Conditions générales d’utilisation · version du %s · page 1</div></article>'%version
    return t
def fenetre_apercu(s,version,sous,droite,avec_versions):
    ico=re.search(r'<span class="fenetre__icone">(<svg.*?</svg>)</span>',MOD,re.S).group(1)
    fer=re.search(r'<button type="button" class="bouton-fermer" aria-label="Fermer">(.*?)</button>',MOD,re.S).group(1)
    return ('<div class="voile voile--centre"><section class="fenetre fenetre--large w20-lecture" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone">%s</span>'
     '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Aperçu du PDF · Conditions générales</h2><p class="fenetre__sous-titre">%s</p></div>'
     '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps">%s</div>'
     '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Fermer</a></div></section></div>')%(ico,sous,fer,papier(version,droite,avec_versions))
def page(e,version,sous,droite,avec_versions,quoi,ajouts):
    NOM=nom(e); DOS=dos(e); DEP=dep(e)
    s=lire(DEP); s=strip_marques(s); s=marque_css(s)
    s=css_force(s,MOD,[r'\.w20-papier',r'\.w20-lecture',r'\.fenetre--large'],'w20m-lecture')
    s=re.sub(r'<header class="(top|pub-haut)"',r'<header class="\1" inert',s,count=1)
    s=re.sub(r'<main ',r'<main inert ',s,count=1)
    s=poser_voile(s,fenetre_apercu(s,version,sous,droite,avec_versions))
    s=titre(s,'Aperçu du PDF des conditions générales du '+version+' · PILIQI')
    s=bande(s,[nouveau('Aperçu du PDF · conditions générales',quoi,RC)]+[ajout(a) for a in ajouts])
    ecrire(DOS,NOM,s)
    lien(NOM,'Fermer','depart')
    return NOM
page('E047','03/12/2027','Version du 03/12/2027 · en vigueur','Remplace la version du 01/09/2027',True,
 'le PDF de la version du 03/12/2027 des conditions générales, lu dans une fenêtre ouverte par « Télécharger (PDF) » de l’écran « Les conditions générales changent » : le texte, la version et sa date',
 ['chaque version s’enregistre avec son PDF, qui ne change plus : le PDF dit sa version et sa date ('+RC+').',
  'une nouvelle version se montre au propriétaire à chaque connexion après son entrée en vigueur, jusqu’à ce qu’il l’accepte ; d’ici là, la précédente s’applique ('+RC+').'])
page('E145','01/09/2027','Version du 01/09/2027 · acceptée le 12/10/2027','Remplacée le 03/12/2027 · acceptée par SAS Maison Ferrand le 12/10/2027',False,
 'le PDF de la version du 01/09/2027, celle que la société a acceptée le 12/10/2027, lu dans une fenêtre ouverte par « Version acceptée (PDF) » : le texte, la version et sa date',
 ['PILIQI garde la version acceptée avec l’instant, la société et la personne ; l’espace de la société montre cette version et son PDF ('+RC+').'])
page('E183','15/03/2027','Version du 15/03/2027 · remplacée le 01/09/2027','Remplacée le 01/09/2027',False,
 'le PDF d’une version précédente des conditions générales, celle du 15/03/2027, lu dans une fenêtre ouverte par « PDF » de la liste des versions : le texte, la version et sa date',
 ['chaque version s’enregistre en ajout seul avec son PDF, qui ne change plus : la liste des versions les donne toutes ('+RC+').'])
sauver_liens(); print('ok')
