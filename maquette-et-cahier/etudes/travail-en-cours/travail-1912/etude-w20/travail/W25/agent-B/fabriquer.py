import json,re
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/'
reste=json.load(open(W+'reste-B.json',encoding='utf8'))
out=[]
def P(x,decision,raison,**kw):
    d={'partie':x['partie'],'page':x['page'],'index':x['i'],'libelle':x['libelle'],'decision':decision}
    d.update(kw); d['raison']=raison
    out.append(d)
for x in reste:
    n,pg,i,l,z=x['partie'],x['page'],x['i'],x['libelle'],x['zone']
    if n=='10' and l=='Enregistrer':
        what='le nom' if i==12 else 'l’adresse e-mail de contact'
        P(x,'a_dessiner','« Enregistrer » '+what+' du profil écrit au serveur (connexion-et-securite.md l. 53 : chacun change lui-même son nom, son adresse e-mail et son mot de passe dans son profil, en donnant son mot de passe actuel) ; aucune page ne montre le profil d’un vendeur ni d’un compte de sa famille après l’enregistrement',
          ecran='Profil du vendeur N. Roux (Montreuil · Croix-de-Chavaux) : la fenêtre qui demande son mot de passe actuel pour enregistrer le changement du '+('nom' if i==12 else 'l’adresse e-mail de contact')+', puis le profil avec la valeur enregistrée et sa confirmation')
    elif n=='11' and l.startswith('MO MOBILE EXPRESS'):
        if pg.startswith('N11.1-accueil'):
            P(x,'affichage','le bloc de la société en haut du menu mène à l’accueil « Bonjour » de la société, qui est la page courante : rien ne change')
        else:
            P(x,'page','le bloc de la société en haut du menu ramène à l’accueil « Bonjour » de l’expert-comptable déclaré, même compte',cible='N11.1-accueil-societe-vu-expert-comptable-declare-c-ma',au_plus_proche=False)
    elif n=='11' and pg.startswith('N11.1-banque'):
        if l=='Affecter' and i==22:
            P(x,'hors','« Affecter » une opération « À affecter » à la facture que PILIQI propose : la fenêtre « Affecter une opération » dessinée pour le côté cabinet (le propriétaire de la société a la sienne, de l’autre côté) (comptabilite-cloture-banque-et-tresorerie.md l. 36)',cible_hors='16:N16.4-fenetre-affecter-operation-cote-cabinet',au_plus_proche=True)
        elif l=='Affecter' and i in (27,30,31):
            P(x,'hors','« Affecter » une opération à classer (compte d’attente 4711) : la fenêtre « Affecter une opération » du côté cabinet, qui affecte ou sort du 4711 (comptabilite-cloture-banque-et-tresorerie.md l. 40)',cible_hors='16:N16.4-fenetre-affecter-operation-cote-cabinet',au_plus_proche=True)
        elif l=='Affecter':
            P(x,'a_dessiner','« Affecter » un remboursement à rapprocher à une opération de la banque : aucune page du côté cabinet ne le montre (le propriétaire de la société a « Affecter un remboursement », de l’autre côté) (comptabilite-cloture-banque-et-tresorerie.md l. 38 ; comptabilite.md l. 64)',
              ecran='La fenêtre « Affecter un remboursement » ouverte par l’expert-comptable déclaré depuis « Remboursements à rapprocher » de la banque de SAS Mobile Express : le remboursement, l’opération de débit du même montant proposée, et le bouton qui les affecte')
        else:
            P(x,'a_dessiner','« Contre-passer l’affectation » d’une opération déjà affectée : aucune page du côté cabinet ne montre ce geste (le propriétaire de la société a sa page, de l’autre côté) (demandes-repetees.md l. 20 : l’affectation d’une opération de banque et sa contre-passation portent chacune leur jeton et le journal d’audit)',
              ecran='La fenêtre « Contre-passer l’affectation » ouverte par l’expert-comptable déclaré sur une opération de la banque de SAS Mobile Express déjà affectée : l’opération et ses écritures, le motif, et le bouton qui contre-passe')
    elif n=='11' and re.match(r'(FAC|PAI)-',l):
        if l.startswith('FAC'):
            P(x,'hors','le numéro d’une facture, dans la colonne « Pièce » du grand livre, ouvre la facture ; côté cabinet, la fenêtre « Facture » du journal des ventes (cabinet-hors-des-etablissements.md l. 23), même écran pour l’expert-comptable déclaré (qui a les mêmes droits que le cabinet lié)',cible_hors='14:R14.1-fenetre-facture',au_plus_proche=True)
        else:
            P(x,'hors','le numéro d’un paiement, dans la colonne « Pièce » du grand livre, ouvre ses encaissements ; côté cabinet, la fenêtre « Encaissements » du journal des encaissements (cabinet-hors-des-etablissements.md l. 23), même écran pour l’expert-comptable déclaré',cible_hors='14:R14.1-fenetre-encaissements',au_plus_proche=True)
    elif n=='12' and l=='Livre de police':
        P(x,'page','l’onglet « Livre de police » de « Stock et occasions » ouvre le livre de l’espace de la société, dessiné pour un autre propriétaire de société (livre-de-police-et-occasion.md l. 22 : le propriétaire lit le livre avec les identités)',cible='E12.2-livre-societe',au_plus_proche=True)
    elif n=='18' and l=='Ouvrir la décision':
        P(x,'page','« Ouvrir la décision » ouvre la fenêtre de lecture de la décision déposée en PDF, dessinée côté société (missions-du-cabinet.md l. 34)',cible='E18.2-apercu-document-juridique-depose-societe',au_plus_proche=True)
    elif n=='18' and l=='Ouvrir':
        # NB 45 et 47 : récépissés ; SR 52 et NB 46 : procès-verbal / décision
        if (pg.startswith('N18.3-juridique-espace-nb') and i in (45,47)):
            P(x,'a_dessiner','« Ouvrir » le récépissé de dépôt au greffe (PDF) : seule la fenêtre de lecture de la décision des associés est dessinée côté société, aucune ne montre un récépissé (missions-du-cabinet.md l. 36)',
              ecran='La fenêtre de lecture du récépissé de dépôt des comptes 2026 au greffe (PDF déposé), vue par un administrateur : date et numéro du récépissé, nature « Récépissé de dépôt », et « Fermer »')
        else:
            P(x,'page','« Ouvrir » le procès-verbal ou la décision déposée : la fenêtre de lecture du document juridique déposé, dessinée côté société (missions-du-cabinet.md l. 34)',cible='E18.2-apercu-document-juridique-depose-societe',au_plus_proche=True)
    elif n=='19' and pg=='E19.1-produits' or n=='19' and pg.startswith('E19.1-produits-') and l=='Nouveau modèle':
        P(x,'page','« Nouveau modèle » ouvre le formulaire « Nouveau modèle » (nom, référence, catégorie), dessiné pour un autre responsable d’établissement (catalogue.md l. 52)',cible='N19.12-fiche-modele-vide',au_plus_proche=True)
    elif n=='19' and l.startswith('Exporter'):
        P(x,'affichage','télécharge un export de la liste (CSV ou Excel) : un fichier, aucun écran de plus, comme sur la page jumelle E19.1-produits')
    elif n=='19' and l=='Rattacher':
        P(x,'affichage','« Rattacher » dans la fenêtre dont la page montre déjà le refus (« Ce modèle a déjà une déclinaison Noir ») : avec les mêmes choix, le geste redonne ce même refus, sans autre écran (catalogue.md l. 52)')
    elif n=='19' and pg=='N19.12-fiche-modele-detacher' and z=='contenu':
        P(x,'affichage','« Détacher » une déclinaison ouvre la fenêtre de confirmation, déjà ouverte sur cette page (pour la déclinaison Bleu) : même fenêtre, autre ligne, aucun écran de plus')
    elif n=='19' and pg=='N19.12-fiche-modele-detacher' and z=='fenetre':
        P(x,'a_dessiner','« Détacher » confirme le détachement de la déclinaison Bleu : la fiche, ses documents et son stock ne changent pas, mais le modèle n’a plus que 2 déclinaisons ; aucune page ne montre ce résultat (catalogue.md l. 52)',
          ecran='La fiche du modèle « Coque cuir iPhone 15 » après le détachement de la déclinaison Bleu : 2 déclinaisons (Noir, Marron), la confirmation du détachement, et le produit Bleu redevenu un produit seul dans la liste')
    elif n=='19' and l=='Reprendre une commande':
        P(x,'hors','« Reprendre une commande » ouvre le choix d’une commande du fournisseur dans la saisie de la facture d’achat, comme sur les autres pages de saisie d’une facture d’achat (achats-et-stock.md l. 113 : la commande au fournisseur)',cible_hors='05:N5.5-reprise-commande-fournisseur-dans-saisie-facture',au_plus_proche=True)
    elif n=='19' and l=='Ajouter le lot':
        P(x,'affichage','« Ajouter le lot » ajoute la ligne du lot d’occasion dans la saisie de la facture : change la page seulement, comme sur les pages jumelles')
    elif n=='19' and pg.startswith('N19.13') and l=='Créer':
        P(x,'hors','« Créer » dans la saisie encore vide (ni fournisseur, ni numéro de facture du fournisseur, ni ligne) est refusé : le refus « numéro et date de la facture du fournisseur exigés » est dessiné pour un autre responsable d’établissement',cible_hors='05:E5.5-mentions-et-refus',au_plus_proche=True)
    elif n=='19' and l=='Retour d’un ticket':
        P(x,'hors','« Retour d’un ticket » ouvre la fenêtre « Retrouver un ticket » de la caisse, dessinée pour un autre responsable d’établissement, comme sur les autres pages de caisse',cible_hors='06:N6.2-retrouver-un-ticket',au_plus_proche=True)
    elif n=='19' and l in ('Client comptoir','Chercher un client'):
        P(x,'affichage','choix ou recherche du client dans la vente en cours : s’ouvre sur place, change l’écran de la vente seulement, comme sur les autres pages de caisse')
    elif n=='19' and l in ('Déplacer','Supprimer','Ajouter un mode de paiement'):
        P(x,'affichage','ajoute, retire ou déplace une ligne du formulaire de la vente : affichage seul, comme sur les autres pages de caisse')
    elif n=='21' and pg.startswith('F21.1-206') and re.match(r'2027-\d+$',l):
        P(x,'hors','le numéro d’ordre d’un rachat ouvre le rachat ; le cabinet le lit dans « Ventes et achats », avec son bon signé (cabinet-hors-des-etablissements.md l. 19) : la fenêtre du rachat dessinée pour le cabinet, comme « Fiche du rachat » sur la même ligne',cible_hors='14:R14.1-fenetre-rachat',au_plus_proche=True)
    elif n=='21' and pg.startswith('N21.8-apres-votre-depart-donnees-activite-effacees'):
        P(x,'laisser','page « Après votre départ » d’une société effacée (donnees-personnelles.md l. 49 à 51 : il ne reste que sa ligne, son compte est vidé en « Compte effacé ») dessinée avec le menu et l’en-tête d’une société vivante, boutons actifs (aucun n’est grisé ni marqué refusé) : aucun écran n’existe pour ce compte et la page ne montre pas le geste refusé ; à l’éditeur de dire si ce menu doit rester sur cette page ou s’y montrer inactif')
    else:
        P(x,'laisser','non classé : '+n+' '+pg+' '+l)
json.dump(out,open(W+'propositions-B.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
import collections
print(len(out),collections.Counter(d['decision'] for d in out))
