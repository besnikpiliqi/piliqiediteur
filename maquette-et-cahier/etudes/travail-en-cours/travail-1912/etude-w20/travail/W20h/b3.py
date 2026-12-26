import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20h')
from lib import *
DOS='images-module-18'
MD='missions-du-cabinet.md'
def R(motif,n=0,f=MD): return '%s l. %d'%(f,lg(f,motif,n))
def retire_et_liens(*a): pass
CTX_DEP={}

# ------------------------------------------------------------ E307
def e307():
    NOM='N18.2-fenetre-noter-formalite-cote-societe'
    DEP='images-module-1d/images-module-18-E18.2-juridique-decision-deposee-et-formalites.html'
    corps=('<p class="note17">Les formalités se font sur le guichet unique, hors de PILIQI.</p>'
      +champ('Formalité','Bénéficiaires effectifs',ident='fo')+champ('Date du dépôt','03/12/2027',ident='df')
      +champ('Récépissé (PDF)','recepisse-beneficiaires-effectifs-2027.pdf','Le récépissé du guichet unique, joint à la note.',ident='fr'))
    fen=fen_form('Noter une formalité','SAS Atelier Morel · guichet unique',corps,'Annuler','Noter la formalité')
    l=lg(MD,'Les formalités (dépôt des comptes')
    bande_=[nouveau('Noter une formalité','la fenêtre qui s’ouvre depuis « Noter une formalité » de « Formalités » de « Juridique » de « Mon cabinet », vue par J. Morel, propriétaire : la formalité, la date de son dépôt et son récépissé (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · « Les formalités se font sur le guichet unique, hors de PILIQI. » : la formalité se note avec son récépissé (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · le propriétaire de la société note les formalités ; PILIQI n’en fait aucune (%s l. %d).'%(MD,lg(MD,'Sur la société se tiennent ses associés'))]
    s=nouvelle(DEP,'Noter une formalité · Juridique'); s=empile(s,fen); s=fin(s,bande_)
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Noter la formalité','18:'+NOM+'-apres'))
    # après
    s=nouvelle(DEP,'Formalité notée · Juridique')
    s=une(s,'<td data-l="Date">à noter avec son récépissé</td><td data-l="Récépissé"></td>','<td data-l="Date">03/12/2027</td><td data-l="Récépissé"><button class="b q s" type="button">Ouvrir</button></td>')
    s=add_flash(s,flash('Formalité notée','Bénéficiaires effectifs · déposée le 03/12/2027, récépissé joint.'))
    s=fin(s,[nouveau('Formalité notée','« Formalités » de « Juridique » après « Noter la formalité » : la ligne « Bénéficiaires effectifs » porte sa date et son récépissé (%s l. %d).'%(MD,l))])
    ecrire(DOS,NOM+'-apres',s)
    liens(NOM+'-apres',('Ouvrir','18:N18.3-apercu-document-juridique-depose-recepisse-depot'))
    return NOM

# ------------------------------------------------------------ E321 + E322
def e321():
    NOM='N18.7-fenetre-noter-echeance-foyer-fiscal'
    DEP='images-module-18/N18.7-foyer-fiscal-echeances-et-notes.html'
    sel=('<div class="champ"><label class="champ__libelle" for="et">État</label><select class="champ__saisie" id="et"><option>Faite</option><option selected>Sans objet</option></select><p class="champ__aide">Faite avec sa pièce, ou « sans objet » avec un motif : jamais préparée ni transmise par PILIQI.</p></div>')
    corps=(champ('Échéance','Impôt sur la fortune immobilière 2028',ident='ec')+sel+champ('Motif (échéance sans objet)','Foyer non concerné, confirmé par J. Masson le 03/12/2027',ident='mo')
      +champ('Pièce (PDF, échéance faite)','','',ident='pi'))
    fen=fen_form('Noter une échéance','Foyer fiscal de J. Masson',corps,'Annuler','Noter l’échéance')
    l=lg(MD,'Il ne tient que des pièces')
    s=nouvelle(DEP,'Noter une échéance · foyer fiscal'); s=empile(s,fen)
    s=fin(s,[nouveau('Noter une échéance du foyer fiscal','la fenêtre qui s’ouvre depuis « Noter une échéance » de « Échéances » du foyer fiscal de J. Masson : l’échéance, son état et, selon l’état, sa pièce ou son motif (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · une échéance se note faite avec sa pièce, ou « sans objet » avec un motif : PILIQI ne prépare ni ne transmet aucune déclaration (%s l. %d).'%(MD,lg(MD,'Les déclarations complémentaires')),
      '<b>Ajout</b> · le foyer ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière) ; aucun calcul d’impôt (%s l. %d).'%(MD,l)])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('État','affichage'),('Noter l’échéance','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Échéance notée · foyer fiscal')
    s=une(s,'seulement si le foyer est concerné : à confirmer avec le dirigeant','sans objet · motif : foyer non concerné, confirmé par J. Masson le 03/12/2027')
    s=une(s,'Sans objet à ce jour','Sans objet')
    s=add_flash(s,flash('Échéance notée','Impôt sur la fortune immobilière 2028 · sans objet, motif enregistré.'))
    s=fin(s,[nouveau('Échéance du foyer fiscal notée','« Échéances » du foyer fiscal après « Noter l’échéance » : l’impôt sur la fortune immobilière 2028 est « sans objet », avec son motif (%s l. %d).'%(MD,lg(MD,'Les déclarations complémentaires')))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM
def notes(NOM,DEP,titre_page,titre_notes,lis_avant,lis_apres,aide,boutons_old,regle_txt,regle_l,qui,msg_apres,nom_notes):
    s=nouvelle(DEP,titre_page)
    ancien=('<div class="msg18">'+lis_avant+'<small>'+aide+'</small></div>')
    assert s.count(ancien)==1,(NOM,s.count(ancien))
    edit=('<div class="champ"><label class="champ__libelle" for="nt">'+nom_notes+'</label><textarea class="champ__saisie" id="nt" rows="5">'+lis_avant.replace('<br>','\n')+'</textarea><p class="champ__aide">'+aide+'</p></div>')
    s=s.replace(ancien,edit)
    b='<div class="barre17"><a class="bouton bouton--secondaire" href="#">'
    k=s.find('Modifier les notes'); a=s.rfind('<div class="barre17">',0,k); e=s.find('</div>',k)+6
    s=s[:a]+'<div class="barre17"><a class="bouton bouton--principal" href="#">'+svg(ICO_OK,18)+'Enregistrer les notes</a><a class="bouton bouton--secondaire" href="#">Annuler</a></div>'+s[e:]
    s=fin(s,[nouveau('Notes en cours de modification',regle_txt),
       '<b>Ajout</b> · %s'%qui])
    ecrire(DOS,NOM,s)
    liens(NOM,('Enregistrer les notes','18:'+NOM+'-apres'),('Annuler','depart'),(nom_notes,'affichage'))
    # après
    s=nouvelle(DEP,titre_page.replace('modification','enregistrées'))
    s=une(s,ancien,'<div class="msg18">'+lis_apres+'<small>'+aide+'</small></div>')
    s=add_flash(s,flash('Notes enregistrées',msg_apres))
    s=fin(s,[nouveau('Notes enregistrées',regle_txt.split(' : ')[0].replace('la page où les notes se modifient','la page après « Enregistrer les notes »')+' : les notes enregistrées remplacent les précédentes (%s l. %d).'%(MD,regle_l))])
    ecrire(DOS,NOM+'-apres',s)
def e322():
    NOM='N18.7-notes-foyer-fiscal-cours-modification'
    l=lg(MD,'Il ne tient que des pièces')
    notes(NOM,'images-module-18/N18.7-foyer-fiscal-echeances-et-notes.html','Notes du foyer fiscal · en cours de modification','Notes',
      '• Voir avec J. Masson avant avril 2028 si une distribution est envisagée sur l’exercice 2027.<br>• Les revenus du ménage ne se saisissent pas dans PILIQI.',
      '• Voir avec J. Masson avant avril 2028 si une distribution est envisagée sur l’exercice 2027.<br>• Les revenus du ménage ne se saisissent pas dans PILIQI.<br>• Demander l’IFU 2027 à Troc Multimédia en janvier 2028.',
      'Notes internes du cabinet : le client ne les lit jamais.','',
      'la page « Échéances et notes » du foyer fiscal de J. Masson quand « Modifier les notes » est ouvert : le texte des notes devient modifiable, avec « Enregistrer les notes » et « Annuler » (%s l. %d)'%(MD,l),l,
      'les notes du foyer fiscal sont une donnée du cabinet : le client ne les lit jamais, et le dossier se lit par son équipe et par le propriétaire du cabinet, chaque consultation inscrite au journal d’audit (%s l. %d).'%(MD,l),
      'Foyer fiscal de J. Masson · les notes internes du cabinet sont à jour.','Notes')
def e085():
    NOM='N18.1-notes-conseil-cours-modification'
    l=lg(MD,'Conseil, missions particulières')
    notes(NOM,'images-module-18/R18.1-conseil-et-is-estimation-preparee.html','Notes de conseil · en cours de modification','Notes de conseil',
      '• Constituer une réserve de trésorerie pour le solde du 15/05/2028.<br>• Comparer rémunération et dividendes une fois le résultat connu.<br>• Suivre le chantier en cours.',
      '• Constituer une réserve de trésorerie pour le solde du 15/05/2028.<br>• Comparer rémunération et dividendes une fois le résultat connu.<br>• Suivre le chantier en cours.<br>• Prévoir un point avec J. Morel en janvier 2028 sur le solde de l’impôt.',
      'Un texte du cabinet, remis en PDF avec l’estimation. Il n’est offert que parce que la lettre de mission prévoit le conseil.','',
      'la page « Conseil et IS » du dossier 0427 quand « Modifier les notes » est ouvert : le texte des notes de conseil devient modifiable, avec « Enregistrer les notes » et « Annuler » (%s l. %d)'%(MD,l),l,
      'les notes de conseil sont un texte du cabinet, remis en PDF avec l’estimation de l’impôt sur les sociétés ; « Conseil et IS » n’est offert que parce que la lettre de mission prévoit le conseil (%s l. %d).'%(MD,l),
      'Notes de conseil enregistrées : elles partiront en PDF avec l’estimation.','Notes de conseil')
if __name__=='__main__':
    for f in (e307,e321,e322,e085): print(f())
