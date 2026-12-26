import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
R='ecrans.md l. 48'
mod=lire('images-module-26/N26.5-carte-de-notification-etablissement-une-carte.html')
pile=re.search(r'<div aria-live="polite" class="p26-pile">.*?</article></div>',mod,re.S).group(0)
modsoc=lire('images-module-26/N26.5-carte-de-notification-societe-une-carte.html')
pile_info=re.search(r'<div aria-live="polite" class="p26-pile">.*?</article></div>',modsoc,re.S).group(0)
CFG={
 'E064':dict(nom='Opérateur A, administrateur de l’éditeur',titre='Cloche ouverte avec sa carte · Opérateur A',base=pile_info,
   t='Ouverture demandée',tx='Le propriétaire d’une société demande une ouverture : à prendre sous 7 jours.',cible='25:N25.11-ouvertures-liste',
   regle='administration-de-l-editeur.md l. 41'),
 'E361':dict(nom='M. Joseph, responsable de Lyon · Les Halles',titre='Cloche ouverte avec sa carte · M. Joseph',base=pile_info,
   t='Devis à transformer',tx='Un devis accepté attend d’être transformé en facture.',cible='07:E7.1-devis-colonne-envoi',regle='tableau-de-bord.md l. 20'),
 'E365':dict(nom='T. Girard, vendeur de Vincennes · Château',titre='Cloche ouverte avec sa carte · T. Girard',base=pile_info,
   t='Devis à transformer',tx='Un de vos devis acceptés attend d’être transformé en facture.',cible='07:E7.1-devis-colonne-envoi',regle='tableau-de-bord.md l. 20'),
 'E371':dict(nom='Inès B., membre du cabinet',titre='Cloche ouverte avec sa carte · Inès B.',base=pile_info,
   t='Réponse reçue',tx='Troc Multimédia a répondu dans le dossier 0655.',cible='15:R15.1-echanges-du-dossier',regle='echanges-cabinet-client.md l. 18'),
}
for id_,c in CFG.items():
    e=ecran(id_); d=e['depart']
    p=Page(d['chemin']); nomp=e['page_nouvelle']
    p.titre(c['titre'])
    p.retirer_pop().nettoyer().css_marque()
    p.css_manquant('images-module-26/N26.5-carte-de-notification-etablissement-une-carte.html','w20b-clo-css')
    neuf=c['base']
    neuf=re.sub(r'<b>.*?</b><p>.*?</p>','<b>%s</b><p>%s</p>'%(c['t'],c['tx']),neuf,count=1,flags=re.S)
    neuf=neuf.replace('class="ico att"','class="ico"')
    fin=p.s.rfind('</div></body>')
    assert '<div aria-live="polite" class="p26-pile">' not in p.s
    p.s=p.s[:fin]+neuf+p.s[fin:]
    p.bande([
      li_nouveau('Cloche ouverte avec sa carte, vue par %s'%c['nom'],'une notification arrivée pendant que la page est ouverte glisse en carte, en haut à droite, sous la barre du haut',R),
      li_ajout('la carte porte l’icône, le titre, le texte, le bouton « Voir », une croix et la barre du temps qui reste ; elle reste 8 secondes et n’écrit rien sur la notification (%s)'%R,R) if False else li_ajout('la carte porte l’icône, le titre, le texte, le bouton « Voir », une croix et la barre du temps qui reste ; elle reste 8 secondes et n’écrit rien sur la notification',R),
      li_ajout('le titre et le texte sont ceux d’une notification que la cloche de ce compte lui montre : « %s »'%c['t'],c['regle']),
    ])
    p.ecrire(e['dossier'],nomp)
    lien(nomp,'Voir',c['cible'])
    lien(nomp,'Fermer la notification','depart')
    print(id_,nomp)
sauver_liens('clo')
