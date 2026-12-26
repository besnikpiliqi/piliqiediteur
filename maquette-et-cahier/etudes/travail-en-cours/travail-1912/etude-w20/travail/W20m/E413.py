import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
RC='connexion-et-securite.md l. 59'
P16=lire('images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees.html')
NOM=nom('E413'); DOS=dos('E413'); DEP=dep('E413')
def base():
    s=lire(DEP); s=strip_marques(s); s=marque_css(s)
    s=css_si_absent(s,P16,[r'\.fenetre',r'\.voile',r'\.bouton-fermer',r'\.choix-groupe',r'\.choix\b',r'\.champ__oeil',r'\.champ__rangee'],'w20m-fen')
    return s
v=P16[P16.index('<div class="voile'):]
v=v[:v.rindex('</div></div></body>')] if v.rstrip().endswith('</body></html>') else v
v=re.sub(r'(<div class="voile.*?</section></div>).*',r'\1',v,flags=re.S)
assert 'Compte C. Ferrand' in v and v.count('<section')==1
v=v.replace('Compte C. Ferrand','Compte S. Marchetti')
# fenêtre
s=base()
s=inerter(s)
s=poser_voile(s,v)
s=titre(s,'Télécharger mes données · PILIQI')
s=bande(s,[nouveau('Télécharger mes données · expert-comptable','la fenêtre ouverte par « Télécharger mes données » du profil de S. Marchetti, expert-comptable de la société : les formats JSON et PDF, le mot de passe actuel',RC),
 ajout('chacun télécharge les données de son compte, en JSON et en PDF : identité, adresses, connexions, appareils de confiance, acceptations des conditions ; les données de la société n’y sont pas ('+RC+').')])
ecrire(DOS,NOM,s)
lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart')
lien(NOM,'Télécharger','2b:'+NOM+'-apres')
lien(NOM,'Afficher le mot de passe','affichage')
lien(NOM,'JSON','affichage'); lien(NOM,'PDF','affichage')
# après
a=base()
ref=lire('images-module-1d/images-module-2b-P13-profil-application-changee.html')
al=re.search(r'<div class="alerte alerte--info" role="alert">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
a=rempl(a,'<main class="main" id="main">','<main class="main" id="main"><div class="alerte alerte--info" role="alert">'+al+'<div class="alerte__texte"><p>Le fichier de vos données est prêt : JSON et PDF.</p></div></div>')
a=titre(a,'Données du compte prêtes · PILIQI')
a=bande(a,[nouveau('Mes données prêtes · expert-comptable','le profil de S. Marchetti après « Télécharger » : la fenêtre est fermée et le fichier des données du compte, en JSON et en PDF, est prêt',RC),
 ajout('le fichier ne contient que les données du compte, jamais celles de la société ('+RC+').')])
ecrire(DOS,NOM+'-apres',a)
sauver_liens(); print('ok')
