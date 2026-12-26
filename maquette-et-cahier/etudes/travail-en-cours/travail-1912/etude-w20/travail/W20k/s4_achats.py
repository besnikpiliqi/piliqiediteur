import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20k')
from lib import *
DOS='images-module-05'
def voile_du(modele_nettoye):
    i=modele_nettoye.index('<div class="voile'); k='</section></div>'
    j=modele_nettoye.rindex(k)+len(k)
    return modele_nettoye[i:j]
def fenetre_modele(chemin):
    mod=nettoyer(lire(chemin)); return voile_du(mod),mod
def bandeau_ok(txt):
    return '<div class="fi-banner info" role="status">'+svg(D_OK,18)+'<div>'+txt+'</div></div>'
def apres_banniere(m,txt):
    k='<div class="fi-stack">'
    assert m.count(k)==1
    return m.replace(k,k+bandeau_ok(txt),1)

# ---------------- E186 : Noter le paiement ----------------
DEP186='images-module-1d/images-module-05-E5.6-fiche-achat.html'
def e186():
    nom='N5.6-fenetre-noter-paiement-facture-achat'
    v,mod=fenetre_modele('images-module-05/N5.10-noter-le-paiement.html')
    s=fiche_base(DEP186,'Noter le paiement d’une facture d’achat'); s=css_du_modele(s,mod)
    s=inserer_fenetre(s,v)
    s=bande(s,[li_nouveau('Noter le paiement d’une facture d’achat','la fenêtre qu’ouvre « Noter le paiement » de la fiche de la facture d’achat ACH-MTR-2027-000088 : date du paiement, mode, restant à payer','prix-et-tva-des-achats.md l. 22'),
      li_ajout('« Noter le paiement » demande la date et le mode (virement, prélèvement, chèque ou carte, jamais espèces) ; il est offert à qui peut valider une facture d’achat dans l’établissement (prix-et-tva-des-achats.md l. 22).'),
      li_ajout('une fois noté, l’achat est dit payé sans écriture ni lettrage, sort des achats à payer et reste proposé à la banque ; le paiement se retire tant qu’aucune opération de banque ne l’a confirmé (prix-et-tva-des-achats.md l. 22 ; comptabilite-cloture-banque-et-tresorerie.md l. 38).')])
    ecrire(DOS,nom,s)
    ap=nom+'-apres'
    liens(nom,('Fermer','depart'),('Annuler','depart'),('Noter le paiement','05:'+ap),('Virement','affichage'),('Prélèvement','affichage'),('Chèque','affichage'),('Carte','affichage'))
    enreg('E186',DOS,nom,'Facture d’achat · noter le paiement',CPT_HP,'fenêtre','La fenêtre « Noter le paiement » d’une facture d’achat : date, mode (virement, prélèvement, chèque, carte) et restant à payer de 864,76 €.','prix-et-tva-des-achats.md l. 22')
    # page d'après
    s=nettoyer(lire(DEP186)); s=titre(s,'Facture d’achat · paiement noté'); s=marques(s)
    m=main_de(s)
    m=un(m,'<span class="ajout--inline ajout--sans-marge"><button class="fi-btn gray" type="button">Noter le paiement</button></span>','')
    m=apres_banniere(m,'<b>Paiement noté.</b> L’achat est payé le 03/12/2027 par virement : il sort des achats à payer et reste proposé à la banque, qui confirmera le paiement.')
    m=re.sub(r'<dt>Restant à payer</dt><dd>864,76 €','<dt>Restant à payer</dt><dd>Payée le 03/12/2027',m,count=1)
    assert 'Payée le 03/12/2027' in m
    s=remplace_main(s,m)
    s=bande(s,[li_nouveau('Facture d’achat · paiement noté','la fiche de la facture d’achat ACH-MTR-2027-000088 après « Noter le paiement » : l’achat est dit payé le 03/12/2027, sans écriture ni lettrage','prix-et-tva-des-achats.md l. 22'),
      li_ajout('l’achat est dit payé, sort des achats à payer et reste proposé à la banque ; ni la pièce ni ses montants ne changent (prix-et-tva-des-achats.md l. 22).')])
    ecrire(DOS,ap,s); liens(ap)
    enreg('E186',DOS,ap,'Facture d’achat · paiement noté',CPT_HP,'après','La fiche de la facture d’achat après « Noter le paiement » : « Payée le 03/12/2027 », bandeau de réussite, plus de bouton « Noter le paiement ».','prix-et-tva-des-achats.md l. 22')

# ---------------- E044 : Reprendre une commande ----------------
DEP044='images-module-1d/images-module-05-E5.5-acquisition-ue.html'
def e044():
    nom='N5.5-reprise-commande-fournisseur-dans-saisie-facture'
    v,mod=fenetre_modele('images-module-05/N5.15-reprendre-une-commande.html')
    v=un(v,'Nouvelle facture d’achat de Caisse Pro Solutions','Nouvelle facture d’achat de Mobilteile Großhandel GmbH')
    v=un(v,'Commandes envoyées à Caisse Pro Solutions, avec des lignes non reçues','Commandes envoyées à Mobilteile Großhandel GmbH, avec des lignes non reçues')
    v=un(v,'BC-MTR-2027-000001<small>Envoyée le 03/12/2027 · 1 ligne non reçue : SD-128 · 28</small>','BC-MTR-2027-000002<small>Envoyée le 03/12/2027 · 1 ligne non reçue : SMS-A15 · 4</small>')
    s=fiche_base(DEP044,'Reprendre une commande au fournisseur'); s=css_du_modele(s,mod)
    s=inserer_fenetre(s,v)
    s=bande(s,[li_nouveau('Reprendre une commande','la fenêtre qu’ouvre « Reprendre une commande » dans la saisie d’une facture d’achat de Mobilteile Großhandel GmbH : les commandes envoyées à ce fournisseur qui ont des lignes non reçues','achats-et-stock.md l. 113'),
      li_ajout('« Reprendre une commande » remplit la facture d’achat des lignes non reçues de la commande et recopie son numéro dans le champ du bon de commande (achats-et-stock.md l. 113).'),
      li_ajout('une commande, de la série « BC » de l’établissement, ne fait ni stock, ni TVA, ni écriture : elle est envoyée, reçue en partie ou reçue selon les quantités que reprennent les achats validés (achats-et-stock.md l. 113).')])
    ecrire(DOS,nom,s)
    ap=nom+'-apres'
    liens(nom,('Fermer','depart'),('Annuler','depart'),('Reprendre la commande','05:'+ap),('BC-MTR-2027-000002','affichage'))
    enreg('E044',DOS,nom,'Facture d’achat · reprendre une commande',CPT_HP,'fenêtre','La fenêtre « Reprendre une commande » dans la saisie d’une facture d’achat de Mobilteile Großhandel GmbH : la commande BC-MTR-2027-000002 et sa ligne non reçue.','achats-et-stock.md l. 113')
    s=nettoyer(lire(DEP044)); s=titre(s,'Facture d’achat · commande reprise'); s=marques(s)
    m=main_de(s)
    k='name="bc"'
    m2=re.sub(r'(<label class="fi-fld[^>]*><span class="lb">N° du bon de commande</span><span class="fi-in"><input[^>]*?)value=""',r'\1value="BC-MTR-2027-000002"',m,count=1)
    if m2==m:
        i=m.find('N° du bon de commande'); print(m[i-100:i+500]); raise SystemExit('champ bon de commande introuvable')
    m=apres_banniere(m2,'<b>Commande reprise.</b> La facture d’achat reprend les lignes non reçues de la commande BC-MTR-2027-000002, dont le numéro est recopié dans « N° du bon de commande ».')
    s=remplace_main(s,m)
    s=bande(s,[li_nouveau('Facture d’achat · commande reprise','la saisie de la facture d’achat après « Reprendre la commande » : la ligne non reçue SMS-A15 · 4 et le numéro BC-MTR-2027-000002 dans « N° du bon de commande »','achats-et-stock.md l. 113'),
      li_ajout('la facture d’achat reprend les lignes non reçues de la commande, chaque ligne visant la sienne, et recopie son numéro dans le champ du bon de commande (achats-et-stock.md l. 113).')])
    ecrire(DOS,ap,s); liens(ap)
    enreg('E044',DOS,ap,'Facture d’achat · commande reprise',CPT_HP,'après','La saisie de la facture d’achat après la reprise : la ligne non reçue et le numéro de la commande dans « N° du bon de commande ».','achats-et-stock.md l. 113')

# ---------------- E148 : liste des commandes ----------------
def e148():
    nom='N5.4-liste-commandes-fournisseur'
    s=fiche_base('images-module-1d/images-module-05-E5.4-liste-achats.html','Commandes au fournisseur')
    mod=nettoyer(lire('images-module-05/N5.11-commandes.html'))
    s=remplace_main(s,main_de(mod)); s=css_du_modele(s,mod)
    s=bande(s,[li_nouveau('Commandes au fournisseur','la liste qu’ouvre « Commandes » de la liste des factures d’achat : chaque commande avec son numéro, son fournisseur, sa date, ses lignes et son état','achats-et-stock.md l. 113'),
      li_ajout('la commande se prépare dans un établissement « Revente d’articles », par qui peut créer une facture d’achat ; elle est brouillon, envoyée, reçue en partie, reçue ou annulée (achats-et-stock.md l. 113).'),
      li_ajout('l’envoi lui donne un numéro de la série « BC » de l’établissement et de l’année ; la commande ne fait ni stock, ni TVA, ni écriture, ni total (achats-et-stock.md l. 113).')])
    ecrire(DOS,nom,s)
    liens(nom,('Nouvelle commande','05:N5.12-nouvelle-commande'),('Voir BC-MTR-2027-000001','05:N5.14-commande'))
    enreg('E148',DOS,nom,'Commandes au fournisseur · liste',CPT_HP,'menu','La liste des commandes au fournisseur : BC-MTR-2027-000001 à Caisse Pro Solutions, envoyée le 03/12/2027.','achats-et-stock.md l. 113')

# ---------------- E125 : rattacher à un modèle ----------------
DEP125='images-module-1d/images-module-05-E5.2-fiche-produit-mouvements.html'
def e125():
    nom='N5.2-rattacher-fiche-produit-modele-declinaisons'
    mod=nettoyer(lire('images-module-05/N5.10-noter-le-paiement.html'))
    corps=('<p class="mention">Fiche <b>Carte microSD 128 Go</b><small>SD-128 · Caisse Pro Solutions</small></p>'
     '<div class="champ"><label class="champ__libelle" for="r-modele">Nom du modèle</label><input class="champ__saisie" id="r-modele" name="r-modele" type="text" value="Carte microSD" aria-describedby="r-modele-aide"><p class="champ__aide" id="r-modele-aide">Un nom déjà pris dans l’établissement, sans tenir compte de la casse ni des accents, rattache la fiche à ce modèle ; sinon le modèle est créé.</p></div>'
     '<div class="alerte alerte--info" role="status">'+svg(D_OK,18)+'<div class="alerte__texte"><p>Une seule fiche par taille et couleur dans un modèle. Rattacher la fiche ne change rien à ses documents ni à son stock ; elle s’en détache quand on veut.</p></div></div>')
    v=('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone">'+svg(D_PAPIER,22)+'</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Rattacher à un modèle</h2><p class="fenetre__sous-titre">Produit SD-128 · Carte microSD 128 Go</p></div><button aria-label="Fermer" class="bouton-fermer" type="button">'+svg(D_X,20)+'</button></div><div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Rattacher</a></div></section></div>')
    s=fiche_base(DEP125,'Rattacher une fiche de produit à un modèle'); s=css_du_modele(s,mod)
    s=inserer_fenetre(s,v)
    s=bande(s,[li_nouveau('Rattacher à un modèle','la fenêtre qu’ouvre « Rattacher à un modèle » de la fiche d’un produit : le nom du modèle, existant ou à créer','catalogue.md l. 52'),
      li_ajout('un modèle regroupe les fiches de produit qui ne diffèrent que par leur taille et leur couleur, une seule fiche par taille et couleur ; son nom est unique dans l’établissement sans tenir compte de la casse ni des accents (catalogue.md l. 52).'),
      li_ajout('une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock ; le modèle n’a ni prix, ni stock, ni TVA (catalogue.md l. 52).')])
    ecrire(DOS,nom,s)
    ap=nom+'-apres'
    liens(nom,('Fermer','depart'),('Annuler','depart'),('Rattacher','05:'+ap),('Nom du modèle','affichage'))
    enreg('E125',DOS,nom,'Produit · rattacher à un modèle',CPT_HP,'fenêtre','La fenêtre « Rattacher à un modèle » de la fiche de SD-128 : nom du modèle, existant ou créé, une seule fiche par taille et couleur.','catalogue.md l. 52')
    s=nettoyer(lire(DEP125)); s=titre(s,'Produit · fiche rattachée à un modèle'); s=marques(s)
    m=main_de(s)
    m=re.sub(r'<dt>Modèle</dt><dd><span class="ph">—</span> <button class="fi-lk" type="button">Rattacher à un modèle</button></dd>','<dt>Modèle</dt><dd>Carte microSD</dd>',m,count=1)
    assert 'Carte microSD</dd>' in m
    m=apres_banniere(m,'<b>Fiche rattachée.</b> Le produit SD-128 fait partie du modèle « Carte microSD » : ses documents et son stock ne changent pas.')
    s=remplace_main(s,m)
    s=bande(s,[li_nouveau('Produit · fiche rattachée à un modèle','la fiche de SD-128 après « Rattacher » : le champ « Modèle » dit « Carte microSD »','catalogue.md l. 52'),
      li_ajout('rattacher une fiche à un modèle ne change rien de ses documents ni de son stock (catalogue.md l. 52).')])
    ecrire(DOS,ap,s); liens(ap)
    enreg('E125',DOS,ap,'Produit · fiche rattachée',CPT_HP,'après','La fiche de SD-128 après « Rattacher » : « Modèle » dit « Carte microSD », bandeau de réussite.','catalogue.md l. 52')
if __name__=='__main__':
    for f in (e186,e044,e148,e125): f(); print(f.__name__)
