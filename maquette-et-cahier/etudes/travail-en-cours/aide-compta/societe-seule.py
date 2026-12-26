"""Chapitres du guide accordés aux écrans N11.21 à N11.25 et N11.9 (impôt). Relançable : chaque valeur est posée, jamais ajoutée deux fois."""
import json
D='/tmp/claude-0/s/776445562285/scratchpad/aide-compta/chapitres/'
def lit(i): return json.load(open(D+i+'.json',encoding='utf-8'))
def ecrit(x):
    json.dump(x,open(D+x['id']+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(x['id'])
def ch(c,q,o='',e='',a=''): return {'c':c,'libre':True,'q':q,'o':o,'e':e,'a':a}
def groupe(x,t,champs,apres=None):
    x['groupes']=[g for g in x['groupes'] if g['t']!=t]; k=[g['t'] for g in x['groupes']]
    x['groupes'].insert(k.index(apres)+1 if apres in k else len(k),{'t':t,'champs':champs})
def repere(x,t,tete,lignes,k=0):
    x['reperes']=[r for r in x['reperes'] if r['t']!=t]; x['reperes'].insert(k,{'t':t,'tete':tete,'lignes':lignes})
def regle(x,*r): x['regles']+= [v for v in r if v not in x['regles']]

# profession libérale
x=lit('profession-liberale')
x['seul']='Vous suivez vos recettes et vos dépenses. PILIQI prépare la 2035 et vous la déposez. La première fois, faites-la relire par un expert-comptable.'
x['etapes'][-1]='« Clôture de l’exercice », « Voir les comptes annuels », puis « Préparer la 2035 » (votre déclaration de résultat). Complétez les cases à saisir, puis « Enregistrer les cases ».'
x['etapes']=x['etapes'][:7]+['Déposez-la dans votre espace professionnel des impôts, ou par un partenaire. Puis, sur la même page, « Noter le dépôt ».']
x['etapes'][5]='Après le 31 décembre, validez l’amortissement (l’usure) du matériel. Factures à cheval et dépenses d’avance : « Sans objet », car seul l’argent reçu ou payé compte.'
groupe(x,'Les cases de la 2035 que PILIQI ne sait pas remplir',[
 ch('Déficits reportables','Les pertes des années d’avant qui n’ont pas encore servi à baisser un bénéfice.','La 2035 de l’année précédente.','0,00','Vide si vous n’avez jamais eu de perte.'),
 ch('Réintégrations','Les dépenses payées par votre activité mais que les impôts n’acceptent pas, comme une amende ou une part personnelle.','Vos dépenses de l’année, une par une.','180,00','Cette somme s’ajoute au bénéfice.'),
 ch('Plus-values','Le gain fait en vendant un bien de votre activité, comme un appareil ou une voiture.','Prix de vente, moins la valeur restante du bien dans le registre des immobilisations.','0,00','Une vente de bien se calcule à part : demandez un avis.'),
 ch('Voiture au barème kilométrique','Vos kilomètres professionnels de l’année, multipliés par le barème des impôts.','Votre carnet de trajets et le barème publié chaque année.','2 480,00','Le barème remplace vos frais réels de voiture pour toute l’année : jamais les deux.')],
 'Le matériel gardé plusieurs années')
x['groupes']=[g for g in x['groupes'] if g['t']!='Noter le dépôt de la 2035, après l’avoir envoyée']
groupe(x,'Noter le dépôt de la 2035, après l’avoir envoyée',[
 ch('Nature','La déclaration déposée. PILIQI l’écrit pour vous.','La fenêtre « Noter le dépôt ».','Déclaration 2035 · revenus 2027'),
 ch('Date du dépôt','Le jour de l’envoi réel aux impôts.','L’accusé de réception.','29/04/2028'),
 ch('Accusé de dépôt','Joignez la preuve du dépôt.','L’espace des impôts, ou votre partenaire.','2035-2027.pdf'),
 ch('Code de votre application d’authentification','Le code à 6 chiffres qui confirme l’enregistrement.','Votre téléphone.','6 chiffres','Une fois le dépôt noté, la 2035 ne se prépare plus.')])
for r in x['reperes']:
    if r['t']=='Ce que PILIQI tient pour vous':
        for l in r['lignes']:
            if l[0]=='2035': l[1]='PILIQI la prépare depuis vos écritures validées. Vous complétez quatre cases et vous la déposez.'
x['exemples']=[e for e in x['exemples'] if e['t']!='La 2035 des revenus 2027 d’EI Studio Marchal']+[{'t':'La 2035 des revenus 2027 d’EI Studio Marchal','champs':[['Recettes encaissées','18 500,00 €'],['Fournitures administratives','1 112,40 €'],['Primes d’assurance','480,00 €'],['Logiciels et redevances','719,88 €'],['Amortissements','833,00 €'],['Total des dépenses','3 145,28 €'],['Bénéfice','15 354,72 €']],'note':'18 500,00 € reçus, moins 3 145,28 € de dépenses et d’usure du matériel : le bénéfice est de 15 354,72 €.'}]
regle(x,'CCB62','CCB22'); ecrit(x)

# modèles d'écritures
x=lit('saisir-une-ecriture')
groupe(x,'Un modèle, pour une écriture qui revient',[
 ch('Nom','Le nom du modèle, pour le retrouver.','« Modèles d’écritures », puis « Nouveau modèle ».','Loyer du mois'),
 ch('Libellé de l’écriture','Le texte de chaque écriture faite avec ce modèle.','Une phrase courte.','Loyer et TVA du mois','Vous pouvez le changer à chaque usage.'),
 ch('Journal proposé','Le journal où va l’écriture. « OD » le plus souvent.','Le tableau « Quel journal ? », plus bas.','OD'),
 ch('Compte et Sens','Pour chaque ligne, le compte et le côté : débit ou crédit.','Le chapitre « Quelle écriture pour quelle opération ».','613 au débit'),
 ch('Montant','« Fixe » : toujours la même somme. « À saisir » : vous l’écrivez chaque mois. « Équilibre » : PILIQI calcule la différence.','Ce qui change ou non d’un mois à l’autre.','613 : 3 100,00 · 44566 : 620,00 · 401 : équilibre','Une seule ligne « Équilibre » par modèle.'),
 ch('Depuis un modèle','Le bouton qui sert le modèle : choisissez-le, vérifiez la date et les sommes, puis « Créer le brouillard ».','Page « Écritures ».','Salaires de novembre','L’écriture reste au brouillard : elle se valide avec sa pièce.')])
regle(x,'CPT81'); ecrit(x)

# règles de banque
x=lit('importer-la-banque')
groupe(x,'Une règle, pour les lignes qui reviennent',[
 ch('Nom','Le nom de la règle.','« Règles d’affectation », puis « Nouvelle règle ».','Cotisations Urssaf'),
 ch('Sens','« Débit » : l’argent sort. « Crédit » : l’argent entre.','Le relevé.','Débit'),
 ch('Texte 1','Le mot que la banque écrit toujours sur cette ligne. « Texte 2 » et « Texte 3 » sont facultatifs : la ligne doit contenir tous les mots écrits.','Le libellé de l’opération, sur le relevé.','URSSAF','De 2 à 60 caractères. Majuscules et accents ne comptent pas.'),
 ch('Montant (règle)','Facultatif : la règle ne vaut que pour cette somme ou entre deux sommes.','Vos relevés précédents.','entre 1,00 et 60,00, pour des frais'),
 ch('Compte proposé','Le compte que PILIQI propose. Vous cliquez sur « Valider » pour l’accepter.','Le tableau « Où classer chaque ligne ? ».','431 · Sécurité sociale','Une dépense avec TVA ne passe pas par une règle : faites sa charge.')],
 'Classer une ligne : la fenêtre « Affecter »')
regle(x,'CCB72'); ecrit(x)

# éditions
x=lit('lire-vos-comptes')
x['etapes'][3]='« Télécharger (PDF) », « CSV » ou « XLSX » pour garder le document. Pour toute la société, « Balance », puis « Éditions ».'
groupe(x,'Les éditions : tous vos livres au même endroit',[
 ch('Du … au …','La période des livres à sortir.','Un mois, un trimestre ou l’exercice.','01/01/2027 au 03/12/2027'),
 ch('Livre-journal','Chaque journal, additionné par mois et par compte.','« Balance », puis « Éditions ».','Livre-journal de 2027'),
 ch('Centralisateur mensuel','Le total de chaque journal, mois par mois.','« Éditions ».','Total des ventes de novembre'),
 ch('Balance âgée','Qui vous doit de l’argent, et depuis combien de jours. Et la même chose pour vos fournisseurs.','« Éditions ».','Lemoine et Fils : 183,10 € en retard de 1 à 30 jours','Au-delà de 90 jours, relancez vite : une vieille facture se paie rarement seule.')],
 'Télécharger')
for r in x['reperes']:
    if r['t']=='Que regarder ?':
        r['lignes']=[l for l in r['lignes'] if l[0]!='Qui me paie en retard ?']+[['Qui me paie en retard ?','« Balance », « Éditions », « Balance âgée »']]
regle(x,'CPT82'); ecrit(x)

# clôture
x=lit('cloturer-l-exercice')
x['avec']='En « Tenue par mon expert-comptable », lui seul clôture. Sinon, vous ou lui. S’il présente vos comptes, la clôture attend qu’il ait terminé.'
x['etapes'][3]='Étape 3 : validez les travaux d’inventaire (stock, usure du matériel, factures à cheval). Validez en dernier la ligne « Impôt sur les sociétés ».'
x['etapes'][5]='Étape 5 : sur « Comptes annuels et liasse », vérifiez les chiffres, puis « Arrêter les comptes ». En profession libérale, c’est « Préparer la 2035 ».'
for r in x['reperes']:
    if r['t']=='Pourquoi la clôture est bloquée ?':
        r['lignes']=[l for l in r['lignes'] if 'votre comptable ait terminé' not in l[0]]; r['lignes'].insert(5,['« La clôture attend que votre comptable ait terminé. »','Votre cabinet prépare vos comptes. Écrivez-lui dans « Échanges » : la clôture se débloque quand il a fini.'])
regle(x,'MET54','CCB62','CCB66'); ecrit(x)

# travaux d'inventaire : l'impôt
x=lit('travaux-d-inventaire'); k=[i for i,e in enumerate(x['etapes']) if 'Estimer l’impôt' in e]; assert len(k)==1
x['etapes'][k[0]]='Société à l’impôt sur les sociétés : refaites « Estimer l’impôt ». Puis, en dernier, « Valider » sur la ligne « Impôt sur les sociétés » : PILIQI écrit l’impôt (695 et 444).'
regle(x,'CCB66'); ecrit(x)

# pièces
ecrit({'id':'traiter-les-pieces','titre':'Traiter les pièces du mois','page':'Pièces','partie':'societe/pieces','moment':'mois','fonction':'Comptabilité',
 'seul':'Vous traitez chaque pièce jusqu’à ce que « À traiter » affiche 0.','avec':'En « Tenue par mon expert-comptable », il le fait dans son espace.',
 'but':'Vos ventes, vos paiements et vos achats sont déjà en comptabilité. Cette page montre seulement ce qui attend un geste de vous : une facture reçue, ou un écart de caisse.',
 'avant':['Le relevé de banque du mois, déjà importé','Vos charges du mois, déjà saisies'],
 'etapes':['Ouvrez « Pièces ». L’onglet « À traiter » montre le nombre de pièces qui attendent.','Choisissez une pièce, à gauche. PILIQI montre la facture et l’écriture qu’il propose, à droite.','Choisissez le bon bouton. Le tableau plus bas vous guide.','Recommencez jusqu’à 0, puis figez le mois dans « Écritures ».'],
 'groupes':[
  {'t':'Une facture reçue par voie électronique','champs':[
   ch('Créer une charge','La facture n’est nulle part encore : PILIQI fait la charge et son écriture.','Le bouton sous l’écriture proposée.','Clim Services · 360,00 €','Vérifiez le compte proposé, ici 615 (entretien et réparations).'),
   ch('Joindre à une écriture','Vous aviez déjà saisi l’écriture à la main, sans sa pièce. Choisissez-la, puis « Joindre la pièce ».','La liste des écritures marquées « Pièce à indiquer ».','29/11/2027 · Entretien de la climatisation · 360,00 €','Ne créez pas aussi une charge : la dépense compterait deux fois.'),
   ch('Joindre à une opération de banque','La dépense est déjà classée dans « Banque ». Choisissez l’opération, puis « Joindre la pièce ».','PILIQI montre d’abord les opérations du même montant.','01/12/2027 · PRLV SEPA CLIM SERVICES · − 360,00 €','Même montant ne veut pas dire même facture : lisez le nom.'),
   ch('Motif','Pour « Classer sans écriture » : pourquoi cette pièce ne va pas en comptabilité.','Ce que vous voyez sur la pièce.','Facture reçue en double','Obligatoire. La pièce reste rangée dans « Classées ».')]},
  {'t':'Un écart de comptage de caisse','champs':[
   ch('Saisir l’écriture','La caisse comptée n’est pas égale à la caisse calculée. PILIQI prépare l’écriture de la différence, avec le comptage comme pièce.','La ligne « Écart de comptage ».','Paris 11e · Oberkampf : il manque 5,00 €','Cherchez d’abord l’erreur : un billet oublié, un rendu faux.')]}],
 'reperes':[
  {'t':'Quel bouton choisir ?','tete':['Ce que vous avez','Le bouton'],'lignes':[['Une facture de frais, rien de saisi','« Créer une charge »'],['Une écriture déjà saisie, sans pièce','« Joindre à une écriture »'],['Une ligne de banque déjà classée','« Joindre à une opération de banque »'],['Une facture en double, une publicité','« Classer sans écriture »'],['Une facture de marchandises à revendre','Dans l’établissement : « Factures d’achat », « Reçues »']]},
  {'t':'Ce que cette page ne montre pas','tete':['Document','Pourquoi'],'lignes':[['Factures, tickets, avoirs','Leur écriture est déjà faite'],['Paiements et clôtures de caisse','Leur écriture est déjà faite'],['Charges validées et factures d’achat','Leur écriture est déjà faite']]}],
 'exemples':[{'t':'La facture de Clim Services, 360,00 €, avec « Créer une charge »','champs':[['Date','29/11/2027'],['Total HT','300,00 €'],['TVA 20 %','60,00 €'],['Total TTC','360,00 €']],'ecriture':[['615','Entretien et réparations','300,00',''],['44566','TVA déductible sur autres biens et services','60,00',''],['401','Fournisseur Clim Services','','360,00']],'note':'Quand le prélèvement arrive à la banque, vous le classez sur cette charge.'},
  {'t':'Il manque 5,00 € dans la caisse','champs':[['Pièce','Le comptage du 29/11/2027']],'ecriture':[['658','Charges diverses de gestion courante','5,00',''],['530','Caisse','','5,00']],'note':'S’il y a 5,00 € de trop, c’est l’inverse : 530 au débit, 758 au crédit.'}],
 'hors':[],'suite':['La pièce passe dans « Classées ».','L’écriture apparaît dans « Écritures », avec sa pièce.','Quand tout est à 0, le mois peut se figer.'],
 'regles':['CPT23','FEL45','CCB36','CPT59','CPT27'],'ecrans':[]})
