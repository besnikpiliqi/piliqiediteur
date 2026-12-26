import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
M=main_de(nettoyer(lire('images-module-11/C11.3-charges-de-toute-la-societe-expert-comptable-declare.html')))
E114=main_de(nettoyer(lire('images-module-11/E11.4-telecharger-les-documents-de-la-societe.html')))
i=E114.index('<section class="fi-sec"><div class="sh2"><div class="tt">Comptabilité'); j=E114.index('</section>',i)+10
CARTE=E114[i:j]
CPT='MR M. Rey Propriétaire · SARL Atelier Rey'
P='N11.11-page-telecharger-documents-societe-micro-entrepr'
# établissements : Toute la société + l'établissement de la société
fs=M.index('<fieldset class="pg-fs"><legend>Établissements'); fe=M.index('</fieldset>',fs)+11
M=M[:fs]+('<fieldset class="pg-fs"><legend>Établissements</legend><div class="pg-cols2"><label class="fi-chk n"><input checked="" data-c="dlsoc" type="checkbox"/><span>Toute la société (charges sans établissement)</span></label>'
 '<label class="fi-chk n"><input checked="" data-c="dletab" type="checkbox" value="REY"/><span>Atelier Rey (REY)</span></label></div></fieldset>')+M[fe:]
# documents
def ligne(num,type_,date,tiers,ttc,v):
    return ('<tr><td><input aria-label="Choisir %s" data-c="dlsel" type="checkbox" value="%s"/></td><td>%s</td><td>Atelier Rey</td><td>%s</td><td>%s</td><td>%s</td><td class="r">%s €</td></tr>'%(num,v,type_,num,date,tiers,ttc))
rows=[
 ligne('LOY-11-REY','Charge<br/><span class="fi-badge warning">Pièce manquante</span>','01/11/2027','SCI Rey Immobilier','1\u202f800,00','Ce901'),
 ligne('FAC-REY-2027-000031','Vente','05/11/2027','Menuiserie Dupuis','1\u202f440,00','VREYf31'),
 ligne('ACH-REY-2027-000009','Facture d’achat (Saisie manuelle)','03/11/2027','Bois et Cie','612,00','achatsREYm9'),
 ligne('FAC-REY-2027-000032','Vente','12/11/2027','Mme Gauthier','360,00','VREYf32'),
 ligne('FAC-REY-2027-000033','Vente','19/11/2027','Hôtel des Tilleuls','2\u202f880,00','VREYf33'),
 ligne('AV-REY-2027-000002','Avoir de client','21/11/2027','Mme Gauthier','−60,00','AVREYa2'),
 ligne('ACH-REY-2027-000010','Facture d’achat (Saisie manuelle)','24/11/2027','Quincaillerie Morin','238,80','achatsREYm10'),
 ligne('FAC-REY-2027-000034','Vente','29/11/2027','SARL Martel','1\u202f200,00','VREYf34'),
]
# par date croissante
import re as _re
rows.sort(key=lambda r:_re.search(r'(\d\d)/11/2027',r).group(1))
tb=M.index('<tbody>')+7; te=M.index('</tbody>')
M=M[:tb]+''.join(rows)+M[te:]
M=un(M,'Documents trouvés : 1482','Documents trouvés : 8')
M=un(M,'<button class="fi-btn gray sm" data-a="dlpage" data-p="2" type="button">Page suivante</button>','<button class="fi-btn gray sm" data-a="dlpage" data-p="2" disabled="" type="button">Page suivante</button>')
M=un(M,'Page 1 sur 60','Page 1 sur 1')
# carte Comptabilité (propriétaire, tenue dans PILIQI) avant la fin des sections
fin=M.rindex('</div></main>')
M=M[:fin]+CARTE+M[fin:]
a=verifier_marque(nettoyer(lire('images-module-11/N11.11-societe-micro-entreprise.html')))
a=titre(a,'Télécharger les documents · société micro-entreprise')
a=nav_on(a,'Télécharger les documents')
a=remplacer_main(a,M)
a=bande(a,[
 li_nouveau('Télécharger les documents de la société · SARL en micro-entreprise','la page « Télécharger les documents » du propriétaire M. Rey : période, types, « Toute la société » et son établissement, huit documents de novembre 2027, format, téléchargements des sept derniers jours, et la carte « Comptabilité » de son exercice tenu dans PILIQI','emails-audit-fichiers.md l. 72'),
 li_ajout('le propriétaire a d’office l’autorisation « télécharger les documents par période » ; chaque téléchargement s’inscrit au journal d’audit de la société (emails-audit-fichiers.md l. 72 ; emails-audit-fichiers.md l. 73).'),
 li_ajout('carte « Comptabilité » : l’exercice est tenu dans PILIQI, son propriétaire produit le FEC dans son écran et télécharge la description de la comptabilité ; le FEC n’entre pas dans les documents de la période (comptabilite.md l. 14 ; comptabilite.md l. 77).'),
 li_ajout('« Atelier Rey (REY) » : établissement inventé pour cette société fictive (SIREN 005 123 450) ; ses huit documents le sont aussi, à titre d’exemple.'),
])
ecrire(DOS,P,a)
lister_liens(P,M,{'Fichier des écritures':'11:N11.12-fec-exercice-en-cours','Description de la comptabilité (PDF)':'11:N11.12-apercu-pdf-description-comptabilite-description'})
enreg('E264',DOS,P,'Télécharger les documents · société micro',CPT,'menu','La page « Télécharger les documents » de M. Rey, propriétaire de la SARL Atelier Rey : huit documents de son établissement, « Toute la société » et la carte « Comptabilité ».','emails-audit-fichiers.md l. 72 ; comptabilite.md l. 14 ; comptabilite.md l. 77')
enregistrer_liens(); enregistrer_crees()
