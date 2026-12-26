import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DEP='images-module-1d/images-module-15-E15.4-091-copie-des-echanges.html'
DOS='images-module-15'
ICO_DOC='M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z'
def lecture(titre,sous,papier,label):
    return ('<section class="fenetre fenetre--large w20-lecture" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
     '<div class="fenetre__tete"><span class="fenetre__icone">'+svg(ICO_DOC,22)+'</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">'+titre+'</h2><p class="fenetre__sous-titre">'+sous+'</p></div>'
     '<button type="button" class="bouton-fermer" aria-label="Fermer">'+svg(ICO_X,20)+'</button></div>'
     '<div class="fenetre__corps"><article class="w20-papier" aria-label="'+label+'">'+papier+'</article></div>'
     '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Fermer</a></div></section>')
def page(titre_page,fen,bande_lis):
    s=nouvelle(DEP,titre_page); s=nettoie(s); s=marques(s); s=papier(s)
    s=bande(s,bande_lis)
    return empile(s,fen)
# --- E041 : bulletins de paie
NOM41='N15.4-visionneuse-document-remis-cabinet-pdf-bulletins'
P41=('<div class="ent"><div><b>SAS Atelier Morel</b>Employeur · SIREN 001 122 332</div><div style="text-align:right"><b>Novembre 2027</b>Bulletin 1 sur 7</div></div>'
 '<h2>Bulletin de paie</h2><p><small>Fichier remis : bulletins-paie-novembre-2027.pdf</small></p>'
 '<div class="cadre"><b>M. Perrin</b><br>Menuisier</div>'
 '<table><tbody>'
 '<tr><th>Salaire brut</th><td class="num">2 650,00 €</td></tr>'
 '<tr><th>Cotisations salariales</th><td class="num">583,00 €</td></tr>'
 '<tr><th>Net avant prélèvement à la source</th><td class="num">2 067,00 €</td></tr>'
 '<tr><th>Prélèvement à la source (5,3 %)</th><td class="num">109,55 €</td></tr>'
 '</tbody><tfoot><tr><td>Net à payer</td><td class="num">1 957,45 €</td></tr></tfoot></table>'
 '<div class="pied">Pièce de paie du mois de novembre 2027 : 7 bulletins dans ce fichier.</div>')
def e041():
    fen=lecture('Bulletins de paie de novembre 2027 (7)','Paie · remis le 26/11/2027 par Sarah V., Cabinet Exemple',P41,'Bulletin de paie de novembre 2027')
    bl=[nouveau('Bulletins de paie de novembre 2027','la visionneuse d’un document remis par le cabinet, au-dessus de « Documents » de « Mon cabinet » : le PDF des bulletins, ici le premier des sept (missions-du-cabinet.md l. 20)')+'.',
     '<b>Ajout</b> · les montants de chaque salarié : nom, poste, brut, cotisations salariales, prélèvement à la source, net (missions-du-cabinet.md l. 20).',
     '<b>Ajout</b> · le document se lit « Remis le JJ/MM/AAAA par [nom], [cabinet] » (production-comptable-du-cabinet.md l. 37) ; chaque ouverture d’un bulletin s’inscrit au journal d’audit de la société (missions-du-cabinet.md l. 24).']
    return page('Document remis · bulletins de paie',fen,bl)
# --- E169 : copie figée des échanges
NOM69='N15.4-visionneuse-copie-figee-echanges-pdf-remise-fin'
def msg(qui,q,txt,pj=''):
    return '<tr><td style="width:150px"><b>%s</b><br><small>%s</small></td><td>%s%s</td></tr>'%(qui,q,txt,pj)
P69=('<div class="ent"><div><b>Cabinet Exemple</b>Expert-comptable</div><div style="text-align:right"><b>SAS Atelier Morel</b>Dossier 0427</div></div>'
 '<h2>Échanges avec Cabinet Exemple du 11/01/2027 au 02/12/2027</h2><p><small>Copie figée remise à la fin du lien, le 02/12/2027.</small></p>'
 '<h3>Fils et messages</h3>'
 '<p><b>Tickets de novembre</b></p><table><tbody>'
 +msg('J. Morel','29/11/2027 à 15:04','Voici les trois photos des tickets de novembre.')
 +msg('Inès B.','29/11/2027 à 16:31','Le troisième ticket est illisible : pouvez-vous le reprendre en photo, sans reflet ?')
 +'</tbody></table>'
 '<p style="margin-top:10px"><b>Chèque Menuiserie Fabre</b></p><table><tbody>'
 +msg('J. Morel','29/11/2027 à 09:12','Le chèque de Menuiserie Fabre est déposé à la banque depuis ce matin.')
 +msg('Inès B.','29/11/2027 à 11:40','Merci, bien reçu.')
 +'</tbody></table>'
 '<h3>Demandes et questions du dossier</h3>'
 '<table><thead><tr><th>Échange</th><th>Demandé</th><th>Réponse</th></tr></thead><tbody>'
 '<tr><td><b>Relevé de novembre du compte Crédit Mutuel</b><br><small>Demande de Paul R.</small></td><td>24/11/2027<br><small>avant le 01/12/2027</small></td><td>Close, lien terminé.</td></tr>'
 '<tr><td><b>Facture Martel du 18/11 : l’acompte a-t-il été versé ?</b><br><small>Question d’Inès B.</small></td><td>26/11/2027</td><td>J. Morel, le 02/12/2027 : « L’acompte de 30 % a été versé le 20/11 par virement. » Pièce jointe : releve-credit-mutuel-novembre.pdf.</td></tr>'
 '</tbody></table>'
 '<h3>Dépôts de la société</h3>'
 '<table><thead><tr><th>Date</th><th>Fichier</th><th>État</th></tr></thead><tbody>'
 '<tr><td>23/11/2027</td><td>photo-note-restaurant.jpg</td><td>Reçu par le cabinet</td></tr>'
 '<tr><td>22/11/2027</td><td>photo-ticket-carburant.jpg</td><td>Reçu par le cabinet</td></tr>'
 '<tr><td>12/11/2027</td><td>scierie-durand-novembre.pdf</td><td>Reçu par le cabinet</td></tr>'
 '<tr><td>10/11/2027</td><td>facture-martel-QM5631.pdf</td><td>Reçu par le cabinet</td></tr>'
 '<tr><td>24/11/2027</td><td>photo-ticket-carburant-doublon.jpg</td><td>Retiré par J. Morel le 24/11/2027</td></tr>'
 '</tbody></table>'
 '<h3>Pièces jointes par le cabinet</h3><ul><li>modele-releve-bancaire.pdf · joint à la demande du 24/11/2027</li></ul>'
 '<div class="pied">Les échanges « Paie » ont leur copie à part, lue par les seuls comptes de la société qui lisent la paie. Copie gardée dix ans.</div>')
def e169():
    fen=lecture('Échanges avec Cabinet Exemple du 11/01/2027 au 02/12/2027','Copie figée (PDF) · remise à la fin du lien',P69,'Copie figée des échanges')
    bl=[nouveau('Copie figée des échanges','la visionneuse du PDF « Échanges avec [cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » remis à la fin du lien, au-dessus de « Documents » de « Mon cabinet » (echanges-cabinet-client.md l. 29)')+'.',
     '<b>Ajout</b> · le contenu du PDF : fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet avait jointes (echanges-cabinet-client.md l. 29).',
     '<b>Ajout</b> · les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la copie se garde dix ans (echanges-cabinet-client.md l. 29).']
    return page('Document remis · copie des échanges',fen,bl)
if __name__=='__main__':
    print(ecrire(DOS,NOM41,e041())); print(ecrire(DOS,NOM69,e169()))
    liens(NOM41,('Fermer','depart'))
    liens(NOM69,('Fermer','depart'))
