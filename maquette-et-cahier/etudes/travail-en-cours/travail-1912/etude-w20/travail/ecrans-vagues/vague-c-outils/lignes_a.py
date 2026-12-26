# Vague C, lots WCa à WCe. l(lot, sorte, motif, quoi, clés de règles, compte)
# motif 'mNN/debut' : page vivante dont le chemin abrégé commence ainsi ; '=...' : chemin abrégé exact ; '*' : joker.
R = {
 'meme': ('cabinets.md',15,'mêmes droits'), 'dec': ('cabinets.md',79,"n'ouvre jamais l'espace de la société"), 'dec80': ('cabinets.md',80,'« Accueil »'),
 'compta': ('cabinets.md',78,'le comptable ceux des membres'), 'gestes': ('cabinets.md',87,'comme dans un cabinet'), 'rempl': ('cabinets.md',88,'un seul, que le propriétaire remplace'),
 'edec': ('equipe-du-cabinet.md',79,'déclare un cabinet par son SIREN et une personne'), 'eroles': ('equipe-du-cabinet.md',80,'signataire n'), 'ebloc': ('equipe-du-cabinet.md',81,'Rien ne bloque son travail'), 'enb': ('equipe-du-cabinet.md',82,'Membres de votre cabinet comptable'), 'eprix': ('equipe-du-cabinet.md',83,'un compte ouvert sans membre ne se paie pas'), 'emon': ('equipe-du-cabinet.md',84,'sa dernière connexion'),
 'fact': ('cabinets.md',25,'« Facturer »'), 'etapes': ('cabinets.md',30,"liste d'étapes"), 'avant': ('cabinets.md',31,"n'invite, ne lie ni ne lit aucun client"),
 'accueil': ('cabinets.md',40,'Accueil : un seul'), 'vues': ('cabinets.md',43,'seul son propriétaire voit les invitations'),
 'sirene': ('cabinets.md',48,'répertoire Sirene'), 'limite': ('cabinets.md',96,'50'), 'gratuit': ('cabinets.md',97,'gratuit'),
 'voit': ('cabinets.md',99,'Ce que voit un cabinet'), 'etab': ('cabinets.md',100,'ni caisse, caisse personnelle'),
 'garde': ('cabinets.md',101,"factures d'honoraires"), 'soc': ('cabinets.md',102,"L'espace de sa société"),
 'refus': ('cabinets-suite.md',22,'Seul un client lié à votre cabinet'), 'permis': ('cabinets-suite.md',23,'Restent permis'),
 'inviter': ('cabinets-suite.md',27,'établissement de facturation'), 'texte': ('cabinets-suite.md',31,'utilise PILIQI gratuitement'),
 'mission': ('cabinets-suite.md',37,'refus de la mission'), 'quitter': ('cabinets-suite.md',49,'provisions'),
 'avis': ('cabinets-suite.md',52,'quitte PILIQI le'), 'effacer': ('cabinets-suite.md',53,'Effacer maintenant'),
 'dossier': ('equipe-du-cabinet.md',63,'établissement de facturation'), 'lettre': ('equipe-du-cabinet.md',69,'papier'),
 'temps': ('equipe-du-cabinet.md',45,'temps passé'), 'renta': ('equipe-du-cabinet.md',46,'rentabilité'),
 'lt': ('equipe-du-cabinet.md',72,'au lien terminé'), 'relation': ('equipe-du-cabinet.md',76,'La relation continue hors de PILIQI'),
 'onglets': ('missions-du-cabinet.md',15,'que les onglets que son'), 'faits': ('missions-du-cabinet.md',18,'lignes de la société'),
 'juri': ('missions-du-cabinet.md',33,'réglages juridiques'), 'foyer': ('missions-du-cabinet.md',46,'rattach'),
 'men100': ('ecrans.md',100,'pages de gestion du propriétaire'), 'mendec': ('ecrans.md',100,"le menu de l'expert-comptable déclaré n'a que"),
 'men101': ('ecrans.md',101,'« Reçues »'), 'men102': ('ecrans.md',102,"Espace de la société d'un cabinet"), 'men105': ('ecrans.md',105,'Mon expert-comptable'),
 'ref': ('nouveau-piliqi.md',35,'page de référence'), 'attente': ('nouveau-piliqi.md',43,"en attente d'image"),
 'hon': ('production-comptable-du-cabinet.md',28,'Ajouter des honoraires'), 'finhon': ('production-comptable-du-cabinet.md',42,'provision non imputée'),
 'rd': ('production-comptable-du-cabinet.md',27,'livre-journal'), 'copie': ('production-comptable-du-cabinet.md',16,'sans aucune copie'),
 'tenue': ('comptabilite.md',17,'Tenue par mon expert-comptable'),
 'tt': ('declaration-de-tva.md',29,'Télétransmise par'), 'note': ('declaration-de-tva.md',27,'CA3 notée'),
 '2fa': ('connexion-et-securite.md',34,'Votre rôle exige la double authentification'),
 'jamais': ('isolation-cabinets.md',51,"jamais l'équipe du cabinet"), 'interne': ('isolation-cabinets.md',52,'travail interne du cabinet'),
 'echsoc': ('isolation-cabinets.md',56,'Échanges'), 'paie55': ('isolation-cabinets.md',55,'Rémunérations'),
 'traiter': ('echanges-cabinet-client.md',25,'aucune page « À traiter »'), 'depot': ('echanges-cabinet-client.md',28,'Retirer'), 'fin29': ('echanges-cabinet-client.md',29,'rien ne se copie'),
 'just': ('cabinet-hors-des-etablissements.md',38,'« Justificatifs » liste'),
 'journee': ('facture-electronique.md',100,'par journée'), 'comm': ('commission-paiement-en-ligne.md',22,'0,22'),
 'api': ('api-et-webhooks.md',16,"L'API publique"), 'cab27': ('abonnements-formules.md',27,'cabinet'), 'forfait': ('abonnements-formules.md',20,'forfait'),
 'credit': ('prorata-et-credit-de-tva.md',45,'à vérifier par votre comptable'),
}
M = 'Mettre le menu de REF-%s.'
L = []
def l(lot, sorte, page, quoi, regles, compte=None): L.append((lot, sorte, page, quoi, regles.split(), compte))
def C(lot, page, quoi, regles, compte=None): l(lot, 'corriger', page, quoi, regles, compte)
def X(lot, page, cible, quoi, regles): l(lot, 'retirer', page, quoi + ' Lien à porter vers : @' + cible, regles)
DEP2={}
def N(lot, page, quoi, regles, compte, depart=None):
    l(lot, 'nouvelle', page, quoi, regles, compte)
    if depart: DEP2[page.split('-')[0]]=depart
E13L='m1d/m13-E13.2-cabinet-comptable-cabinet-lie-verifie'
# ---- WCa : modèles et menus de référence
a='WCa'
C(a,'m1d/REF-1-','Menu exact « Propriétaire d’une société » de vague-c.md : « Mon expert-comptable » puis « Échanges » après « Tableau de bord », ni « Cabinet comptable » ni groupe « Mon cabinet ». Phrase de la page : « Ce menu est celui d’une société qui a « Votre comptable », avec un cabinet lié comme avec un expert-comptable déclaré ; sans cette fonction, « Mon expert-comptable » et « Échanges » n’y sont pas. »','men105 ref')
C(a,'m1d/REF-3-','Mêmes entrées que REF-1 pour « Mon expert-comptable » et « Échanges ». Phrase : « « Mon expert-comptable » et « Échanges » s’y lisent, sans aucun geste. »','men105')
C(a,'m1d/REF-5-','Titre « Menu de référence · Jean P., expert-comptable déclaré » dans la coquille de l’espace comptable ; menu exact « Expert-comptable déclaré » de vague-c.md. Phrase : « L’expert-comptable déclaré travaille dans l’espace comptable, avec les membres de son cabinet, sur le dossier de la seule société qui l’a déclaré. »','mendec dec')
C(a,'m1d/REF-11-','Menu exact « Propriétaire du cabinet » : « Invitations et demandes » après « Dossiers », « Inviter un client » à la place de « Nouveau dossier », 0719 ôté du groupe « Dossiers », 0388 en « Lié ».','men100 vues')
C(a,'m1d/REF-12-','Menu exact « Membre du cabinet », groupe « Mes dossiers » ; ajouter le tableau « Onglets d’un dossier selon le rôle » de vague-c.md. Phrase : « Le menu d’un membre est celui du propriétaire, sans ses pages de gestion. »','men100 onglets')
C(a,'m1d/REF-13-','Menu exact « Établissement du cabinet » : ni caisse, devis, produit, stock, fournisseur, activité ni poste reconnu ; « Services » seul dans « Catalogue », « Paiement en ligne » gardé.','men101 etab garde')
C(a,'m1d/REF-14-','Menu exact « Espace de la société du cabinet » : ni « Mon expert-comptable », ni « Échanges », ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses », ni les pages de l’espace comptable.','men102 soc')
C(a,'m1d/m26b-F26.22-R13.1-accueil-proprietaire','Accueil modèle : « Vos étapes : les cinq sont faites · 5 sur 5 » ; « Vos clients » : 8 dossiers, « Tous 8 », « Liés 7 », « Liens terminés 1 », 0388 lié, 0719 ôté ; ligne « Inviter le Dr A. K. à relier son espace PILIQI » ôtée ; « À faire » : « 1 invitation expire le 05/12/2027 », menant à « Invitations et demandes » ; recompter les tuiles.','accueil etapes vues')
C(a,'m26b/F26.22-R13.3-dossiers-proprietaire','Page « Dossiers » modèle : seulement les dossiers liés ou au lien terminé ; « Tous 8 », « Liés 7 », « Liens terminés 1 » ; « Inviter un client » à la place de « Nouveau dossier » ; ôter les blocs des invitations et des demandes, qui sont dans « Invitations et demandes ».','vues dossier')
C(a,E13L,'Page modèle « Mon expert-comptable » (titre et entrée allumée) : cabinet et sa vérification, signataire (nom, qualité vérifiée, n° d’inscription), huit cases, établissements et, sur la même page, les partages « Compte bancaire, en lecture seule », « Justificatifs déposés », « Factures électroniques », « Paie », « Juridique ». Ôter « Ont accès à votre société… » et le renvoi à « Liaison et partage ». Phrase : « La double authentification est obligatoire pour chaque personne, dès sa première connexion. Chaque geste ci-dessus demande votre code de double authentification. »','men105 jamais 2fa')
C(a,'m1d/m13-E13.2-cabinet-comptable-expert-comptable-declare','Même page modèle avec un expert-comptable déclaré : mêmes cases, mêmes partages ; « Le comptable » (Jean P., « Remplacer ») puis « Membres de son cabinet », chacun avec son rôle du dossier, sa dernière connexion, « Suspendre » et « Retirer » ; ôter « Ajouter une personne », garder « Qualité non vérifiée par PILIQI. » après chaque nom ; même phrase sur la double authentification ; « Il travaille dans l’espace comptable, jamais dans l’espace de la société. »','men105 emon gestes 2fa')
C(a,'m1d/m15-E15.3-090-messages','Page modèle « Échanges » (titre et entrée allumée) : fils, demandes, questions et « Vos dépôts » en onglets d’une seule page ; ôter « Votre équipe ».','echsoc jamais')
X(a,'m1d/REF-2-','m1d/REF-1-','L’espace de la société n’a qu’un menu.','men105 ref')
# ---- WCb : établissement et société du cabinet
b='WCb'
C(b,'m1d/NC3-',M%13+' La page n’a que l’onglet « Reçues ».','men101')
C(b,'m1d/m04-E4.3-fiche-client-reprendre-l-identite',M%13+' « Nouveau devis » ôté, « Nouvelle facture » gardé ; dénomination, SIREN et adresse en lecture, « Reprendre l’identité du dossier » étant le seul geste sur eux.','men101 etab')
C(b,'m26/N26.1-panneau-etablissement-cabinet',M%13+' « Nouvelle facture » à la place de « Nouveau devis » ; ôter « Panier moyen », « Aucune caisse ouverte », « Les caisses » et les mots « ticket » et « vente » ; tuiles « Factures du jour », « Encaissé », « Honoraires à encaisser ».','etab garde')
for k in ('m13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres','=m13/R13.1-credit-de-tva-de-depart-societe-du-cabinet'): C(b,k,M%14+' L’état du crédit se lit « non vérifié par un comptable ».','men102 credit')
C(b,'m13/R13.1-regime-de-tva-societe-du-cabinet-apres',M%14,'men102')
C(b,'=m13/R13.1-regime-de-tva-societe-du-cabinet',M%14+' « aucun de vos établissements d’un territoire de la TVA ne peut facturer » ; « Obligatoire avant toute facture, tout avoir ou tout encaissement ».','men102 etab')
C(b,'m13/R13.5-etablissements',M%14+' Aucune activité ni caisse sur les fiches des établissements.','men102 etab')
C(b,'m21/N21.1-fenetre-noter-demande-espace-cabinet*',M%11+' « Au comptoir » devient « En personne ».','men100 etab')
C(b,'m26/N25.2-administration-societe-cabinet',M%14+' Ôter la ligne « 1 compte a encore son identifiant pour mot de passe : il n’ouvre son compte que depuis un poste reconnu de l’établissement. »','men102 etab')
C(b,'m26b/N26.22-administration-societe-cabinet-page-comptes',M%14+' « Comptes » garde les seuls membres et le seul geste « Transmettre la propriété ».','men102')
C(b,'m1d/NC1-',M%14+' Le menu du compte ouvert ne change pas.','men102')
C(b,'m1d/NC2-',M%14,'men102')
N(b,'WC1-etablissement-du-cabinet-vu-par-un-membre-qui-facture','Établissement du cabinet vu par Paul R., qui a « Facturer » : menu REF-13 borné à ses autorisations (Tableau de bord, Clients, Factures, Avoirs, Paiements, Services), sans « La société » ni « Paramètres » ; page « Factures » avec « Nouvelle facture ».','fact men101','Paul R., membre du cabinet, chef de mission')
N(b,'WC2-equipe-de-l-etablissement-du-cabinet','« Équipe de l’établissement », fenêtre « Autorisations de Paul R. » : « Facturer : créer et émettre une facture, enregistrer un encaissement » ; rien de précoché, aucune case de caisse, de devis, de stock ni de prix ; le propriétaire y facture d’office. Bouton « Enregistrer ».','fact etab','Claire D., propriétaire du cabinet')
N(b,'WC3-nouveau-client-depuis-un-dossier','Fenêtre « Nouveau client » : un seul choix, « Depuis un dossier », et la liste des dossiers liés sans fiche ici ; dénomination, SIREN et adresse repris du dossier, jamais saisis. Bouton « Créer la fiche ».','attente refus','Claire D., propriétaire du cabinet')
N(b,'WC4-facture-refusee-client-non-lie','Émission d’un brouillon au nom de Café Rivoli (lien terminé), refusée en alerte : « Seul un client lié à votre cabinet a une fiche et des factures ici. » ; le brouillon ne garde que « Supprimer ».','refus lt','Claire D., propriétaire du cabinet')
for k in ('m1d/m2c-PR6','m1d/m-remises-PR6','m2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet*','m2c/N2c-retirer-poste-etablissement-cabinet*'): X(b,k,'m1d/REF-13-','Un établissement du cabinet n’a aucun poste reconnu.','etab')
# ---- WCc : accueils de l'espace comptable
d='WCc'; A='m1d/m26b-F26.22-R13.1-accueil-proprietaire'; AF='m1d/m18-F18.2-R15.2-a-faire-du-cabinet'
C(d,AF,'« À faire » complet du propriétaire : ôter « Inviter le Dr A. K. à relier son espace PILIQI » et le filtre 0719 ; ajouter « Café Rivoli : 240,00 € de provision ou de crédit reste à régler depuis la fin du lien. », « La relation avec Café Rivoli continue hors de PILIQI : a-t-elle pris fin ? » (rappel de chaque année) et « 1 demande de rattachement reçue » ; recompter.','accueil relation finhon')
C(d,'m26b/F26.22-R13.2-accueil-chef-de-mission',M%12+' « Mes dossiers » : les seuls dossiers où Paul R. a un rôle, son rôle sur chaque ligne ; 0388 « Lié ».','accueil men100')
C(d,'m13/R13.1-accueil-proprietaire-etapes-depliees','Cinq étapes : « Saisir le code du courrier recommandé », « Faire vérifier votre inscription à l’Ordre », « Créer vos membres et déclarer vos experts-comptables », « Inviter vos clients », « Composer l’équipe de chaque dossier » ; « 5 sur 5 ». Le reste comme l’accueil modèle.','etapes')
C(d,'m13/R13.1-accueil-cabinet-suspendu','« L’accès à vos clients liés est suspendu : aucun client n’accepte votre invitation ni votre demande de lien, il peut seulement la refuser. Vos clients et vos liens ne changent pas. » ; menu REF-11, 0388 lié et suspendu comme les autres.','avant')
C(d,'m1d/m13-R13.1-accueil-cabinet-non-actif','Menu REF-11 sans aucun dossier ; « Vos clients » vide : « Aucun dossier : vous inviterez vos clients une fois votre cabinet vérifié. » ; « En attendant, préparez votre équipe, vos méthodes et vos modèles : votre cabinet n’invite, ne lie ni ne lit encore aucun client. » à la place de chaque phrase sur les dossiers non liés.','avant')
C(d,'m1d/m13-R13.1-accueil-sans-dossier','Menu REF-11 sans aucun dossier ; « Aucun client lié. Invitez votre premier client : son dossier naît quand il accepte. » et « Inviter un client » ; étapes « 3 sur 5 ».','etapes dossier')
C(d,'m18/F18.2-R15.2-a-faire-filtre-par-dossier','Filtre par dossier sans 0719 ; aucune entrée « À traiter » au menu.','traiter')
C(d,'=m26b/N26.22-noter-date-fin-relation-avec-client','Fenêtre à deux choix, aucun précoché : « La relation a pris fin le » (date) et « La relation continue hors de PILIQI ». Aide : « La vigilance du dossier se garde cinq ans après la date que vous notez, puis s’efface. Si la relation continue, PILIQI vous le redemande chaque année. »','relation attente')
C(d,'m26b/N26.22-noter-date-fin-relation-avec-client-apres','« La date de fin de la relation est notée : 30/11/2027. » ; l’entrée sort de l’« À faire » ; fond de l’accueil modèle.','relation')
for k in ('=m26b/N26.22-revue-annuelle-vigilance-dossier','m26b/N26.22-revue-annuelle-vigilance-dossier-apres'): C(d,k,'Fond de l’accueil modèle ; la fenêtre de la revue ne change pas.','accueil')
for k in ('N26.2-maintenance-bandeau-cabinet','N26.3-trop-de-demandes-cabinet','N26.4-connexion-cabinet-perdue','R26.1-menu-du-compte-du-cabinet-informations-legales','R26.1-menu-du-compte-du-cabinet-ouvert','R26.2-carte-de-notification-cabinet-ouverture-de-session','R26.2-carte-de-notification-cabinet-trois-cartes','R26.2-carte-de-notification-cabinet-une-carte'):
    C(d,'m1d/m26-'+k,'Fond de l’accueil modèle ; ôter « Ajoutez un moyen de paiement à votre abonnement avant le 15/12/2027. » et « Ajouter un moyen de paiement » ; ce que la page montre en propre ne change pas.','accueil gratuit')
for k in ('m03/E3.13-a-traiter','m03/F3.15-a-traiter','m18/F18.2-R15.2-a-traiter-retire','m15/R15.2-a-traiter-retire'): X(d,k,AF,'« À faire » rassemble tout ; aucune page « À traiter ».','traiter')
for k in ('m03/R3.5-menu-du-cabinet','m1d/m21-R21.1-menu-du-cabinet','m1d/m25-R25.2-menu-du-cabinet'): X(d,k,'m1d/REF-11-','La page de référence dessine ce menu.','ref')
for k in ('m1d/m24-R24.2-accueil-du-cabinet-espace','m1d/m24-R24.2-accueil-du-cabinet-menu'): X(d,k,A,'Même accueil que le modèle ; un cabinet n’a aucun moyen de paiement à ajouter.','gratuit accueil')
for k in ('m1d/m22-R22.1-menu-du-cabinet-api','m22/R22.1-page-api-et-webhooks-du-cabinet'): X(d,k,A,'Aucun écran ni aucune entrée « API et webhooks ».','api')
X(d,'=m13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont','=m26b/N26.22-noter-date-fin-relation-avec-client','Même fenêtre.','relation')
X(d,'m13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres','m26b/N26.22-noter-date-fin-relation-avec-client-apres','Même page.','relation')
for k in ('=m18/N18.2-revue-annuelle-vigilance-dossier','m26/N26.1-revue-annuelle'): X(d,k,'=m26b/N26.22-revue-annuelle-vigilance-dossier','Même fenêtre.','accueil')
X(d,'m18/N18.2-revue-annuelle-vigilance-dossier-apres','m26b/N26.22-revue-annuelle-vigilance-dossier-apres','Même page.','accueil')
# ---- WCd : dossiers, portefeuille, invitations et demandes
e='WCd'; INV='m1d/m13-R13.3-inviter-sur-piliqi'; RI='m26b/N26.22-retrait-invitation-ou-demande-rattachement-envoy'
C(e,'m24/N24.14-dossiers-invitation-en-attente','Devient la page « Invitations et demandes » (entrée allumée) : « Invitations envoyées » (« Envoyée », « En attente », « Expirée », « Refusée », « Close », « Non activée », sans raison), « Demandes de rattachement envoyées », « Demandes reçues » (Dr A. K., SIREN 003 344 553, reçue le 01/12/2027, expire le 08/12/2027) ; « Inviter un client » en tête ; aucune liste de dossiers, 0388 absent du menu. « Une invitation refusée, retirée ou expirée ne laisse aucun dossier ; la vigilance que vous avez déjà faite reste chez vous cinq ans. »','vues attente')
C(e,'m24/R24.1-dossiers-invitations-envoyees-qui-paie','Devient la fenêtre « Accepter la demande du Dr A. K. » sur « Invitations et demandes » : « Établissement de facturation » (Lyon 2e, Lyon 7e, aucun précoché), code de double authentification, « Un dossier naît, sans équipe, dès votre acceptation. », « Annuler », « Accepter » ; 0388 absent du menu.','attente dossier')
C(e,INV,'Fenêtre « Inviter un client » sur « Invitations et demandes », sans dossier dessous : « SIREN », « Adresse e-mail du représentant », établissements lus au répertoire Sirene et leurs activités, « Établissement de facturation », « Votre mot de passe » ; pas de téléphone. « Votre client paie son propre abonnement ; votre cabinet ne paie rien pour lui. »','inviter sirene attente')
C(e,'m1d/m13-R13.3-inviter-limite-du-jour','Même fenêtre, refus : « Vous avez envoyé 50 invitations en 24 heures : réessayez plus tard. »','limite inviter')
for k in ('='+RI,RI+'-apres'): C(e,k,'Même fenêtre et même message, sur la page « Invitations et demandes » ; aucune ligne « dossier non lié ».','vues')
C(e,'=m26b/N16.10-refus-demande-lien-dr-k','Fenêtre « Refuser la demande du Dr A. K. » sur « Invitations et demandes » : « Aucun dossier ne naît. Le Dr A. K. ne pourra vous envoyer une nouvelle demande que 7 × 24 heures après ce refus. »','vues dossier')
C(e,'m26b/N16.10-refus-demande-lien-dr-k-apres','« Invitations et demandes » après le refus : Dr A. K. « Refusée le 03/12/2027 » ; aucun 0388 au menu.','vues')
C(e,'m13/N13.6-portefeuille-proprietaire','Les 8 dossiers, 0388 « Lié », sans 0719 ni filtres « Non liés » et « Invitations envoyées ».','men100 dossier')
C(e,'m16/N16.1-portefeuille-cabinet',M%12+' Les seuls dossiers où le membre tient un rôle, 0388 « Lié » ; filtres « Tous », « Liés », « Liens terminés ».','men100')
C(e,'m26b/F26.22-R13.3-dossiers-membre',M%12+' Filtres « Tous », « Liés », « Liens terminés » ; aucun bouton d’invitation.','men100')
C(e,'m13/R13.3-dossiers-vide','« Aucun dossier. Un dossier naît quand un client accepte votre invitation ou quand vous acceptez sa demande. » ; « Inviter un client » ; menu REF-11 sans dossier.','dossier')
C(e,'=m13/N13.5-invitation-du-cabinet','Au-dessus du bouton : « Cabinet Exemple utilise PILIQI gratuitement, hors une commission de 0,22 € TTC sur chacun de ses propres paiements en ligne, et ne reçoit rien de l’éditeur pour vous inviter. Votre abonnement permet à Cabinet Exemple de suivre votre dossier dans PILIQI sans frais pour lui. Vous payez votre abonnement, dont « Votre comptable » ([prix] HT par mois). Vous pouvez refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données. » ; étape 1 « Votre compte et vos fonctions ».','texte attente')
X(e,'m13/N13.2-page-dossiers-vue-pr','m26b/F26.22-R13.3-dossiers-membre','Même page « Dossiers » d’un membre.','men100')
for k in ('m13/N13.3','m24/N24.1'):
    X(e,'='+k+'-retrait-invitation-envoyee-cabinet-confirmation','='+RI,'Même fenêtre.','vues'); X(e,k+'-retrait-invitation-envoyee-cabinet-confirmation-apres',RI+'-apres','Même page.','vues')
for k in ('m1d/m24-R24.1-inviter-sur-piliqi-qui-paie','m1d/m13-R13.3-nouveau-dossier'): X(e,k,INV,'Un dossier ne naît que d’un lien : la seule fenêtre est « Inviter un client ».','inviter')
for k in ('m13/N13.1-dossier-dr-k-apres-refus','m16/N16.1-demande-lien-dr-k-refusee'): X(e,k,'m26b/N16.10-refus-demande-lien-dr-k-apres','Une demande refusée ne laisse aucun dossier.','dossier')
# ---- WCe : naissance d'un dossier, équipe, foyer fiscal, lien terminé, refus
g='WCe'; LT='m18/R18.1-onglets-lien-termine-paie-0731'
C(g,'m13/N13.1-dossier-dr-k-apres-acceptation','Le dossier qui naît d’un lien : « Demande acceptée : le dossier 0388 du Dr A. K. est lié depuis le 03/12/2027. » ; « Composez l’équipe de ce dossier. » ; l’établissement de facturation choisi à l’acceptation ; onglets d’un BNC.','attente dossier')
for k in ('m09/F9.4-dossier-du-cabinet-date','m09/R9.4-bilan-d-ouverture-du-dossier-apres','=m09/R9.4-bilan-d-ouverture-du-dossier'): C(g,k,'Dossier 0719 « Lié depuis le 03/12/2027 », né de l’invitation acceptée (0719 au menu de ces pages) ; ôter « Invitation envoyée » et « Inviter le client » ; la mise en place perd l’étape de l’invitation.','dossier')
for k in ('=m09/R9.4-identification-du-client-vigilance','m09/R9.4-identification-du-client-vigilance-apres'): C(g,k,'Dossier 0719 « Lié depuis le 03/12/2027 » ; ajouter « Date réelle de l’identification » (premier contact, avant l’invitation), la date de l’enregistrement notée à part ; aucun niveau de risque précoché ; ôter « Inviter le client ».','dossier attente')
for k in ('m13/N13.2-equipe-du-dossier-deja','m13/N13.2-equipe-du-dossier-qualite','=m26b/F26.22-N13.2-equipe-du-dossier'): C(g,k,'Liste sans 0719 ; 0388 « Lié » ; ce que la page montre en propre ne change pas.','dossier')
C(g,'m26b/F26.22-R13.4-equipes','Liste sans 0719, 0388 « Lié » ; phrase finale : « Le client ne lit jamais l’équipe du cabinet : il lit le signataire que nomment sa lettre de mission et son mandat. »','jamais')
C(g,'m18/N18.7-*','« dossier tenu à part des dossiers par SIREN » devient « rattaché au dossier 0655 Troc Multimédia » ; ajouter « Il suit le lien de ce dossier et passe en lecture seule à sa fin. »','foyer')
C(g,LT,'Le dossier au lien terminé, page unique : bandeau « Le lien avec SARL Café Rivoli (SIREN 009 663 345) a pris fin le 30/11/2027. Le dossier se lit ; rien d’autre de la société ne se lit plus. » ; onglets « Fiche », « Contrôles » (révision et livrables remis), « Mission », « Échanges » ; ôter « Client non lié » et « La comptabilité est celle de votre dossier. » ; gestes grisés, « Ce dossier est au lien terminé. » ; reste « Noter la fin de la relation ».','lt attente')
C(g,'m26b/F26.22-R15.1-echanges-lien-termine','Même bandeau et mêmes quatre onglets ; les seuls échanges de ce lien, en lecture, demandes « Close, lien terminé ».','lt')
C(g,'m18/R18.1-onglets-role-sans-acces-paie-0633-ines-b','La page de refus gardée en exemple : barre d’onglets du rôle d’Inès B., sans « Paie et DSN » ni « Juridique » ; contenu : « Cette page n’est pas ouverte à votre compte. », rien du client.','onglets attente')
N(g,'WC5-noter-le-refus-de-la-mission','Fenêtre « Refuser la mission » sur la fiche d’un dossier lié : date du refus, motif gardé au cabinet, code de double authentification ; « Le lien prend fin aujourd’hui. La vigilance se garde cinq ans à compter de cette date. Votre client ne lit jamais le motif. » ; « Annuler », « Refuser la mission ».','mission attente','Propriétaire du cabinet ou signataire du dossier')
N(g,'WC6-foyer-fiscal-changer-le-dossier-de-rattachement','Fenêtre « Rattacher à un autre dossier » sur la fiche du foyer : dossiers liés dont le dirigeant est celui du foyer ; « Son équipe ne change pas. » ; « Annuler », « Rattacher ».','foyer attente','Propriétaire du cabinet')
X(g,'m18/R18.1-onglets-role-sans-acces-*','m18/R18.1-onglets-role-sans-acces-paie-0633-ines-b','Un membre ne voit pas l’onglet que son rôle n’ouvre pas ; une seule page de refus reste, en exemple.','onglets')
for k in ('=m18/R18.1-onglets-lien-termine','m26b/F26.22-R17.1-tva-lien-termine','m17/R17.1-tva-lien-termine','m16/R16.1-synthese-lien-termine','m17/N17.1-cloture-lien-termine','m13/N13.4-comptabilite-lien-termine'): X(g,k,LT,'Après la fin du lien, le cabinet ne lit plus la comptabilité ni la TVA de la société ; une seule page montre le dossier au lien terminé.','lt')
for k in ('m1d/m26b-F26.22-R13.3-dossier-lien-termine','m1d/m13-R13.3-dossier-lien-termine'): X(g,k,LT,'Une seule page montre le dossier au lien terminé.','lt')
X(g,'m14/R14.2-role-sans-acces','m18/R18.1-onglets-role-sans-acces-paie-0633-ines-b','Une seule page de refus d’un onglet reste, en exemple.','onglets')
X(g,'m15/R15.1-echanges-lien-termine','m26b/F26.22-R15.1-echanges-lien-termine','Même page.','lt')
X(g,'m16/R16.5-ecritures-copie-au-rattachement','m16/R16.5-ecritures-validees-et-extourne','La comptabilité est celle de la société : rien ne se copie au rattachement.','copie')
