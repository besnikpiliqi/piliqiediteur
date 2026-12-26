import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
D='images-module-11/'
src=D+'N11.3-saisie-compte-hors-plan'
nom='N11.3-saisie-compte-nouvelle-subdivision'
s=lire(src)
s=rep(s,'champ__saisie--erreur" value="9010"','" value="606410"') if False else rep(s,'class="champ__saisie champ__saisie--petit champ__saisie--erreur" value="9010"','class="champ__saisie champ__saisie--petit" value="606410"')
s=rep(s,'value="Charge exceptionnelle"','value="Fournitures de bureau"',2)
m=re.search(r'<div class="alerte alerte--danger" role="alert">.*?Ce numéro ne prolonge.*?</div></div>',s,re.S)
enc=('<div class="alerte alerte--info" role="status">'+INFO+'<div class="alerte__texte"><p>Ce compte n’est pas encore dans votre plan : il s’ouvre sous 6064 « Fournitures administratives ».</p>'
 '<div class="champ"><label class="champ__libelle" for="intitule-compte">Intitulé</label><input class="champ__saisie" id="intitule-compte" name="intitule-compte" type="text" value="Fournitures de bureau · Paris 11e" maxlength="100" autocomplete="off"></div>'
 '<a class="bouton bouton--principal" href="#">Ouvrir ce compte</a></div></div>')
s=rep(s,m.group(0),enc)
s=titre(s,'Saisie · ouvrir un compte du plan · PILIQI')
s=sans_marques(s)
lis=[nouveau_li('Saisie d’une écriture · numéro à ouvrir au plan','le numéro tapé, 606410, n’est pas encore dans le plan : un encadré d’information dit qu’il s’ouvre sous 6064 « Fournitures administratives », avec son intitulé et « Ouvrir ce compte », à la place du refus','comptabilite-cloture-banque-et-tresorerie.md l. 57'),
ajout_li('le champ « Intitulé » de la nouvelle subdivision, de 100 caractères au plus, rempli « Fournitures de bureau · Paris 11e »','comptabilite-cloture-banque-et-tresorerie.md l. 56'),
ajout_li('le compte parent est le plus long compte du plan, d’au moins trois chiffres, par lequel le numéro commence : ici 6064','comptabilite-cloture-banque-et-tresorerie.md l. 56'),
'<li><b>Données fixes</b> · le numéro 606410 et l’intitulé « Fournitures de bureau · Paris 11e » sont inventés ; les libellés des deux lignes passent de « Charge exceptionnelle » à « Fournitures de bureau » pour rester justes avec le compte (comptabilite-cloture-banque-et-tresorerie.md l. 56).</li>']
s1=vide_liste(s,''.join(lis))
open(EC+D+nom+'.html','w',encoding='utf-8').write(s1)
# après
t=s
t=rep(t,enc,'<div class="alerte alerte--ok" role="status">'+OK+'<div class="alerte__texte"><p>Compte 606410 ouvert dans votre plan.</p></div></div>')
t=rep(t,'class="champ__saisie champ__saisie--petit" value="606410"','class="champ__saisie champ__saisie--petit" value="606410 · Fournitures de bureau · Paris 11e"')
t=titre(t,'Saisie · compte ouvert · PILIQI')
lis2=[nouveau_li('Saisie d’une écriture · compte ouvert','la ligne garde « 606410 · Fournitures de bureau · Paris 11e », l’encadré disparaît et un bandeau dit « Compte 606410 ouvert dans votre plan. »','comptabilite-cloture-banque-et-tresorerie.md l. 57'),
ajout_li('la subdivision 606410 s’est ouverte sous 6064, suit son parent dans la table de passage de la liasse et les comptes annuels, et le FEC porte son numéro et son intitulé','comptabilite-cloture-banque-et-tresorerie.md l. 57')]
t=vide_liste(t,''.join(lis2))
open(EC+D+nom+'-apres.html','w',encoding='utf-8').write(t)
liens_ajoute('W21',[{"page":nom,"libelle":"Ouvrir ce compte","cible":"11:"+nom+"-apres"},{"page":nom,"libelle":"Intitulé","cible":"affichage"}])
print('ok')
