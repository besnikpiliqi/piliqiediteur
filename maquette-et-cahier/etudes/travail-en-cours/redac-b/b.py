# -*- coding: utf-8 -*-
exec(open('/tmp/claude-0/s/776445562285/scratchpad/redac-b/a.py',encoding='utf-8').read().split('# 1 TVA')[0])

# 4 contrôles
ecrire({'id':'verifier-les-controles','titre':'Passer les contrôles','page':'Contrôles','partie':'societe/controles','moment':'mois','fonction':'Comptabilité',
'seul':'Vous lancez les contrôles et vous réparez ce qu’ils signalent.',
'avec':'Qui tient la comptabilité répare : vous en « Tenue dans PILIQI », votre comptable en tenue par lui.',
'but':'PILIQI compare vos soldes et signale ce qui cloche. Regardez chaque mois, et toujours avant de clôturer l’exercice.',
'avant':['Le relevé de banque du mois, importé','Les charges du mois, validées'],
'etapes':['Ouvrez « Contrôles » et choisissez l’exercice.','Touchez « Relancer les contrôles ».','Sur chaque point à régler, touchez « Corriger » quand le bouton est là.','Relancez les contrôles pour vérifier.'],
'groupes':[{'t':'La page','champs':[
  f('Exercice','L’année comptable à contrôler.','La liste en haut de la page.','Exercice 2027 (en cours)'),
  f('Relancer les contrôles','Refait tous les calculs et note la date. PILIQI les refait aussi seul, à l’ouverture après un changement.','','Contrôles calculés le 03/12/2027 à 08:40','Ils ne se calculent pas à chaque écriture saisie : relancez pour voir le résultat à jour.',True),
  f('Corriger','Ce bouton vous mène là où réparer : la banque ou les charges.','','','',True)]}],
'reperes':[
 {'t':'Les huit contrôles','tete':['Contrôle','Ce qu’il vérifie','Comment réparer'],'lignes':[
  ['Pièces reçues non comptabilisées','Des charges attendent encore leur validation.','Dans « Charges », validez-les, ou demandez à qui les valide.'],
  ['Factures en double','Deux pièces du même fournisseur : même numéro, ou même mois et même montant TTC.','Comparez les deux, puis corrigez celle de trop. Voir « Corriger une charge ou saisir un avoir ».'],
  ['Rapprochement bancaire','Chaque ligne du relevé est classée et le solde de la banque tombe juste.','Dans « Banque », classez les opérations restantes.'],
  ['Compte d’attente 4711','Des opérations de banque mises de côté, sans compte.','Dans « Banque », donnez à chacune son compte.'],
  ['Créances échues depuis plus de 30 jours','Des clients n’ont pas payé, 30 jours après la date prévue.','Relancez ces clients.'],
  ['Écritures en brouillard','Des écritures saisies, pas encore validées.','Dans « Écritures », validez-les ou supprimez-les.'],
  ['Balance équilibrée','Le total des débits (gauche) égale celui des crédits (droite).','Normalement rien : PILIQI refuse de valider une écriture déséquilibrée.'],
  ['Chiffre d’affaires déclaré et comptabilisé','Vos CA3 déposées disent les mêmes ventes que la comptabilité.','Comparez la page « TVA » et la comptabilité, puis corrigez la CA3 notée ou l’écriture fausse.']]},
 {'t':'Les trois résultats','tete':['Résultat','Ce que ça veut dire'],'lignes':[
  ['Satisfaisants','Rien à faire.'],['À surveiller','À régler quand vous pouvez, avant la clôture de préférence.'],['Anomalies','À réparer. Le compte 4711, tant qu’il n’est pas à zéro, empêche de clôturer.']]},
 {'t':'À la clôture','tete':['Cas','Effet'],'lignes':[
  ['Compte 4711 pas soldé (pas à zéro)','La clôture est refusée.'],['Mois pas figé, ou écriture en brouillard','La première étape de la clôture reste à faire.'],['Banque sans état de rapprochement justifié','Une confirmation écrite vous est demandée.']]}],
'exemples':[{'t':'Une opération bancaire attend son compte','champs':[['Exercice','Exercice 2027 (en cours)'],['Compte d’attente 4711','Bloque la clôture']],'note':'Ouvrez « Banque », donnez à l’opération son compte, puis relancez les contrôles.'}],
'suite':['Le résultat reste affiché avec sa date et la date des soldes.','La page ne fait pas la révision de votre cabinet : elle reste chez lui.'],
'regles':['CCB47','CCB40','CCB42','CCB46','CPT27','CPT29','CPT19','ISS67','TDB43'],
'ecrans':['868']})

# 5 impôt
L=True
ecrire({'id':'estimer-votre-impot','titre':'Estimer l’impôt sur les sociétés','page':'Impôts et taxes','partie':'societe/impots-et-taxes','moment':'impots','fonction':'Comptabilité',
'seul':'PILIQI calcule sur votre comptabilité, vous vérifiez et enregistrez l’estimation.',
'avec':'En « Tenue dans PILIQI », vous gardez ce calcul. En tenue par votre comptable, il le prépare et vous le lisez.',
'but':'Pour savoir combien d’impôt vous paierez, quel acompte (avance) verser et ce qui restera. Surtout avant le 15 décembre.',
'avant':['Vos écritures à jour','L’impôt de l’an dernier','Les acomptes déjà versés','Qui détient le capital de la société'],
'etapes':['Ouvrez « Impôts et taxes », puis « Estimer l’impôt ».','Vérifiez chaque montant proposé.','Cochez les trois conditions du taux réduit, seulement si elles sont vraies.','Relisez le calcul, puis « Enregistrer l’estimation ».'],
'groupes':[
 {'t':'Les montants à vérifier','champs':[
  f('Résultat estimé de décembre (€)','Le bénéfice attendu sur le dernier mois. PILIQI propose la moyenne des onze premiers.','Votre prévision.','14 975,95','Ne laissez pas la moyenne si décembre est très différent.',L),
  f('Amortissements de l’année (€)','La part du prix de votre matériel comptée en charge cette année.','Le tableau des immobilisations.','11 162,42','',L),
  f('Réintégrations fiscales (€)','Des dépenses comptées en charge que l’impôt refuse : elles sont rajoutées au bénéfice.','Amendes, part non déductible… Votre comptable peut vous les préciser.','0,00','',L),
  f('Déductions fiscales (€)','Ce que la loi permet de retirer du bénéfice. Laissez 0,00 sans cas particulier.','','0,00','',L),
  f('Impôt de l’exercice 2026 (€)','L’impôt du dernier exercice terminé. Chaque acompte en vaut le quart.','La comptabilité, compte 695.','11 400,00','',L)]},
 {'t':'Les trois conditions du taux réduit','champs':[
  f('Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’euros','Cochez si vos ventes de l’année, comptées sur douze mois, restent sous ce montant.','Votre chiffre d’affaires. Si une société vous détient : celui du groupe.','Cochée','',L),
  f('Capital entièrement libéré','Cochez si les associés ont versé tout l’argent promis au capital.','Les statuts et la banque.','Cochée','',L),
  f('Capital détenu de manière continue pour 75 % au moins par des personnes physiques, ou par une société qui remplit les mêmes conditions','Cochez si des personnes, ou une société qui répond aux mêmes règles, en détiennent au moins les trois quarts.','La liste des associés.','Cochée','Le taux réduit ne s’applique que si les trois cases sont cochées.',L)]},
 {'t':'Enregistrer','champs':[
  f('Enregistrer l’estimation','Garde l’estimation avec votre nom et la date.','','Estimation de S. Haddad du 03/12/2027','Une estimation ne se modifie pas. Faites-en une nouvelle.',L),
  f('Préparer une nouvelle estimation','Refait le calcul. L’ancienne reste lisible dans l’historique.','','','',L)]}],
'reperes':[
 {'t':'Le calcul, avec l’exemple de 2027','tete':['Ligne','Montant'],'lignes':[
  ['Résultat comptable au 30/11','164 735,47 €'],['+ résultat estimé de décembre','14 975,95 €'],['− amortissements de l’année','11 162,42 €'],['+ réintégrations, − déductions','0,00 €'],['= bénéfice fiscal estimé','168 549,00 €'],['Impôt : 15 % jusqu’à 42 500 €, 25 % au-delà','37 887,00 €'],['− acomptes de mars, juin et septembre','8 550,00 €'],['− 4e acompte du 15/12','2 850,00 €'],['Solde estimé au 15/05/2028','26 487,00 €']]},
 {'t':'Faut-il verser un acompte ?','tete':['Votre cas','Réponse'],'lignes':[
  ['Premier exercice','Aucun acompte.'],['Impôt du dernier exercice de 3 000 € au plus','Aucun acompte.'],['Les acomptes versés couvrent déjà l’impôt estimé','Le 4e acompte peut ne pas être versé.'],['Le dernier acompte dépasse ce qui reste dû','Versez seulement le reste et cochez « minoration » sur le relevé.'],['L’impôt final dépasse l’estimation','La part non versée supporte un intérêt de retard et une majoration.']]},
 {'t':'Les dates, pour un exercice clos le 31 décembre','tete':['Paiement','Date'],'lignes':[
  ['Acomptes','15 mars, 15 juin, 15 septembre, 15 décembre'],['Solde','15 mai'],['Autre date de clôture','Solde le 15 du 4e mois après la clôture']]},
 {'t':'Ce que PILIQI ne fait pas','tete':['Tâche','Où la faire'],'lignes':[
  ['Payer un acompte ou le solde','Sur impots.gouv.fr, hors de PILIQI.'],['Envoyer le relevé d’acompte ou de solde','Sur impots.gouv.fr, hors de PILIQI.'],['Envoyer l’estimation aux impôts','Jamais : elle reste dans la société.']]}],
'exemples':[
 {'t':'Mobile Express en 2027','champs':[['Résultat estimé de décembre (€)','14 975,95'],['Amortissements de l’année (€)','11 162,42'],['Réintégrations fiscales (€)','0,00'],['Déductions fiscales (€)','0,00'],['Impôt de l’exercice 2026 (€)','11 400,00']],
  'note':'Impôt 37 887 €. Le 4e acompte vaut 11 400 ÷ 4 = 2 850 €. Il restera environ 26 487 € en mai 2028.'},
 {'t':'Le paiement du 4e acompte, vu par la banque','champs':[['4e acompte du 15/12','2 850,00 €']],
  'ecriture':[['444','Impôt sur les bénéfices','2 850,00',''],['512','Banque','','2 850,00']],
  'note':'Payez sur impots.gouv.fr, puis classez la ligne dans « Banque » au compte 444.'}],
'suite':['L’estimation paraît sous « Impôts et taxes », avec son auteur et sa date.','Elle donne le montant du 4e acompte et du solde dans la liste des échéances.','PILIQI ne l’enregistre jamais sans vous.'],
'regles':['MIS43','MIS44','MIS45','CCB53','CPT19','PRO34','DTV30','AFO23'],
'ecrans':[]})

# 6 échéance
ecrire({'id':'noter-une-echeance','titre':'Noter une échéance ou un dépôt','page':'Impôts et taxes','partie':'societe/impots-et-taxes','moment':'impots','fonction':'',
'seul':'Vous notez vos échéances et vos dépôts.',
'avec':'Vous et votre comptable lisez les mêmes échéances. Chacun note celles qu’il suit et les dépôts qu’il fait.',
'but':'Pour suivre une date que PILIQI ne crée pas (CFE, autre taxe). Ou pour dire qu’une liasse ou des comptes sont déposés.',
'avant':['L’avis (la lettre des impôts) pour une échéance','L’accusé ou le récépissé pour un dépôt'],
'etapes':['Ouvrez « Impôts et taxes » et lisez la liste des échéances.','Pour une date à suivre : « Noter une échéance ».','Pour un dépôt fait : « Noter un dépôt ».','Confirmez avec le code à 6 chiffres.'],
'groupes':[
 {'t':'Noter une échéance','champs':[
  f('Titre','Le nom de ce qu’il faut faire ou payer.','L’avis reçu.','Taxe sur les salaires 2027'),
  f('Date','La date limite.','L’avis reçu.','31/01/2028'),
  f('Montant facultatif','Le montant à payer, s’il est connu. Laissez vide sinon.','L’avis reçu.','1 260,00'),
  f('Pièce (PDF)','Joignez l’avis en PDF.','Votre espace professionnel des impôts.','avis-taxe-salaires-2027.pdf','',True),
  CODE]},
 {'t':'Noter un dépôt','champs':[
  f('Nature','Choisissez : liasse fiscale, déclaration de résultats (2031 ou 2035) ou comptes déposés au greffe.','Ce que vous venez de déposer.','Liasse fiscale 2027 (2065 et annexes)','La TVA et la DSN se notent ailleurs.',True),
  f('Date du dépôt','Le jour où vous avez envoyé ou remis le document.','L’accusé ou le récépissé.','12/05/2028'),
  f('Accusé ou récépissé','Le document qui prouve le dépôt, en pièce jointe.','Le site des impôts ou le greffe.','accuse-liasse-2027-troc.pdf','',True),
  f('Enregistrer le dépôt','La note marque l’échéance « faite » et arrête le rappel.','','','PILIQI ne transmet pas la liasse : déposez-la d’abord par votre propre voie.',True)]}],
'reperes':[
 {'t':'Que noter, et où ?','tete':['Votre cas','Où aller'],'lignes':[
  ['CFE, autre taxe, date à suivre','« Noter une échéance »'],['Liasse fiscale (tableaux de résultats), résultats, comptes au greffe déposés','« Noter un dépôt »'],['CA3 (TVA) déposée','« TVA », puis « Noter une CA3 »'],['DSN (paie) déposée','« Rémunérations »'],['Guichet unique','« Noter le dépôt » sur sa page']]},
 {'t':'Les grandes dates des sociétés à l’impôt sur les sociétés','tete':['À faire','Au plus tard'],'lignes':[
  ['Liasse et déclaration de résultat','3 mois après la clôture ; au 31/12 : 2e jour ouvré après le 1er mai.'],['Acomptes d’impôt','15 mars, 15 juin, 15 septembre, 15 décembre.'],['Solde de l’impôt','15 du 4e mois après la clôture ; 15 mai pour un 31/12.'],['Délais en ligne et week-ends','Lisez le calendrier publié par les impôts.']]},
 {'t':'La CFE (cotisation foncière des entreprises)','tete':['Question','Réponse'],'lignes':[
  ['Qui la calcule ?','Les impôts. PILIQI ne l’estime pas.'],['Combien d’avis ?','Un par commune où la société a un établissement.'],['Où les lire ?','Dans votre espace professionnel des impôts.']]}],
'exemples':[
 {'t':'La CFE 2027','champs':[['Titre','CFE 2027 (solde)'],['Date','15/12/2027'],['Montant facultatif','2 940,00'],['Pièce (PDF)','avis-cfe-2027.pdf']],'note':'La liste affiche « Échéance notée par la société », avec sa pièce.'},
 {'t':'La liasse d’une société, déposée hors de PILIQI','champs':[['Nature','Liasse fiscale 2027 (2065 et annexes)'],['Date du dépôt','12/05/2028'],['Accusé ou récépissé','accuse-liasse-2027-troc.pdf']],'note':'L’échéance devient « faite ».'}],
'suite':['Chaque échéance montre qui l’a notée.','Une échéance passée sans dépôt apparaît dans « À faire ».','Payez vos taxes hors de PILIQI : PILIQI ne déplace aucun argent.'],
'regles':['CCB51','CCB52','PRO31','PRO32','PRO33','PRO34','PRO39','CCB23','DTV30'],
'ecrans':['671','673','670']})

# 7 paie
ecrire({'id':'enregistrer-la-paie','titre':'Enregistrer la paie','page':'Rémunérations','partie':'societe/remunerations','moment':'impots','fonction':'',
'seul':'La paie se calcule hors de PILIQI. Vous déposez les pièces, notez la DSN (déclaration sociale) et saisissez l’écriture.',
'avec':'Le comptable, avec le partage « paie », peut déposer les pièces et noter la DSN.',
'but':'Chaque mois, pour chaque établissement qui emploie, dès que les bulletins sont faits. La DSN est la déclaration sociale mensuelle.',
'avant':['Les bulletins de paie (PDF)','Le journal de paie (PDF) : le récapitulatif de la paie du mois','Le fichier de la DSN et, une fois déposée, son compte rendu'],
'etapes':['Faites les bulletins hors de PILIQI et remettez-les aux salariés.','Dans « Rémunérations », déposez les pièces du mois.','Déposez la DSN hors de PILIQI, puis « Noter le dépôt de la DSN ».','Avec « Comptabilité », saisissez l’écriture de paie dans « Écritures », puis « Valider ».','Classez les paiements dans « Banque ».'],
'groupes':[
 {'t':'Déposer les pièces de paie du mois','champs':[
  f('Établissement employeur','L’établissement où travaillent ces salariés.','Les bulletins portent son SIRET.','Troc Multimédia · SIRET 00667931000018'),
  f('Mois','Le mois de la paie.','Les bulletins.','Novembre 2027'),
  f('Bulletins de paie (PDF)','Un fichier par salarié, ou un seul fichier pour tous.','Le logiciel de paie de votre prestataire.','bulletins-2027-11.pdf','PILIQI ne les envoie pas aux salariés : remettez-les vous-même.'),
  f('Journal de paie (PDF)','Le récapitulatif du mois.','Le logiciel de paie.','journal-de-paie-2027-11.pdf'),
  f('Fichier de la DSN','Le fichier préparé pour la déclaration sociale.','Le logiciel de paie.','dsn-2027-11.xml'),
  f('Compte rendu de la DSN','La réponse qui suit le dépôt. Laissez vide si la DSN n’est pas encore déposée.','Le site de dépôt de la DSN.'),
  f('Les lignes des salariés','Pour chacun : nom, poste, brut, cotisations salariales, prélèvement à la source, net versé. Un tableur s’importe aussi.','Le journal de paie.','Hugo B. : 2 200,00 · 484,00 · 40,00 · 1 676,00','N’écrivez jamais le numéro de sécurité sociale.',True),
  f('Cotisations patronales du mois (€)','Le total des cotisations que paie l’employeur.','Le journal de paie.','817,00'),
  f('Déposer','Enregistre les pièces. Un nouveau dépôt du même mois remplace l’ancien, qui reste lisible.','','','',True)]},
 {'t':'Noter le dépôt de la DSN','champs':[
  f('Mois','Le mois de la DSN déposée.','Le compte rendu.','Novembre 2027'),
  f('Établissement employeur','Celui de la DSN.','Le compte rendu.','Troc Multimédia · SIRET 00667931000018'),
  f('Date du dépôt','Le jour où la DSN a été déposée, un jour ouvré.','Le compte rendu.','13/12/2027'),
  f('Compte rendu (pièce jointe)','Joignez la réponse du dépôt.','Le site de dépôt de la DSN.','compte-rendu-dsn-2027-11.pdf'),
  f('État','« Déposée », ou « Rejetée » avec son motif.','Le compte rendu.','Déposée','Une DSN rejetée redevient à déposer.'),
  CODE]},
 {'t':'L’écriture de paie','champs':[
  f('Saisir une écriture','Dans « Écritures », recopiez le journal de paie et joignez-le comme pièce. L’écriture reste un brouillon jusqu’à « Valider ».','Le journal de paie.','Voir l’exemple plus bas.','PILIQI ne la passe jamais seul. Il faut la fonction « Comptabilité ».',True)]}],
'reperes':[
 {'t':'Du journal de paie aux comptes','tete':['Colonne du journal','Compte','Côté'],'lignes':[
  ['Salaires bruts','641','débit (gauche)'],['Cotisations patronales','645','débit (gauche)'],['Net à payer aux salariés','421','crédit (droite)'],['Cotisations Urssaf, salariales et patronales','431','crédit (droite)'],['Retraite complémentaire et prévoyance','437','crédit (droite)'],['Prélèvement à la source','4421','crédit (droite)']]},
 {'t':'Quand la DSN est-elle due ?','tete':['Employeur','Au plus tard le'],'lignes':[
  ['Au moins 50 salariés, payés pendant le mois travaillé','5 du mois suivant'],['Les autres','15 du mois suivant'],['Jour férié ou non ouvré','Le jour ouvrable suivant'],['Aucun salaire ce mois-là','Elle se dépose quand même.']]},
 {'t':'Qui fait quoi','tete':['Tâche','Sans comptable','Avec un comptable'],'lignes':[
  ['Faire les bulletins','Hors de PILIQI','Hors de PILIQI, par le cabinet ou un prestataire'],['Remettre les bulletins aux salariés','Vous','Vous'],['Déposer les pièces dans PILIQI','Vous','Vous, ou le comptable avec le partage « paie »'],['Déposer la DSN','Vous, hors de PILIQI','Le comptable, hors de PILIQI, ou vous'],['Noter le dépôt de la DSN','Vous','Vous, ou le comptable avec le partage « paie »'],['Saisir l’écriture de paie','Vous','Vous ou lui en « Tenue dans PILIQI » ; lui seul en tenue par lui'],['Primes, heures, absences du mois','À donner à qui fait la paie','Échange « Paie » avec le comptable']]},
 {'t':'Qui paie quoi','tete':['Somme','Comment'],'lignes':[
  ['Net des salariés','Vous le virez vous-même.'],['Cotisations et prélèvement à la source','Les organismes les prélèvent sur le compte, d’après la DSN.'],['PILIQI','Ne paie rien et ne déplace aucun argent.']]}],
'exemples':[
 {'t':'La paie de novembre 2027 de Troc Multimédia','champs':[['Établissement employeur','Troc Multimédia · SIRET 00667931000018'],['Mois','Novembre 2027'],['Cotisations patronales du mois (€)','817,00']],
  'ecriture':[['641','Salaires bruts','4 300,00',''],['645','Cotisations patronales','817,00',''],['421','Net dû aux salariés','','3 281,00'],['431','Urssaf','','1 315,80'],['437','Autres organismes sociaux (retraite, prévoyance)','','447,20'],['4421','Prélèvement à la source','','73,00']],
  'note':'La DSN porte 1 836 € : 946 de cotisations salariales, 817 patronales, 73 de prélèvement.'},
 {'t':'La date de la DSN de novembre','champs':[['Date du dépôt','13/12/2027'],['État','Déposée']],'note':'Elle était due le 15/12/2027 au plus tard.'}],
'suite':['Les montants déposés ne se recalculent jamais.','Une DSN passée sans dépôt noté apparaît dans « À faire ».','Les pièces de paie se gardent dix ans.','Pour un salarié qui demande ses pièces, préparez le ZIP depuis « Rémunérations ».'],
'regles':['MIS19','MIS20','MIS21','MIS22','MIS23','MIS25','MIS26','MIS27','MIS28','MIS29','MIS30','CEQ70','CEQ71','CPT17','CPT19','CPT27','CPT28','AFO23'],
'ecrans':['816','823','824']})

# 8 mots
M=[
 ['Acompte d’impôt','Une avance sur l’impôt de l’année, versée avant son calcul final.','Le 15 décembre, 2 850 € d’avance.'],
 ['Amortissement','La part du prix d’un matériel comptée en charge chaque année, parce qu’il dure longtemps.','Un présentoir se compte sur plusieurs années.'],
 ['À-nouveaux','Les écritures qui reportent les soldes au début de l’exercice suivant.','La banque et les dettes repartent du 31 décembre.'],
 ['Auxiliaire (compte)','Le sous-compte d’un client ou d’un fournisseur précis.','401, fournisseur Énergie Locale.'],
 ['Balance','La liste de tous les comptes avec leurs totaux et leurs soldes.','Le total des débits égale celui des crédits.'],
 ['Bilan','La photo de ce que la société possède et doit, à une date.','Au 31 décembre 2027.'],
 ['Brouillard','Une écriture pas encore validée. Elle se modifie et ne compte pas dans les comptes.','L’écriture de paie avant « Valider ».'],
 ['Charge','Une dépense de la société, qui diminue le résultat.','Loyer, électricité, assurance.'],
 ['Clôture','La fin définitive d’un exercice : plus rien ne s’y modifie.','Clôturer l’exercice 2027.'],
 ['Compte','Une case numérotée où se rangent les sommes de même nature.','6132 pour le loyer.'],
 ['Compte d’attente','Le compte 4711, pour un mouvement de banque qu’on ne sait pas encore classer.','Un virement reçu sans nom.'],
 ['Compte de résultat','Le tableau des produits et des charges d’un exercice. Sa différence est le bénéfice ou la perte.','Ventes moins dépenses de 2027.'],
 ['Crédit','La colonne de droite d’une écriture. Elle ne veut pas dire « argent gagné ».','La banque au crédit : l’argent sort.'],
 ['Crédit de TVA','La TVA à récupérer qui dépasse la TVA due.','3 906 € en septembre 2027.'],
 ['Débit','La colonne de gauche d’une écriture.','La banque au débit : l’argent entre.'],
 ['Écriture','Une opération notée en colonnes, débit et crédit, au total égal.','Une charge payée.'],
 ['Exercice','La période d’une année comptable, qui peut ne pas suivre l’année civile.','Du 1er janvier au 31 décembre 2027.'],
 ['Extourne','L’écriture qui annule une autre, à l’envers. Rien ne s’efface.','Corriger une écriture déjà validée.'],
 ['FEC','Le fichier de toutes les écritures, demandé en cas de contrôle fiscal.','À télécharger après la clôture.'],
 ['Grand livre','Le détail de chaque compte, écriture par écriture.','Toutes les lignes du compte 401.'],
 ['HT','Hors taxes : le prix sans la TVA.','205 € HT.'],
 ['Immobilisation','Un bien gardé plusieurs années : machine, meuble, ordinateur.','Un présentoir à 1 200 € HT.'],
 ['Journal','La liste des écritures d’une même famille, dans l’ordre.','Ventes, achats, banque.'],
 ['Lettrage','Relier un paiement à sa facture par la même lettre.','Facture et virement de 246 €.'],
 ['Liasse fiscale','Les tableaux de résultats envoyés aux impôts après la clôture.','Déclaration 2065 et annexes.'],
 ['Pièce','Le document qui prouve une écriture.','La facture, le ticket, le relevé.'],
 ['Produit','Une recette de la société, qui augmente le résultat.','Une vente.'],
 ['Prorata','La part de TVA récupérable quand des ventes sont avec et sans TVA.','92 % en 2027.'],
 ['Rapprochement bancaire','Vérifier que la banque et la comptabilité disent la même chose.','Le solde du relevé du 30 novembre.'],
 ['Régularisation','Une écriture de correction ou de rattrapage sur une période.','La TVA d’un montant arrivé en retard.'],
 ['TTC','Toutes taxes comprises : le prix avec la TVA.','246 € TTC.'],
 ['TVA collectée','La TVA que vos clients vous paient et que vous devez aux impôts.','41 € sur 246 € TTC.'],
 ['TVA déductible','La TVA payée sur vos achats, que vous récupérez.','La TVA d’une facture d’électricité.'],
 ['Validation','Le geste qui fige une écriture ou une charge : elle ne change plus.','« Valider » une écriture saisie.']]
ecrire({'id':'les-mots','titre':'Les mots de la comptabilité','page':'Écritures','partie':'societe/ecritures','moment':'main','fonction':'Comptabilité',
'seul':'Vous lisez ces mots ici quand vous en avez besoin.',
'avec':'Ces mots servent aussi à comprendre ce que vous dit votre comptable.',
'but':'Débit, crédit, brouillard, lettrage : chaque mot en une phrase, avec un exemple.',
'avant':[],'groupes':[],
'reperes':[{'t':'Les mots, de A à Z','tete':['Le mot','Ce que ça veut dire','Exemple'],'lignes':M}],
'suite':[],
'regles':['CPT25','CPT27','CPT32','CCB40','CCB43','CCB47','MIS44','PRR16','CPT14','CPT67'],
'ecrans':[]})
print(len(M))
