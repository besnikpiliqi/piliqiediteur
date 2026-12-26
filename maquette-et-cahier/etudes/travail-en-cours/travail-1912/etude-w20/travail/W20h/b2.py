import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20h')
from lib import *
DOS='images-module-18'
MD='missions-du-cabinet.md'
def ligne(motif,n=0,f=MD): return lg(f,motif,n)
def R(f,m,n=0): return '%s l. %d'%(f,lg(f,m,n))

# ---------- E032 : aperçu d'un document juridique déposé (décision des associés)
def e032():
    NOM='N18.3-apercu-document-juridique-depose-recepisse-depot'
    pap=('<article class="w20-papier" aria-label="Décision des associés du 25/06/2027">'
     '<div class="ent"><div><b>SAS Mobile Express</b>SIREN 005 569 900 · capital de 30 000 €</div><div style="text-align:right"><b>Décision des associés</b>du 25/06/2027</div></div>'
     '<h2>Procès-verbal des décisions des associés</h2><p><small>Fichier déposé : decision-associes-2027-06-25.pdf</small></p>'
     '<h3>Associés présents</h3><p>S. Haddad, président et associé (70 %) · L. Fontaine, associée (30 %)</p>'
     '<h3>Première décision · approbation des comptes</h3><p>Les associés approuvent les comptes de l’exercice clos le 31/12/2026.</p>'
     '<h3>Deuxième décision · affectation du résultat</h3>'
     '<table><tbody><tr><th>Bénéfice de l’exercice 2026</th><td class="num">96 400,00 €</td></tr><tr><th>Affecté en réserves</th><td class="num">66 400,00 €</td></tr><tr><th>Distribué en dividendes</th><td class="num">30 000,00 €</td></tr></tbody></table>'
     '<div class="sig"><span>S. Haddad, président<br><span class="trait"></span></span><span>L. Fontaine, associée<br><span class="trait"></span></span></div>'
     '<div class="pied">Décision signée hors de PILIQI, déposée en PDF par Marc L., juriste du cabinet, le 25/06/2027.</div></article>')
    fen=fen_lecture(ICO_DOC,'Décision des associés du 25/06/2027','Approbation des comptes 2026 · déposée par Marc L.',pap)
    s=nouvelle('images-module-18/R18.3-juridique-comptes-a-approuver.html','Décision des associés déposée · aperçu')
    s=papier(s); s=empile(s,fen)
    l=ligne('PILIQI ne tient pas les registres légaux')
    s=fin(s,[nouveau('Aperçu d’un document juridique déposé','la fenêtre de lecture qui s’ouvre depuis « Ouvrir la décision » de « Vie sociale », au-dessus de « Juridique » du dossier 0641 : la décision signée des associés, en PDF (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · la décision signée se lit telle qu’elle a été déposée : sa date, sa forme et l’affectation du résultat ; PILIQI ne tient aucun registre légal et ne fait signer aucun procès-verbal (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · « Déposée en PDF par Marc L., juriste du cabinet » : la décision se dépose par le juriste ou le signataire du dossier, sous le partage « juridique » (%s l. %d).'%(MD,ligne('Sur la société se tiennent ses associés')),
      '<b>Ajout</b> · l’affectation du résultat : 96 400,00 € de bénéfice, 66 400,00 € en réserves et 30 000,00 € de dividendes, comme sur la ligne « Affectation du résultat 2026 » de la page (%s l. %d).'%(MD,ligne('Dividendes (décision'))])
    ecrire(DOS,NOM,s); liens(NOM,('Fermer','depart')); return NOM

# ---------- E078 : aperçu d'une pièce du foyer fiscal
def e078():
    NOM='N18.7-apercu-piece-foyer-fiscal-avis-declaration-ifu'
    pap=('<article class="w20-papier" aria-label="Avis d’impôt sur le revenu 2026">'
     '<div class="ent"><div><b>Avis d’impôt sur le revenu 2026</b>Direction générale des Finances publiques</div><div style="text-align:right"><b>J. Masson</b>Foyer fiscal</div></div>'
     '<h2>Avis d’impôt 2027 sur les revenus de 2026</h2><p><small>Fichier déposé : avis-impot-2026.pdf</small></p>'
     '<table><tbody><tr><th>Revenu fiscal de référence</th><td class="num">64 180 €</td></tr><tr><th>Impôt sur le revenu</th><td class="num">7 412 €</td></tr><tr><th>Prélèvements déjà versés</th><td class="num">7 412 €</td></tr><tr><th>Reste à payer</th><td class="num">0 €</td></tr></tbody></table>'
     '<div class="pied">Pièce reçue le 03/09/2027, déposée comme pièce par Inès B. dans le dossier du foyer. PILIQI ne lit, ne calcule ni ne contrôle rien de ce document.</div></article>')
    fen=fen_lecture(ICO_DOC,'Avis d’impôt sur le revenu 2026','Foyer fiscal de J. Masson · déposé par Inès B.',pap)
    s=nouvelle('images-module-18/N18.7-foyer-fiscal-pieces.html','Pièce du foyer fiscal · aperçu')
    s=papier(s); s=empile(s,fen)
    l=ligne('Foyer fiscal d\'un dirigeant')
    s=fin(s,[nouveau('Aperçu d’une pièce du foyer fiscal','la fenêtre de lecture qui s’ouvre depuis « Ouvrir » de « Pièces » du foyer fiscal de J. Masson : l’avis d’impôt sur le revenu 2026 reçu le 03/09/2027, en PDF (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · le dossier du foyer ne tient que des pièces, des notes et des échéances : la pièce se range et se lit, PILIQI n’y calcule ni l’impôt sur le revenu ni l’impôt sur la fortune immobilière (%s l. %d).'%(MD,ligne('Il ne tient que des pièces')),
      '<b>Ajout</b> · chaque consultation du dossier du foyer est inscrite au journal d’audit du cabinet ; il se lit par les membres de son équipe et par le propriétaire du cabinet (%s l. %d).'%(MD,l)])
    ecrire(DOS,NOM,s); liens(NOM,('Fermer','depart')); return NOM

# ---------- E103 : aperçu d'une pièce de paie déposée (journal de paie)
def e103():
    NOM='N18.1-apercu-piece-paie-deposee-bulletins-journal-paie'
    L=[('J. Morel','Président (assimilé salarié)','6 000,00','1 290,00','478,33','4 231,67'),
       ('L. Garnier','Chef d’atelier · CDI','3 650,00','803,00','150,50','2 696,50'),
       ('T. Bernard','Menuisier · CDI','2 900,00','638,00','56,27','2 205,73'),
       ('K. Diallo','Menuisier · CDI','2 430,00','534,60','0,00','1 895,40'),
       ('M. Petit','Menuisière poseuse · CDI','2 900,00','638,00','75,03','2 186,97'),
       ('N. Faure','Poseur · CDI','2 750,00','605,00','42,24','2 102,76'),
       ('C. Roux','Assistante · CDI 80 %','2 340,00','514,80','0,00','1 825,20')]
    rows=''.join('<tr><td data-l="Salarié"><b>%s</b><br><small>%s</small></td><td class="num" data-l="Brut">%s €</td><td class="num" data-l="Cotisations salariales">%s €</td><td class="num" data-l="Prélèvement à la source">%s €</td><td class="num" data-l="Net versé">%s €</td></tr>'%x for x in L)
    pap=('<article class="w20-papier" aria-label="Journal de paie de novembre 2027">'
     '<div class="ent"><div><b>SAS Atelier Morel</b>Employeur · SIREN 001 122 332</div><div style="text-align:right"><b>Novembre 2027</b>Journal de paie</div></div>'
     '<h2>Journal de paie de novembre 2027</h2><p><small>Fichier déposé : journal-de-paie-2027-11.pdf · 7 salariés</small></p>'
     '<table class="resp"><thead><tr><th>Salarié</th><th class="num">Brut</th><th class="num">Cotisations salariales</th><th class="num">Prélèvement à la source</th><th class="num">Net versé</th></tr></thead><tbody>'+rows+'</tbody>'
     '<tfoot><tr><td data-l="Total">Total</td><td class="num" data-l="Brut">22 970,00 €</td><td class="num" data-l="Cotisations salariales">5 023,40 €</td><td class="num" data-l="Prélèvement à la source">802,37 €</td><td class="num" data-l="Net versé">17 144,23 €</td></tr></tfoot></table>'
     '<div class="tot"><span>Cotisations patronales du mois</span><span>7 637,00 €</span></div>'
     '<div class="pied">Pièces déposées le 26/11/2027 par Sarah V., gestionnaire de paie du cabinet. Le journal de paie se fait dans le logiciel du cabinet : PILIQI ne calcule aucun bulletin.</div></article>'
     '<p class="muted small">L’ouverture de cette pièce s’inscrit au journal d’audit de la société.</p>')
    fen=fen_lecture(ICO_DOC,'Journal de paie de novembre 2027','Paie · déposé le 26/11/2027 par Sarah V., Cabinet Exemple',pap)
    s=nouvelle('images-module-1d/images-module-18-E18.1-paie-pieces-deposees-et-dsn-a-deposer.html','Pièce de paie déposée · aperçu')
    s=papier(s); s=empile(s,fen)
    l=ligne('Pour chaque mois et chaque établissement employeur')
    s=fin(s,[nouveau('Aperçu d’une pièce de paie déposée','la fenêtre de lecture qui s’ouvre depuis « Ouvrir » de « Pièces de paie de novembre », vue par J. Morel : ici le journal de paie de novembre 2027, d’où sont repris les montants de chaque salarié (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · le journal de paie : nom, poste, brut, cotisations salariales, prélèvement à la source et net de chaque salarié, et les totaux du dépôt (brut 22 970,00 €, cotisations salariales 5 023,40 €, prélèvement à la source 802,37 €, net 17 144,23 €), gardés avec lui et jamais recalculés (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · chaque ouverture d’un bulletin ou des montants d’un salarié s’inscrit au journal d’audit de la société (%s l. %d).'%(MD,ligne('chaque ouverture d\'un bulletin')),
      '<b>Ajout</b> · aucun numéro de sécurité sociale n’est lu ni affiché (%s l. %d).'%(MD,ligne('ne lit, n\'extrait, n\'affiche'))])
    ecrire(DOS,NOM,s); liens(NOM,('Fermer','depart')); return NOM
if __name__=='__main__':
    for f in (e032,e078,e103): print(f())
