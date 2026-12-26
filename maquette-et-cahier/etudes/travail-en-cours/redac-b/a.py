# -*- coding: utf-8 -*-
import json
D='/tmp/claude-0/s/776445562285/scratchpad/aide-compta/chapitres/'
def f(c,q,o='',e='',a='',libre=False):
    d={'c':c}
    if libre: d['libre']=True
    d.update({'q':q,'o':o,'e':e,'a':a}); return d
def ecrire(x): json.dump(x,open(D+x['id']+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
CODE=f('Code de votre application d’authentification','Le code à 6 chiffres affiché sur votre téléphone. Il confirme l’enregistrement.','Votre application d’authentification.','482 913','',True)

# 1 TVA
ecrire({'id':'declarer-votre-tva','titre':'Déclarer votre TVA','page':'TVA','partie':'societe/tva','moment':'mois','fonction':'TVA en temps réel',
'seul':'PILIQI prépare les lignes. Vous déposez sur impots.gouv.fr, puis vous notez la CA3 (la déclaration de TVA).',
'avec':'Votre comptable prépare la CA3. Cabinet lié : vous donnez l’accord, il l’envoie aux impôts (télétransmission).',
'but':'Après chaque période terminée : un mois ou un trimestre, selon votre régime. La CA3 est votre déclaration de TVA.',
'avant':['Vos charges et vos achats de la période, validés','Votre espace professionnel sur impots.gouv.fr','Votre dernière déclaration de TVA, pour le crédit de départ'],
'etapes':['Ouvrez « TVA » et regardez la période à déclarer.','Si PILIQI le demande, touchez « Indiquer mon crédit de TVA ».','Sans cabinet lié : recopiez chaque ligne sur impots.gouv.fr, puis déposez.','Payez la TVA hors de PILIQI.','Revenez, touchez « Noter une CA3 » et joignez l’accusé de réception.','Avec un cabinet lié : relisez la CA3 envoyée, puis « Donner mon accord ».'],
'groupes':[
 {'t':'Une seule fois : le crédit de TVA de départ','champs':[
  f('Déclaration','Choisissez une déclaration de TVA déjà déposée, pour une période terminée. PILIQI part de la plus récente.','Vos déclarations sur impots.gouv.fr.','Septembre 2027','La liste commence à votre mois d’arrivée dans PILIQI.'),
  f('Solde de la déclaration (€)','Un crédit s’écrit avec un signe moins. Sans crédit, écrivez 0,00.','La ligne « Crédit de TVA à reporter » de cette déclaration.','-2 106,00','Un montant positif est refusé : une TVA déjà payée ne se reporte pas.')]},
 {'t':'Noter la CA3 déposée (fenêtre « Noter une CA3 »)','champs':[
  f('Période','Choisissez la période que vous venez de déposer. Seules les périodes finies sont proposées.','L’accusé de réception.','novembre 2027'),
  f('TVA nette due (ligne 28)','La TVA à payer, en euros entiers. Laissez vide si vous avez un crédit.','La ligne 28 de la déclaration déposée.','10 942','Une TVA à payer et un crédit ne se notent jamais ensemble.'),
  f('Crédit de TVA (ligne 25)','Le crédit, quand la TVA à déduire dépasse la TVA due. Laissez vide sinon.','La ligne 25 de la déclaration.','3 906'),
  f('Remboursement demandé (ligne 26)','La part du crédit que vous demandez à vous faire rembourser. Laissez vide si vous gardez tout.','La ligne 26.','1 800','Il faut au moins 760 € en cours d’année, 150 € en décembre ou au dernier trimestre.'),
  f('Crédit à reporter (ligne 27)','La part du crédit gardée pour la déclaration suivante.','La ligne 27.','2 106','La ligne 26 plus la ligne 27 doit égaler la ligne 25.'),
  f('Date de dépôt','Le jour où vous avez envoyé la déclaration.','L’accusé de réception de la DGFiP (les impôts).','02/12/2027','Une date avant la fin de la période est refusée.'),
  f('Accusé de réception de la DGFiP (PDF)','Joignez le document qui prouve le dépôt.','Votre espace professionnel, après l’envoi.','accuse-reception-TVA-0641-M11.pdf','',True),
  f('Motif de la nouvelle note','Pour corriger une période déjà notée : expliquez l’erreur. La dernière note vaut.','','Erreur de saisie de la ligne 28','Une note ne s’efface jamais : l’ancienne reste dans l’historique.'),
  CODE]},
 {'t':'Avec un cabinet lié : donner votre accord','champs':[
  f('Compte qui paiera','Choisissez le compte que les impôts prélèveront. Trois comptes au plus.','La fenêtre « Donner mon accord ».','Compte courant · •••• 4821','Ce compte doit être déclaré sur impots.gouv.fr, avec un mandat signé à la banque.',True),
  f('Ajouter un compte','Sans compte enregistré, l’accord est refusé. Indiquez le titulaire, l’IBAN et le BIC.','Votre RIB.','','PILIQI ne vérifie pas ce compte : relisez l’IBAN.',True),
  f('Donner mon accord','Vérifiez le montant et la date de prélèvement, puis confirmez avec le code à 6 chiffres.','','','Seul le propriétaire peut le faire. Un montant prélevé en partie laisse un reste à payer par vous.',True),
  f('Poser une question','Un doute sur un montant ? Posez la question à votre comptable au lieu de donner l’accord.','','','',True)]}],
'reperes':[
 {'t':'Le cadre A : ce que vous avez vendu et acheté','tete':['Case','D’où vient le montant dans PILIQI'],'lignes':[
  ['A1','Vos ventes taxables, hors taxes, marge des occasions comprise. Pas la vente d’un bien de la société.'],
  ['A2','Vente d’un bien de la société, cadeau dont la TVA est reprise, sous-traitance de travaux autoliquidée (vous comptez la TVA).'],
  ['A3','Services achetés à un prestataire établi hors de France.'],
  ['A4','Les importations : biens venus d’un pays hors de l’Union.'],
  ['B2','Biens achetés dans un autre pays de l’Union (charges et achats).'],
  ['B4','Achats en France à un fournisseur établi ailleurs.'],
  ['B5','Les avoirs du mois et autres sommes rendues aux clients : leur montant hors taxes.'],
  ['E1','Exportations, ventes vers un département d’outre-mer, détaxes validées par la douane.'],
  ['E2','Part hors marge des occasions, ventes exonérées, services à un client hors de France, vos travaux sous-traités sans TVA.'],
  ['E3','Ventes à distance déclarées au guichet unique.'],
  ['F2','Livraisons à des professionnels d’un autre pays de l’Union.'],
  ['F8','Avoirs sur des ventes non imposables ou du guichet unique.']]},
 {'t':'La TVA due : une ligne par taux','tete':['Où','Cases et taux'],'lignes':[
  ['Métropole (hors Corse)','08 : 20 % · 9B : 10 % · 09 : 5,5 % · T6 : 2,1 %'],
  ['Corse','08 : 20 % · 09 : 5,5 % · TC : 13 % · T3 : 10 % · T4 : 2,1 % · T5 : 0,9 %'],
  ['Guadeloupe, Martinique, La Réunion','10 : 8,5 % · 11 : 2,1 % · T1 : 1,75 % · T2 : 1,05 %'],
  ['Lignes I','Les importations, sur la ligne I de leur taux.'],
  ['13','Un montant à un taux qui n’est plus en vigueur.'],
  ['15','TVA à rendre : avoir d’un fournisseur, charge annulée après sa déclaration, prorata en baisse, stock sorti.'],
  ['5B','TVA d’une vente arrivée en retard, et le surplus de TVA enregistrée.'],
  ['16','Le total de la TVA due.'],
  ['17 et 18','Dont : TVA des achats dans l’Union (17), et des opérations vers Monaco (18).']]},
 {'t':'La TVA à déduire et le résultat','tete':['Case','D’où vient le montant dans PILIQI'],'lignes':[
  ['19','TVA des immobilisations (matériel gardé plusieurs années).'],
  ['20','TVA des marchandises et des autres charges.'],
  ['21','TVA des avoirs rendus aux clients, prorata en hausse, TVA à déduire oubliée.'],
  ['22','Le crédit de la déclaration d’avant (sa ligne 27).'],
  ['22A','Le prorata (part de TVA récupérable) d’une société mixte : ventes avec et sans TVA.'],
  ['23','Le total de la TVA à déduire.'],
  ['24','Dont la TVA des importations, déjà comptée en 19 ou 20.'],
  ['25 · 26 · 27','Crédit (23 moins 16) · remboursement demandé · crédit à reporter (25 moins 26).'],
  ['TD · 28','La TVA due (16 moins 23) · la TVA nette due.'],
  ['29','Taxes assimilées : PILIQI n’en calcule aucune. Remplissez-la si vous en devez.'],
  ['32','Total à payer : la ligne 28 plus la ligne 29.'],
  ['B3, F3, X, Y, Z, AA, AB, Y6','Pétrole, énergie, groupe : PILIQI les laisse vides. Remplissez-les si vous êtes concerné.']]},
 {'t':'Avant de recopier','tete':['Point','À faire'],'lignes':[
  ['Les centimes','Arrondissez chaque ligne à l’euro : 0,50 € et plus montent. Additionnez ensuite ces lignes.'],
  ['La TVA d’un taux','Comparez la TVA enregistrée et la base × le taux. Déclarez la plus haute ; un surplus va en 5B.'],
  ['Un montant en retard','Il part dans la déclaration en cours. PILIQI prépare le texte du cadre « correspondance ».'],
  ['La date','PILIQI dit « vers le » si vous avez saisi votre jour. Vérifiez-le sur impots.gouv.fr.']]},
 {'t':'Une erreur après le dépôt','tete':['Votre cas','Ce qu’il faut faire'],'lignes':[
  ['Vous avez noté un mauvais chiffre','Notez la même période à nouveau, avec un motif.'],
  ['La déclaration déposée est fausse, sans cabinet','Corrigez-la sur impots.gouv.fr, puis notez la correction avec un motif.'],
  ['Elle a été télétransmise par votre cabinet','Le cabinet la remplace ou envoie une déclaration qui la corrige. Vous redonnez votre accord.'],
  ['Elle est « Rejetée »','Le cabinet la reprend, puis vous redonnez votre accord.']]}],
'exemples':[
 {'t':'Noter la CA3 de novembre 2027','champs':[['Période','novembre 2027'],['TVA nette due (ligne 28)','10 942'],['Date de dépôt','02/12/2027']],'note':'Lignes arrondies : 17 523 de TVA due, moins 6 181 à déduire, moins 400 de crédit, donnent 10 942.'},
 {'t':'Un mois à payer, avec le crédit d’avant (octobre 2027)','champs':[['Période','octobre 2027'],['TVA nette due (ligne 28)','7 805'],['Date de dépôt','19/11/2027']],
  'ecriture':[['44571','TVA collectée (due aux impôts)','23 965,00',''],['44566','TVA à récupérer','','14 054,00'],['44567','Crédit de TVA à reporter','','2 106,00'],['44551','TVA à payer','','7 805,00']],
  'note':'PILIQI passe l’écriture seul à la note. Le débit est la colonne de gauche, le crédit celle de droite. Montants ronds pour l’exemple.'},
 {'t':'Un mois de crédit (septembre 2027)','champs':[['Crédit de TVA (ligne 25)','3 906'],['Remboursement demandé (ligne 26)','1 800'],['Crédit à reporter (ligne 27)','2 106'],['Date de dépôt','19/10/2027']],'note':'1 800 + 2 106 = 3 906 : la somme égale bien la ligne 25.'}],
'hors':[['Compte courant','choix du compte, expliqué par « Compte qui paiera »'],['Compte de TVA','choix du compte, expliqué par « Compte qui paiera »']],
'suite':['La période est « Notée » : sa ligne 27 sera le crédit de la déclaration suivante.','Sans cabinet lié, payez la TVA vous-même, hors de PILIQI. PILIQI ne déplace aucun argent.','Avec un cabinet lié, la TVA est prélevée à l’échéance, après votre accord.','Quand la banque montre le paiement, classez la ligne dans « Banque ».','Une date dépassée apparaît dans « À faire ». PILIQI ne calcule ni intérêt ni majoration.'],
'regles':['AFO22','DTV22','DTV27','DTV34','DTV35','DTV36','DTV40','DTV41','DTV42','DTV46','DTV47','DTV48','DTV49','DTV52','DTV53','DTV54','DTV57','DTV58','DTV59','DTV61','DTV63','DTV64','DTV65','DTV66','DTV67','DTV68','DTV70','DTV71','TEX24','TEX27','PRR26','PRR34','PRR37','PRR38','PRR39','PRR42','CPT52','GUO95'],
'ecrans':['614','620','618','646','624','626']})

# 2 crédit et prorata
ecrire({'id':'credit-de-tva-et-prorata','titre':'Crédit de TVA et prorata','page':'TVA','partie':'societe/credit-de-tva-et-prorata','moment':'cas','fonction':'TVA en temps réel',
'seul':'Vous demandez le remboursement sur impots.gouv.fr, notez la réponse et suivez le prorata.',
'avec':'Le comptable qui voit votre TVA peut indiquer ou confirmer le crédit de départ. Le prorata revient à qui valide les charges.',
'but':'Vous avez plus de TVA à récupérer que de TVA due. Ou votre société est mixte : ventes avec et sans TVA.',
'avant':['La CA3 (déclaration de TVA) qui porte le crédit','La réponse des impôts, si vous en avez une','Pour le prorata : vos ventes prévues de l’année'],
'etapes':['Demandez le remboursement sur impots.gouv.fr, en ligne 26 de votre déclaration.','Notez la CA3 : la demande apparaît dans PILIQI.','Ouvrez-la depuis la ligne 26 de la page « TVA ».','À la réponse des impôts, touchez « Noter la décision ».','Société mixte : saisissez le prévisionnel, puis confirmez le prorata après l’année.'],
'groupes':[
 {'t':'La réponse des impôts (fenêtre « Noter la décision »)','champs':[
  f('Date de la décision','La date de la réponse des impôts.','Leur courrier ou message.','12/11/2027'),
  f('Pièce de l’administration','Joignez leur réponse. Elle est facultative.','Votre espace professionnel.','decision-remboursement-TVA-sept-2027.pdf'),
  f('Versée','La part que les impôts versent sur le compte de la société.','La réponse reçue.','1 200,00'),
  f('Imputée sur une dette fiscale','La part qu’ils utilisent pour payer une autre dette fiscale. Elle est accordée, sans être versée.','La réponse reçue.','200,00'),
  f('Refusée en la forme','La part refusée pour un défaut de la demande, seuil non atteint compris. Elle redevient un crédit.','La réponse reçue.','400,00'),
  f('Refusée au fond','La part refusée sur le fond. Elle ne revient pas.','La réponse reçue.','0,00','Les quatre parts font ensemble le montant demandé.'),
  f('Période qui reprend la part refusée en la forme','La déclaration qui remettra cette part en ligne 22.','Une période pas encore déclarée, ou déjà notée avec cette part.','novembre 2027','Une CA3 déjà déposée ne change jamais.'),
  CODE]},
 {'t':'Le crédit de départ (« Modifier »)','champs':[
  f('Déclaration','La déclaration de TVA dont vous reprenez le crédit.','Vos déclarations sur impots.gouv.fr.','Septembre 2027','La période doit être terminée.'),
  f('Solde de la déclaration (€)','Un crédit s’écrit avec un signe moins. Sans crédit, 0,00.','La ligne « Crédit de TVA à reporter ».','-2 106,00','Faites vérifier ce montant par votre comptable. Une erreur fausse la suite.')]},
 {'t':'Le prorata : avant et pendant l’année','champs':[
  f('Ventes prévues ouvrant droit à déduction','Vos ventes hors taxes prévues cette année, avec TVA ou donnant droit à la déduire.','Votre prévision. PILIQI propose vos ventes de l’année en cours.','600 000,00'),
  f('Toutes les ventes prévues','Toutes vos ventes hors taxes prévues, avec et sans TVA.','Votre prévision.','1 000 000,00','C’est le total : il contient la somme du champ précédent.'),
  f('Le dire non représentatif','Le prorata de l’an dernier ne ressemble plus à votre activité ? PILIQI applique alors le prévisionnel.','','','',True)]},
 {'t':'Le prorata : après l’année','champs':[
  f('Confirmer le prorata définitif','Vérifiez le prorata calculé, puis confirmez. Les régularisations partent sur la déclaration en cours.','La carte du prorata.','93 %','Au plus tard sur la déclaration déposée avant le 25 avril.',True),
  f('Prorata corrigé, en pourcentage','Seulement si le calcul ne reflète pas la réalité : écrivez le bon pourcentage.','Le détail du calcul, ou votre comptable.','94'),
  f('Motif','Expliquez pourquoi vous corrigez.','','Un ancien local loué nu est exclu du calcul.','La correction demande aussi le code à 6 chiffres.')]}],
'reperes':[
 {'t':'Demander un remboursement : le minimum','tete':['Déclaration','Montant minimum'],'lignes':[
  ['Un mois de janvier à novembre, ou un des trois premiers trimestres','760 €'],['Décembre ou quatrième trimestre','150 €']]},
 {'t':'Ce que devient le crédit','tete':['Votre choix','Effet'],'lignes':[
  ['Le garder (ligne 27)','Il diminue la TVA de la déclaration suivante.'],['Le demander (ligne 26)','Il ne se reporte plus. Sa demande passe par le formulaire n° 3519.'],['Quitter un régime avec TVA','Vous pouvez demander tout le crédit, avec le formulaire n° 3519.']]},
 {'t':'Le prorata, pas à pas','tete':['Moment','Ce qu’il faut faire'],'lignes':[
  ['Êtes-vous mixte ?','Oui si une partie de vos ventes est sans TVA et ne permet pas de la récupérer. Sinon, rien à faire.'],
  ['Pendant l’année','Un achat « mixte » ne récupère que la part du prorata de l’an dernier.'],
  ['Première année','Saisissez le prévisionnel avant de valider un achat mixte.'],
  ['L’année finie','PILIQI calcule le prorata définitif. Confirmez-le ou corrigez-le.'],
  ['Les écarts','Un écart en plus va en ligne 21, un écart en moins en ligne 15.'],
  ['Le matériel','Une régularisation est à faire chaque année, jusqu’à 5 ans (20 pour un immeuble). PILIQI ne la calcule pas.']]}],
'exemples':[
 {'t':'3 906 € de crédit en septembre, dont 1 800 € demandés','champs':[['Crédit de TVA (ligne 25)','3 906'],['Remboursement demandé (ligne 26)','1 800'],['Crédit à reporter (ligne 27)','2 106']],
  'ecriture':[['44571','TVA collectée','27 255,00',''],['44583','Remboursement de TVA demandé','1 800,00',''],['44567','Crédit de TVA à reporter','2 106,00',''],['44566','TVA à récupérer','','31 161,00']],
  'note':'PILIQI passe l’écriture seul quand la CA3 est notée. Le débit est la colonne de gauche.'},
 {'t':'La réponse : une partie versée, une partie refusée','champs':[['Date de la décision','12/11/2027'],['Versée','1 200,00'],['Imputée sur une dette fiscale','200,00'],['Refusée en la forme','400,00'],['Refusée au fond','0,00'],['Période qui reprend la part refusée en la forme','novembre 2027']],'note':'1 200 + 200 + 400 + 0 = 1 800 € demandés. Les 400 € reviennent en ligne 22 de novembre.'},
 {'t':'Un prorata prévisionnel de 60 %','champs':[['Ventes prévues ouvrant droit à déduction','600 000,00'],['Toutes les ventes prévues','1 000 000,00']],'note':'Un ordinateur qui sert aux deux activités porte 200 € de TVA : vous en déduisez 120 €.'}],
'suite':['La décision notée reste lisible dans l’historique, même après une annulation de la demande.','Si la ligne 26 change (nouvelle note), l’ancienne demande est annulée et une nouvelle naît.','Le prorata d’une année sans aucune vente se garde, sans régularisation.'],
'regles':['PRR13','PRR14','PRR15','PRR16','PRR17','PRR18','PRR22','PRR24','PRR25','PRR26','PRR32','PRR33','PRR34','PRR35','PRR37','PRR38','PRR42','PRR43','CPT52','CPT58','DTV52'],
'ecrans':['633','643','644','642']})

# 3 OSS
ecrire({'id':'ventes-dans-l-union','titre':'Ventes à distance dans l’Union','page':'TVA','partie':'societe/guichet-unique-oss','moment':'cas','fonction':'',
'seul':'Vous vous inscrivez sur impots.gouv.fr. PILIQI prépare la déclaration, que vous déposez puis notez.',
'avec':'Vous notez l’inscription. Le comptable qui voit votre TVA peut noter le dépôt et le paiement.',
'but':'Vous vendez à des particuliers d’autres pays de l’Union. Au-delà de 10 000 € HT, la TVA est celle de leur pays.',
'avant':['Votre espace professionnel sur impots.gouv.fr','La date de votre demande d’inscription','Après le dépôt : le numéro de référence unique et l’attestation'],
'etapes':['Ouvrez « TVA », puis « Ventes à distance dans l’Union ».','Inscrivez-vous sur impots.gouv.fr, puis touchez « Noter l’inscription ».','Chaque trimestre, ouvrez « Déclarations du guichet unique ».','Déposez sur impots.gouv.fr, puis « Noter le dépôt ».','Payez par virement, puis « Noter le paiement ».'],
'groupes':[
 {'t':'Le seuil','champs':[
  f('Le seuil de 10 000 € HT des ventes à distance est dépassé','Cochez seulement si vos ventes faites hors de PILIQI vous font dépasser. PILIQI compte les siennes.','Vos ventes ailleurs, sans la TVA.','Non cochée','Cochée et sans inscription : vente à distance refusée jusqu’à la fin de l’année qui suit le dépassement.')]},
 {'t':'Noter l’inscription au guichet unique','champs':[
  f('Date de la demande','Le jour où vous avez demandé l’inscription sur impots.gouv.fr.','Votre espace professionnel.','08/01/2027'),
  f('Date d’effet','Choisissez la date proposée : premier jour du trimestre suivant, ou jour de votre première vente au guichet.','La liste sous le champ.','01/04/2027','La date de première vente exige une demande faite au plus tard le 10 du mois suivant.'),
  CODE]},
 {'t':'Arrêter ou annuler','champs':[
  f('Motif','« Sortie demandée » ou « Exclusion par l’administration », puis les dates de la demande et d’effet.','La décision prise ou reçue.','Sortie demandée','Une sortie se demande au moins 15 jours avant la fin d’un trimestre.'),
  f('Date d’effet','Pour une fin : toujours le premier jour d’un trimestre.','','01/01/2028'),
  f('Motif (obligatoire)','Pour annuler une inscription notée par erreur, dites pourquoi.','','Date de la demande saisie par erreur.','Possible seulement si aucune vente n’a encore été taxée au guichet.')]},
 {'t':'Noter le dépôt de la déclaration','champs':[
  f('Date du dépôt','Le jour du dépôt sur impots.gouv.fr.','L’attestation de dépôt.','24/01/2028'),
  f('Numéro de référence unique','Recopiez le numéro donné par le portail.','L’attestation de dépôt.','FR/FR07005569900/Q4.2027'),
  f('Total à payer déclaré','Le montant de l’attestation. PILIQI propose le total préparé.','L’attestation de dépôt.','842,41','S’il diffère du total préparé, l’écriture reste à compléter par vous ou votre comptable.'),
  f('Attestation de dépôt (PDF)','Joignez le document du portail.','Votre espace professionnel.','attestation-depot-OSS-T4-2027.pdf','',True)]},
 {'t':'Noter le paiement','champs':[
  f('Date du paiement','Le jour où vous avez fait le virement.','Votre relevé de banque.','25/01/2028','Le paiement se note seulement après le dépôt.'),
  f('Montant','La somme virée.','Votre relevé de banque.','842,41','Un paiement partiel laisse un reste à payer.'),
  f('Référence du virement','La référence du virement : le numéro de référence unique de la déclaration.','L’attestation de dépôt.','FR/FR07005569900/Q4.2027')]}],
'reperes':[
 {'t':'Deux pages à ne pas confondre','tete':['Page','Pour qui'],'lignes':[
  ['Ventes dans l’Union','Vos clients professionnels d’autres pays de l’Union.'],['Ventes à distance dans l’Union','Vos clients particuliers d’autres pays de l’Union.']]},
 {'t':'Le seuil, en pratique','tete':['Votre situation','Ce qui se passe'],'lignes':[
  ['Sous 10 000 € HT, l’an dernier et cette année','La TVA française s’applique.'],['Dès 8 000 € cette année','PILIQI vous prévient.'],['Au-delà de 10 000 €','Sans inscription, la vente à distance est refusée.'],['Inscrit au guichet','Taux du pays du client, même sous le seuil.'],['Franchise en base','Pas d’inscription dans PILIQI : la vente au-delà du seuil reste refusée.']]},
 {'t':'Les dates limites de dépôt','tete':['Trimestre','Déposez au plus tard le'],'lignes':[
  ['1er trimestre','30 avril'],['2e trimestre','31 juillet'],['3e trimestre','31 octobre'],['4e trimestre','31 janvier']]},
 {'t':'La durée de l’engagement','tete':['Question','Réponse'],'lignes':[
  ['Combien de temps ?','L’année de la demande et les deux suivantes, puis par périodes de deux ans.'],['Pour arrêter l’option','Écrivez aux impôts au plus tard le 31 octobre de la dernière année. PILIQI ne note pas cet écrit.'],['Après la sortie','La déclaration du dernier trimestre reste à déposer.']]},
 {'t':'Lire la déclaration','tete':['Partie','Ce que vous y voyez'],'lignes':[
  ['Ventes du trimestre','Une ligne par pays, type et taux : base, TVA de vos documents, TVA du portail.'],['Corrections','Un avoir d’un trimestre passé, dans les trois ans.'],['Total à payer','La somme des pays dus. Un pays négatif vous rembourse après le dépôt.'],['Aucune vente','La déclaration « néant » se dépose quand même.']]}],
'exemples':[
 {'t':'Une inscription demandée le 8 janvier 2027','champs':[['Date de la demande','08/01/2027'],['Date d’effet','01/04/2027']],'note':'Le trimestre suivant la demande commence le 1er avril.'},
 {'t':'Le dépôt du 4e trimestre 2027','champs':[['Date du dépôt','24/01/2028'],['Numéro de référence unique','FR/FR07005569900/Q4.2027'],['Total à payer déclaré','842,41']],
  'ecriture':[['658','Écart d’arrondi (charge)','0,01',''],['44575','TVA due au guichet unique','','0,01']],
  'note':'Le portail compte 1 centime de plus que vos documents : PILIQI passe l’écart seul.'},
 {'t':'Le virement qui suit','champs':[['Date du paiement','25/01/2028'],['Montant','842,41'],['Référence du virement','FR/FR07005569900/Q4.2027']],'note':'La déclaration passe à « Payée ».'}],
'suite':['Une fois notée déposée, la déclaration se fige. Son registre se télécharge et se garde dix ans.','PILIQI ne transmet rien et ne paie rien.','Sans dépôt après la date limite, l’« À faire » le dit en rouge.','Sans suite aux rappels trois trimestres de suite, le guichet peut vous exclure deux ans.'],
'regles':['GUO17','GUO20','GUO21','GUO22','GUO25','GUO28','GUO29','GUO31','GUO55','GUO59','GUO60','GUO61','GUO62','GUO63','GUO65','GUO68','GUO69','GUO70','GUO71','GUO74','GUO75','GUO78','GUO82','GUO86','GUO90','TER70','TER71','TER73','DTV25'],
'ecrans':['659','665','666','667','655','657','658']})
