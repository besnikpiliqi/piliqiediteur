import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
CPT='AM A. Marchal Propriétaire · EI Studio Marchal'
depart='images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements.html'
AUX='EDPH · Éditions du Phare'

def entre(s,debut,fin,nouveau):
    i=s.index(debut); j=s.index(fin,i)
    return s[:i]+nouveau+s[j:]

# ---------------- E270 : Grand livre ----------------
M=main_de(nettoyer(lire('images-module-11/N11.4-grand-livre.html')))
M=un(M,'value="OPEX · Opérateur Mobile Exemple"','value="%s"'%AUX)
# pas de sélecteur d'établissement : l'entreprise n'en a qu'un
i=M.index('<div class="champ"><label class="champ__libelle" for="etab">'); j=M.index('</select></div>',i)+len('</select></div>')
M=M[:i]+M[j:]
corps=('<tr class="ligne-sous-total"><td colspan="4"><b>Solde d’ouverture</b></td><td class="num"></td><td class="num"></td><td class="num"><b>1 200,00 D</b></td><td></td></tr>'
 '<tr><td>03/11/2027</td><td><b>CA-VIR-STU 000003</b></td><td><span class="nombre-fixe">PAI-STU-2027-000011</span></td><td class="lib">Paiement de FAC-STU-2027-000019 par virement · Éditions du Phare</td><td class="num"><span class="gris">–</span></td><td class="num"><span class="nombre-fixe">1 200,00</span></td><td class="num">0,00</td><td><span class="nombre-fixe">AA</span></td></tr>'
 '<tr><td>30/11/2027</td><td><b>VT-STU 000024</b></td><td><span class="nombre-fixe">FAC-STU-2027-000024</span></td><td class="lib">Facture FAC-STU-2027-000024 · Éditions du Phare</td><td class="num"><span class="nombre-fixe">840,00</span></td><td class="num"><span class="gris">–</span></td><td class="num">840,00 D</td><td><span class="gris">–</span></td></tr>'
 '<tr class="ligne-total"><td colspan="4"><b>Totaux de la période</b></td><td class="num"><b><span class="nombre-fixe">840,00</span></b></td><td class="num"><b><span class="nombre-fixe">1 200,00</span></b></td><td class="num"><b>840,00 D</b></td><td></td></tr>')
M=entre(M,'<tbody>','</tbody>','<tbody>'+corps)
M=un(M,'Lignes 1 à 10 sur 24 · les totaux sont ceux de toute la période, la page ne montre qu’une partie des lignes.','Lignes 1 à 2 sur 2.')
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Grand livre · EI au BNC')
a=nav_on(a,'Grand livre')
a=remplacer_main(a,M)
P='N11.17-page-grand-livre-menu-entrepreneur-individuel-bn'
a=bande(a,[
 li_nouveau('Grand livre · EI au BNC','la page « Grand livre » de A. Marchal, propriétaire de STUDIO MARCHAL : le compte 411 « Clients » du client Éditions du Phare du 01/11/2027 au 03/12/2027, avec son solde d’ouverture, ses lignes, la lettre de chacune et ses totaux','comptabilite.md l. 36'),
 li_ajout('le solde d’ouverture de la période (1 200,00 D : la facture du 28/10/2027) précède les lignes ; la lettre AA est celle du lettrage de la facture et de son paiement (comptabilite.md l. 36).'),
 li_ajout('« Télécharger (PDF) », « CSV » et « XLSX » : le grand livre s’édite en PDF, chaque journal centralisé par mois et par compte, et s’exporte en CSV et en XLSX (comptabilite.md l. 35 ; emails-audit-fichiers.md l. 77).'),
 li_ajout('aucun sélecteur d’établissement : l’entreprise n’en a qu’un, sans nom, comme sur son livre-journal et son registre des immobilisations.'),
 li_ajout('le client, ses numéros de pièce (FAC-STU-…, PAI-STU-…), le code de journal STU et les montants sont des exemples inventés pour cette entreprise fictive.'),
])
ecrire(DOS,P,a)
lister_liens(P,M,{'Télécharger (PDF)':'11:N11.4-grand-livre-telecharger','CSV':'11:N11.4-grand-livre-telecharger','XLSX':'11:N11.4-grand-livre-telecharger'})
enreg('E270',DOS,P,'Grand livre · EI au BNC',CPT,'menu','La page « Grand livre » de A. Marchal : compte 411 d’Éditions du Phare, solde d’ouverture 1 200,00 D, deux lignes, totaux.','comptabilite.md l. 35 ; comptabilite.md l. 36')

# ---------------- E272 : Lettrage ----------------
M=main_de(nettoyer(lire('images-module-11/N11.6-lettrage.html')))
M=un(M,'value="OPEX · Opérateur Mobile Exemple"','value="%s"'%AUX)
M=un(M,'<option>4117 · Clients, retenues de garantie</option>','')
M=un(M,'<option>4191 · Clients, acomptes reçus</option>','')
ch='<td><input type="checkbox" aria-label="Choisir la ligne"></td>'
non=('<tbody><tr class="">'+ch+'<td>30/11/2027</td><td><b>VT-STU 000024</b></td><td class="lib">Facture FAC-STU-2027-000024 · Éditions du Phare</td><td class="num"><span class="nombre-fixe">840,00</span></td><td class="num"><span class="gris">–</span></td></tr></tbody>')
# première table = non lettrées, deuxième = lettrées
i=M.index('<tbody>'); j=M.index('</tbody>',i)+8
M=M[:i]+non+M[j:]
k=M.index('<tbody>',i+len(non)); l=M.index('</tbody>',k)+8
let=('<tbody><tr class="">'+ch+'<td>28/10/2027</td><td><b>VT-STU 000019</b></td><td class="lib">Facture FAC-STU-2027-000019 · Éditions du Phare</td><td class="num"><span class="nombre-fixe">1 200,00</span></td><td class="num"><span class="gris">–</span></td><td class="nombre-fixe">AA</td></tr>'
 '<tr class="">'+ch+'<td>03/11/2027</td><td><b>CA-VIR-STU 000003</b></td><td class="lib">Paiement de FAC-STU-2027-000019 par virement · Éditions du Phare</td><td class="num"><span class="gris">–</span></td><td class="num"><span class="nombre-fixe">1 200,00</span></td><td class="nombre-fixe">AA</td></tr></tbody>')
M=M[:k]+let+M[l:]
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Lettrage · EI au BNC')
a=nav_on(a,'Lettrage')
a=remplacer_main(a,M)
P2='N11.17-page-lettrage-menu-entrepreneur-individuel-bnc-m'
a=bande(a,[
 li_nouveau('Lettrage · EI au BNC','la page « Lettrage » de A. Marchal, propriétaire de STUDIO MARCHAL : le compte 411 « Clients » d’Éditions du Phare, sa facture du 30/11/2027 non lettrée et, lettrées AA, sa facture du 28/10/2027 et son paiement du 03/11/2027','comptabilite-cloture-banque-et-tresorerie.md l. 43'),
 li_ajout('PILIQI lettre de lui-même une facture et le paiement qui la solde : ne restent « non lettrées » que les lignes qu’aucun paiement ne solde encore ; le lettrage est une ligne d’une table à part, jamais une écriture modifiée (comptabilite-cloture-banque-et-tresorerie.md l. 43 ; comptabilite-cloture-banque-et-tresorerie.md l. 44).'),
 li_ajout('« Lettrer » et « Délettrer » ne s’activent que quand des lignes sont choisies.'),
 li_ajout('les numéros de pièce, le code de journal STU, le client et les montants sont des exemples inventés pour cette entreprise fictive, les mêmes que dans son grand livre.'),
])
ecrire(DOS,P2,a)
lister_liens(P2,M)
enreg('E272',DOS,P2,'Lettrage · EI au BNC',CPT,'menu','La page « Lettrage » de A. Marchal : une facture non lettrée de 840,00 € d’Éditions du Phare, et une facture et son paiement lettrés AA.','comptabilite-cloture-banque-et-tresorerie.md l. 43 ; comptabilite-cloture-banque-et-tresorerie.md l. 44')

# ---------------- E274 : Fichier des écritures ----------------
M=main_de(nettoyer(lire('images-module-11/N11.12-fec-exercice-en-cours.html')))
M=un(M,'12690 lignes · 3666 écritures validées','412 lignes · 138 écritures validées')
M=un(M,'Lignes 1 à 8 sur 12690.','Lignes 1 à 3 sur 412.')
def c(lbl,v,cl=''):
    return '<td class="%s" data-l="%s">%s</td>'%(cl,lbl,v)
def f(t): return '<span class="nombre-fixe">%s</span>'%t
G='<span class="gris">–</span>'
def ligne(cpt,lib,deb,cre):
    return ('<tr class="">'+c('JournalCode',f('AN'))+c('JournalLib',f('À-nouveaux'))+c('EcritureNum',f('000001'))+c('EcritureDate',f('20270101'))
      +c('CompteNum',f(cpt))+c('CompteLib',f(lib))+c('CompAuxNum',G)+c('CompAuxLib',G)+c('PieceRef',f('Bilan d’ouverture'))+c('PieceDate',f('20270101'))
      +c('EcritureLib',f('Bilan d’ouverture · repris du FEC de l’exercice 2026'))+c('Debit',f(deb),'num')+c('Credit',f(cre),'num')
      +c('EcritureLet',G)+c('DateLet',G)+c('ValidDate',f('20270101'))+c('Montantdevise',G)+c('Idevise',G)+'</tr>')
lignes=ligne('2183','Matériel de bureau et matériel informatique','600,00','0,00')+ligne('28183','Amortissements du matériel de bureau et du matériel informatique','0,00','100,00')+ligne('108','Compte de l’exploitant','0,00','500,00')
M=entre(M,'<tbody>','</tbody>','<tbody>'+lignes)
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Fichier des écritures · EI au BNC')
a=nav_on(a,'Fichier des écritures')
a=remplacer_main(a,M)
P3='N11.17-page-fichier-ecritures-menu-entrepreneur-individ'
a=bande(a,[
 li_nouveau('Fichier des écritures · EI au BNC','la page « Fichier des écritures » de A. Marchal, propriétaire de STUDIO MARCHAL : les écritures de l’exercice en cours au 03/12/2027, les premières lignes de l’extraction, la description du FEC','comptabilite.md l. 72'),
 li_ajout('le FEC se produit pour un exercice clos ; l’exercice ouvert donne « Écritures de l’exercice en cours », dix-huit champs séparés par une tabulation ; un brouillard n’entre pas dans l’extraction (comptabilite.md l. 72).'),
 li_ajout('description du FEC : « Comptabilité tenue par PILIQI · description », en PDF ; PILIQI en produit une nouvelle version à chaque changement de ses règles de génération (comptabilite.md l. 76 ; comptabilite.md l. 77).'),
 li_ajout('les premières lignes sont les à-nouveaux de l’exercice 2027 : la tablette graphique (compte 2183, 600,00), son amortissement déjà constaté (28183, 100,00) et le compte de l’exploitant (108, 500,00) ; le nombre de lignes et d’écritures est un exemple inventé.'),
])
ecrire(DOS,P3,a)
lister_liens(P3,M,{'Télécharger la description (PDF)':'11:N11.12-apercu-pdf-description-comptabilite-description'})
enreg('E274',DOS,P3,'Fichier des écritures · EI au BNC',CPT,'menu','La page « Fichier des écritures » de A. Marchal : écritures de l’exercice en cours, trois premières lignes (à-nouveaux) et description du FEC.','comptabilite.md l. 72 ; comptabilite.md l. 76 ; comptabilite.md l. 77')
enregistrer_liens(); enregistrer_crees()
