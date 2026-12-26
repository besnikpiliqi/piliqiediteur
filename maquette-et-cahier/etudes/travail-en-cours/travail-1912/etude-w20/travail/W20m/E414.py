import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
RC='charges-et-tva.md l. 51'
N104=lire('images-module-10/N10.4-deposer-une-note.html')
N109=lire('images-module-10/N10.9-mes-vehicules.html')
NOM=nom('E414'); DOS=dos('E414'); DEP=dep('E414')
def base():
    s=lire(DEP); s=strip_marques(s); s=marque_css(s)
    s=css_si_absent(s,N104,[r'\.grille-champs',r'\.depot',r'\.champ__saisie--liste',r'\.fenetre',r'\.voile',r'\.bouton-fermer',r'\.choix\b'],'w20m-fen')
    return s
dep_=re.search(r'<div class="depot">(<svg(?:(?!</svg>).)*</svg>)',N104,re.S).group(1)
corps=('<div class="grille-champs">'
 '<div class="champ champ--large"><label class="champ__libelle" for="veh-type">Type</label><select class="champ__saisie champ__saisie--liste" id="veh-type" name="veh-type"><option selected>Automobile</option><option>Deux-roues de plus de 50 cm³</option><option>Cyclomoteur</option></select></div>'
 '<div class="champ"><label class="champ__libelle" for="veh-cv">Puissance administrative (CV)</label><input class="champ__saisie" id="veh-cv" name="veh-cv" type="text" value="5" inputmode="numeric"></div>'
 '<div class="champ"><label class="champ__libelle" for="veh-immat">Immatriculation</label><input class="champ__saisie" id="veh-immat" name="veh-immat" type="text" value="FD-325-AB" autocomplete="off"></div>'
 '<label class="choix choix--case champ--large" for="veh-elec"><input type="checkbox" name="veh-elec" id="veh-elec" value="1"><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">100 % électrique</span></span></label></div>'
 '<div class="depot">@@ICO@@<p class="depot__titre">Carte grise (PDF, JPEG ou PNG)</p><p class="depot__aide">carte-grise-ferrand.pdf</p></div>'
 '<p class="pub-note" style="margin:12px 0 0">Un véhicule personnel, ni acheté ni loué par la société, sert aux indemnités kilométriques : sa carte grise est exigée pour valider un trajet.</p>').replace('@@ICO@@',dep_)
pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Ajouter le véhicule</a>'
# fenêtre
s=base(); s=inerter(s)
vf=fenetre_nouveau('Ajouter un véhicule','Compte C. Ferrand',corps,pied,large=False)
icv=re.search(r'<h2 class="carte__titre">(<svg(?:(?!</svg>).)*</svg>)Mes véhicules</h2>',s,re.S).group(1)
vf=re.sub(r'(<span class="fenetre__icone">).*?(</span><div class="fenetre__titres">)',lambda m:m.group(1)+icv+m.group(2),vf,count=1,flags=re.S)
s=poser_voile(s,vf)
s=titre(s,'Ajouter un véhicule · PILIQI')
s=bande(s,[nouveau('Ajouter un véhicule','la fenêtre ouverte par « Ajouter un véhicule » de « Mes véhicules » du profil de C. Ferrand : le type, la puissance administrative, « 100 % électrique » ou non, l’immatriculation et la carte grise',RC),
 ajout('« Mes véhicules » garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l’immatriculation, unique parmi les véhicules actifs du compte, et la carte grise, exigée pour valider un trajet ('+RC+').')])
ecrire(DOS,NOM,s)
lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart')
lien(NOM,'Ajouter le véhicule','2b:'+NOM+'-apres')
lien(NOM,'Type','affichage'); lien(NOM,'Puissance administrative (CV)','affichage'); lien(NOM,'Immatriculation','affichage'); lien(NOM,'100 % électrique','affichage')
# après
a=base()
ref=lire('images-module-1d/images-module-2b-P13-profil-application-changee.html')
al=re.search(r'<div class="alerte alerte--info" role="alert">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
ico=re.search(r'<svg(?:(?!</svg>).)*</svg>',N109[N109.index('<b class="nombre-fixe"><svg'):],re.S).group(0)
carte=('<div class="identite-profil"><div class="identite-profil__textes"><p class="identite-profil__nom">FD-325-AB</p><div><span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Actif</span></div></div></div>'
 '<ul class="liste-donnees" style="margin-top:16px"><li><span>Type</span><b>Automobile</b></li><li><span>Puissance administrative</span><b>5 CV</b></li><li><span>Motorisation</span><b>Non électrique</b></li>'
 '<li><span>Immatriculation</span><b class="nombre-fixe">FD-325-AB</b></li><li><span>Carte grise</span><b class="nombre-fixe">%s carte-grise-ferrand.pdf</b></li></ul>'
 '<p class="pub-note" style="margin-top:12px">Déposée le 03/12/2027. Elle est exigée pour valider un trajet et se joint à chacun d’eux.</p>')%ico
m=re.search(r'(Mes véhicules</h2></div>)<div class="etat-securite">.*?</div></div>(<div class="carte__pied"><a class="bouton bouton--secondaire" href="#">(?:(?!</a>).)*Ajouter un véhicule</a></div>)',a,re.S)
assert m
a=a[:m.start()]+m.group(1)+carte+m.group(2)+a[m.end():]
a=rempl(a,'<main class="main" id="main">','<main class="main" id="main"><div class="alerte alerte--info" role="alert">'+al+'<div class="alerte__texte"><p>Véhicule FD-325-AB ajouté.</p></div></div>')
a=css_si_absent(a,N109,[r'\.liste-donnees',r'\.identite-profil'],'w20m-liste')
a=titre(a,'Véhicule ajouté · PILIQI')
a=bande(a,[nouveau('Véhicule ajouté','« Mes véhicules » du profil de C. Ferrand après « Ajouter le véhicule » : la fiche du véhicule avec son type, sa puissance, son immatriculation et sa carte grise',RC),
 ajout('la carte grise est exigée pour valider un trajet et se joint à chacun d’eux ('+RC+').')])
ecrire(DOS,NOM+'-apres',a)
sauver_liens(); print('ok')
