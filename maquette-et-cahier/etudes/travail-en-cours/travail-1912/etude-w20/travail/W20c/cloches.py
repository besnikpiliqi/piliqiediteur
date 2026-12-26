import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
PILE=open(W+'travail/W20c/p26pile.css',encoding='utf-8').read().lstrip('}\n ')
_t=lire('images-module-26/N26.5-carte-de-notification-etablissement-trois-cartes.html')
ICOS=re.findall(r'<span class="ico[^"]*">(<svg.*?</svg>)',_t,flags=re.S)
XB=re.findall(r'<button aria-label="Fermer la notification".*?</button>',_t,flags=re.S)[0]
def carte(att,titre,texte,quand,ico,pct):
    return ('<article class="p26-nt" role="status"><span class="ico%s">%s</span><div><b>%s</b><p>%s</p><div class="btns"><a class="fi-btn gray sm" href="#">Voir</a></div><span class="t">%s</span></div>%s<span class="temps" style="width:%d%%"></span></article>'
      %(' att' if att else '',ico,titre,texte,quand,XB,pct))
def cloche(dep,nom,titre_ecran,compte,cartes,cible_voir,extra):
    s=base(dep,titre_ecran); s=retire_pop(s)
    s=css(s,PILE) if '.p26-pile' not in s else s
    s=fixc(s)
    s=pose_ov(s,'<div aria-live="polite" class="p26-pile">'+''.join(cartes)+'</div>')
    s=bande(s,[nouveau(titre_ecran,'une notification de la cloche arrivée pendant que la page est ouverte, en haut à droite sous la barre du haut, vue par '+compte,'ecrans.md l. 48')+'',
      ajout('la carte glisse depuis le bord droit ; elle porte l’icône, le titre, le texte et le bouton de la notification, une croix et la barre du temps qui reste ; elle reste 8 secondes, ou tant que la souris ou le clavier est dessus (ecrans.md l. 48 et l. 49).'),
      ajout('la carte n’écrit rien sur la notification, que la cloche garde telle quelle ; seul son bouton la marque comme lue ; la notification montrée est un exemple parmi ce que la cloche de ce compte montre dans cet espace (ecrans.md l. 52 ; isolation-et-lectures.md l. 28).')]+extra)
    ecrire('images-module-26',nom,s)
    liens(nom,('Voir',cible_voir),('Fermer la notification','affichage'))
cloche('images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html','N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c','Carte de la cloche · membre du cabinet','Paul R., membre du cabinet',
  [carte(False,'Nouveau message de SAS Atelier Morel','SAS Atelier Morel a répondu dans le fil « Acompte de la facture Martel du 18/11 ».','il y a 1 min',ICOS[1],70)],'15:R15.3-messagerie',
  [ajout('l’espace du cabinet a la même carte que les deux autres espaces ; la pastille de la cloche reste celle de la page (ecrans.md l. 48).')])
cloche('images-module-26/F26.20-menu-du-compte-panneau-administrateur.html','N26.20-cloche-ouverte-avec-sa-carte-vue-fontaine-admini','Carte de la cloche · administrateur','L. Fontaine, administrateur de Montreuil · Croix-de-Chavaux',
  [carte(True,'Facture échue','FAC-MTR-2027-000391 : 1 353,20 € à encaisser, échue.','il y a 1 min',ICOS[0],70)],'26:E26.5-liste-factures-telephone',
  [ajout('la cloche d’un panneau ne montre que les notifications de l’établissement de la session (isolation-et-lectures.md l. 28).')])
cloche('images-module-26/N26.2-maintenance-bandeau-etablissement-outre-mer.html','N26.2-cloche-ouverte-avec-sa-carte-vue-p-lucien-respon','Carte de la cloche · responsable de Fort-de-France','P. Lucien, responsable de Fort-de-France · Martinique',
  [carte(False,'Devis à transformer','Un devis accepté attend d’être transformé en facture.','il y a 1 min',ICOS[1],70)],'26:E26.5-liste-devis-telephone',
  [ajout('la carte est la même pendant l’annonce de maintenance : le bandeau de la page est gardé tel quel (ecrans.md l. 48).')])
