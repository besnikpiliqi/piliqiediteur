import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
from lib import *

def ptable(cols,rows,foot=None,widths=None):
    """cols : liste de (libellé, num?) ; rows : liste de listes de cellules (HTML) ; foot : liste de rangées (cellules, colspan optionnel)"""
    h='<table class="resp">'
    if widths: h+='<colgroup>'+''.join('<col style="width:%s%%">'%w for w in widths)+'</colgroup>'
    h+='<thead><tr>'+''.join('<th%s>%s</th>'%(' class="num"' if n else '',l) for l,n in cols)+'</tr></thead><tbody>'
    for r in rows:
        h+='<tr'+(' class="'+r[0]+'"' if isinstance(r,tuple) else '')+'>'
        cells=r[1] if isinstance(r,tuple) else r
        for k,c in enumerate(cells):
            h+='<td%s data-l="%s">%s</td>'%(' class="num"' if cols[k][1] else '',cols[k][0],c)
        h+='</tr>'
    h+='</tbody>'
    if foot:
        h+='<tfoot>'
        for r in foot:
            h+='<tr>'
            k=0
            for c in r:
                if isinstance(c,tuple):
                    txt,span=c
                    h+='<td colspan="%d">%s</td>'%(span,txt); k+=span
                else:
                    h+='<td%s data-l="%s">%s</td>'%(' class="num"' if cols[k][1] else '',cols[k][0],c); k+=1
            h+='</tr>'
        h+='</tfoot>'
    return h+'</table>'

D='images-module-11'
RL='comptabilite.md'
SAS='<b>SAS Mobile Express</b>SIREN 005 569 900'

def e040():
    cols=[('Journal',False),('Compte',False),('Intitulé',False),('Débit',True),('Crédit',True)]
    bq=[('BQ01 · Banque 1','401','Fournisseurs','15 400,00','–'),
        ('','512','Banque','33 391,70','15 400,00'),
        ('','5112','Chèques à encaisser','–','6 214,90'),
        ('','5115','Cartes à encaisser','–','14 500,00'),
        ('','5116','Virements et prélèvements à encaisser','–','5 614,30'),
        ('','530','Caisse','–','7 062,50')]
    rows=[]
    for j,c,i,d,cr in bq: rows.append([('<b>%s</b>'%j if j else ''),c,i,d,cr])
    rows.append(('', ['<b>Total du journal BQ01</b>','','','<b>48 791,70</b>','<b>48 791,70</b>']))
    ch=[('CH · Charges','626','Frais postaux et de télécommunications','360,00','–'),
        ('','44566','TVA déductible sur autres biens et services','72,00','–'),
        ('','401','Fournisseurs · Télécom Entreprises','–','432,00')]
    for j,c,i,d,cr in ch: rows.append([('<b>%s</b>'%j if j else ''),c,i,d,cr])
    rows.append(['<b>Total du journal CH</b>','','','<b>432,00</b>','<b>432,00</b>'])
    t=ptable(cols,rows,foot=[[('Total de la page 1 · à reporter',3),'49 223,70','49 223,70']],widths=[22,11,35,16,16])
    p=papier('Livre-journal · décembre 2027',SAS+'<br>Exercice du 01/01/2027 au 31/12/2027','<b>Décembre 2027</b>Du 01/12/2027 au 03/12/2027',
      'Livre-journal · centralisé par journal et par compte','Chaque journal est centralisé par mois et par compte : une édition tirée des écritures validées, jamais une écriture enregistrée · édité le 03/12/2027',
      t,'Édition du livre-journal arrêtée au 03/12/2027 : les écritures validées ne changent plus. Page 1 sur 14.')
    band=[nouveau('Aperçu du PDF du livre-journal','le livre-journal de décembre 2027 de SAS Mobile Express, centralisé par journal et par compte, lu dans une fenêtre au-dessus de la page « Écritures »','comptabilite.md l. 35'),
          ajout('le livre-journal s’édite en PDF, chaque journal centralisé par mois et par compte ; la centralisation est une édition, jamais une écriture enregistrée','comptabilite.md l. 35'),
          ajout('chaque journal total débit = total crédit, au centime, comme chaque écriture qu’il centralise','comptabilite.md l. 31')]
    apercu_page(D+'/N11.2-ecritures.html',D,'N11.2-apercu-pdf-livre-journal-societe','Aperçu du PDF · livre-journal',band,
       'Aperçu du PDF · Livre-journal','SAS Mobile Express · décembre 2027',p)

def e093():
    cols=[('Immobilisation',False),('Compte',False),('Mise en service',False),('Valeur HT',True),('Amortissement',False),('Cumul',True),('Valeur nette',True)]
    R=[('Postes de caisse · Paris 11e<br><small>Paris 11e · Oberkampf</small>','2183','01/03/2024','6 900,00 €','Linéaire · 3 ans','6 900,00 €','Amortie'),
       ('Postes de caisse · Montreuil<br><small>Montreuil · Croix-de-Chavaux</small>','2183','15/06/2024','8 400,00 €','Linéaire · 3 ans','8 400,00 €','Amortie'),
       ('Serveur et sauvegarde<br><small>Toute la société</small>','2183','03/02/2025','5 200,00 €','Linéaire · 4 ans','3 686,94 €','1 513,06 €'),
       ('Agencement de l’établissement de Vincennes<br><small>Vincennes · Château</small>','2184','01/09/2023','28 500,00 €','Linéaire · 10 ans','12 136,25 €','16 363,75 €'),
       ('Vitrines et mobilier · Montreuil<br><small>Montreuil · Croix-de-Chavaux</small>','2184','04/04/2022','13 000,00 €','Linéaire · 10 ans','7 366,66 €','5 633,34 €'),
       ('Banc de réparation et outillage<br><small>Paris 11e · Oberkampf</small>','2154','08/01/2024','18 900,00 €','Linéaire · 5 ans','14 763,00 €','4 137,00 €'),
       ('Imprimante d’étiquettes<br><small>Montreuil · Croix-de-Chavaux</small>','2183','12/05/2027','1 290,00 €','Linéaire · 3 ans','241,27 €','1 048,73 €')]
    t=ptable(cols,[list(r) for r in R],foot=[[('Totaux au 03/12/2027',3),'82 190,00 €','','53 494,12 €','28 695,88 €']],widths=[28,8,12,13,15,12,12])
    p=papier('Tableau des immobilisations et des amortissements',SAS+'<br>Exercice du 01/01/2027 au 31/12/2027','<b>Au 03/12/2027</b>Amortissement linéaire',
      'Tableau des immobilisations et des amortissements','Tiré des fiches d’immobilisation de la société · valeurs hors taxe, amortissement linéaire au prorata des jours (année de 360 jours)',
      t,'Édition tirée des fiches d’immobilisation : ce n’est pas une écriture. Dotations de 2027 : proposées dans les travaux d’inventaire. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du tableau des immobilisations','le tableau des immobilisations et des amortissements de SAS Mobile Express au 03/12/2027, lu dans une fenêtre au-dessus de la page « Immobilisations »','comptabilite-cloture-banque-et-tresorerie.md l. 33'),
          ajout('une ligne par fiche d’immobilisation : compte, mise en service, valeur HT, amortissement linéaire au prorata des jours sur 360 jours, cumul et valeur nette','comptabilite-cloture-banque-et-tresorerie.md l. 33'),
          ajout('l’état est une édition tirée des fiches, jamais une écriture','comptabilite.md l. 98')]
    apercu_page(D+'/N11.8-immobilisations.html',D,'N11.8-apercu-pdf-tableau-immobilisations-amortissement','Aperçu du PDF · tableau des immobilisations',band,
      'Aperçu du PDF · Tableau des immobilisations','SAS Mobile Express · au 03/12/2027',p)

def e261():
    cols=[('Année',False),('Dotation',True),('Cumul',True),('Valeur nette',True)]
    R=[('2025','1 184,44 €','1 184,44 €','4 015,56 €'),('2026','1 300,00 €','2 484,44 €','2 715,56 €'),('2027 · en cours','1 300,00 €','3 784,44 €','1 415,56 €'),('2028','1 300,00 €','5 084,44 €','115,56 €'),('2029','115,56 €','5 200,00 €','–')]
    t=ptable(cols,[list(r) for r in R],foot=[['Total','5 200,00 €','','']])
    desc=('<div class="cadre"><b>Serveur et sauvegarde</b><br>Compte 2183 · Matériel de bureau et matériel informatique<br>Mise en service le 03/02/2025 · valeur HT 5 200,00 € · amortissement linéaire sur 4 ans<br>Charge d’origine : facture d’achat · Caisse Pro Solutions</div>')
    p=papier('Plan d’amortissement · Serveur et sauvegarde',SAS+'<br>Exercice du 01/01/2027 au 31/12/2027','<b>Plan d’amortissement</b>Au 03/12/2027',
      'Plan d’amortissement · Serveur et sauvegarde','Une fiche d’immobilisation · amortissement linéaire au prorata des jours (année de 360 jours)',
      desc+t,'Plan tiré de la fiche d’immobilisation : ce n’est pas une écriture. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du plan d’amortissement','le plan d’amortissement de la fiche « Serveur et sauvegarde » de SAS Mobile Express, lu dans une fenêtre au-dessus de la fiche','comptabilite-cloture-banque-et-tresorerie.md l. 33'),
          ajout('le plan reprend la fiche : compte, mise en service, valeur HT, durée, puis une ligne par année avec sa dotation, son cumul et sa valeur nette ; PILIQI calcule seulement l’amortissement linéaire au prorata des jours','comptabilite-cloture-banque-et-tresorerie.md l. 33')]
    apercu_page(D+'/N11.8-immobilisation-fiche.html',D,'N11.8-apercu-pdf-plan-amortissement-immobilisation','Aperçu du PDF · plan d’amortissement',band,
      'Aperçu du PDF · Plan d’amortissement','Serveur et sauvegarde · SAS Mobile Express',p)

def e160():
    pied='Établi dans PILIQI par S. Haddad, propriétaire, le 12/04/2028.'
    c2=[('Poste',False),('2027',True),('2026',True)]
    actif=[('Immobilisations corporelles, brutes','82 190,00 €','à saisir'),('Amortissements','−54 218,62 €','à saisir'),('Stocks de marchandises','148 120,00 €','à saisir'),('Créances clients','9 624,00 €','à saisir'),('Autres créances (TVA, charges constatées d’avance)','23 076,83 €','à saisir'),('Disponibilités et valeurs à encaisser','204 430,47 €','à saisir')]
    passif=[('Capital et réserves','94 431,21 €','à saisir'),('Résultat de l’exercice précédent','18 000,00 €','à saisir'),('Résultat de l’exercice','177 097,92 €','à saisir'),('Emprunts','67 920,00 €','à saisir'),('Fournisseurs','18 887,00 €','à saisir'),('Dettes fiscales et sociales','36 248,55 €','à saisir'),('Autres dettes (dépôts, remboursements à rapprocher)','638,00 €','à saisir')]
    res=[('Chiffre d’affaires net','1 451 468,34 €','à saisir'),('Achats de marchandises et variation de stock','– 818 235,00 €','à saisir'),('Autres achats et charges externes','– 161 394,23 €','à saisir'),('Impôts et taxes','– 2 070,00 €','à saisir'),('Salaires et charges sociales','– 279 626,00 €','à saisir'),('Dotations aux amortissements','– 11 162,42 €','à saisir'),('Autres charges','– 2,20 €','à saisir'),('Produits divers','0,84 €','à saisir'),('Charges financières','– 1 881,41 €','à saisir')]
    h='<h3>Bilan au 31/12/2027 · actif</h3>'+ptable(c2,[list(r) for r in actif],foot=[['Total de l’actif','413 222,68 €','–']])
    h+='<h3>Bilan au 31/12/2027 · passif</h3>'+ptable(c2,[list(r) for r in passif],foot=[['Total du passif','413 222,68 €','–']])
    h+='<h3>Compte de résultat de 2027</h3>'+ptable(c2,[list(r) for r in res],foot=[['Résultat de l’exercice','177 097,92 €','–']])
    h+='<h3>Annexe</h3><ul><li>Méthodes comptables : rempli · plan comptable général</li><li>Immobilisations : rempli · tableau des immobilisations</li><li class="a-completer">Engagements hors bilan : à saisir</li><li class="a-completer">Effectif moyen : à saisir</li></ul>'
    p=papier('Comptes annuels 2027',SAS+'<br>Petite entreprise · bilan et compte de résultat abrégés','<b>Exercice 2027</b>Comptes arrêtés le 12/04/2028',
      'Comptes annuels · exercice 2027','Total du bilan 413 222,68 € · chiffre d’affaires net 1 451 468,34 € · 12 salariés en moyenne (saisi) · la colonne 2026 reste à saisir',h,pied)
    band=[nouveau('Aperçu du PDF des comptes annuels arrêtés','le bilan, le compte de résultat et l’annexe de 2027 de SAS Mobile Express, arrêtés, lus dans une fenêtre au-dessus de la page « Comptes annuels et liasse »','comptabilite-cloture-banque-et-tresorerie.md l. 14'),
          ajout('le bilan et le compte de résultat du modèle que la catégorie permet, avec la colonne de l’exercice précédent « à saisir » et l’annexe remplie de ce que PILIQI sait','comptabilite-cloture-banque-et-tresorerie.md l. 14'),
          ajout('le pied du PDF dit « Établi dans PILIQI par S. Haddad, propriétaire, le 12/04/2028 » ; ni bloc de signature, ni attestation de présentation, ni visa','comptabilite-cloture-banque-et-tresorerie.md l. 16')]
    apercu_page(D+'/N11.11-comptes-arretes.html',D,'N11.11-apercu-pdf-comptes-annuels-arretes','Aperçu du PDF · comptes annuels arrêtés',band,
      'Aperçu du PDF · Comptes annuels','SAS Mobile Express · exercice 2027 · arrêtés',p)

def e263():
    cols=[('Tableau',False),('Case',False),('Comptes',False),('Montant',True),('État',False)]
    R=[('2050 · bilan actif','Matériel et outillage, amortissements','2154, 2815','18 900,00 €','Préparée'),
       ('2050 · bilan actif','Stocks de marchandises','37','148 120,00 €','Préparée'),
       ('2050 · bilan passif','Emprunts auprès d’établissements de crédit','164','67 920,00 €','Préparée'),
       ('2052 · résultat','Ventes de marchandises','707','1 131 488,31 €','Préparée'),
       ('2058-A · résultat fiscal','Déficits reportables','à saisir','–','<span class="a-completer">À saisir</span>'),
       ('2058-A · résultat fiscal','Réintégrations et déductions','à saisir','–','<span class="a-completer">À saisir</span>')]
    t=ptable(cols,[list(r) for r in R],widths=[22,36,14,16,12])
    p=papier('Liasse fiscale 2027',SAS+'<br>Exercice du 01/01/2027 au 31/12/2027','<b>Liasse fiscale de 2027</b>Préparée',
      'Liasse fiscale · exercice 2027','Chaque case avec ses comptes, tirée de la balance de clôture · les cases que PILIQI ne sait pas remplir restent à saisir',t,
      'Établi dans PILIQI par S. Haddad, propriétaire, le 13/04/2028. PILIQI ne transmet jamais la liasse : au réel normal, elle se dépose par un partenaire EDI seulement.')
    band=[nouveau('Aperçu du PDF de la liasse fiscale préparée','la liasse de 2027 de SAS Mobile Express, case par case avec ses comptes, lue dans une fenêtre au-dessus de la page « Comptes annuels et liasse »','comptabilite-cloture-banque-et-tresorerie.md l. 21'),
          ajout('chaque case avec ses comptes ; les cases que PILIQI ne sait pas remplir (déficits reportables, réintégrations, plus-values) restent à saisir','comptabilite-cloture-banque-et-tresorerie.md l. 21'),
          ajout('le pied du PDF dit « Établi dans PILIQI par [nom], [qualité], le JJ/MM/AAAA » ; aucun bloc de signature ni visa','comptabilite-cloture-banque-et-tresorerie.md l. 16')]
    apercu_page(D+'/N11.11-liasse-preparee.html',D,'N11.11-apercu-pdf-liasse-fiscale-preparee','Aperçu du PDF · liasse fiscale préparée',band,
      'Aperçu du PDF · Liasse fiscale','SAS Mobile Express · exercice 2027',p)

LEM='<b>EI Atelier Lemoine</b>SIREN 008 123 465<br>Atelier Lemoine · Lyon 3e'
def inputs(depart):
    s=load(depart)
    return re.findall(r'<input[^>]*value="([^"]*)"',s)
def e154():
    cols=[('Date',False),('Pièce',False),('Client',False),('Nature',False),('Vente ou service',False),('Mode',False),('Montant',True),('Dont espèces',True)]
    R=[('02/11/2027','FAC-ATL-2027-000041','Mme Aubry','Réparation d’écran','Service','Carte','89,00 €','–'),
       ('02/11/2027','Ventes de moins de 76 €','7 tickets du jour','Accessoires','Vente','Divers','214,50 €','96,50 €'),
       ('05/11/2027','FAC-ATL-2027-000042','Garage du Parc','Remplacement de batterie, 3 appareils','Service','Virement','252,00 €','–'),
       ('09/11/2027','FAC-ATL-2027-000043','M. Bensaïd','Réparation d’un connecteur','Service','Espèces','65,00 €','65,00 €'),
       ('12/11/2027','AV-ATL-2027-000004','Mme Aubry','Remboursement · avoir','Service','Espèces','– 24,00 €','– 24,00 €'),
       ('16/11/2027','Ventes de moins de 76 €','5 tickets du jour','Accessoires','Vente','Divers','143,80 €','41,80 €'),
       ('19/11/2027','FAC-ATL-2027-000044','Café des Sports','Diagnostic et réparation','Service','Chèque','156,00 €','–'),
       ('26/11/2027','FAC-ATL-2027-000045','Mme Vidal','Remplacement d’écran','Service','Carte','139,00 €','–')]
    t=ptable(cols,[list(r) for r in R],foot=[[('Total de la période',6),'1 035,30 €','179,30 €'],[('Dont ventes',6),'358,30 €',''],[('Dont services',6),'677,00 €','']],widths=[10,17,14,19,9,9,11,11])
    p=papier('Livre des recettes · novembre 2027',LEM,'<b>Novembre 2027</b>Du 01/11/2027 au 30/11/2027',
      'Livre des recettes','Micro-entrepreneur · recettes perçues, espèces distinguées, ventes et services distingués · remboursements notés en négatif, à leur date',t,
      'Les ventes de moins de 76 € d’un même jour se totalisent sur une ligne ; un remboursement noté réduit les recettes à sa date, avec son mode. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du livre des recettes','le livre des recettes de novembre 2027 d’EI Atelier Lemoine, lu dans une fenêtre au-dessus de la page « Livre des recettes »','emails-audit-fichiers.md l. 63'),
          ajout('chronologique, les ventes au détail et services à des particuliers de moins de 76 € regroupés par jour ; les règlements en espèces distingués des autres ; la référence de chaque pièce ; les ventes distinguées des services','emails-audit-fichiers.md l. 64'),
          ajout('chaque remboursement noté en négatif, à sa date, avec son mode, les espèces distinguées','emails-audit-fichiers.md l. 65')]
    apercu_page(D+'/N11.13-livre-des-recettes.html',D,'N11.13-apercu-pdf-livre-recettes-micro-entrepreneur','Aperçu du PDF · livre des recettes',band,
      'Aperçu du PDF · Livre des recettes','EI Atelier Lemoine · novembre 2027',p)

def e259():
    cols=[('Date',False),('Fournisseur',False),('Pièce',False),('Nature',False),('Mode',False),('Montant',True)]
    R=[('03/11/2027','Pièces Mobiles France','FA-88213','Facture d’achat','Virement','186,40 €'),
       ('08/11/2027','Écrans Distribution','FA-7714','Facture d’achat','Virement','325,00 €'),
       ('15/11/2027','Pièces Mobiles France','AF-1207','Avoir fournisseur','–','– 24,00 €'),
       ('22/11/2027','Grossiste Accessoires Est','FA-9031','Facture d’achat','Carte','98,80 €'),
       ('25/11/2027','Papeterie du Centre','CH-0018','Charge d’achat · fournitures','Carte','34,65 €')]
    t=ptable(cols,[list(r) for r in R],foot=[[('Total de la période',5),'620,85 €']],widths=[13,26,14,25,10,12])
    t2=ptable([('Année',False),('Achats',True),('Avoirs fournisseur',True),('Total',True)],[['2027','644,85 €','– 24,00 €','620,85 €']])
    p=papier('Registre des achats · novembre 2027',LEM,'<b>Novembre 2027</b>Du 01/11/2027 au 30/11/2027',
      'Registre des achats','Dans l’ordre chronologique, récapitulé par année · factures d’achat validées, avoirs fournisseur et charges d’achat',
      t+'<h3>Récapitulatif par année</h3>'+t2,'Registre tenu dans PILIQI depuis les factures d’achat validées, leurs avoirs fournisseur et les charges d’achat validées. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du registre des achats','le registre des achats de novembre 2027 d’EI Atelier Lemoine, lu dans une fenêtre au-dessus de la page « Registre des achats »','emails-audit-fichiers.md l. 63'),
          ajout('les factures d’achat validées et leurs avoirs fournisseur, dans l’ordre chronologique et récapitulés par année, avec la date, le fournisseur, la référence de la pièce et le montant','emails-audit-fichiers.md l. 64'),
          ajout('les charges validées dont le type est un achat, avec les mêmes colonnes et le mode de règlement quand PILIQI le connaît','emails-audit-fichiers.md l. 65')]
    apercu_page(D+'/N11.13-registre-des-achats.html',D,'N11.13-apercu-pdf-registre-achats-micro-entrepreneur','Aperçu du PDF · registre des achats',band,
      'Aperçu du PDF · Registre des achats','EI Atelier Lemoine · novembre 2027',p)

MAR='<b>EI Studio Marchal</b>SIREN 009 245 630<br>Déclaration contrôlée (BNC)'
def e267():
    cols=[('Date',False),('Client ou fournisseur',False),('Nature',False),('Forme du versement',False),('Recettes',True),('Dépenses',True)]
    R=[('03/11/2027','Éditions du Phare','Maquette d’une couverture','Virement','1 200,00 €','–'),
       ('08/11/2027','Imprimerie Lenoir','Épreuves couleur','Carte','–','86,40 €'),
       ('15/11/2027','Mme Caradec','Création d’un logo','Chèque','450,00 €','–'),
       ('20/11/2027','Recettes en espèces de moins de 76 € du jour','3 recettes','Espèces','120,00 €','–'),
       ('28/11/2027','Adobe Systems','Abonnement au logiciel','Prélèvement','–','71,99 €')]
    t=ptable(cols,[list(r) for r in R],foot=[[('Totaux de la période',4),'1 770,00 €','158,39 €']],widths=[11,28,24,14,12,11])
    p=papier('Livre-journal des recettes et des dépenses · novembre 2027',MAR,'<b>Novembre 2027</b>Du 01/11/2027 au 30/11/2027',
      'Livre-journal des recettes et des dépenses','Chaque mouvement des comptes de trésorerie, dans l’ordre des dates · les recettes de moins de 76 € payées en espèces au comptant regroupées par jour',t,
      'Édition tirée des écritures validées : ce n’est pas une écriture. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du livre-journal des recettes et des dépenses','le livre-journal de novembre 2027 d’EI Studio Marchal, lu dans une fenêtre au-dessus de la page « Livre-journal des recettes et des dépenses »','comptabilite.md l. 98'),
          ajout('chaque mouvement des comptes de trésorerie dans l’ordre des dates, avec sa date, le client ou le fournisseur tel qu’écrit sur la pièce, la nature de l’opération, la forme du versement et le montant ; les recettes de moins de 76 € payées en espèces au comptant regroupées par jour','comptabilite.md l. 98'),
          ajout('l’état est une édition tirée des écritures validées, jamais une écriture','comptabilite.md l. 98')]
    apercu_page(D+'/N11.16-livre-journal-des-recettes-et-des-depenses.html',D,'N11.16-apercu-pdf-livre-journal-recettes-depenses','Aperçu du PDF · livre-journal des recettes et des dépenses',band,
      'Aperçu du PDF · Livre-journal des recettes et des dépenses','EI Studio Marchal · novembre 2027',p)

def e275():
    cols=[('Immobilisation',False),('Mise en service',False),('Valeur HT',True),('Amortissement',False),('Dotation 2027',True),('Cumul',True),('Valeur nette',True)]
    R=[('Ordinateur iMac 24 pouces','01/01/2027','1 899,00 €','Linéaire · 3 ans','633,00 €','633,00 €','1 266,00 €'),
       ('Tablette graphique','01/07/2026','600,00 €','Linéaire · 3 ans','200,00 €','300,00 €<br><small>dont 100,00 € reconstitués avant le 01/01/2027</small>','300,00 €')]
    t=ptable(cols,[list(r) for r in R],foot=[[('Totaux',2),'2 499,00 €','','833,00 €','933,00 €','1 566,00 €']],widths=[22,12,12,15,13,14,12])
    p=papier('Registre des immobilisations et des amortissements · 2027',MAR,'<b>Exercice 2027</b>Du 01/01/2027 au 31/12/2027',
      'Registre des immobilisations et des amortissements','Tiré des fiches d’immobilisation · amortissement linéaire au prorata des jours (année de 360 jours)',t,
      'Édition tirée des fiches d’immobilisation : ce n’est pas une écriture. Page 1 sur 1.')
    band=[nouveau('Aperçu du PDF du registre des immobilisations et des amortissements','le registre de 2027 d’EI Studio Marchal, lu dans une fenêtre au-dessus de la page « Registre des immobilisations et des amortissements »','comptabilite.md l. 98'),
          ajout('le registre tiré des fiches d’immobilisation, une édition jamais une écriture ; les amortissements reconstitués avant le 01/01/2027 sont dits dans la colonne du cumul','comptabilite.md l. 98')]
    apercu_page(D+'/N11.17-registre-des-immobilisations-et-des-amortissements.html',D,'N11.17-apercu-pdf-registre-immobilisations-amortissemen','Aperçu du PDF · registre des immobilisations et des amortissements',band,
      'Aperçu du PDF · Registre des immobilisations','EI Studio Marchal · exercice 2027',p)

def e114():
    s=load(D+'/N11.12-fec-exercice-clos.html')
    m=s[s.index('<main'):s.index('</main>')]
    i=m.index('Premières lignes')
    t=m[i:]
    tb=t[t.index('<table'):t.index('</table>')]
    rows=re.findall(r'<tr[^>]*>(.*?)</tr>',tb,re.S)
    lines=[]
    for r in rows:
        cells=re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)
        cells=[re.sub(r'<[^>]+>','',c) for c in cells]
        cells=[html.unescape(c) for c in cells]
        cells=['' if c=='–' else c for c in cells]
        assert len(cells)==18,len(cells)
        lines.append('\t'.join(cells))
    body='<pre class="w20-fichier" tabindex="0" aria-label="Début du fichier 005569900FEC20271231.txt">'+esc('\n'.join(lines))+'</pre><p class="phrase-grise">Début du fichier : 8 lignes sur 13773 ; les champs sont séparés par une tabulation, les dates en AAAAMMJJ, les montants avec une virgule.</p>'
    css='.w20-fichier{margin:0;padding:14px 16px;border:1px solid var(--m1-bordure,#c9ced8);border-radius:10px;background:var(--sf2,#f3f4f7);font:12.5px/1.6 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;overflow:auto;white-space:pre;tab-size:4;max-width:100%}'
    band=[nouveau('Fichier du FEC téléchargé','le début du fichier 005569900FEC20271231.txt de SAS Mobile Express, lu dans une fenêtre au-dessus de la page « Fichier des écritures »','comptabilite.md l. 72'),
          ajout('le fichier a les dix-huit champs de l’article A. 47 A-1 du LPF dans leur ordre, séparés par une tabulation, la première ligne portant leurs noms, les dates en AAAAMMJJ, et se nomme SIREN + FEC + date de clôture','comptabilite.md l. 72'),
          ajout('le FEC garde son format, sans aucune mention ajoutée','comptabilite-cloture-banque-et-tresorerie.md l. 16')]
    s=load(D+'/N11.12-fec-exercice-clos.html')
    s=set_title(s,'Aperçu du fichier · FEC de 2027 · PILIQI')
    s=strip_marks(s); s=ensure_marque(s); s=set_band(s,band); s=add_css(s,css)
    s=add_voile(s,voile('Aperçu du fichier · FEC de l’exercice 2027','005569900FEC20271231.txt · 13773 lignes · 3975 écritures',body,BT_FERMER,icone=ICON_DL,large=True,lecture=True))
    write(D,'N11.12-fichier-fec-ou-ecritures-telecharge-apercu-son-d',s)
    lien('N11.12-fichier-fec-ou-ecritures-telecharge-apercu-son-d','Fermer','depart')

def build():
    e040(); e093(); e261(); e160(); e263(); e154(); e259(); e267(); e275(); e114()
if __name__=='__main__':
    build(); save_liens()
