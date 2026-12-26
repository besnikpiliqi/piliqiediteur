import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
R_PAL='ecrans.md l. 69'
CFG={
 'E062':dict(compte='S. Haddad',role='propriétaire de la société',sous=None,titre='Palette Ctrl K · S. Haddad, propriétaire'),
 'E367':dict(compte='Paul R.',role='membre du cabinet',sous='Cabinet Exemple',titre='Palette Ctrl K · Paul R., membre du cabinet'),
 'E373':dict(compte='L. Fontaine',role='administrateur',sous=None,titre='Palette Ctrl K · L. Fontaine, administrateur'),
 'E407':dict(compte='P. Lucien',role='responsable de l’établissement',sous=None,titre='Palette Ctrl K · P. Lucien, responsable'),
}
for id_,c in CFG.items():
    e=ecran(id_); d=e['depart']
    p=Page(d['chemin'])
    nom,items=sidebar_items(p.s)
    sous=c['sous'] or nom
    p.titre(c['titre'])
    p.retirer_pop().nettoyer().css_marque()
    p.css_manquant('images-module-26/E26.11-palette-ouverte.html','w20b-pal-css')
    p.css('.palres .pr small{color:var(--tx2)}','w20b-pal-small')
    p.ov(palette_ov(sous,items))
    n=min(12,len(items))
    extra=''
    if id_=='E367':
        extra='<li><b>Ajout</b> · la liste du menu d’un membre du cabinet ne porte aucun dossier : la palette ne cherche aucune fiche ni aucun dossier (%s).</li>'%R_PAL
    p.bande([
      li_nouveau('Palette Ctrl K ouverte, vue par %s'%c['compte'],'la palette « Rechercher, aller à… » ouverte par « Rechercher » (Ctrl K) liste les écrans permis à %s, %s'%(c['compte'],c['role']),R_PAL),
      li_ajout('la liste reprend, dans l’ordre du menu de ce compte, ses %d premiers écrans, chacun avec son groupe et le nom de %s ; elle ne montre que des écrans permis au compte'%(n,'la société' if id_=='E062' else ("l’éditeur" if False else 'son espace')),R_PAL),
      li_ajout('la palette ne cherche pas de fiches et ne fait aucun appel au serveur',R_PAL),
    ]+([extra] if extra else []))
    nomp=e['page_nouvelle']
    p.ecrire(e['dossier'],nomp)
    lien(nomp,'Fermer','depart')
    lien(nomp,'Un écran…','affichage')
    for g,t in items[:12]: lien(nomp,t,'affichage')
    print(id_,nomp,n,'entrées')
sauver_liens('pal')
