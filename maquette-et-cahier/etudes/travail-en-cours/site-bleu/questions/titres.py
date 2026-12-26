"""La liste fixe des questions. python3 -I titres.py écrit titres.json. verbatim : texte déjà en ligne, repris mot pour mot."""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))+'/'; P=D+'../src/pages/'
RUB=[('commencer','Commencer','fusee'),('abonnement','Votre abonnement',''),('connexion','Connexion et équipe',''),('caisse','La caisse',''),('ventes','Devis et factures',''),('paiements','Paiements',''),('electronique','Facture électronique',''),('achats','Achats',''),('produits','Produits et stock',''),('metiers','Votre métier',''),('tva','Charges et TVA',''),('comptable','Votre comptable et la comptabilité',''),('donnees','Vos données et votre départ','')]
T='''commencer G1
essai-gratuit|Comment marche l’essai gratuit ?|acces/inscription commun/verification-par-courrier
essai-vendre|Puis-je vendre et facturer pendant l’essai ?|acces/inscription societe/verification
essai-fin|Que se passe-t-il à la fin des 14 jours ?|acces/inscription societe/abonnement
inscrire|Que me faut-il pour inscrire ma société ?|acces/inscription
courrier-depart|Quand le courrier recommandé part-il, et à quelle adresse ?|commun/verification-par-courrier societe/abonnement
courrier-code|Où saisir le code du courrier ?|societe/verification
courrier-absent|=SP10 Le courrier n’arrive pas|
inscrite-sans-moi|=SP10 Ma société est inscrite sans moi|
ajouter-etablissement|Comment ajouter un établissement ?|societe/etablissements
choisir-activites|Où choisir ce que vend mon établissement (ses activités) ?|societe/etablissements
reprendre-donnees|Comment reprendre mes clients et mon stock d’un autre logiciel ?|etablissement/clients etablissement/inventaire-d-ouverture etablissement/services
ajouter-logo|Comment ajouter le logo de mon établissement ?|etablissement/factures-et-devis societe/etablissements
abonnement G1
prix|=SP10 Que coûte PILIQI ?|
changer-fonctions|Comment ajouter ou retirer une fonction ?|societe/fonctions-et-options
depasser-factures|=SP8 Que se passe-t-il si je dépasse mon nombre de factures ?|
factures-comptees|=SP8 Quelles factures comptent ?|
comptes-comptes|=SP8 Qui compte comme un compte ?|
payer-annee|Puis-je payer à l’année ?|societe/abonnement societe/fonctions-et-options
changer-moyen-paiement|Comment changer ma carte ou mon prélèvement ?|societe/abonnement
paiement-abonnement-refuse|Le paiement de mon abonnement est refusé : que se passe-t-il ?|societe/abonnement societe/abonnement.regles-2
factures-piliqi|Où trouver les factures de PILIQI ?|societe/abonnement
place-pleine|Que se passe-t-il quand la place de mes documents est pleine ?|commun/fichiers-recus-et-place societe/abonnement.regles-2
resilier|Comment résilier mon abonnement ?|societe/abonnement
micro-entrepreneur|=SP8 Je suis micro-entrepreneur : que me faut-il ?|
sans-devis-en-ligne|=SP8 Et si je n’ai pas « Devis en ligne » ?|
connexion G1
mot-de-passe|J’ai oublié mon mot de passe : que faire ?|acces/connexion
double-authentification|Comment mettre en place la double authentification ?|acces/profil commun/double-authentification
telephone-perdu|J’ai perdu le téléphone qui me donne mes codes|commun/double-authentification acces/connexion
acces-perdu|=SP10 J’ai perdu l’accès à mon compte de propriétaire|
changer-email|Comment changer mon adresse e-mail de connexion ?|acces/profil
ajouter-compte|Comment ouvrir un accès à un vendeur ou à un responsable ?|societe/comptes etablissement/equipe-de-l-etablissement
choisir-autorisations|Comment choisir ce qu’un compte peut faire ?|societe/comptes
salarie-part|Un salarié s’en va : que faire de son compte ?|societe/comptes
caisse G2
vendre-caisse|Comment faire une vente à la caisse ?|etablissement/caisse
vendre-sans-fiche|Puis-je vendre sans créer de fiche client ?|etablissement/caisse etablissement/clients
remise|Comment faire une remise ?|commun/calcul-des-ventes etablissement/caisse
deux-modes|Mon client veut payer en deux modes : est-ce possible ?|commun/encaissements etablissement/caisse
especes-maximum|Jusqu’à combien un client peut-il payer en espèces ?|commun/encaissements
titres-restaurant|Comment accepter les titres-restaurant et les chèques-vacances ?|commun/encaissements etablissement/reglages-de-la-caisse
erreur-ticket|Je me suis trompé sur un ticket : comment le corriger ?|etablissement/avoirs etablissement/caisse
article-rapporte|Un client rapporte un article : que faire ?|etablissement/avoirs commun/encaissements
facture-apres-ticket|Mon client veut une facture après son ticket : comment faire ?|etablissement/caisse etablissement/factures commun/documents-de-vente
cloturer-journee|Comment clôturer ma journée de caisse ?|etablissement/clotures-de-caisse commun/journee-de-caisse
ecart-especes|Mes espèces ne tombent pas juste : que faire ?|etablissement/clotures-de-caisse commun/journee-de-caisse
cloture-oubliee|J’ai oublié de clôturer hier : que se passe-t-il ?|etablissement/clotures-de-caisse commun/journee-de-caisse
retrouver-ticket-z|Où retrouver un ancien ticket Z ?|etablissement/clotures-de-caisse
attestation-caisse|=SP10 Qu’est-ce qui prouve ma caisse sécurisée ?|
controle-fiscal|Que montrer en cas de contrôle ?|etablissement/caisse-securisee societe/fichier-des-ecritures
internet-coupe|=SP10 Et si internet coupe ?|
materiel|Quel matériel faut-il pour la caisse ?|etablissement/les-caisses etablissement/reglages-de-la-caisse etablissement/caisse commun/outillage
ventes G3
faire-devis|Comment faire un devis ?|etablissement/devis
devis-accepte|Comment mon client accepte-t-il un devis en ligne ?|commun/lien-du-devis etablissement/lien-du-devis
devis-en-facture|Comment transformer un devis en facture ?|etablissement/devis
demander-acompte|Comment demander un acompte ?|etablissement/devis commun/encaissements commun/calcul-des-ventes
faire-facture|Comment faire une facture ?|etablissement/factures
corriger-facture|Comment corriger une facture émise ?|commun/documents-de-vente etablissement/avoirs
supprimer-facture|Puis-je supprimer une facture ?|commun/documents-de-vente etablissement/factures
avoir-rembourse|Un avoir rembourse-t-il mon client tout seul ?|commun/encaissements etablissement/avoirs
avoir-en-credit|Que devient un avoir laissé en crédit ?|commun/encaissements etablissement/avoirs
facture-repetee|Comment facturer le même client chaque mois ?|etablissement/factures
bon-de-livraison|Comment imprimer un bon de livraison ?|etablissement/factures commun/documents-de-vente
numero-facture|Puis-je choisir le numéro de mes factures ?|commun/documents-de-vente etablissement/factures-et-devis
envoyer-facture|Comment envoyer une facture à mon client ?|etablissement/factures commun/documents-de-vente commun/emails-audit-et-fichiers
relancer|Comment relancer un client qui n’a pas payé ?|etablissement/relances etablissement/factures
mentions-obligatoires|Les mentions obligatoires sont-elles déjà sur mes factures ?|commun/documents-de-vente etablissement/factures-et-devis
aspect-factures|Puis-je changer l’aspect de mes factures ?|etablissement/factures-et-devis commun/documents-de-vente
paiements G3
enregistrer-paiement|Comment enregistrer un paiement reçu ?|etablissement/paiements commun/encaissements
payer-par-lien|Comment faire payer une facture par un lien ?|etablissement/lien-de-paiement etablissement/paiement-en-ligne commun/lien-de-paiement
connecter-stripe|Comment connecter mon compte Stripe ?|societe/integrations commun/lien-de-paiement
cout-lien|Que coûte un paiement par un lien ?|commun/commission-du-paiement-en-ligne
argent-du-lien|Quand l’argent d’un paiement par lien arrive-t-il sur mon compte ?|commun/lien-de-paiement etablissement/paiement-en-ligne
paiement-conteste|Mon client conteste son paiement par carte : que faire ?|commun/lien-de-paiement etablissement/paiement-en-ligne etablissement/paiements
cheque-impaye|Un chèque revient impayé : que faire ?|etablissement/paiements commun/encaissements
corriger-paiement|Je me suis trompé en saisissant un paiement : comment corriger ?|etablissement/paiements
electronique G3
recevoir-obligatoire|=SP10 Dois-je recevoir des factures électroniques ?|
emettre-quand|À partir de quand dois-je envoyer mes factures en électronique ?|commun/facture-electronique societe/facture-electronique
activer-electronique|Comment mettre en route la facture électronique ?|societe/facture-electronique commun/facture-electronique
ventes-particuliers|Mes ventes aux particuliers sont-elles aussi déclarées ?|commun/facture-electronique etablissement/e-reporting
facture-rejetee|Ma facture électronique est rejetée ou refusée : que faire ?|commun/facture-electronique etablissement/factures
factures-recues|Où arrivent les factures de mes fournisseurs ?|etablissement/factures-d-achat commun/facture-electronique
facturer-mairie|Comment facturer une mairie ou une administration ?|commun/facture-electronique etablissement/clients
achats G4
facture-achat|Comment enregistrer une facture d’achat ?|etablissement/factures-d-achat
produits-automatiques|Faut-il créer mes produits un par un ?|etablissement/factures-d-achat etablissement/produits
corriger-achat|J’ai validé une facture d’achat avec une erreur : que faire ?|etablissement/factures-d-achat etablissement/avoirs-fournisseur
avoir-fournisseur|Mon fournisseur me fait un avoir : où le saisir ?|etablissement/avoirs-fournisseur
commander|Comment commander à un fournisseur ?|etablissement/commandes-aux-fournisseurs
payer-achat|Comment noter le paiement d’un achat ?|etablissement/factures-d-achat
produits G4
prix-de-vente|Comment PILIQI fait-il mes prix de vente ?|etablissement/prix-de-vente
changer-prix|Puis-je changer un prix moi-même ?|etablissement/produits etablissement/prix-de-vente
mots-cles|À quoi servent les mots-clés du barème ?|etablissement/prix-de-vente
compter-stock|Comment compter mon stock ?|commun/stock etablissement/produits
stock-vide|Puis-je vendre un article qui n’est plus en stock ?|commun/stock etablissement/caisse
article-casse|Un article est cassé, perdu ou volé : comment le sortir du stock ?|commun/stock etablissement/produits
ajouter-service|Comment ajouter un service ou une prestation ?|etablissement/services
grouper-modeles|Comment grouper des produits par modèle ?|etablissement/produits
retirer-produit|Comment ne plus vendre un produit ?|etablissement/produits
metiers G4
acheter-particulier|Comment acheter un objet d’occasion à un particulier ?|etablissement/livre-de-police commun/livre-de-police
depot-vente|Comment prendre un objet en dépôt-vente ?|etablissement/livre-de-police commun/livre-de-police commun/tva-sur-la-marge
tva-occasion|Comment se calcule la TVA d’un objet d’occasion ?|commun/tva-sur-la-marge
sur-place-emporter|Sur place ou à emporter : quelle TVA ?|commun/calcul-des-ventes etablissement/caisse
taxe-de-sejour|Comment gérer la taxe de séjour ?|etablissement/taxe-de-sejour commun/hebergement
chantier-situations|Comment facturer un chantier au fur et à mesure ?|etablissement/chantiers commun/chantiers
contrat-location|Comment faire un contrat de location ?|etablissement/contrats-de-location
outre-mer|Mon établissement est outre-mer : quelle TVA s’applique ?|commun/ventes-hors-de-france
client-etranger|Je vends à un client hors de France : comment faire ?|commun/ventes-hors-de-france
tva G5
ajouter-charge|Comment ajouter une charge (loyer, téléphone, assurance…) ?|societe/charges
noter-trajet|Comment noter un trajet en voiture ?|societe/charges societe/charges.regles-2
tva-non-deductible|Pourquoi la TVA d’une charge n’est-elle pas toujours déductible ?|societe/charges societe/charges.regles-2
tva-a-payer|D’où vient le montant « TVA à payer » ?|societe/tva societe/tableau-de-bord
declarer-tva|Comment déclarer ma TVA ?|societe/declaration-ca3 societe/tva
credit-de-tva|J’arrive avec un crédit de TVA : où l’indiquer ?|societe/credit-de-tva-et-prorata
franchise-tva|Je suis en franchise de TVA : que change PILIQI ?|societe/parametres-fiscaux societe/tva
regime-tva|Où choisir mon régime de TVA ?|societe/parametres-fiscaux
comptable G5
lier-comptable|Comment lier mon expert-comptable ?|societe/cabinet-comptable commun/cabinets-et-liens
comptable-hors-piliqi|Mon comptable n’est pas dans PILIQI : est-ce un problème ?|societe/cabinet-comptable commun/cabinets-et-liens
voit-comptable|Que voit mon comptable ?|societe/cabinet-comptable commun/ce-que-voit-un-cabinet
question-comptable|Mon comptable m’a posé une question : où répondre ?|cabinet/echanges societe/tableau-de-bord societe/cabinet-comptable
fin-du-lien|Comment arrêter avec mon comptable ?|societe/cabinet-comptable commun/cabinets-et-liens
sans-comptable|Puis-je tenir ma comptabilité sans comptable ?|societe/tenue-de-l-exercice societe/ecritures commun/ecritures-comptables
telecharger-fec|Comment télécharger le fichier des écritures (FEC) ?|societe/fichier-des-ecritures commun/fichier-des-ecritures
releve-banque|Comment importer un relevé de banque ?|societe/banque commun/banque-et-rapprochement
je-suis-comptable|Je suis expert-comptable : comment travailler avec mes clients ?|commun/cabinets-et-liens cabinet/inviter-le-client
donnees G5
telecharger-documents|Comment télécharger mes documents d’une période ?|etablissement/telecharger-les-documents commun/emails-audit-et-fichiers
duree-conservation|Combien de temps mes documents sont-ils gardés ?|commun/conservation
sauvegardes|Mes données sont-elles sauvegardées ?|commun/outillage
droits-donnees|=SP10 Comment exercer mes droits sur mes données ?|
client-efface|Un client me demande d’effacer ses données : que faire ?|societe/donnees-personnelles
fermer-etablissement|Comment fermer un établissement ?|commun/lecture-seule-et-fermeture societe/etablissements
transmettre-societe|Je cède ma société : comment transmettre l’accès ?|societe/comptes societe/identite
partir|=SP10 Et si je pars ?|
documents-apres-depart|=SP8 Que deviennent mes documents si je pars ?|'''
V={}
for k,f in (('SP10','SP10-aide-et-contact.html'),('SP8','SP8-abonnements.html')):
    for q,r in re.findall(r'<details[^>]*><summary>(.*?)</summary><div>(.*?)</div></details>',open(P+f,encoding='utf-8').read(),re.S): V[k,q.strip()]=r.strip()
o=[]; rub=g=None
for l in T.split('\n'):
    if '|' not in l: rub,g=l.split(); continue
    i,q,src=l.split('|'); e={'id':i,'rubrique':rub,'groupe':g,'q':q}
    if q.startswith('='):
        k,q=q[1:].split(' ',1); e.update(q=q,verbatim=k,html=V[k,q])
    else: e['lire']=src.split()
    o.append(e)
assert len({x['id'] for x in o})==len(o)
for x in o:
    for f in x.get('lire',[]): assert os.path.exists(f'/home/user/piliqiediteur/.claude/rules/{f}.md'),f
json.dump({'rubriques':[(a,b) for a,b,_ in RUB],'questions':o},open(D+'titres.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
import collections; print(len(o),'questions',sum('verbatim' in x for x in o),'reprises',collections.Counter(x['groupe'] for x in o if 'lire' in x),collections.Counter(x['rubrique'] for x in o))
