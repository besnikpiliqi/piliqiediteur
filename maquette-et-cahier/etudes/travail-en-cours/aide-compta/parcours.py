"""Le parcours du guide « Faire sa comptabilité pas à pas » : ordre des moments et des chapitres. Un chapitre écrit a son fichier chapitres/<id>.json."""
import json,os,glob
D='/tmp/claude-0/s/776445562285/scratchpad/aide-compta/'
MOMENTS=[('depart','Avant de commencer','Une seule fois, au début'),('fil','Au fil des jours','Dès qu’une facture ou un ticket arrive'),('mois','Chaque mois','Quand le relevé de la banque est là'),('impots','Les impôts et la paie','À leurs dates'),('an','En fin d’année','Après le dernier jour de l’exercice'),('cas','Selon votre activité','Seulement si vous êtes concerné'),('main','À garder sous la main','Pour s’y retrouver')]
CH=[ # id, moment, titre, phrase
('choisir-qui-tient-la-comptabilite','depart','Choisir qui tient la comptabilité','Vous, votre comptable ou un autre logiciel'),
('regler-votre-tva','depart','Régler votre TVA','Régime, rythme des déclarations, options'),
('regler-votre-exercice','depart','Régler votre exercice','Sa date de fin et le régime de vos bénéfices'),
('ajouter-votre-compte-bancaire','depart','Ajouter votre compte bancaire','Celui de la société, jamais le vôtre'),
('reprendre-votre-comptabilite','depart','Reprendre votre comptabilité d’avant','Le bilan d’ouverture, si la société existait déjà'),
('ajouter-un-fournisseur','depart','Ajouter un fournisseur','Son nom, son SIREN et son compte bancaire'),
('ajouter-une-charge','fil','Ajouter une charge','Loyer, électricité, assurance, honoraires…'),
('note-de-frais-et-trajet','fil','Noter un frais ou un trajet','Ce que vous avez payé avec votre propre argent'),
('corriger-une-charge','fil','Corriger une charge ou saisir un avoir','Une erreur, ou un remboursement du fournisseur'),
('enregistrer-une-immobilisation','fil','Enregistrer du matériel','Ce que vous gardez plusieurs années'),
('importer-la-banque','mois','Importer la banque et classer chaque ligne','D’où vient l’argent, où il part'),
('verifier-la-banque','mois','Vérifier que la banque tombe juste','Le rapprochement bancaire'),
('traiter-les-pieces','mois','Traiter les pièces du mois','Factures reçues et écarts de caisse'),
('saisir-une-ecriture','mois','Saisir une écriture','Ce que PILIQI ne passe pas de lui-même'),
('lettrer-un-compte','mois','Lettrer un compte','Relier un paiement à sa facture'),
('lire-vos-comptes','mois','Lire vos comptes','Grand livre, balance et plan de comptes'),
('declarer-votre-tva','mois','Déclarer votre TVA','Où recopier chaque montant, puis noter le dépôt'),
('verifier-les-controles','mois','Passer les contrôles','Ce que PILIQI vérifie, et comment réparer'),
('estimer-votre-impot','impots','Estimer l’impôt sur les sociétés','Acomptes et solde de l’année'),
('noter-une-echeance','impots','Noter une échéance ou un dépôt','CFE, liasse, impôt déjà payé'),
('enregistrer-la-paie','impots','Enregistrer la paie','Bulletins, cotisations et DSN'),
('travaux-d-inventaire','an','Faire les travaux d’inventaire','Stock, amortissements, factures à cheval sur deux années'),
('cloturer-l-exercice','an','Clôturer l’exercice','Comptes annuels, liasse et clôture'),
('approuver-les-comptes','an','Approuver les comptes et verser un dividende','La décision des associés'),
('telecharger-le-fec','an','Télécharger le fichier des écritures','Le FEC, demandé en cas de contrôle'),
('micro-entrepreneur','cas','Vous êtes micro-entrepreneur','Livre des recettes et registre des achats'),
('profession-liberale','cas','Vous êtes en profession libérale','Recettes, dépenses et déclaration 2035'),
('credit-de-tva-et-prorata','cas','Crédit de TVA et prorata','Vous récupérez plus de TVA que vous n’en devez'),
('ventes-dans-l-union','cas','Ventes à distance dans l’Union','La déclaration du guichet unique (OSS)'),
('les-mots','main','Les mots de la comptabilité','Débit, crédit, brouillard, lettrage… en clair'),
('les-ecritures-courantes','main','Quelle écriture pour quelle opération','Apport, emprunt, impôt payé, frais de banque…'),
]
def donnees():
    c=[]
    for i,m,t,p in CH:
        f=D+f'chapitres/{i}.json'; x=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else None
        c.append({'i':i,'m':m,'t':t,'p':p,'x':x})
    return {'m':[{'i':i,'t':t,'p':p} for i,t,p in MOMENTS],'c':c}
