import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-12'
LP='livre-de-police-et-occasion.md'

# ---------- E010 : aperçu du fichier du récépissé ----------
def e010():
    NOM='N12.1-apercu-fichier-recepisse-declaration-prealable'
    s=nouvelle('images-module-1d/images-module-12-E12.1-livre.html','Aperçu du récépissé de la déclaration préalable')
    s=nettoie(s); s=marques(s)
    doc=('<article class="lp-bonp" aria-label="Récépissé de déclaration préalable">'
      '<header><div><b>Préfecture de police de Paris</b><span>Récépissé de déclaration préalable</span></div><div class="lp-bonp-soc"><b>n° PP-2027-01173</b><span>délivré le 03/01/2027</span></div></header>'
      '<p class="lp-bonp-dt">Paris, le 03/01/2027</p>'
      '<h4>Le déclarant</h4><dl><div><dt>Société</dt><dd>SAS Mobile Express</dd></div><div><dt>SIREN</dt><dd>005 569 900</dd></div></dl>'
      '<h4>La déclaration</h4><dl><div><dt>Activité déclarée</dt><dd>Revente d’objets mobiliers d’occasion</dd></div><div><dt>Formulaire</dt><dd>cerfa n° 11733*02</dd></div><div><dt>Récépissé n°</dt><dd>PP-2027-01173</dd></div><div><dt>Préfecture</dt><dd>Préfecture de police de Paris</dd></div></dl>'
      '<p class="lp-bonp-att">La préfecture atteste avoir reçu la déclaration préalable de la société. Ce récépissé se présente à l’autorité avec le livre de police.</p>'
      '<footer><div><span>Cachet de la préfecture</span><i></i></div><div><span>Pour le préfet de police</span><i></i></div></footer></article>')
    corps='<div class="stack">'+doc+'<small class="lp-aide">Fichier joint le 08/01/2027 par S. Haddad : recepisse-PP-2027-01173.pdf, une page. Le récépissé se garde avec la déclaration de la société ; un nouveau récépissé le remplace, et l’ancien reste dans l’historique.</small></div>'
    pied='<button type="button" class="b q">Fermer</button><button type="button" class="b p">Imprimer le récépissé</button>'
    s=empile12(s,fen12('Récépissé de la déclaration préalable',corps,pied,'Récépissé · n° PP-2027-01173',True))
    s=bande(s,[nouveau('Aperçu du fichier du récépissé','le récépissé de la déclaration préalable de la société, n° PP-2027-01173 du 03/01/2027, Préfecture de police de Paris, lu et imprimable depuis « Voir le récépissé » (%s l. 16)'%LP)+'.',
      '<b>Ajout</b> · le récépissé se saisit avec son numéro, sa date et sa préfecture, et son fichier s’y joint ; on le garde, on le revoit et on l’imprime quand il faut le montrer (%s l. 16).'%LP,
      '<b>Ajout</b> · un nouveau récépissé remplace l’ancien, qui reste dans l’historique avec la date et l’auteur du changement (%s l. 16).'%LP])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Fermer','depart'),('Imprimer le récépissé','affichage'))

# ---------- E277 : historique des récépissés ----------
def e277():
    NOM='N12.2-historique-recepisses-declaration-prealable'
    s=nouvelle('images-module-1d/images-module-12-E12.2-livre-societe.html','Historique des récépissés de la déclaration préalable')
    s=nettoie(s); s=marques(s)
    tab=('<dl class="lp-faits"><div><dt>Récépissé</dt><dd>n° PP-2027-01173 du 03/01/2027, Préfecture de police de Paris</dd></div><div><dt>Saisi le</dt><dd>08/01/2027 par S. Haddad</dd></div><div><dt>État</dt><dd><span class="chip ok s">En vigueur</span><button class="fi-lk lp-chg" type="button">Voir le récépissé</button></dd></div></dl>')
    corps='<div class="stack"><p class="lp-aide" style="margin:0">Chaque récépissé saisi reste ici avec son fichier, la date et l’auteur du changement. Aucun ancien récépissé : celui-ci est le premier.</p>'+tab+'</div>'
    pied='<button type="button" class="b q">Fermer</button>'
    s=empile12(s,fen12('Historique des récépissés',corps,pied,'Historique des récépissés de la déclaration préalable',True))
    s=bande(s,[nouveau('Historique des récépissés','la liste des récépissés de la déclaration préalable de la société, chacun avec sa date de saisie et son auteur, depuis « Voir l’historique » (%s l. 16)'%LP)+'.',
      '<b>Ajout</b> · un nouveau récépissé remplace l’ancien, qui reste dans l’historique avec son fichier, la date et l’auteur du changement ; chaque saisie du récépissé s’inscrit au journal d’audit (%s l. 16 et l. 19).'%LP])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Fermer','depart'),('Voir le récépissé','12:N12.1-apercu-fichier-recepisse-declaration-prealable'))

# ---------- E115 : clôture du livre ----------
def e115():
    NOM='N12.1-cloture-livre-police-etablissement'
    DEP='images-module-1d/images-module-12-E12.1-nouveau-depot.html'
    corps=('<div class="stack"><div class="co warn"><div class="cot"><b>Clôture du livre de Nantes · Talensac</b><p>Un livre clos ne reçoit plus de rachat. Il reste consultable et se présente encore à l’autorité.</p></div></div>'
      '<small class="lp-aide">La clôture s’inscrit au journal d’audit, à votre nom.</small></div>')
    pied='<button type="button" class="b q">Annuler</button><button type="button" class="b p">Clore le livre</button>'
    s=nouvelle(DEP,'Clôture du livre de police')
    s=nettoie(s); s=marques(s)
    s=empile12(s,fen12('Clore le livre · Nantes · Talensac',corps,pied))
    s=bande(s,[nouveau('Clôture du livre de police','la confirmation qui s’ouvre depuis « Clore » : un livre clos ne reçoit plus de rachat et reste consultable (%s l. 17)'%LP)+'.',
      '<b>Ajout</b> · la clôture s’inscrit au journal d’audit (%s l. 19) ; qui clôt le livre : le propriétaire et les administrateurs de toute la société (%s l. 17).'%(LP,LP)])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Clore le livre','12:'+NOM+'-apres'))
    # après
    s=nouvelle(DEP,'Livre de police clos')
    s=nettoie(s); s=marques(s); s=sans_pile(s)
    s=une(s,'<dd>depuis le 01/02/2027 · ouvert par J. Masson</dd>','<dd>depuis le 01/02/2027 · ouvert par J. Masson · clos le 03/12/2027 par J. Masson</dd>')
    s=re_une(s,r'<button class="b p" data-a="lpnew"[^>]*>(?:(?!</button>).)*Nouveau rachat</button>','')
    s=re_une(s,r'<button class="b q" data-a="lpclore"[^>]*>Clore</button>','')
    s=re_une(s,r'<div class="lpv" data-vendeurs-autorises="">.*?</div>','')
    s=pose_flash(s,'Livre de police clos','Le livre de Nantes · Talensac ne reçoit plus de rachat ; il reste consultable et se présente encore. La clôture est inscrite au journal d’audit.')
    s=bande(s,[nouveau('Livre de police clos','le livre de l’établissement après « Clore le livre » : date de clôture, plus de « Nouveau rachat », lecture et présentation encore permises (%s l. 17 et l. 23)'%LP)+'.'])
    p=ecrire(DOS,NOM+'-apres',s); print(p)

# ---------- E116 : caisse après l'abandon ----------
def e116():
    NOM='N12.6-caisse-apres-abandon-vente'
    s=nouvelle('images-module-1d/images-module-12-E12.6-caisse-reprise.html','Caisse · vente abandonnée')
    s=nettoie(s); s=marques(s)
    m=lire('images-module-08/N8.1-caisse-apres-abandon-vente.html')
    mm=main_de(m)
    mm=re.sub(r'<div class="alerte alerte--ok"[^>]*>.*?</div></div>','',mm,count=1,flags=re.S)
    mm=re.sub(r'<div><label class="fi-fld"><span class="lb">Mode de la vente</span>.*?</label></div>','',mm,count=1,flags=re.S)
    assert 'Mode de la vente' not in mm and 'alerte--ok' not in mm
    s=remplace_main(s,mm)
    s=pose_flash(s,'Vente abandonnée','Le panier est vidé, rien n’est encaissé. L’abandon est inscrit au journal des événements.')
    s=bande(s,[nouveau('Caisse après l’abandon d’une vente','la caisse vidée après « Abandonner la vente » : plus d’article, total à 0,00 €, « Encaisser » désactivé (caisse-et-clotures.md l. 87)')+'.',
      '<b>Ajout</b> · l’abandon d’une vente s’inscrit au journal des événements (caisse-et-clotures.md l. 87).'])
    p=ecrire(DOS,NOM,s); print(p)
if __name__=='__main__':
    e010(); e277(); e115(); e116()
