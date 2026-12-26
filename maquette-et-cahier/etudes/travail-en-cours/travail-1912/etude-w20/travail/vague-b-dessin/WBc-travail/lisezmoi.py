import json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
d=json.load(open(W+'lots/WBc.json'))
COMPTE={'Propriétaire · SAS Mobile Express':'SH S. Haddad Propriétaire · SAS Mobile Express',
 'Administrateur · SAS Mobile Express':'LF L. Fontaine Administrateur · SAS Mobile Express',
 'Propriétaire · SARL Hôtel des Tilleuls':'SR S. Renaud Propriétaire · SARL Hôtel des Tilleuls',
 'Propriétaire · SARL Troc Multimédia':'JM J. Masson Propriétaire · SARL Troc Multimédia'}
M={'WBc-C1':('Après votre départ : factures de PILIQI','page','Le reste dû après le départ passe à 56,40 € TTC ; les marques de travail sont ôtées.'),
'WBc-C2':('À faire : facture en retard et suspension annoncée','page','La facture 000010 est due à 282,00 € ; les marques de travail sont ôtées.'),
'WBc-C3':('À faire vu par l’administrateur','page','La facture 000010 est due à 282,00 €, sans bouton ; les marques de travail sont ôtées.'),
'WBc-C4':('À faire vu par l’administrateur','page','La facture 000010 est due à 282,00 €, sans bouton ; les marques de travail sont ôtées.'),
'WBc-C5':('À attribuer : facture de PILIQI','page','La facture de novembre arrive à 320,12 € TTC ; les marques de travail sont ôtées.'),
'WBc-C6':('Importer en charge la facture de PILIQI','fenêtre','La facture de novembre s’importe à 320,12 € TTC ; les marques de travail sont ôtées.'),
'WBc-C7':('À faire après « Vérifié après appel »','page','La facture 000010 est due à 282,00 €.'),
'WBc-C8':('Factures de PILIQI : liste','page','Montants des huit fonctions au plafond ; la facture des commissions 000013 et l’avoir 000014 en tête de liste.'),
'WBc-C9':('Changer le moyen de paiement : carte','fenêtre','Fond « Abonnement » : forfait, huit fonctions, plafond, « Paiement par lien » avec sa bulle, place des documents ; décembre à 299,70 € TTC.'),
'WBc-C10':('Changer le moyen de paiement : code incorrect','fenêtre','Même fond « Abonnement » recalculé, le code refusé.'),
'WBc-C11':('Changer le moyen de paiement : prélèvement SEPA','fenêtre','Même fond « Abonnement » recalculé.'),
'WBc-C12':('Régler maintenant : choix','fenêtre','282,00 € TTC à régler ; fond « Abonnement » de novembre par fonctions.'),
'WBc-C13':('Régler maintenant : rien à payer','fenêtre','La facture n’a plus rien à payer ; même fond de novembre.'),
'WBc-C14':('Régler maintenant : virement','fenêtre','Virement de 282,00 € TTC ; même fond de novembre.'),
'WBc-C15':('Avoir de PILIQI (PDF)','fenêtre','Le reste dû de la facture 000010 passe de 306,00 € à 282,00 €.'),
'WBc-C16':('Facture de l’année (Hôtel des Tilleuls)','fenêtre','Lignes du forfait, des huit fonctions et du plafond, 966,96 € TTC.'),
'WBc-C17':('Facture de PILIQI sur deux territoires','fenêtre','Une ligne pour le forfait et chaque fonction, la ligne du plafond, 320,12 € TTC.'),
'WBc-C18':('Factures au-delà du nombre de l’année','fenêtre','251 factures de l’année pour 240, dont 4 facturées en octobre.'),
'WBc-C19':('Facture d’une hausse en cours d’année','fenêtre','Factures en plus de 20 à 50 par mois, 13,08 € TTC.'),
'WBc-C20':('Paiement en cours de confirmation','page','Le paiement de 282,00 € attend sa confirmation.'),
}
out=['# Vague B, lot WBc : règler une facture due, factures et avoirs de PILIQI','',
'Pages corrigées pour le forfait et les fonctions, et trois PDF de la commission du paiement en ligne.','',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
def regles(t): return t.split(' — ')[0]
for e in d['pages_a_corriger']:
    dossier,nom=e['chemin'].split('/')
    titre,sorte,montre=M[e['id']]
    who=COMPTE.get(e['who'],'page publique de PILIQI, sans compte' if not e['who'] else e['who'])
    out.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(e['id'],dossier,nom[:-5],titre,who,sorte,montre,regles(e['raison'])))
N=[('W30-PDF-COMMISSIONS','N24.6-facture-des-commissions','Facture des commissions du mois (PDF)','Les 57 paiements de novembre 2027, trois taux, 12,54 € TTC retenus par Stripe.','commission-paiement-en-ligne.md l. 23, l. 24, l. 25'),
('W30-PDF-COMPLEMENTAIRE','N24.6-facture-complementaire-des-commissions','Facture complémentaire des commissions (PDF)','Une commission trouvée après la facture du mois, 0,22 € TTC, payée.','commission-paiement-en-ligne.md l. 23, l. 24'),
('W30-PDF-AVOIR-COMMISSION','N24.6-avoir-d-une-commission-remboursee','Avoir d’une commission remboursée (PDF)','L’avoir 000014 de −0,22 € TTC, déjà remboursé par Stripe.','commission-paiement-en-ligne.md l. 30, l. 38 ; abonnements.md l. 50')]
for i,n,t,m,r in N:
    out.append('| %s | images-module-24 | %s | %s | SH S. Haddad Propriétaire · SAS Mobile Express | écran nouveau | %s | %s |'%(i,n,t,m,r))
open(EC+'images-module-1d/LISEZMOI-ECH-WBc.md','w').write('\n'.join(out).replace('règler','régler')+'\n')
files=[]
for e in d['pages_a_corriger']: files.append(e['chemin'])
files+=['images-module-24/'+n+'.html' for _,n,_,_,_ in N]
lst=[]
for f in files:
    lst.append(f)
    for v in ('clair-1280','clair-390','sombre-1280','sombre-390'): lst.append(f[:-5]+'-'+v+'.webp')
lst.append('images-module-1d/LISEZMOI-ECH-WBc.md')
import os
assert all(os.path.exists(EC+x) for x in lst), [x for x in lst if not os.path.exists(EC+x)]
open(W+'travail/vague-b-dessin/WBc-a-commiter.txt','w').write(''.join('maquette-et-cahier/en-cours/'+x+'\n' for x in lst))
print(len(lst))
