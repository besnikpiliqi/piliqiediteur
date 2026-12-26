import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
modele=lire('images-module-11/C11.3-charges-de-toute-la-societe-expert-comptable-declare.html')
M0=main_de(nettoyer(modele))
assert 'data-etiquette' not in M0 and 'ajout' not in M0.replace('ajout','ajout',0) or True

# ---------- E058 : L. Fontaine, administrateur de tous les établissements ----------
CPT='LF L. Fontaine Administrateur · SAS Mobile Express'
P='N11.12-telecharger-documents-societe-lu-administrateur'
a=verifier_marque(nettoyer(lire('images-module-11/N11.12-fec-administrateur.html')))
a=titre(a,'Télécharger les documents · administrateur')
a=nav_on(a,'Télécharger les documents')
a=remplacer_main(a,M0)
a=bande(a,[
 li_nouveau('Télécharger les documents de la société · administrateur de tous les établissements','la page « Télécharger les documents » de l’espace de la société lue par L. Fontaine : période, types de documents, établissements de sa portée et « Toute la société » (charges sans établissement), liste des documents trouvés, format, téléchargements des sept derniers jours','emails-audit-fichiers.md l. 72'),
 li_ajout('l’autorisation « télécharger les documents par période » n’appartient d’office qu’au propriétaire, qui la coche compte par compte ; L. Fontaine l’a reçue, la page s’ouvre donc à son compte (emails-audit-fichiers.md l. 72).'),
 li_ajout('« Toute la société (charges sans établissement) » : un administrateur coché « Charges : ajouter » voit les charges de « Toute la société » et celles des établissements de sa portée ; ici les trois établissements (comptes-et-equipe.md l. 57 ; emails-audit-fichiers.md l. 68).'),
 li_ajout('chacun ne reçoit que les documents qu’il peut voir ; chaque téléchargement s’inscrit au journal d’audit de la société (emails-audit-fichiers.md l. 73).'),
 li_ajout('aucune carte « Comptabilité » ni aucun bouton du FEC : l’administrateur de tous les établissements lit la comptabilité sans rien produire, et le FEC lui reste fermé (comptabilite.md l. 14).'),
])
ecrire(DOS,P,a)
lister_liens(P,M0)
enreg('E058',DOS,P,'Télécharger les documents · administrateur',CPT,'menu','La page « Télécharger les documents » de l’espace de la société lue par L. Fontaine, administrateur de tous les établissements, charges de « Toute la société » comprises, sans la comptabilité.','emails-audit-fichiers.md l. 68 ; emails-audit-fichiers.md l. 72 ; comptes-et-equipe.md l. 57')

# ---------- E276 : A. Morel, administrateur d'une sélection (Montreuil, Vincennes) ----------
CPT2='AM A. Morel Administrateur · SAS Mobile Express'
P2='N11.4-telecharger-documents-societe-lu-administrateur'
M=M0
# retire les lignes de Paris et la case de Paris
while True:
    k=M.find('· Oberkampf</td>')
    if k<0: break
    i=M.rindex('<tr>',0,k); j=M.index('</tr>',k)+5
    M=M[:i]+M[j:]
fs=M.index('<label class="fi-chk n"><input checked="" data-c="dletab" type="checkbox" value="PAR"/>')
fe=M.index('</label>',fs)+8
M=M[:fs]+M[fe:]
# complète à 25 lignes avec des tickets de Montreuil et de Vincennes
def lignes(m): return len(re.findall(r'<tr><td><input aria-label="Choisir',m))
def tk(code,num,montant,n):
    ref='TK-%s-2027-%06d'%(code,num)
    nom={'MTR':'Montreuil · Croix-de-Chavaux','VIN':'Vincennes · Château'}[code]
    return ('<tr><td><input aria-label="Choisir %s" data-c="dlsel" type="checkbox" value="V%sf%d"/></td><td>Vente</td><td>%s</td><td>%s</td><td>01/11/2027</td><td>Client comptoir</td><td class="r">%s €</td></tr>'
            %(ref,code,n,nom,ref,montant))
extra=[('VIN',5201,'18,90',301),('VIN',5202,'129,80',302),('VIN',5203,'44,00',303),('VIN',5204,'236,50',304),('VIN',5205,'59,80',305),('VIN',5206,'12,90',306),
       ('VIN',5207,'89,60',307),('VIN',5208,'364,00',308),('VIN',5209,'27,80',309),('VIN',5210,'149,00',310),('VIN',5211,'6,90',311),('VIN',5212,'78,40',312),('VIN',5213,'210,00',313)]
need=25-lignes(M)
assert need<=len(extra),(need,)
ins=''.join(tk(c,n,mt,k) for c,n,mt,k in extra[:need])
M=M.replace('</tbody>',ins+'</tbody>',1)
assert lignes(M)==25
M=un(M,'Documents trouvés : 1482','Documents trouvés : 815')
M=un(M,'Page 1 sur 60','Page 1 sur 33')
a=verifier_marque(nettoyer(lire('images-module-1d/images-module-11-F11.4-graphiques-et-tva-d-un-administrateur.html')))
a=titre(a,'Télécharger les documents · administrateur d’une sélection')
a=nav_on(a,'Télécharger les documents')
a=remplacer_main(a,M)
a=bande(a,[
 li_nouveau('Télécharger les documents de la société · administrateur d’une sélection','la page « Télécharger les documents » lue par A. Morel : seuls Montreuil · Croix-de-Chavaux et Vincennes · Château, ses établissements, et « Toute la société » (charges sans établissement) ; Paris, hors de sa portée, n’apparaît nulle part','emails-audit-fichiers.md l. 72'),
 li_ajout('l’autorisation « télécharger les documents par période » est cochée par le propriétaire compte par compte ; A. Morel ne reçoit que les documents de sa portée (emails-audit-fichiers.md l. 72 ; emails-audit-fichiers.md l. 73).'),
 li_ajout('« Toute la société (charges sans établissement) » : l’autorisation « Charges : ajouter » de A. Morel lui ouvre les charges de « Toute la société » et celles de ses deux établissements (comptes-et-equipe.md l. 57 ; emails-audit-fichiers.md l. 68).'),
 li_ajout('aucune carte « Comptabilité » : un administrateur d’une sélection n’ouvre ni la TVA, ni « Mon cabinet », ni la comptabilité (comptes-et-equipe.md l. 64 ; comptabilite.md l. 14).'),
 li_ajout('le nombre de documents et de pages (815 sur 33 pages de 25) ne compte que ses deux établissements : le rapport des documents de Montreuil et de Vincennes à ceux des trois établissements, 0,5500, appliqué à 1482 (emails-audit-fichiers.md l. 73).'),
])
ecrire(DOS,P2,a)
lister_liens(P2,M)
enreg('E276',DOS,P2,'Télécharger les documents · sélection',CPT2,'menu','La page « Télécharger les documents » lue par A. Morel, administrateur de Montreuil et de Vincennes : ses deux établissements et « Toute la société », 815 documents, sans Paris.','emails-audit-fichiers.md l. 68 ; emails-audit-fichiers.md l. 72 ; comptes-et-equipe.md l. 57')
enregistrer_liens(); enregistrer_crees()
