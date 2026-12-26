import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g6 import *
# ------------------------------------------------ états de la feuille (pages hors lot)
mk13('N17.13-feuille-maitresse-d-un-cycle-prete','W22-13','Feuille maîtresse · prête à viser','menu','Tout est justifié, les diligences sont faites, la conclusion est écrite : « Viser au niveau 1 » est offert à Inès B.','prete',qui='ines',extra=[ajt('« Viser au niveau 1 », offert au collaborateur comptable une fois toute ligne justifiée, chaque contrôle expliqué, chaque diligence faite ou sans objet et la conclusion écrite',M+' l. 49')])
mk13('N17.13-feuille-maitresse-d-un-cycle-visee-niveau-1','W22-13','Feuille maîtresse · visée niveau 1','menu','Version du 03/12/2027 visée au niveau 1 par Inès B. ; « Viser au niveau 2 » est offert à Paul R.','visee1',extra=[ajt('« Viser au niveau 2 », offert au chef de mission après le niveau 1 ; la feuille montre la version figée, en lecture',M+' l. 49 et l. 51')])
mk13('N17.13-feuille-maitresse-d-un-cycle-visee-niveau-2','W22-13','Feuille maîtresse · visée niveau 2','menu','Version du 03/12/2027, visée par Inès B. (niveau 1) et Paul R. (niveau 2), en lecture avec « Rouvrir ».','visee2',extra=[ajt('« Rouvrir », offert au chef de mission et au signataire sur une feuille visée, avec un motif écrit',M+' l. 53')])
mk13('N17.13-feuille-maitresse-d-un-cycle-a-revoir','W22-13','Feuille maîtresse · à revoir','menu','« À revoir : les soldes ont changé depuis le visa du 03/12/2027 », les visas gardés à l’historique sans plus compter.','revoir',extra=[ajt('une feuille visée dont un solde lu diffère de sa dernière version est « À revoir » : ses visas restent à son historique sans plus compter et elle se vise de nouveau depuis le niveau 1',M+' l. 52')])
mk13('N17.13-feuille-maitresse-d-un-cycle-sans-objet','W22-13','Feuille maîtresse · sans objet','menu','Cycle « Stocks et en-cours » : « Aucun compte de ce cycle n’a de solde : cette feuille ne se vise pas. »','sansobjet',cycle='Stocks et en-cours',code='3, 71',extra=[ajt('une feuille sans aucune ligne est « Sans objet » et ne se vise pas',M+' l. 47')],regles=M+' l. 47')
mk13('N17.13-feuille-maitresse-d-un-cycle-exercice-clos','W22-13','Feuille maîtresse · exercice clos','menu','Exercice 2026 clos : la feuille se lit, sans aucun geste, avec le visa de niveau 3.','clos',extra=[ajt('un exercice clos garde sa révision en lecture seule',M+' l. 53')],regles=M+' l. 53')
mk13('N17.13-feuille-maitresse-d-un-cycle-refus-role','W22-13','Feuille maîtresse · demande refusée','menu','Refus : « Votre rôle dans ce dossier ne permet pas de viser. »','refus',qui='sarah',extra=[ajt('une demande de visa d’un rôle qui ne vise pas est refusée par le serveur',EQ+' l. 59')],regles=M+' l. 49 et '+EQ+' l. 59')
# ------------------------------------------------ fenêtre 14 : justifier une ligne
def fen14(etat):
    val=''; err=False; renvoi=False; haut=''
    if etat in('remplie','refus'):
        renvoi=True
    if etat=='remplie': val='Solde conforme au relevé de novembre ; rapprochement arrêté au 30/11/2027, écart nul.'
    if etat=='refus': haut=alerte('danger','Écrivez la justification : un renvoi seul ne suffit pas.'); err=True
    t=texte('Justification','j-txt',val,'Texte interne du cabinet, 2 000 caractères au plus · %d / 2 000'%len(val),rows=4)
    if err: t=t.replace('class="champ__saisie m22-texte"','class="champ__saisie champ__saisie--erreur m22-texte"')
    corps=(haut
     +'<div class="m22-fiche"><div class="dd16"><span>Compte</span><b>512000 Banque Exemple · compte courant</b></div><div class="dd16"><span>Solde 2027 · Solde 2026</span><b>142 318,40 € · 96 870,15 €</b></div><div class="dd16"><span>Variation</span><b>+45 448,25 € (+46,9 %)</b></div></div>'
     +t
     +'<div class="champ"><label class="champ__libelle" for="j-pj">Pièces jointes (facultatif)</label><input class="champ__saisie" type="file" id="j-pj" name="j-pj" multiple><p class="champ__aide">Chaque fichier est contrôlé comme tout fichier reçu avant d’être joint.</p></div>'
     +'<div class="m22-pile"><span class="champ__libelle">Renvois (facultatifs)</span>'
     +case('j-r1','État de rapprochement arrêté','coché' if renvoi else '', '') .replace(' checked','') if False else '')
    return corps
def corps14(etat):
    val=''; err=False; renvoi=etat in('remplie','refus'); haut=''
    if etat=='remplie': val='Solde conforme au relevé de novembre ; rapprochement arrêté au 30/11/2027, écart nul.'
    if etat=='refus': haut=alerte('danger','Écrivez la justification : un renvoi seul ne suffit pas.'); err=True
    t=texte('Justification','j-txt',val,'Texte interne du cabinet, 2 000 caractères au plus · %d / 2 000'%len(val),rows=4)
    if err: t=t.replace('class="champ__saisie m22-texte"','class="champ__saisie champ__saisie--erreur m22-texte"')
    return (haut
     +'<div class="m22-fiche"><div class="dd16"><span>Compte</span><b>512000 Banque Exemple · compte courant</b></div><div class="dd16"><span>Solde 2027 · Solde 2026</span><b>142 318,40 € · 96 870,15 €</b></div><div class="dd16"><span>Variation</span><b>+45 448,25 € (+46,9 %)</b></div></div>'
     +t
     +'<div class="champ"><label class="champ__libelle" for="j-pj">Pièces jointes (facultatif)</label><input class="champ__saisie" type="file" id="j-pj" name="j-pj" multiple><p class="champ__aide">Chaque fichier est contrôlé comme tout fichier reçu avant d’être joint.</p></div>'
     +'<div class="m22-pile"><span class="champ__libelle">Renvois (facultatifs)</span>'
     +case('j-r1','État de rapprochement arrêté · État au 30/11/2027, écart 0,00 €',renvoi)
     +case('j-r2','Balance âgée du 03/12/2027',False)
     +case('j-r3','Contrôle · Opérations bancaires à affecter',False)+'</div>')
def mk14(nom,etat,tg,quoi,qui='paul'):
    fond=feuille('cours',qui)
    s=dossier(qui,'Contrôles',fond)
    f=fen('Justifier la ligne 512000','Feuille Trésorerie · exercice 2027',corps14(etat),pied('Enregistrer la justification'),grande=True)
    cp={'paul':PAUL,'ines':INES}[qui]
    mkd(D17,nom,'W22-14',tg,'fenêtre',quoi,M+' l. 44 et l. 46',s,[nouv(tg,quoi,M+' l. 44 et l. 46'),
      ajt('la fenêtre dit le compte, ses deux soldes et sa variation ; la justification (2 000 caractères au plus, avec son compteur), les pièces jointes, contrôlées comme tout fichier reçu, et les renvois (un état de rapprochement arrêté, la balance âgée ou un contrôle) ; un renvoi seul ne suffit pas',M+' l. 44'),
      ajt('« Enregistrer la justification » écrit avec son jeton et à l’historique du dossier ; elle se fait par le collaborateur comptable, le chef de mission et le signataire',M+' l. 46'),
      donnees('le compte, ses soldes et les textes de justification sont inventés')],cp,css=CSSF,hautes=True,fenetre=f)
mk14('N17.13-fenetre-justifier-une-ligne','vide','Justifier une ligne · vide','Fenêtre « Justifier la ligne 512000 » ouverte par « Justifier » : le compte, ses deux soldes, la justification vide, les pièces jointes et les renvois.')
mk14('N17.13-fenetre-justifier-une-ligne-remplie','remplie','Justifier une ligne · remplie','Justification de 512000 écrite, avec le renvoi « État au 30/11/2027, écart 0,00 € ».')
mk14('N17.13-fenetre-justifier-une-ligne-refus','refus','Justifier une ligne · refus','Refus : « Écrivez la justification : un renvoi seul ne suffit pas. »')
s=dossier('paul','Contrôles',feuille('apres-justif','paul'))
mkd(D17,'N17.13-fenetre-justifier-une-ligne-apres','W22-14','Feuille maîtresse · ligne justifiée','après','Retour à la feuille : 512000 passe « Justifiée », avec « Justification enregistrée. », et la bulle compte une ligne à justifier.',M+' l. 44',s,lis13('Feuille maîtresse · ligne justifiée','la feuille après « Enregistrer la justification » : la ligne 512000 est « Justifiée », avec son texte, et la bulle du visa dit « 1 ligne à justifier, 1 point en suspens »'),PAUL,css=CSSF,hautes=True)
# ------------------------------------------------ fenêtre 15 : viser la feuille
def corps15(niv,sans_titulaire=False,refus=False):
    haut=''
    if refus: haut=alerte('danger','Cette feuille a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    if sans_titulaire: haut+=alerte('info','Visée aux niveaux 1 et 2 par Paul R. : le dossier n’a pas de collaborateur comptable.')
    res=('<div class="m22-fiche"><div class="dd16"><span>Lignes</span><b>3 justifiées · 1 sous le seuil</b></div>'
     +'<div class="dd16"><span>Contrôles</span><b>3 sur 3 conformes ou expliqués</b></div>'
     +'<div class="dd16"><span>Diligences</span><b>2 faites · 1 sans objet</b></div>'
     +'<div class="dd16"><span>Conclusion</span><b>Écrite le 03/12/2027</b></div></div>')
    if niv==2: res=res.replace('Écrite le 03/12/2027','Écrite le 03/12/2027 · niveau 1 : Inès B., 03/12/2027')
    txt='<p class="petit13">Le visa fige la feuille telle qu’elle est ; une écriture qui change un solde la remettra à revoir.</p>'
    return haut+res+txt
def mk15(nom,tg,quoi,niv,qui,sans_titulaire=False,refus=False,scen='prete',bouton=None):
    fond=feuille('prete' if niv==1 else 'visee1',qui)
    s=dossier(qui,'Contrôles',fond,sans_ines=sans_titulaire)
    if sans_titulaire: s=s  # fond identique, sans collaborateur dans l'équipe
    titre='Viser la feuille Trésorerie au niveau %s'%('1' if niv==1 else '2')
    if sans_titulaire: titre='Viser la feuille Trésorerie aux niveaux 1 et 2'
    f=fen(titre,'Exercice 2027',corps15(niv,sans_titulaire,refus),pied(bouton or ('Viser au niveau %d'%niv)),grande=False)
    cp={'paul':PAUL,'ines':INES}[qui]
    mkd(D17,nom,'W22-15',tg,'fenêtre',quoi,M+' l. 49 à 51',s,[nouv(tg,quoi,M+' l. 49 à 51'),
      ajt('le résumé de la feuille (lignes et états, contrôles, diligences, conclusion) et le texte « Le visa fige la feuille telle qu’elle est ; une écriture qui change un solde la remettra à revoir. » ; le niveau 1 se vise par le collaborateur comptable, le niveau 2 par le chef de mission, après lui',M+' l. 49'),
      ajt('sans titulaire du niveau 1, le rôle au-dessus vise, la feuille le disant : « Visée aux niveaux 1 et 2 par Paul R. : le dossier n’a pas de collaborateur comptable. »',M+' l. 50'),
      ajt('chaque visa porte son jeton unique, s’inscrit au journal d’audit du cabinet et à l’historique du dossier, et fige la feuille dans une version en ajout seul ; la fenêtre envoie la version qu’elle a lue',M+' l. 51'),
      donnees('les noms, les dates et les décomptes du résumé sont inventés')],cp,css=CSSF,hautes=True,fenetre=f)
mk15('N17.13-fenetre-viser-la-feuille','Viser la feuille · niveau 1','Fenêtre « Viser la feuille Trésorerie au niveau 1 » ouverte par Inès B. : résumé de la feuille et texte du visa.',1,'ines')
mk15('N17.13-fenetre-viser-la-feuille-niveau-2','Viser la feuille · niveau 2','La même fenêtre pour le niveau 2, ouverte par Paul R. une fois le niveau 1 donné.',2,'paul')
mk15('N17.13-fenetre-viser-la-feuille-sans-titulaire','Viser la feuille · sans collaborateur comptable','Dossier sans collaborateur comptable : « Visée aux niveaux 1 et 2 par Paul R. : le dossier n’a pas de collaborateur comptable. »',1,'paul',sans_titulaire=True,bouton='Viser aux niveaux 1 et 2')
mk15('N17.13-fenetre-viser-la-feuille-refus-version','Viser la feuille · feuille changée','Refus : « Cette feuille a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »',1,'ines',refus=True)
s=dossier('ines','Contrôles',feuille('visee1','ines'))
mkd(D17,'N17.13-fenetre-viser-la-feuille-apres','W22-15','Feuille maîtresse · visée','après','Retour à la feuille : « Version du 03/12/2027, visée par Inès B. (niveau 1). », le niveau 2 revenant à Paul R.',M+' l. 49',s,lis13('Feuille maîtresse · visée','la feuille après « Viser au niveau 1 » : la version figée du 03/12/2027, visée par Inès B., en lecture'),INES,css=CSSF,hautes=True)
# ------------------------------------------------ fenêtre 16 : rouvrir la feuille
def corps16(etat):
    val=''; haut=''
    if etat in('rempli','refus'): val='Un solde de trésorerie a changé après le visa : une écriture de régularisation passe en décembre.'
    if etat=='refus': haut=alerte('danger','L’attestation est signée : la révision de 2027 ne se rouvre plus.')
    t=texte('Motif (exigé)','r-motif',val,'Texte gardé avec le visa rouvert, 2 000 caractères au plus · %d / 2 000'%len(val),rows=4)
    return haut+'<p class="petit13">Les visas restent à l’historique sans plus compter ; la révision perd son visa de niveau 3.</p>'+t
def mk16(nom,etat,tg,quoi):
    s=dossier('paul','Contrôles',feuille('visee2','paul'))
    f=fen('Rouvrir la feuille Trésorerie','Exercice 2027',corps16(etat),pied('Rouvrir la feuille',icone=''))
    mkd(D17,nom,'W22-16',tg,'fenêtre',quoi,M+' l. 52 et l. 53',s,[nouv(tg,quoi,M+' l. 52 et l. 53'),
      ajt('le motif écrit, exigé, et le texte « Les visas restent à l’historique sans plus compter ; la révision perd son visa de niveau 3. » ; le chef de mission ou le signataire rouvre une feuille visée, aux mêmes effets que « À revoir »',M+' l. 53'),
      ajt('rien ne se rouvre après la signature de l’attestation de l’exercice : « L’attestation est signée : la révision de 2027 ne se rouvre plus. » ; « Rouvrir la feuille » porte son jeton et s’inscrit à l’historique du dossier',M+' l. 53'),
      donnees('le motif et les dates sont inventés')],PAUL,css=CSSF,hautes=True,fenetre=f)
mk16('N17.13-fenetre-rouvrir-la-feuille','vide','Rouvrir la feuille · vide','Fenêtre « Rouvrir la feuille Trésorerie » ouverte par « Rouvrir » : le motif, exigé, est vide.')
mk16('N17.13-fenetre-rouvrir-la-feuille-remplie','rempli','Rouvrir la feuille · remplie','Le motif écrit, prêt pour « Rouvrir la feuille ».')
mk16('N17.13-fenetre-rouvrir-la-feuille-refus-attestation','refus','Rouvrir la feuille · attestation signée','Refus : « L’attestation est signée : la révision de 2027 ne se rouvre plus. »')
s=dossier('paul','Contrôles',feuille('rouverte','paul'))
mkd(D17,'N17.13-fenetre-rouvrir-la-feuille-apres','W22-16','Feuille maîtresse · rouverte','après','Retour à la feuille « En cours » : les visas du 03/12/2027 restent à l’historique, grisés, « ne compte plus ».',M+' l. 52 et l. 53',s,lis13('Feuille maîtresse · rouverte','la feuille après « Rouvrir la feuille » : état « En cours », visas grisés « ne compte plus », version du 03/12/2027 gardée'),PAUL,css=CSSF,hautes=True)
print('g6b ok')
