import json, re
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lot=json.load(open(W+'lots/W20i.json',encoding='utf-8'))['ecrans']
compte={e['id']:e['depart']['compte'] for e in lot}
M17,M14='images-module-17','images-module-14'
CH='charges-et-tva.md'
rows=[
('E020',M17,'N17.12-apercu-piece-charge','aperçu','la pièce déposée d’une charge (facture du Garage du Port) lue à côté du détail de la charge',CH+' l. 29–30'),
('E060',M17,'N17.12-suppression-charge-confirmation','fenêtre','confirmation de la suppression d’une charge « à valider » et de sa pièce',CH+' l. 44'),
('E060',M17,'N17.12-suppression-charge-confirmation-apres','après','la liste du mois sans la charge supprimée ; la TVA estimée ne change pas',CH+' l. 44 et l. 48'),
('E102',M17,'N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form','fenêtre','formulaire des chiffres d’une pièce déposée sans chiffres, au plus simple (champs préremplis de la ligne)',CH+' l. 29–37'),
('E102',M17,'N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form-apres','après','la charge garde l’état « à valider » avec ses chiffres saisis',CH+' l. 37'),
('E042',M17,'N17.12-correction-charge-validee-formulaire-charge-edit','fenêtre','correction d’une charge validée : motif obligatoire et nouvelle charge',CH+' l. 44'),
('E042',M17,'N17.12-correction-charge-validee-formulaire-charge-edit-apres','après','la charge d’origine, son extourne et la nouvelle charge ; totaux et TVA du mois recalculés',CH+' l. 44 et l. 48'),
('E033',M17,'N17.1-saisie-ou-modification-credit-tva-societe-son-pr','fenêtre','le propriétaire indique son crédit de TVA de départ : déclaration et solde',CH+' l. 106–115'),
('E033',M17,'N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres','après','le crédit saisi, « à vérifier par votre comptable », avec son geste « Modifier »',CH+' l. 114'),
('E071',M17,'N17.4-correction-saisie-temps-ligne-semaine-edition','fenêtre','correction d’une saisie de temps de la semaine',"equipe-du-cabinet.md l. 43"),
('E072',M17,'N17.4-retrait-saisie-temps-confirmation','fenêtre','confirmation du retrait d’une saisie de temps (marquée « Retirée », jamais effacée)',"equipe-du-cabinet.md l. 43"),
('E142',M17,'N17.12-modification-charge-formulaire-edition','fenêtre','formulaire d’une charge « à valider » en modification',CH+' l. 33–37'),
('E142',M17,'N17.12-modification-charge-formulaire-edition-apres','après','la liste après la modification, avec l’auteur de la modification',CH+' l. 44 et l. 48'),
('E119',M17,'N17.12-saisie-ecriture-formulaire-nouvelle-ecriture','fenêtre','saisie d’une écriture au brouillard : journal, date, libellé, pièce, lignes',"comptabilite.md l. 27–29"),
('E119',M17,'N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres','après','l’écriture au brouillard dans la liste',"comptabilite.md l. 27–29"),
('E171',M17,'N17.12-mois-novembre-fige-confirmation-etat-fige','après','novembre « Figé » après le geste, décembre ouvert',"comptabilite.md l. 19 et l. 33"),
('E302',M17,'N17.12-fec-produit-dossier-telechargement-etat-fec-prod','après','extraction « Écritures de l’exercice en cours » d’un dossier dont l’exercice est ouvert',"comptabilite.md l. 72 et l. 74"),
('E303',M17,'N17.12-fec-produit-remis-societe-etat-fec-remis','après','FEC de l’exercice remis à la société par le cabinet, avec auteur, date et empreinte',"production-comptable-du-cabinet.md l. 25"),
('E300',M17,'N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de','après','page TVA d’un dossier non lié : CA3 « Déposée », notée le 17/12/2027',"declaration-de-tva.md l. 32 et l. 52"),
('E301',M17,'N17.2-feuille-maitresse-cycle-revision','après','page de refus du serveur : la feuille maîtresse ne se dessine ni ne se code (question ouverte QW15-11)',"equipe-du-cabinet.md l. 52"),
('E304',M17,'N17.5-honoraires-facturer-apres-emission-cinq-factures','après','honoraires à facturer après l’émission des cinq factures prêtes ; une ligne reste à préciser',"production-comptable-du-cabinet.md l. 28 et l. 29"),
('E305',M17,'N17.7-lecture-pdf-lettre-mission-version-2','aperçu','lecture du PDF de la lettre de mission (version 2) dans une fenêtre',"equipe-du-cabinet.md l. 67"),
('E306',M17,'N17.7-comptes-arretes-apres-enregistrement-arrete-prop','après','comptes arrêtés par le Gérant le 15/04/2028 (option a de Q17.7, question ouverte)',"comptabilite-cloture-banque-et-tresorerie.md l. 15 et l. 18"),
('E205',M17,'N17.4-correction-credit-tva-depart-champ-edition','fenêtre','correction du crédit de TVA de départ par le comptable : solde et motif obligatoire',CH+' l. 112'),
('E205',M17,'N17.4-correction-credit-tva-depart-champ-edition-apres','après','crédit corrigé à -613,89 €, vérifié, avec auteur, date et motif',CH+' l. 112'),
('E206',M17,'N17.4-modification-credit-tva-depart-expert-comptable','fenêtre','modification du crédit de TVA de départ par l’expert-comptable déclaré',CH+' l. 111 et l. 112'),
('E206',M17,'N17.4-modification-credit-tva-depart-expert-comptable-apres','après','crédit modifié à -613,89 €, vérifié, avec auteur, date et motif',CH+' l. 112'),
('E200',M14,'N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti','après','la TVA après « Confirmer le crédit » : bandeau « à vérifier » retiré, crédit vérifié',CH+' l. 112'),
('E201',M14,'N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob','fenêtre','fenêtre pour corriger le crédit de TVA de départ avec un motif obligatoire',CH+' l. 112'),
('E201',M14,'N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres','après','crédit corrigé à -613,89 €, vérifié',CH+' l. 112'),
]
def titre(dossier,name):
    s=open(EC+dossier+'/'+name+'.html',encoding='utf-8').read(3000000)
    t=re.search(r'<title>(.*?)</title>',s,re.S).group(1)
    return t.replace(' · PILIQI','').strip()
out=['# Lot W20i : écrans manquants des parties 17 et 14','',
'Pages dessinées par le lot W20i, chacune à partir de sa page de départ : un « Nouvel écran » en tête de l’annotation, la fenêtre ou l’état que le bouton ouvre, les images claire et sombre en 1280 et en 390 à côté de la page. Les écrans sans règle détaillée sont dessinés au plus simple ou comme une page de refus.','',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
def regle(dossier,name):
    s=open(EC+dossier+'/'+name+'.html',encoding='utf-8').read()
    a=s.find('<aside class="annotation"'); l=s[a:s.find('</li>',a)]
    m=re.findall(r'\(([^()]*\.md l\.[^()]*)\)',l)
    return m[-1] if m else ''
for i,d,n,sorte,quoi,reg in rows:
    reg=regle(d,n) or reg
    out.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(i,d,n,titre(d,n),compte[i],sorte,quoi,reg))
open(EC+'images-module-1d/LISEZMOI-ECH-W20i.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(rows),'lignes')
