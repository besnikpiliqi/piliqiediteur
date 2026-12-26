import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
MOD='images-module-26/N26.4-bouton-enregistrement.html'
R='societe-et-etablissements.md l. 96'
CFG={
 'E363':dict(compte='M. Joseph',role='responsable de Lyon · Les Halles',
    nom='Lyon · Les Halles',siret='00778899500012',adr='102 cours Lafayette, 69003 Lyon',email='lyon@maison-ferrand.example',tel='04 72 61 30 40',refs=False),
 'E391':dict(compte='L. Fontaine',role='administrateur',nom=None),
 'E405':dict(compte='S. Haddad',role='propriétaire',nom=None),
}
for id_,c in CFG.items():
    e=ecran(id_); d=e['depart']; nomp=e['page_nouvelle']
    p=Page(d['chemin'])
    p.titre('Coordonnées · %s'%c['compte'])
    p.retirer_pop().nettoyer().css_marque()
    mp=Page(MOD); mp.nettoyer()
    p.css_manquant(MOD,'w20b-css-coord')
    m=main_de(mp.s)
    interne=re.search(r'<main\b[^>]*>(.*)</main>',m,re.S).group(1)
    if c['nom']:
        for a,b in [('Montreuil · Croix-de-Chavaux',c['nom']),('00556990000029',c['siret']),('4 place de la Croix-de-Chavaux, 93100 Montreuil',c['adr']),('montreuil@mobile-express.example',c['email']),('01 69 46 45 44',c['tel'])]:
            assert a in interne,a
            interne=interne.replace(a,b)
        interne=re.sub(r'<span class="pg-tag">CLI-2473<button.*?</button></span>','',interne,flags=re.S)
    old=re.search(r'<button aria-disabled="true" class="fi-btn" disabled="" type="submit">.*?</button>',interne,re.S).group(0)
    interne=interne.replace(old,'<button class="fi-btn" type="submit">Enregistrer</button>')
    p.main_remplacer(interne)
    p.nav_on('Coordonnées')
    nom_etab=c['nom'] or 'Montreuil · Croix-de-Chavaux'
    p.bande([
      li_nouveau('« Coordonnées » du panneau de %s, vue par %s, %s'%(nom_etab,c['compte'],c['role']),'les coordonnées de l’établissement imprimées sur ses documents et ses e-mails, avec leur bouton « Enregistrer »',R),
      li_ajout('même écran que pour le responsable de Montreuil : le nom, l’adresse et le SIRET se lisent sans se changer, l’adresse e-mail, le téléphone et les références des fournisseurs se règlent ici, paramètres locaux de l’établissement',R),
    ])
    p.ecrire(e['dossier'],nomp)
    liens_dummy=None
    lien(nomp,'Adresse e-mail','affichage'); lien(nomp,'Téléphone','affichage')
    lien(nomp,'Ajouter une référence','affichage')
    if c['nom'] is None: lien(nomp,'Retirer CLI-2473','affichage')
    lien(nomp,'Enregistrer','26:N26.4-bouton-enregistrement')
    print(id_,nomp)
sauver_liens('coord')
