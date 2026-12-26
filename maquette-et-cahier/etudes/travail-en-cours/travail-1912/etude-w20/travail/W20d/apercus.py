import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DOS='images-module-11'
CPT='SH S. Haddad Propriétaire · SAS Mobile Express'
CSSP=open(TW+'css-papier.txt',encoding='utf-8').read().replace('/* w20-papier-css */','')
def avec_papier(s):
    if 'w20-papier{' not in s: s=css_avant_fin(s,CSSP)
    return s
PIED_FERMER='<a class="bouton bouton--secondaire" href="#">Fermer</a>'

# ---------- E023 : aperçu du PDF de la description
P='N11.12-apercu-pdf-description-comptabilite-description'
s=avec_papier(verifier_marque(nettoyer(lire('images-module-11/N11.12-fec-exercice-clos.html'))))
s=titre(s,'Description de la comptabilité (PDF)')
art=('<article class="w20-papier" aria-label="Comptabilité tenue par PILIQI · description">'
 '<div class="ent"><div><b>Comptabilité tenue par PILIQI · description</b>Rédigée par PILIQI</div><div style="text-align:right"><b>Version du 12/12/2026</b>Exercice 2027 · SAS Mobile Express · SIREN 005 569 900</div></div>'
 '<h3>1. Plan de comptes</h3><p>Le plan comptable général en vigueur (règlement ANC n° 2014-03, modifié par le règlement n° 2022-06) et ses subdivisions de PILIQI, chacune avec son compte parent et son intitulé : par exemple 530 caisse, 5115 cartes, 5118 paiements en ligne, 4684 « Remboursements aux clients à rapprocher », 4711 opérations bancaires à classer.</p>'
 '<h3>2. Journaux</h3><p>Par établissement : VT (ventes), AC (achats) et la caisse par mode (CA-ESP, CA-CB, CA-CHQ, CA-VIR, CA-TR, CA-DG, CA-EL), suffixés du code de l’établissement. Pour la société : CH (charges), BQ01… (un par compte bancaire), TV, OD, IN (inventaire) et AN (à-nouveaux).</p>'
 '<h3>3. Écritures générées</h3><ul><li>Facture : 411 du client au débit du TTC ; au crédit, chaque ligne sur le compte de sa nature et la TVA exigible.</li><li>Avoir : les comptes de la vente qu’il corrige, en sens inverse.</li><li>Paiement : le compte de son mode contre 411.</li><li>Facture d’achat : 607 et 44566 au débit, 401 du fournisseur au crédit.</li><li>Charge, déclaration de TVA, affectation bancaire : une écriture chacune ; une écriture par clôture du jour pour les tickets.</li></ul>'
 '<h3>4. Numérotation</h3><p>Continue par journal et par exercice, dans l’ordre de validation, sans trou, doublon ni inversion.</p>'
 '<h3>5. Validation</h3><p>Une écriture générée naît validée ; une écriture saisie naît au brouillard. Validée, elle ne change plus : une erreur se corrige par une extourne liée, puis une nouvelle écriture.</p>'
 '<h3>6. Périodes</h3><p>Chaque mois se fige d’un geste de qui tient la comptabilité, ou de lui-même au plus tard le dernier jour du mois qui le suit. Une opération d’un mois figé prend le premier jour du premier mois ouvert ; sa date de survenance reste dans PieceDate et dans son libellé.</p>'
 '<h3>7. Clôture et à-nouveaux</h3><p>Une écriture d’inventaire est datée du dernier jour de l’exercice. Les à-nouveaux prennent les premiers numéros du FEC suivant ; PieceRef y vaut « Bilan d’ouverture » ou « À-nouveaux ».</p>'
 '<h3>8. Contenu du FEC</h3><p>Dix-huit champs séparés par une tabulation, dans l’ordre de l’article A. 47 A-1 du LPF : JournalCode, JournalLib, EcritureNum, EcritureDate, CompteNum, CompteLib, CompAuxNum, CompAuxLib, PieceRef, PieceDate, EcritureLib, Debit, Credit, EcritureLet, DateLet, ValidDate, Montantdevise, Idevise. Dates en AAAAMMJJ, fichier nommé SIRENFECAAAAMMJJ ; l’établissement se lit dans JournalCode et JournalLib.</p>'
 '<h3>9. Conservation</h3><p>Écritures, journaux, grand livre, balance, FEC et cette description se gardent dix ans (C. com., L. 123-22).</p>'
 '<div class="pied">Version du 12/12/2026 · une version par changement des règles de génération · gardée aussi longtemps que les documents qu’elle décrit.</div></article>')
fen=fenetre('Comptabilité tenue par PILIQI · description','Version du 12/12/2026 · PDF',art,PIED_FERMER,large=True,extra='w20-lecture')
s=inserer_fenetre(s,fen)
s=bande(s,[
 li_nouveau('Fichier des écritures · description en PDF','le PDF « Comptabilité tenue par PILIQI · description », version du 12/12/2026, lu dans une fenêtre : plan de comptes, journaux, écritures générées, numérotation, validation, périodes, clôture, FEC, conservation','comptabilite.md l. 77'),
 li_ajout('les neuf rubriques sont celles de la documentation de PILIQI, datée, une version par changement de ses règles de génération (comptabilite.md l. 77).'),
 li_ajout('le contenu du FEC : dix-huit champs, tabulation, AAAAMMJJ, nom SIRENFECAAAAMMJJ, établissement dans JournalCode (comptabilite.md l. 72).'),
])
ecrire(DOS,P,s)
enreg('E023',DOS,P,'Fichier des écritures · description en PDF',CPT,'aperçu','Le PDF de la description de la comptabilité (version du 12/12/2026) lu dans une fenêtre.','comptabilite.md l. 72 ; comptabilite.md l. 77')
lien(P,'Fermer','depart')

# ---------- E258 : aperçu du PDF du grand livre
P='N11.4-apercu-pdf-grand-livre-compte-apres-telecharger'
s=avec_papier(verifier_marque(nettoyer(lire('images-module-11/N11.4-grand-livre-telecharger.html'))))
s=retirer_fenetre(s)
s=titre(s,'Grand livre du compte 411 (PDF)')
lignes=[('02/11/2027','VT-PAR 000302','FAC-PAR-2027-000301','Facture FAC-PAR-2027-000301 · Opérateur Mobile Exemple','3 000,00','','4 409,20 D',''),
('04/11/2027','VT-VIN 000244','FAC-VIN-2027-000243','Facture FAC-VIN-2027-000243 · Opérateur Mobile Exemple','205,25','','4 614,45 D','EA'),
('04/11/2027','CA-CB-VIN 000057','PAI-VIN-2027-000236','Paiement de FAC-VIN-2027-000236 par carte bancaire · Opérateur Mobile Exemple','','56,00','4 558,45 D','DX'),
('05/11/2027','VT-PAR 000305','FAC-PAR-2027-000304','Facture FAC-PAR-2027-000304 · Opérateur Mobile Exemple','172,72','','4 731,17 D','DZ'),
('10/11/2027','VT-PAR 000309','FAC-PAR-2027-000308','Facture FAC-PAR-2027-000308 · Opérateur Mobile Exemple','263,59','','4 994,76 D','DY'),
('12/11/2027','VT-PAR 000311','FAC-PAR-2027-000310','Facture FAC-PAR-2027-000310 · Opérateur Mobile Exemple','361,24','','5 356,00 D','EF')]
tr=''.join('<tr><td data-l="Date">%s</td><td data-l="Numéro">%s</td><td data-l="Pièce">%s</td><td data-l="Libellé">%s</td><td class="num" data-l="Débit">%s</td><td class="num" data-l="Crédit">%s</td><td class="num" data-l="Solde">%s</td><td data-l="Lettre">%s</td></tr>'%l for l in lignes)
art=('<article class="w20-papier" aria-label="Grand livre du compte 411">'
 '<div class="ent"><div><b>SAS Mobile Express</b>SIREN 005 569 900 · toute la société</div><div style="text-align:right"><b>Grand livre</b>Du 01/11/2027 au 03/12/2027</div></div>'
 '<h2>411 · Clients</h2><p><small>Compte auxiliaire OPEX · Opérateur Mobile Exemple · centralisé par mois</small></p>'
 '<table class="resp"><thead><tr><th>Date</th><th>Numéro</th><th>Pièce</th><th>Libellé</th><th class="num">Débit</th><th class="num">Crédit</th><th class="num">Solde</th><th>Lettre</th></tr></thead><tbody>'
 '<tr><td colspan="6"><b>Solde d’ouverture</b></td><td class="num" data-l="Solde"><b>1 409,20 D</b></td><td></td></tr>'+tr+
 '</tbody><tfoot><tr><td colspan="4">Totaux de la période</td><td class="num">5 508,79</td><td class="num">2 564,79</td><td class="num">4 353,20 D</td><td></td></tr></tfoot></table>'
 '<div class="pied">Lignes 1 à 6 sur 24 · les totaux sont ceux de toute la période · page 1 · Édition tirée des écritures validées : la centralisation par mois n’est pas une écriture.</div></article>')
fen=fenetre('Grand livre · 411 Clients','Opérateur Mobile Exemple · du 01/11/2027 au 03/12/2027 · PDF',art,PIED_FERMER,large=True,extra='w20-lecture')
s=inserer_fenetre(s,fen)
s=bande(s,[
 li_nouveau('Grand livre · PDF du compte 411','le PDF produit par « Télécharger » dans la fenêtre du grand livre, lu dans une fenêtre : solde d’ouverture, lignes, totaux de la période, centralisation par mois','comptabilite.md l. 35'),
 li_ajout('le grand livre s’édite en PDF, chaque journal centralisé par mois et par compte ; la centralisation est une édition, jamais une écriture (comptabilite.md l. 35).'),
 li_ajout('solde d’ouverture de la période, lignes et totaux (comptabilite.md l. 36).'),
])
ecrire(DOS,P,s)
enreg('E258',DOS,P,'Grand livre · PDF du compte 411',CPT,'aperçu','Le PDF du grand livre du compte 411 (Opérateur Mobile Exemple) lu dans une fenêtre, avec solde d’ouverture, lignes et totaux.','comptabilite.md l. 35 ; comptabilite.md l. 36')
lien(P,'Fermer','11:N11.4-grand-livre')

# ---------- E070 : fichier de la liste des opérations de la banque
P='N11.7-fichier-liste-operations-banque-societe-telechar'
s=verifier_marque(nettoyer(lire('images-module-11/N11.7-banque-operations-a-affecter.html')))
s=titre(s,'Liste des opérations de la banque (fichier)')
ops=[('02/12/2027','VIR SEPA Opérateur Mobile Exemple · FAC-MTR-2027-000391 FAC-PAR-2027-000301','+ 4 353,20','À affecter',''),
('30/11/2027','VIR SEPA Reconditionneur Atlantique · ACH-MTR-2027-000098','− 1 750,22','Affectée','ACH-MTR-2027-000098'),
('30/11/2027','VIR SEPA Reconditionneur Atlantique · ACH-PAR-2027-000098','− 1 973,46','Affectée','ACH-PAR-2027-000098'),
('30/11/2027','CB Fournitures Bureau Express','− 200,00','À classer','Compte 4711'),
('29/11/2027','VIR SEPA Accessoires Pro Distribution · ACH-MTR-2027-000097','− 2 131,68','Affectée','ACH-MTR-2027-000097'),
('26/11/2027','PRLV Autoroutes de l’Est · télépéage de novembre','− 191,80','À classer','Compte 4711'),
('24/11/2027','CB Station du Port','− 21,00','À classer','Compte 4711')]
tr=''.join('<tr><td data-l="Date">%s</td><td data-l="Libellé">%s</td><td class="num" data-l="Montant"><span class="nombre-fixe">%s</span></td><td data-l="État">%s</td><td data-l="Affectée à">%s</td></tr>'%(a,b,c,d,e or '<span class="gris">–</span>') for a,b,c,d,e in ops)
corps=('<div class="lectures"><div class="lecture"><span class="lecture__libelle">Fichier</span><span class="lecture__valeur"><span class="nombre-fixe">operations-banque-20271203.csv</span></span></div>'
 '<div class="lecture"><span class="lecture__libelle">Compte</span><span class="lecture__valeur">Banque Exemple · compte professionnel</span></div>'
 '<div class="lecture"><span class="lecture__libelle">Opérations</span><span class="lecture__valeur">7 lignes</span></div></div>'
 '<div class="apercu apercu--defile"><table class="apercu__table"><thead><tr><th>Date</th><th>Libellé</th><th class="num">Montant</th><th>État</th><th>Affectée à</th></tr></thead><tbody>'+tr+'</tbody></table></div>'
 '<p class="phrase-grise">Un texte qui commencerait comme une formule est précédé d’une apostrophe. Cet export s’inscrit au journal d’audit de la société, au nom de votre compte.</p>')
fen=fenetre('Liste des opérations de la banque','Fichier produit au 03/12/2027',corps,PIED_FERMER,large=True,icone=ICO_DL)
s=inserer_fenetre(s,fen)
s=bande(s,[
 li_nouveau('Banque de la société · fichier de la liste des opérations','le fichier produit par « Télécharger » sur la banque de la société : les sept opérations de la liste, avec leur état et leur affectation','emails-audit-fichiers.md l. 77'),
 li_ajout('les listes s’exportent en CSV et en XLSX ; tout texte qui commence comme une formule est précédé d’une apostrophe (emails-audit-fichiers.md l. 77 et l. 78).'),
 li_ajout('chaque export s’inscrit au journal d’audit de la société, au nom du compte qui l’a fait (emails-audit-fichiers.md l. 79).'),
])
ecrire(DOS,P,s)
enreg('E070',DOS,P,'Banque · fichier de la liste des opérations',CPT,'aperçu','Le fichier de la liste des opérations de la banque, lu dans une fenêtre : date, libellé, montant, état, affectation.','emails-audit-fichiers.md l. 77')
lien(P,'Fermer','depart')

# ---------- E048 : fenêtre Télécharger de la balance + après
P='N11.5-fenetre-telecharger-balance-pdf-csv-xlsx'
base=verifier_marque(nettoyer(lire('images-module-11/N11.5-balance.html')))
s=titre(base,'Télécharger la balance')
corps=('<fieldset class="choix-motif"><legend class="sr">format</legend>'
 '<label class="choix-motif__option"><input type="radio" name="format" value="pdf" checked><span>PDF<small>La balance de la période, au niveau Comptes.</small></span></label>'
 '<label class="choix-motif__option"><input type="radio" name="format" value="csv"><span>CSV<small>Une ligne par compte, séparée par un point-virgule.</small></span></label>'
 '<label class="choix-motif__option"><input type="radio" name="format" value="xlsx"><span>XLSX<small>Un tableur : un texte qui commencerait comme une formule est précédé d’une apostrophe.</small></span></label></fieldset>'
 '<p class="phrase-grise">Le fichier reprend la période et l’établissement choisis ; chaque téléchargement s’inscrit au journal d’audit.</p>')
pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+ICO_DL+'Télécharger</a>'
s=inserer_fenetre(s,fenetre('Télécharger la balance','Du 01/01/2027 au 03/12/2027 · Toute la société · Comptes',corps,pied,icone=ICO_DL))
s=bande(s,[
 li_nouveau('Balance · fenêtre Télécharger','la fenêtre ouverte par « Télécharger (PDF) », « CSV » ou « XLSX » : le format au choix, la période et l’établissement de la page','emails-audit-fichiers.md l. 77'),
 li_ajout('les éditions s’exportent en CSV et en XLSX ; un texte qui commence comme une formule est précédé d’une apostrophe (emails-audit-fichiers.md l. 77 et l. 78).'),
 li_ajout('chaque export s’inscrit au journal d’audit de la société (emails-audit-fichiers.md l. 79).'),
])
ecrire(DOS,P,s)
enreg('E048',DOS,P,'Balance · fenêtre Télécharger',CPT,'fenêtre','La fenêtre de téléchargement de la balance : PDF, CSV ou XLSX, « Annuler » ou « Télécharger ».','emails-audit-fichiers.md l. 77')
lien(P,'Fermer','depart'); lien(P,'Annuler','depart'); lien(P,'Télécharger','11:'+P+'-apres')
for l in ['PDF','CSV','XLSX']: lien(P,l,'affichage')
a=titre(base,'Balance téléchargée')
a=apres_pile(a,alerte_ok('La balance du 01/01/2027 au 03/12/2027 est téléchargée au format PDF. Le téléchargement est inscrit au journal d’audit.'))
a=bande(a,[
 li_nouveau('Balance · téléchargée','la balance après « Télécharger » : le bandeau dit le format et l’inscription au journal d’audit','emails-audit-fichiers.md l. 79'),
 li_ajout('chaque export s’inscrit au journal d’audit de la société, au nom du compte qui l’a fait (emails-audit-fichiers.md l. 79).'),
])
ecrire(DOS,P+'-apres',a)
enreg('E048',DOS,P+'-apres','Balance · téléchargée',CPT,'après','La balance avec le bandeau « téléchargée au format PDF, inscrit au journal d’audit ».','emails-audit-fichiers.md l. 79')
enregistrer_liens(); enregistrer_crees()
