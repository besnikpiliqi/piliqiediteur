import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-23'
BANDEAU_COUPE=lambda d,jusqua: '<div class="p23-bandeau"><div>Coupé le %s par S. Haddad. Les contestations, les remboursements et les versements de vos paiements passés se lisent encore jusqu’au %s ; PILIQI débranche ensuite le compte chez Stripe.</div></div>'%(d,jusqua)
CIT='integrations-et-paiement-en-ligne.md'
CARTE='<section aria-label="Compte Stripe de la société" class="p23-carte">'
CARTE12='<section aria-label="Compte Stripe de Mobile Express · Montreuil · Croix-de-Chavaux" class="p23-carte">'

# ---------- E144 : compte propre de Créteil · Soleil, coupé ----------
def e144():
    NOM='N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m'
    s=nouvelle('images-module-23/N23.8-compte-de-la-societe-branche.html','Compte Stripe de Créteil · Soleil, coupé')
    s=nettoie(s); s=marques(s)
    main=('<main class="main" id="main"><div class="nouveau-ecran"><header class="fi-hd"><div class="tt"><h1>Compte Stripe de Mobile Express · Créteil · Soleil</h1><p class="p21-sous">SAS Mobile Express</p></div><div class="acts"></div></header><div class="fi-stack"><div class="lx-page">'
     '<p class="fi-desc">Vos clients paient vos factures en ligne, par carte bancaire, Apple Pay et Google Pay compris. L’argent va directement sur le compte Stripe de SAS Mobile Express : PILIQI ne le touche jamais et ne prend rien dessus. Stripe vous facture ses frais ; ils ne s’ajoutent jamais au montant que paie votre client.</p>'
     '<section class="p23-carte"><div class="p23-carte__tete"><div class="p23-carte__id"><span class="p23-logo p23-logo--off">ST</span><div><h2>Compte Stripe de Mobile Express · Créteil · Soleil</h2><p class="p23-carte__sous">Compte propre de Mobile Express · Créteil · Soleil, au nom de SAS Mobile Express</p></div></div><span class="pastille pastille--neutre">Coupé</span></div>'
     '<div class="p21-ligne2"><div><span>Identifiant chez Stripe</span><b><span class="p23-mono">acct_…3M8B</span></b></div><div><span>Nom lu chez Stripe</span><b>SAS Mobile Express</b></div><div><span>Connecté le</span><b>08/11/2027 à 14:20 par S. Haddad</b></div></div>'
     +BANDEAU_COUPE('12/11/2027','12/02/2029')+
     '<div class="p23-btns">'+btn_sec('Reconnecter le compte',ICO_REFRESH)+'</div></section></div></div></div></main>')
    s=remplace_main(s,main)
    s=bande(s,[nouveau('Compte Stripe propre de Créteil · Soleil, coupé','la page du compte propre d’un établissement dont le compte est coupé : état « Coupé », date de la coupure, lecture encore permise quinze mois (%s l. 28)'%CIT)+'.',
      '<b>Ajout</b> · « Coupé » : les liens ouverts de l’établissement sont fermés « Fermé » et aucun passage ne s’ouvre ; le compte reste connecté chez Stripe, et les contestations, les remboursements et les versements des paiements passés se lisent quinze mois, puis PILIQI le débranche chez Stripe (%s l. 28).'%CIT,
      '<b>Ajout</b> · « Reconnecter le compte » : le propriétaire seul connecte, coupe et reconnecte, sa double authentification redemandée (%s l. 23).'%CIT])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Reconnecter le compte','23:N23.6-fenetre-brancher-le-compte'))

# ---------- E343 : compte Stripe de la société, coupé ----------
def e343():
    NOM='N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre'
    s=nouvelle('images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html','Compte Stripe de la société, coupé')
    s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    t=bloc_txt(s,CARTE)
    t=une(t,'<span class="p23-logo">ST</span>','<span class="p23-logo p23-logo--off">ST</span>')
    t=une(t,pastille('ok','Connecté'),'<span class="pastille pastille--neutre">Coupé</span>')
    t=re_une(t,r'<div class="p23-btns">.*?</div>',BANDEAU_COUPE('03/12/2027','03/03/2029')+'<div class="p23-btns">'+btn_sec('Reconnecter le compte',ICO_REFRESH)+'</div>')
    s=remplace_bloc(s,CARTE,t)
    s=pose_flash(s,'Compte Stripe de la société coupé','Les liens ouverts de Paris 11e · Oberkampf et de Rennes · Rénovation sont fermés. La coupure est inscrite au journal d’audit et une alerte de sécurité part au propriétaire.')
    s=bande(s,[nouveau('Compte Stripe de la société, coupé','la page du compte de la société après « Couper » : état « Coupé », date de la coupure, lecture permise quinze mois (%s l. 28)'%CIT)+'.',
      '<b>Ajout</b> · couper le compte de la société ferme les liens ouverts des établissements qui s’en servent ; les établissements qui ont leur propre compte le gardent (%s l. 28).'%CIT,
      '<b>Ajout</b> · la coupure s’inscrit au journal d’audit de la société et envoie une alerte de sécurité au propriétaire (%s l. 31).'%CIT,
      '<b>Ajout</b> · « Reconnecter le compte » : le propriétaire seul reconnecte, sa double authentification redemandée (%s l. 23).'%CIT])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Reconnecter le compte','23:N23.8-fenetre-brancher-le-compte-de-la-societe'))

# ---------- E344 : fenêtre couper le compte propre + après ----------
def e344():
    NOM='N23.12-fenetre-couper-compte-compte-propre-etablissemen'
    DEP='images-module-23/N23.12-compte-d-un-etablissement.html'
    code='<label class="fi-fld"><span class="lb">Code à 6 chiffres</span><span class="fi-in"><input autocomplete="one-time-code" inputmode="numeric" maxlength="6" placeholder="123456" type="text"/></span></label>'
    corps=('<p>Les liens ouverts de Mobile Express · Montreuil · Croix-de-Chavaux se ferment et aucun nouveau ne s’ouvre. Les autres établissements ne sont pas touchés. Les contestations, les remboursements et les versements de vos paiements passés se liront encore jusqu’au 03/03/2029 ; PILIQI débranchera ensuite le compte chez Stripe.</p>'
      '<p class="phrase-grise">Vous pourrez reconnecter le compte plus tard.</p>'
      '<p>Pour couper ce compte, saisissez le code de votre application d’authentification, même si cet appareil est de confiance.</p>'+code)
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--danger" href="#">Couper</a>'
    s=nouvelle(DEP,'Fenêtre couper le compte propre d’un établissement')
    s=nettoie(s); s=marques(s)
    s=pose_voile(s,fenetre_votre('Couper le compte','Mobile Express · Montreuil · Croix-de-Chavaux',corps,pied))
    s=bande(s,[nouveau('Couper le compte propre d’un établissement','la confirmation qui s’ouvre depuis « Couper le compte » de la page du compte propre de Montreuil · Croix-de-Chavaux ; elle ne touche que ses liens, jamais ceux des autres établissements (%s l. 28)'%CIT)+'.',
      '<b>Ajout</b> · le code à 6 chiffres : le propriétaire seul coupe, sa double authentification redemandée, jamais depuis un poste reconnu (%s l. 23).'%CIT,
      '<b>Ajout</b> · couper le compte d’un établissement ferme ses seuls liens ; ses paiements passés se lisent encore quinze mois (jusqu’au 03/03/2029), puis PILIQI débranche le compte chez Stripe (%s l. 28).'%CIT])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Couper','23:'+NOM+'-apres'),('Code à 6 chiffres','affichage'))
    # après
    s=nouvelle('images-module-23/N23.1-compte-coupe.html','x') if False else nouvelle(DEP,'Compte propre de Montreuil, coupé')
    s=nettoie(s); s=marques(s)
    t=bloc_txt(s,CARTE12)
    t=une(t,'<span class="p23-logo">ST</span>','<span class="p23-logo p23-logo--off">ST</span>')
    t=une(t,pastille('ok','Connecté'),'<span class="pastille pastille--neutre">Coupé</span>')
    t=re_une(t,r'<div class="p23-btns">.*?</div>',BANDEAU_COUPE('03/12/2027','03/03/2029')+'<div class="p23-btns">'+btn_sec('Reconnecter le compte',ICO_REFRESH)+'</div>')
    s=remplace_bloc(s,CARTE12,t)
    s=pose_flash(s,'Compte coupé','Les liens ouverts de Mobile Express · Montreuil · Croix-de-Chavaux sont fermés. La coupure est inscrite au journal d’audit et une alerte de sécurité part au propriétaire.')
    s=bande(s,[nouveau('Compte propre de Montreuil, coupé','la page du compte propre après « Couper » : état « Coupé », date de la coupure, lecture permise quinze mois (%s l. 28)'%CIT)+'.',
      '<b>Ajout</b> · la coupure s’inscrit au journal d’audit et envoie une alerte de sécurité au propriétaire (%s l. 31).'%CIT])
    p=ecrire(DOS,NOM+'-apres',s); print(p)
    liens(NOM+'-apres',('Reconnecter le compte','23:N23.6-fenetre-brancher-le-compte'))
if __name__=='__main__':
    e144(); e343(); e344()
