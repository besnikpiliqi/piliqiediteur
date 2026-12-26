import json, re, html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/WBi.json'))
H='Propriétaire · SAS Mobile Express'
PANH='Responsable de l’établissement de Montreuil'
PROP_L='Propriétaire · EI Atelier Lemoine'
PROP_B='Propriétaire · SARL Boulangerie des Quais'
# ce qui se montre et compte des pages corrigées
C={
'WBi-C1':('—','Index du module 5 : section « formule-légère » retirée, « Stock » reformulé','abonnements-formules.md l. 20'),
'WBi-C2':('Visiteur','Aide : le paiement par lien est dans le forfait et demande un compte Stripe connecté','abonnements-formules.md l. 26'),
'WBi-C3':(H,'Guichet unique : la page s’ouvre aussi depuis la page « TVA » avec « TVA en temps réel »','guichet-unique-oss.md l. 90 ; abonnements-formules.md l. 22'),
'WBi-C4':(PROP_L,'Tenue à la sortie du micro : comptabilité avec « Comptabilité », « Ajouter cette fonction »','abonnements-formules.md l. 23 ; regime-micro-et-reel.md l. 29'),
'WBi-C5':(PROP_L,'Bilan d’ouverture après le micro : bande à la carte','abonnements-formules.md l. 23'),
'WBi-C6':(PROP_L,'« À faire » du passage au réel : rappel des fonctions','abonnements-formules.md l. 23 ; regime-micro-et-reel.md l. 29'),
'WBi-C7':(PROP_L,'« À faire » après « J’ai compris » : bande à la carte','abonnements-formules.md l. 23 ; regime-micro-et-reel.md l. 29'),
'WBi-C8':('—','Index du module 11 : vocabulaire à la carte','abonnements-formules.md l. 23'),
'WBi-C9':(PANH,'Liste des achats en lecture seule : citations de la bande remises à jour','abonnements-formules.md l. 20'),
'WBi-C10':(PANH,'Liste des achats vide : citations de la bande remises à jour','abonnements-formules.md l. 20'),
'WBi-C11':(PANH,'Liste des achats : citations de la bande remises à jour, tableau tenu à 1 280 px','abonnements-formules.md l. 20'),
'WBi-C12':(PANH,'Prix de vente en lecture seule : bande à la carte','abonnements-formules.md l. 20'),
'WBi-C13':(PANH,'Prix de vente : bande à la carte','abonnements-formules.md l. 20'),
'WBi-C14':(PANH,'Paiement en ligne choisi : le lien est dans le forfait','abonnements-formules.md l. 26'),
'WBi-C15':(PANH,'Paiement en ligne sans compte Stripe : le lien est dans le forfait','abonnements-formules.md l. 26'),
'WBi-C16':(H,'TVA de la société : avec « TVA en temps réel », la page mène au guichet unique','guichet-unique-oss.md l. 90'),
'WBi-C17':('Visiteur','Politique de confidentialité : la commission telle que la règle la dit','donnees-personnelles.md l. 39'),
'WBi-C18':(H,'E-reporting : « Pas encore transmise », « Échéance le 10/12 »','facture-electronique.md l. 101'),
'WBi-C19':('—','Index du module 9 : vignette de N9.6 remise à jour','facture-electronique.md l. 101'),
}
N={
'C08':'Page d’une fonction non prise : message et « Ajouter cette fonction »',
'C08b':'La même page pour un autre compte : message seul',
'C10':'Devis émis sans « Devis en ligne » : PDF, impression, accord et refus notés',
'C11':'Société au forfait seul : menu et tableau de bord',
'C11b':'Établissement au forfait seul : menu et « À faire »',
'C12':'Fenêtre des autorisations : « Comptabilité » grisée, « Hors de votre abonnement »',
'C20':'Charges en lecture seule après le retrait',
'C21':'CA3 notées en lecture seule après le retrait de la TVA en temps réel',
'C22':'Comptabilité en lecture seule après le retrait',
'C23':'Dépôt refusé, place pleine, dans un établissement : sans chiffre ni bouton',
'C23b':'Dépôt refusé, place pleine, dans l’espace de la société : place, poids et « Ajouter « Stockage » »',
'C24':'« À faire » : place des documents à 80 %',
'W30-PLACE-COMPTABLE':'Alerte : place pleine née d’un envoi du comptable',
'W30-FIN-STOCKAGE':'Alerte : « Stockage » a pris fin',
'C25':'Trésorerie sans TVA estimée ni échéance de la CA3',
'C27':'Charge en attente de sa pièce : « À valider », sans TVA déduite',
}
def titre(p):
    s=open(EC+p,encoding='utf-8').read()
    return html.unescape(re.search(r'<title>(.*?)</title>',s,re.S).group(1)).replace('|','-').strip()
out=['# Lot WBi (vague B)','','Fonctions à la carte, menus, lectures après un retrait, place des documents : 19 pages corrigées et 16 écrans nouveaux, aux données fictives fixes. Les ids des écrans nouveaux (C08 à C27, W30) sont distincts des entrées WBi-C1 à WBi-C19. La page à retirer (N5.13) est pour le coordinateur.','',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
def ligne(i,p,compte,sorte,montre,regles):
    dos,page=p.rsplit('/',1)
    out.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(i,dos,page,titre(p),compte,sorte,montre,regles))
for e in d['pages_a_corriger']:
    c=C[e['id']]; ligne(e['id'],e['chemin'],c[0],e['sorte'],c[1],c[2])
for e in d['ecrans_nouveaux']:
    ligne(e['id'],e['chemin'],e['compte'],'écran nouveau',N[e['id']],e['regle'])
open(EC+'images-module-1d/LISEZMOI-ECH-WBi.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
L=[]
for e in d['pages_a_corriger']+d['ecrans_nouveaux']:
    p=e['chemin']; L.append('maquette-et-cahier/en-cours/'+p)
    if not p.endswith('/index.html'):
        for s in ('clair-1280','clair-390','sombre-1280','sombre-390'):
            f=p[:-5]+'-'+s+'.webp'
            import os; assert os.path.exists(EC+f), f
            L.append('maquette-et-cahier/en-cours/'+f)
L.append('maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-WBi.md')
open('../WBi-a-commiter.txt','w').write('\n'.join(L)+'\n')
print(len(out)-6, len(L), len(set(L)))
