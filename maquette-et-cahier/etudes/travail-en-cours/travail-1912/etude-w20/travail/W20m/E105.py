import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
NOM=nom('E105'); DOS=dos('E105'); DEP=dep('E105')
RC='connexion-et-securite.md l. 58'
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
m=re.search(r'<li class="poste"><span class="poste__icone">(?:(?!</li>).)*?Téléphone · Safari · iPhone.*?</li>',s,re.S)
assert m and m.group(0).count('<li')==1
s=s[:m.start()]+s[m.end():]
al=re.search(r'<div class="alerte alerte--info" role="alert">(<svg(?:(?!</svg>).)*</svg>)',s,re.S).group(1)
s=rempl(s,'<main class="main" id="main">','<main class="main" id="main"><div class="alerte alerte--info" role="alert">'+al+'<div class="alerte__texte"><p>Téléphone · Safari · iPhone est déconnecté.</p></div></div>')
s=titre(s,'Profil · un appareil déconnecté · PILIQI')
s=bande(s,[nouveau('Appareils connectés · un appareil déconnecté','la liste « Connectés maintenant » du profil de C. Ferrand après « Déconnecter » sur le téléphone : il n’y est plus, les autres appareils restent connectés',RC),
 ajout('chaque appareil connecté a son « Déconnecter » ; « Déconnecter tous les autres appareils » reste à côté et demande le mot de passe ('+RC+').')])
ecrire(DOS,NOM,s)
sauver_liens(); print('ok')
