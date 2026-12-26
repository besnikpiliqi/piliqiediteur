import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
DEP='images-module-26/E26.2-menu-du-compte-societe-informations-legales.html'
NOM='N26.2-annulation-nomination-responsable-administrateur'
s=base(DEP,'Nomination annulée')
s=retire_pop(s)
# la carte de la nomination disparaît de l'« À faire »
a=s.index('<li data-a-faire="nomination"'); b=s.index('</li>',a)+5
s=s[:a]+s[b:]
if '.alerte--ok{' not in s: s=css(s,CSS_OK)
s=une(s,'<div class="sb"><ul class="pg-afaire">','<div class="sb">'+ok_alerte('Nomination annulée : K. Benali redevient vendeur de Paris 11e · Oberkampf, avec ses autorisations d’avant. Votre choix est inscrit au journal d’audit.')+'<ul class="pg-afaire">')
s=bande(s,[
 nouveau('Espace de la société · nomination annulée','l’« À faire » du propriétaire après « Annuler la nomination » : la carte de la nomination de K. Benali a disparu et un message bref dit que K. Benali redevient vendeur','comptes-et-equipe.md l. 43 et l. 44'),
 ajout('la carte « En attente » du groupe « Équipe » n’est plus dans l’« À faire », la nomination étant décidée ; elle y restait jusqu’à « Annuler la nomination » ou « Garder » (comptes-et-equipe.md l. 43).'),
 ajout('message bref de réussite : « K. Benali redevient vendeur, avec ses autorisations d’avant », et le choix est inscrit au journal d’audit (comptes-et-equipe.md l. 44).'),
])
s=fixc(s)
ecrire('images-module-26',NOM,s)
print('ok',len(s))
