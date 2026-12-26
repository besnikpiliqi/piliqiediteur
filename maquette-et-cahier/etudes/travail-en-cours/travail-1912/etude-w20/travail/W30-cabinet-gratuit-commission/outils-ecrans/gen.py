import re,csv,os,collections
from an import *
T='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail'
W30=T+'/W30-cabinet-gratuit-commission'
w29={}
for l in open(T+'/W29-proprietaire-vend/releve-maquette.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)==3: w29[c[0]]=c[2]
def court29(t):
    if '« Caisse » ajouté' in t: return 'entrée « Caisse » au menu'
    if 'Votre vente' in t: return 'étape « Votre vente » de la frise'
    if 'Nouvelle facture' in t: return 'geste « Nouvelle facture »'
    return t[:90]

def P(court):
    """court : 'm24/N24.1-abonnement-actif' -> chemin courant (copie de images-module-1d préférée)."""
    mod,nom=court.split('/',1)
    if mod=='site-public':
        f='site-public/%s.html'%nom; assert f in d,f; return f
    n=mod[1:]
    c=['images-module-1d/images-module-%s-%s.html'%(n,nom),'images-module-%s/%s.html'%(n,nom)]
    for f in c:
        if f in d: return f
    raise SystemExit('introuvable : '+court)

lignes=collections.OrderedDict()  # chemin -> (groupe, famille, nature, changement)
def add(g,fam,nature,texte,*pages):
    for p in pages:
        f=p if p.startswith('/') else (p if p in d else P(p))
        if f in lignes: raise SystemExit('doublon '+f)
        lignes[f]=(g,fam,nature,texte)

# ---------------- (a) carte et abonnement d'une société
BULLE='bulle du forfait : « Paiement d’une facture par lien : 0,20 € HT par paiement, en plus des frais de Stripe »'
add('a','Fenêtre des fonctions','image',
 'carte : case « Paiement par lien » (20 €) ôtée, huit fonctions ; la ligne du paiement par lien passe dans le forfait ; '+BULLE+' ; plus de ligne « Paiement par lien : déjà dans votre formule » à cocher',
 'm24/N24.10-changer-votre-formule-fenetre','m24/N24.10-prendre-plus-de-factures-a-l-annee','m24/N24.14-changer-votre-formule-prendre-la-complete')
add('a','Fenêtre des fonctions','image',
 'fenêtre du forfait propre : case « Paiement par lien » ôtée des fonctions à ajouter ; '+BULLE,
 'm24/N24.10-changer-votre-formule-formule-propre')
add('a','Fenêtre des fonctions','image',
 'devient la confirmation d’un retrait (carte) : le bloc « « Paiement par lien » : liens déjà envoyés payables » tombe, la fonction ne se retire plus',
 'm24/N24.10-changer-votre-formule-sous-la-complete')
add('a','Fenêtre des fonctions','image',
 'refus sur un poste reconnu : le fond (liste des fonctions) suit la carte à huit fonctions, sans « Paiement par lien » ; '+BULLE,
 'm24/N24.10-changer-votre-formule-refus-poste-reconnu')
add('a','Premières étapes et invitation','image',
 'huit fonctions à cocher, sans « Paiement par lien » ; '+BULLE,
 'm24/N24.11-premieres-etapes-votre-formule')
add('a','Premières étapes et invitation','bande',
 'annotation : la liste des fonctions proposées n’a plus « Paiement par lien » (image à vérifier au dessin)',
 'm24/N24.11-societe-invitee-par-son-cabinet')
add('a','Premières étapes et invitation','image',
 'invitation du cabinet : ligne « Le paiement par lien » ôtée de « Ce qu’il vous faut » et des fonctions ; '+BULLE,
 'm13/N13.5-invitation-du-cabinet')
add('a','Premières étapes et invitation','image',
 '« Votre abonnement commence » (SARL Boulangerie des Quais, qui ne prend pas le paiement par lien dans les données de la carte) : « Formule Complète » devient forfait et fonctions, aucune ligne « Paiement par lien », montants de la carte inchangés par la décision (82,00 € HT avec « Votre comptable ») ; bulle du forfait',
 'm13/N13.5-invitation-du-cabinet-votre-abonnement-commence')
add('a','Premières étapes et invitation','image',
 '« Votre abonnement commence » sans « Votre comptable » (SARL Boulangerie des Quais, 67,00 € HT à la carte) : aucune ligne « Paiement par lien » ; montants inchangés par la décision ; '+BULLE,
 'm13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete')
add('a','Premières étapes et invitation','image',
 'résumé des fonctions choisies (SAS Brasserie du Quai, toutes) : ôter « Paiement par lien » ; total inchangé (plafond 79 €)',
 'm24/E24.1-verification-validee-abonnement-proprietaire','m24/E24.1-verification-validee-abonnement-administrateur')

ABO='page « Abonnement » : la mention « … votre comptable et le paiement par lien » de la formule disparaît ; à la carte, aucune ligne « Paiement par lien » (20 €) dans les fonctions ni dans le détail ; ligne « Plafond de 79 € » : −3,00 € au lieu de −23,00 € pour un mois entier, à recalculer à l’année ou au prorata ; totaux inchangés (société aux neuf fonctions des données de la carte : forfait et huit fonctions font encore 82,00 €, plafond toujours atteint) ; '+BULLE
add('a','Page « Abonnement »','image',ABO,*['m24/N24.1-abonnement-'+x for x in (
 'actif','a-l-annee','annee-qui-se-renouvelle','au-dela-du-nombre','baisse-a-venir','carte-expire','en-retard','mandat-revoque',
 'nombre-de-factures-proche','paiement-echoue','poste-reconnu','prix-annonce','resiliation-a-venir','resiliee',
 'suspendue-par-l-editeur','suspendue-pour-impaye','suspension-annoncee')])
add('a','Page « Abonnement »','image',ABO,'m24/N24.1-abonnement-vue-de-l-administrateur')
add('a','Page « Abonnement »','image',
 'forfait propre (Logistique Rivage) : pas de ligne « Paiement par lien » à retirer des fonctions gardées ; '+BULLE,
 'm24/N24.1-abonnement-formule-propre')
add('a','Page « Abonnement »','image',
 'fenêtre du paiement à l’année / au mois : liste des fonctions sans « Paiement par lien » ; lignes et plafond recalculés (total inchangé) ; '+BULLE,
 'm24/N24.13-passer-a-l-annee-fenetre','m24/N24.13-revenir-au-mois-fenetre')
FOND='fenêtre inchangée ; fond (page « Abonnement ») sans ligne « Paiement par lien », plafond recalculé, '+BULLE
add('a','Fonds des fenêtres de paiement et de résiliation','image',FOND,*['m24/'+x for x in (
 'N24.3-fenetre-carte','N24.3-fenetre-code-incorrect','N24.3-fenetre-prelevement-sepa','N24.3-regler-maintenant-choix',
 'N24.3-regler-maintenant-rien-a-payer','N24.3-regler-maintenant-virement',
 'N24.4-resilier-a-l-annee','N24.4-resilier-date-future','N24.4-resilier-fenetre','N24.4-resilier-refus-code','N24.4-resilier-refus-nom',
 'N24.4-resilier-refus-poste-reconnu','N24.5-reactiver-fenetre','N24.5-reactiver-refus-societe-effacee','N24.5-reactiver-refus-societe-revoquee')])
add('a','Factures de PILIQI','conditionnel',
 'liste « Factures de PILIQI » : le retrait des 20 € ne change aucun montant (sociétés au plafond ; la ligne par fonction est dans le PDF, à la carte) ; la facture des commissions s’ajouterait à la liste (PO6)',
 'm24/N24.6-avoir-de-piliqi','m24/N24.6-facture-de-l-annee','m24/N24.6-facture-de-piliqi-deux-territoires','m24/N24.6-facture-factures-au-dela','m24/N24.6-facture-hausse-en-cours-d-annee')
add('a','Factures de PILIQI','image',
 'liste « Factures de PILIQI » : la facture mensuelle des commissions s’y ajoute (forme selon PO6) ; montants d’abonnement inchangés par le retrait des 20 €',
 'm24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du')
add('a','Conditions générales','image',
 'texte : huit fonctions au lieu de neuf, paiement par lien dans le forfait ; article nouveau sur la commission de 0,20 € HT par paiement réussi (qui la paie, quand, comment elle est prise et facturée, remboursement et contestation selon PO2, changement du montant selon PO9)',
 'm24/E24.9-conditions-generales-abonnement','m24/N24.9-apercu-pdf-version-conditions-generales','m2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20','m2b/N24.9-apercu-pdf-version-acceptee-conditions-generales')
add('a','Conditions générales','image',
 'annonce d’un changement des conditions : le texte à la carte (huit fonctions, commission) ; à aligner sur la nouvelle version',
 'm24/E24.9-conditions-changent-prix')
add('a','Pages légales','image',
 'phrase sur le compte Stripe de plateforme (« ne sert qu’à connecter le compte de votre société et à y agir pour elle ») : il prélève aussi la commission de PILIQI ; données de la commission et leur conservation',
 'm2b/N10-politique-de-confidentialite')
CARTE=T+'/carte/proposition-stock/abonnements-a-la-carte-v9-stockage.html'
lignes[CARTE]=('a','Page de la carte','image','page v9 montrée à l’éditeur : case « Paiement par lien · 20 € HT » et sa ligne du tableau des prix ôtées ; ligne « Paiement par lien » ajoutée dans « Dans votre forfait » avec sa bulle des 0,20 € HT ; « neuf fonctions » devient huit ; calculateur : toutes les fonctions 79,00 € (82,00 € sans le plafond, au lieu de 102,00 €) ; notes de travail de la page à réécrire')

# ---------------- (b) paiement par lien dans un établissement
PILIQI='en-tête : « PILIQI ne le touche jamais et ne prend rien dessus » devient faux ; dire la commission de PILIQI de 0,20 € HT par paiement, en plus des frais de Stripe, sans supplément pour le client payeur'
rx=re.compile(r'ne prend rien dessus')
dessus=[f for f in C if rx.search(d[f]['v']+d[f]['c'])]
for f in sorted(dessus):
    lignes[f]=('b','Page « Paiement en ligne » et compte Stripe','image',PILIQI)
def maj(f,suite,fam=None):
    f=P(f) if f not in d else f
    if f in lignes:
        g,fa,n,t=lignes[f]; lignes[f]=(g,fam or fa,n,t+' ; '+suite)
    else:
        lignes[f]=('b',fam,'image',suite)
for x in ('m23/N23.6-fenetre-brancher-le-compte','m23/N23.8-fenetre-brancher-le-compte-de-la-societe'):
    maj(x,'fenêtre de connexion : annoncer le coût (0,20 € HT par paiement réussi, plus les frais de Stripe) avant « Continuer vers Stripe », et faire accepter la condition','Page « Paiement en ligne » et compte Stripe')
for x in ('m23/N23.11-confirmer-le-compte-stripe','m23/N23.11-confirmer-le-compte-stripe-nom-different'):
    maj(x,'confirmation du compte : rappeler la commission de 0,20 € HT par paiement','Page « Paiement en ligne » et compte Stripe')
COUT='annoncer le coût avant de créer ou d’envoyer le lien : « Chaque paiement par ce lien coûte 0,20 € HT à votre société, en plus des frais de Stripe » (rien n’est ajouté au montant du client) ; qui le voit : PO8'
add('b','Annonce du coût avant un lien','image',COUT,
 'm23/E23.1-fiche-facture-fenetre-lien-cree','m23/E23.1-fiche-facture-fenetre-nouveau-lien','m23/E23.3-facture-envoyer-par-e-mail-lien','m23/E23.3-facture-relancer-lien',
 'm06/E6.11-paiement-en-ligne-lien-et-qr-code','m06/E6.11-paiement-en-ligne-envoyer-par-e-mail')
add('b','Annonce du coût avant un lien','image',COUT+' ; l’annotation ne dit plus « dans la Complète » / « avec « Paiement par lien » »','m06/E6.11-paiement-en-ligne-choisi')
add('b','Annonce du coût avant un lien','bande','annotation : « dans la Complète, hors d’elle il ne se montre pas » devient « dans le forfait » ; image inchangée','m06/E6.11-paiement-en-ligne-sans-compte-stripe')
add('b','Refus qui tombe','image','page retirée : « Il demande la formule Complète » (la carte disait « la fonction « Paiement par lien » ») devient : le paiement par lien est dans le forfait, il demande un compte Stripe connecté, 0,20 € HT par paiement','m06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen')
FAIT='paiement réussi : montrer la commission de 0,20 € HT prise sur ce paiement dans la section « Paiement en ligne » (proposition, à confirmer au dessin)'
add('b','Fiche d’une facture payée','image',FAIT,'m06/E6.11-paiement-en-ligne-paye')
REMB='remboursement ou contestation : dire ce que devient la commission (selon PO2) ; image touchée seulement si l’éditeur veut qu’elle se voie'
add('b','Remboursement et contestation','conditionnel',REMB,
 'm23/E23.1-fiche-facture-contestation','m23/E23.1-fiche-facture-remboursement-a-noter','m23/E23.8-rembourser-paiement-en-ligne','m23/E23.8-rembourser-prerempli-depuis-la-facture',
 'm23/EM23.1-email-paiement-en-ligne-conteste','m23/N23.13-contre-passer-un-paiement-en-ligne-fenetre')
VERS='versements : distinguer les frais de Stripe et la commission de PILIQI (colonne ou ligne « Commission PILIQI »), le net versé les retirant tous deux ; écriture de la commission (charge, TVA sur la facture de PILIQI) distincte des frais de Stripe en attente'
maj('m23/N23.1-versements',VERS,'Versements et banque')
add('b','Versements et banque','image',VERS,
 'm23/E23.7-banque-versements-du-prestataire','m23/E23.7-affecter-versement-du-prestataire-choix','m23/E23.7-affecter-versement-du-prestataire-charge','m23/E23.7-affecter-versement-du-prestataire-attente',
 'm23/N23.7-banque-societe-apres-affectation-versement-strip','m23/N23.10-banque-versement-du-compte-de-la-societe')
add('b','Versements vus par le cabinet','image','écran du cabinet (dossier d’un client lié) : '+VERS,
 'm23/R23.2-banque-versement-du-prestataire-a-affecter','m23/R23.2-banque-versement-du-prestataire-affecte','m26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte')

add('b','Annonce du coût avant un lien','conditionnel','fenêtre « Lien de paiement » en refus : si la ligne du coût est dans la fenêtre de création, elle est aussi au fond de ses refus',
 'm23/E23.1-lien-de-paiement-refus-compte-non-branche','m23/E23.1-lien-de-paiement-refus-devis','m23/E23.1-lien-de-paiement-refus-rien-a-payer','m23/E23.1-fiche-facture-lien-devis-signe-hors-etablissement')
add('b','Annonce du coût avant un lien','conditionnel','page « Intégrations » (là où le propriétaire connecte Stripe) : rappeler sous « Paiement en ligne » les 0,20 € HT par paiement réussi ; facultatif si le coût est annoncé dans la fenêtre de connexion',
 'images-module-1c/images-module-23-N23.5-integrations-administrateur.html','m23/N23.5-integrations-proprietaire')

# ---------------- (c) cabinet et son abonnement
GRAT='PILIQI gratuit pour toujours, sous condition d’au moins un client invité devenu société abonnée avec « Votre comptable »'
add('c','Page « Abonnement » du cabinet','image','page à refaire : plus de formule ni de montant (aujourd’hui « Étendue », 86,00 € HT) ; '+GRAT+', son état (acquis ou non, depuis quand) ; les commissions du mois ; limites éventuelles selon PO11',
 'm24/N24.1-abonnement-cabinet')
add('c','Page « Abonnement » du cabinet','image','page à refaire (cabinet sans établissement ouvert : la ligne « Espace du cabinet » payante disparaît) ; '+GRAT,
 'm24/N24.1-abonnement-cabinet-espace-du-cabinet')
add('c','Fenêtres de l’abonnement du cabinet','image','à retirer ou réduire : « Changer votre formule et vos options » n’a plus d’objet si le cabinet est gratuit (options payantes restantes : PO11)',
 'm24/N24.1-fenetre-changer-votre-formule-vos-options-cabine','m24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres')
add('c','Fenêtres de l’abonnement du cabinet','image','à retirer : « Passer à l’année : 15 % de moins » sans objet quand rien ne se paie',
 'm24/N24.1-fenetre-passer-annee-cabinet-exemple','m24/N24.1-fenetre-passer-annee-cabinet-exemple-apres')
add('c','Fenêtres de l’abonnement du cabinet','image','résiliation d’un abonnement gratuit : texte des effets (rien à rembourser ni à payer, commissions dues) ; à vérifier si le geste reste',
 'm24/N24.1-fenetre-resilier-abonnement-cabinet-exemple','m24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres')
add('c','Factures de PILIQI du cabinet','image','plus de facture d’abonnement : facture(s) des commissions (0,20 € HT par paiement) ou état vide « Aucune facture »',
 'm24/N24.1-onglet-factures-piliqi-cabinet-exemple')
add('c','Moyen de paiement du cabinet','image','fenêtre sans objet si la commission est retenue par Stripe (PO3) ; sinon elle reste, avec le texte « seules les commissions se paient »',
 'm24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple')
BAN='bandeau ou « À faire » « Ajoutez un moyen de paiement à votre abonnement avant le 15/12/2027 » (Cabinet Exemple) à retirer : le cabinet ne paie plus d’abonnement (sauf si PO3 b)'
add('c','Accueil et menus du cabinet','image',BAN+' ; accueil : l’état de la gratuité se montre ici ou dans « Vos étapes »','m24/R24.2-accueil-du-cabinet-menu-et-a-faire')
add('c','Accueil et menus du cabinet','image',BAN,
 'm25/R25.2-menu-du-cabinet-assistance-de-piliqi','m26/N26.1-revue-annuelle-vigilance-dossier-cabinet','m26/N26.2-maintenance-bandeau-cabinet','m26/N26.3-trop-de-demandes-cabinet','m26/N26.4-connexion-cabinet-perdue',
 'm26/R26.1-menu-du-compte-du-cabinet-informations-legales','m26/R26.1-menu-du-compte-du-cabinet-ouvert','m26/R26.2-carte-de-notification-cabinet-ouverture-de-session','m26/R26.2-carte-de-notification-cabinet-trois-cartes','m26/R26.2-carte-de-notification-cabinet-une-carte')
add('c','Accueil et menus du cabinet','image','accueil « Espace du cabinet » : dire la gratuité et sa condition (étape ou carte)','m24/R24.2-accueil-du-cabinet-espace-du-cabinet')
add('c','Accueil et menus du cabinet','image','étape « Inviter vos clients » : dire que l’invitation d’un client qui s’abonne avec « Votre comptable » rend PILIQI gratuit pour le cabinet (et ce qui reste fermé avant, selon PO5)','m13/R13.1-accueil-sans-dossier')
add('c','Invitation d’un client','image','texte « Votre client paie son propre abonnement » : ajouter la condition de gratuité ; « formule Complète » devient « « Votre comptable » » (carte)',
 'm24/R24.1-inviter-sur-piliqi-qui-paie','m24/R24.1-dossiers-invitations-envoyees-qui-paie','m24/N24.14-dossiers-invitation-en-attente','m24/N24.1-retrait-invitation-envoyee-cabinet-confirmation','m24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres')
add('c','Invitation d’un client','image','fenêtre « Inviter sur PILIQI » : ajouter la condition de gratuité, comme R24.1','m13/R13.3-inviter-sur-piliqi')
add('c','Inscription d’un cabinet','conditionnel','dire « PILIQI gratuit pour un cabinet » et sa condition à l’inscription (à vérifier : PO5)','m2/A2-inscription-cabinet')
add('c','Inscription d’un cabinet','conditionnel','au choix « Cabinet d’expertise comptable » : annoncer la gratuité et sa condition (W28 n° 7 ; PO5)','m03/F3.7-la-societe-type-de-societe')
add('c','Établissement d’un cabinet','conditionnel','menu de l’établissement où le cabinet facture ses honoraires : entrée « Paiement en ligne » à ajouter (cabinets.md : « paiement en ligne selon son abonnement »), si le cabinet encaisse par lien (PO4)','m26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses')
SP17=T+'/W28-abonnement/page/SP17-abonnement-des-cabinets.html'
lignes[SP17]=('c','Proposition SP17 (hors maquette)','image','à refaire : « 0 € HT » devient gratuit pour toujours sous la condition du client abonné (et non « pour tout cabinet vérifié à l’Ordre ») ; retirer 3 membres, 20 Go, 5 € par 100 Go, factures en plus, à l’année et le simulateur tant que PO11 n’est pas tranché ; paiement par lien : 0,20 € HT par paiement en plus des frais de Stripe ; question « Pourquoi pas de commission ? » à renommer (elle parle d’argent versé au cabinet) ; « 3 mois offerts » au client à re-trancher')

# ---------------- (d) espace de l'éditeur
add('d','Forfait propre','image','liste des fonctions comprises : huit cases, sans « Paiement par lien » (il est dans le forfait)','m25/N25.21-ecrire-formule-propre')
add('d','Forfait propre','bande','récapitulatif et fiche : aucune fonction « Paiement par lien » à nommer ; annotation à vérifier (Logistique Rivage ne l’avait pas)',
 'm25/N25.21-geste-formule-propre-en-attente','m25/N25.21-geste-formule-propre-refus-meme-operateur','m25/N25.21-fiche-abonnement-formule-propre-en-vigueur')
add('d','Fiche d’une société','image','« Forfait + 9 fonctions » devient 8 (carte) ; accès aux commissions de la société (lien vers l’écran des commissions), sans montant sur la fiche (administration-de-l-editeur.md l. 97 : « jamais […] un montant »)','m25/N25.4-fiche-societe-validee-abonnement')
add('d','Fiche d’une société','bande','annotation : la fiche montre le forfait et les fonctions prises, huit au plus','m25/N25.21-fiche-abonnement-sans-formule-propre')
add('d','Abonnements et factures','image','vue du mois : la facture d’abonnement du Cabinet Exemple (103,20 € TTC) disparaît, des factures de commissions apparaissent ; compteurs du mois à revoir ; entrée vers l’écran des commissions (onglet ou menu, PO7)','m25/N25.16-vue-du-mois')
add('d','Abonnements et factures','conditionnel','facture vue par l’éditeur (totaux seuls, sans lignes à l’écran) : inchangée par le retrait des 20 € ; elle sert aussi à voir une facture de commissions (PO6)','m25/N25.16-facture-de-piliqi')
add('d','Abonnements et factures','conditionnel','avoir de PILIQI : doit aussi corriger une facture de commissions (selon PO2 et PO6)','m25/N25.16-avoir-de-piliqi')
add('d','Statistiques','image','fonctions comptées (carte) : huit, sans « Paiement par lien » ; aucun montant de commissions ici sauf décision (administration-de-l-editeur.md l. 69 : la page des statistiques compte « jamais un montant ni une ligne d’un vendeur »)','m25/N25.18-statistiques-jour')
add('d','Tableau de bord','conditionnel','bloc « commissions du mois » (nombre et total) sur le tableau de bord de l’éditeur, proposition','m25/N25.2-tableau-de-bord-administrateur')

# ---------------- (e) site public
add('e','Tarifs','image','page à refaire (carte) : huit fonctions ; « Paiement par lien » dans « Dans votre forfait » avec sa bulle « chaque paiement coûte 0,20 € HT, en plus des frais de Stripe » ; la phrase « vous payez vos commissions à Stripe » et « PILIQI ne touche jamais l’argent » à réécrire ; calculateur 82,00 € sans le plafond ; encart cabinet : gratuit sous condition','site-public/SP8-abonnements')
add('e','Accueil','image','« PILIQI ne touche jamais l’argent des paiements en ligne : vous payez vos commissions à Stripe » : dire aussi les 0,20 € HT de PILIQI par paiement ; « Quatre formules » (carte)','site-public/SP1-accueil')
add('e','Aide et contact','image','« Que coûte PILIQI ? » : ajouter les 0,20 € HT par paiement en ligne ; phrase sur les commissions de Stripe à compléter','site-public/SP10-aide-et-contact')
add('e','Ce que fait PILIQI','image','« Ce paiement est dans la formule Complète » devient : compris dans le forfait, 0,20 € HT par paiement, en plus des frais de Stripe','site-public/SP2-ce-que-fait-piliqi')
add('e','Aide','image','« Il demande la formule Complète » devient : compris dans le forfait, compte Stripe connecté, 0,20 € HT par paiement','site-public/SP16-aide-enregistrer-un-paiement-recu')
add('e','Cabinets','image','dire : PILIQI gratuit pour toujours pour un cabinet dès qu’un client qu’il invite est abonné avec « Votre comptable » ; clients hors de PILIQI gérés dans ses dossiers ; 0,20 € HT par paiement en ligne ; « Inscrire mon cabinet »','site-public/SP6-cabinets')
add('e','Cabinets','conditionnel','une phrase sur la gratuité du cabinet invitant, si le site en parle au client','site-public/SP13-avec-votre-comptable')

# écriture
for f in lignes: assert os.path.exists(f if f.startswith('/') else M+f),f
with open(W30+'/releve-ecrans.tsv','w',encoding='utf-8',newline='') as o:
    o.write('chemin\tgroupe\tchangement\n')
    for g in 'abcde':
        for f,(gg,fam,n,t) in lignes.items():
            if gg!=g: continue
            x='['+n+'] '+t
            if f in w29: x+=' ; [aussi W29 : '+court29(w29[f])+']'
            assert '\t' not in x and '\n' not in x
            o.write(f+'\t'+g+'\t'+x+'\n')
c=collections.Counter((v[0],v[2]) for v in lignes.values())
print(len(lignes),sorted(c.items()))
print('communes W29',[f for f in lignes if f in w29])

import pickle
pickle.dump((dict(lignes),{f:(d[f]['t'] if f in d else '') for f in lignes},{f:court29(w29[f]) for f in lignes if f in w29}),open('lignes.pkl','wb'))
