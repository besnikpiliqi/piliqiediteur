import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
NOM=nom('E031'); DOS=dos('E031'); DEP=dep('E031')
RC='connexion-et-securite.md l. 47'
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
k=s.index('<div class="voile'); s=s[:k]+'</div></body></html>'
s=sans_inert(s)
ref=lire('images-module-1d/images-module-2b-P13-profil-application-changee.html')
vide=re.search(r'<div class="etat-vide">(?:(?!</div>).)*</div>',ref,re.S).group(0)
assert 'Aucun appareil de confiance' in vide
m=re.search(r'(<h2 class="carte__titre">(?:(?!</h2>).)*Appareils de confiance</h2></div>)<ul class="liste-postes">.*?</ul>',s,re.S)
assert m and s.count('poste__nom">Ordinateur personnel')==1
s=s[:m.start()]+m.group(1)+vide+s[m.end():]
al=re.search(r'<div class="alerte alerte--info" role="alert">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
s=rempl(s,'<main class="main" id="main">','<main class="main" id="main"><div class="alerte alerte--info" role="alert">'+al+'<div class="alerte__texte"><p>Appareil de confiance retiré : le code se demandera à la prochaine connexion.</p></div></div>')
s=titre(s,'Profil · appareil de confiance retiré · PILIQI')
s=bande(s,[nouveau('Profil · appareil retiré','le profil de C. Ferrand après « Retirer » : l’appareil de confiance n’est plus dans la liste, qui dit que le code se demandera à la prochaine connexion',RC),
 ajout('l’appareil se retire à tout moment depuis le profil, sous « Appareils de confiance » ; sans lui, le code de la double authentification se redemande à la prochaine connexion ('+RC+').')])
ecrire(DOS,NOM,s)
sauver_liens(); print('ok')
