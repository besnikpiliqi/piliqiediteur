import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
RC='connexion-et-securite.md l. 36'
RC2='connexion-et-securite.md l. 36 et l. 40 à l. 44'
D3=lire('images-module-2b/D3-2fa-secours-v2.html')
# --- E182 : fenêtre avec le code de secours
NOM=nom('E182'); DOS=dos('E182'); DEP=dep('E182')
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
s=css_si_absent(s,D3,[r'\.champ__saisie--grand'],'w20m-champ')
lab=re.search(r'<label class="champ__libelle" for="secours">(<svg(?:(?!</svg>).)*</svg>)Code de secours</label>',D3,re.S).group(1)
corps=('<p class="pub-corps">Ce geste demande un code de secours à la place du code de votre application, même sur un appareil de confiance.</p>'
 '<div class="champ champ--large"><label class="champ__libelle" for="secours">%sCode de secours</label>'
 '<input class="champ__saisie champ__saisie--grand" id="secours" name="secours" type="text" value="T4KD-9WQ2" autocomplete="off" aria-describedby="secours-aide">'
 '<p class="champ__aide" id="secours-aide">Un des dix codes remis à l’activation. Chaque code ne sert qu’une fois.</p></div>'
 '<p class="pub-note" style="text-align:center"><a class="lien" href="#">Revenir au code de l’application</a></p>')%lab
a=s.index('<div class="fenetre__corps">'); b=s.index('<div class="fenetre__pied">')
s=s[:a]+'<div class="fenetre__corps">'+corps+'</div>'+s[b:]
s=titre(s,'Confirmer avec un code de secours · PILIQI')
s=bande(s,[nouveau('Confirmation par un code de secours','la fenêtre « Confirmez avec la double authentification » avec un code de secours à la place du code de l’application : un champ pour le code, et le retour au code de l’application',RC),
 ajout('un code de secours remplace le code de l’application pour confirmer un geste, même sur un appareil de confiance ('+RC+').'),
 ajout('chacun des dix codes remis à l’activation ne sert qu’une fois (texte de la page « Un code de secours », partie 2).')])
ecrire(DOS,NOM,s)
lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart')
lien(NOM,'Revenir au code de l’application','depart')
lien(NOM,'Confirmer','2b:'+nom('E412'))
# --- E412 : résultat
NOM=nom('E412'); DOS=dos('E412'); DEP=dep('E412')
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
k=s.index('<div class="voile'); s=s[:k]+'</div></body></html>'
s=sans_inert(s)
ref=lire('images-module-1d/images-module-2b-P13-profil-application-changee.html')
al=re.search(r'<div class="alerte alerte--info" role="alert">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
s=rempl(s,'<main class="main" id="main">','<main class="main" id="main"><div class="alerte alerte--info" role="alert">'+al+'<div class="alerte__texte"><p>Code confirmé : le geste demandé est fait.</p></div></div>')
s=titre(s,'Code confirmé · PILIQI')
s=bande(s,[nouveau('Code confirmé','le profil de C. Ferrand après « Confirmer » dans la fenêtre de la double authentification : la fenêtre se ferme et le geste demandé est fait ; ce que ce geste change dépend de lui',RC2),
 ajout('la fenêtre sert à plusieurs gestes (signer, accord sur une déclaration de TVA, lien avec un cabinet, gérer la double authentification) ; le résultat propre à chacun se montre sur l’écran de ce geste ('+RC2+').')])
ecrire(DOS,NOM,s)
sauver_liens(); print('ok')
