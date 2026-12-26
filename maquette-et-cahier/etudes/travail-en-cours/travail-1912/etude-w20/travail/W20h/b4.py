import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20h')
from lib import *
DOS='images-module-18'
MD='missions-du-cabinet.md'
CE='echanges-cabinet-client.md'
def R(motif,n=0,f=MD): return '%s l. %d'%(f,lg(f,motif,n))
def L(motif,n=0,f=MD): return lg(f,motif,n)

# ---------------- E143 réglages juridiques
def e143():
    NOM='N18.4-reglages-juridiques-societe-modification-associe'
    DEP='images-module-1d/images-module-18-E18.4-associes-et-dividendes-reglages-et-decisions.html'
    cases=('<div class="cond18"><label class="case13"><input type="checkbox"><span>Associé unique</span></label>'
      '<label class="case13"><input type="checkbox"><span>L’associé unique est le seul dirigeant (président ou gérant)</span></label>'
      '<label class="case13"><input type="checkbox" checked><span>La consultation écrite ou l’acte signé de tous les associés est prévu par les statuts</span></label></div>')
    corps=cases+champ('Délai d’approbation des statuts (autre SAS)','','Sans saisie : « six mois, à vérifier dans vos statuts »',ident='dl')
    fen=fen_form('Modifier les réglages juridiques','SAS Atelier Morel',corps,'Annuler','Enregistrer les réglages')
    l=L('Sur la société se tiennent ses associés')
    s=nouvelle(DEP,'Modifier les réglages juridiques'); s=empile(s,fen)
    s=fin(s,[nouveau('Réglages juridiques en modification','la fenêtre qui s’ouvre depuis « Modifier les réglages » de « Associés et dividendes », vue par J. Morel, propriétaire : associé unique, dirigeant associé unique, délai des statuts, consultation écrite prévue (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · la consultation écrite ou l’acte signé de tous les associés ne se propose que si la société a coché qu’ils sont prévus par ses statuts (%s l. %d).'%(MD,L('Approbation des comptes et décisions des associés')),
      '<b>Ajout</b> · pour une autre société par actions simplifiée, le délai de ses statuts se saisit ; sans saisie, « six mois, à vérifier dans vos statuts » (%s l. %d).'%(MD,L('Approbation des comptes et décisions des associés')),
      '<b>Ajout</b> · les réglages juridiques s’écrivent par le propriétaire (%s l. %d).'%(MD,l)])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Associé unique','affichage'),('L’associé unique est le seul dirigeant (président ou gérant)','affichage'),
          ('La consultation écrite ou l’acte signé de tous les associés est prévu par les statuts','affichage'),('Enregistrer les réglages','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Réglages juridiques enregistrés')
    s=une(s,'<li><span>Consultation écrite ou acte signé prévu par les statuts</span><b>Non</b></li>','<li><span>Consultation écrite ou acte signé prévu par les statuts</span><b>Oui</b></li>')
    s=add_flash(s,flash('Réglages juridiques enregistrés','La consultation écrite ou l’acte signé de tous les associés est prévu par les statuts.'))
    s=fin(s,[nouveau('Réglages juridiques enregistrés','« Réglages juridiques » de « Associés et dividendes » après « Enregistrer les réglages » : « Consultation écrite ou acte signé prévu par les statuts » passe à « Oui » (%s l. %d).'%(MD,l))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM

# ---------------- E208 revue de vigilance
def e208():
    NOM='N18.2-revue-annuelle-vigilance-dossier'
    DEP='images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html'
    ro='<select class="champ__saisie" id="%s">%s</select>'
    corps=('<p class="note17">Dossier 0427 · SAS Atelier Morel. Dernière revue le 02/12/2026 : elle est échue, le délai du niveau de risque étant celui des réglages du cabinet.</p>'
      +champ('Identité légale du client','SAS Atelier Morel · SAS au capital de 20 000 € · SIREN 001 122 332 · ZA des Grands Champs, lot 12 · J. Morel, président','Lue au registre national des entreprises le 03/12/2027.',ident='id')
      +'<div class="barre17"><a class="bouton bouton--secondaire" href="#">Reprendre l’identité légale</a></div>'
      +champ('Bénéficiaire effectif','J. Morel · 85 % du capital et des droits de vote','Il se saisit : PILIQI ne lit pas le registre des bénéficiaires effectifs.',ident='be')
      +'<div class="champ"><label class="champ__libelle" for="nr">Niveau de risque</label>'+ro%('nr','<option>Faible</option><option selected>Normal</option><option>Élevé</option>')+'</div>'
      +'<label class="case13"><input type="checkbox"><span>Personne politiquement exposée ou pays listé<small class="muted">Garder la mission demande alors l’accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier.</small></span></label>'
      +'<div class="champ"><label class="champ__libelle" for="dc">Décision</label>'+ro%('dc','<option selected>Garder la mission</option><option>Mettre fin à la mission</option>')+'</div>'
      +'<p class="note17">Prochaine revue : le 03/12/2028, la revue datant la suivante. La vigilance ne se lit que par le signataire, le responsable du dispositif et le propriétaire ; le client ne la voit jamais.</p>')
    fen=fen_form('Revue de la vigilance','Dossier 0427 · SAS Atelier Morel',corps,'Annuler','Enregistrer la revue',large=True)
    ES='equipe-du-cabinet.md'
    l1=lg(ES,'Il tient la vigilance anti-blanchiment du dossier'); l2=lg(ES,'Le propriétaire ou le responsable du dispositif fixe'); l3=lg(ES,'La vigilance anti-blanchiment d\'un dossier ne se lit que par'); l4=lg(ES,'Pour un client lié, le signataire reprend')
    s=nouvelle(DEP,'Revue de la vigilance · dossier 0427'); s=empile(s,fen)
    bande_=[nouveau('Revue annuelle de la vigilance','la fenêtre qui s’ouvre depuis « Ouvrir » de « 1 vigilance à revoir » de « Mes signatures » à l’accueil de Claire D., propriétaire et signataire du dossier 0427 : identité du client, bénéficiaire effectif, niveau de risque, décision de garder la mission et date de la prochaine revue (%s l. %d).'%(ES,l1)),
      '<b>Ajout</b> · le signataire tient la vigilance : identification du client et de son bénéficiaire effectif, niveau de risque, décision d’accepter ou de garder la mission ; pour une personne politiquement exposée ou un pays listé, l’accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier (%s l. %d).'%(ES,l1),
      '<b>Ajout</b> · « Reprendre l’identité légale » : l’identité légale lue au registre national des entreprises, avec sa source et sa date ; le bénéficiaire effectif se saisit (%s l. %d).'%(ES,l4),
      '<b>Ajout</b> · le délai de revue de chaque niveau de risque est celui des réglages du cabinet ; chaque revue date la suivante, et une revue passée sa date est « échue » (%s l. %d).'%(ES,l2),
      '<b>Ajout</b> · la vigilance ne se lit que par son signataire, le responsable du dispositif et le propriétaire ; le client ne la voit jamais (%s l. %d).'%(ES,l3)]
    s=fin(s,bande_)
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Reprendre l’identité légale','affichage'),('Niveau de risque','affichage'),('Personne politiquement exposée ou pays listé','affichage'),('Décision','affichage'),('Enregistrer la revue','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Revue de vigilance enregistrée · accueil')
    li='<li><span class="liste13__icone liste13__icone--info"><svg/></span><span class="liste13__texte"><span><b>1 vigilance</b> à revoir</span><small>0427 · dossier à revoir une fois par an</small></span><span class="liste13__gestes"><a class="bouton bouton--secondaire" href="#">Ouvrir</a></span></li>'
    i=s.find('<span><b>1 vigilance</b> à revoir</span>'); a=s.rfind('<li>',0,i); e=s.find('</li>',i)+5
    assert a>0
    s=s[:a]+s[e:]
    s=add_flash(s,flash('Revue de la vigilance enregistrée','Dossier 0427 · prochaine revue le 03/12/2028.'))
    s=fin(s,[nouveau('Revue de vigilance enregistrée','l’accueil du propriétaire après « Enregistrer la revue » : « 1 vigilance à revoir » quitte « Mes signatures », la revue datant la suivante au 03/12/2028 (%s l. %d).'%(ES,l2))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM

# ---------------- E210 distribution (EC déclaré) -> cible existante
def e210():
    NOM='N18.6-fenetre-noter-distribution-vue-expert-comptable'
    DEP='images-module-1d/images-module-18-N18.6-expert-comptable-associes-et-reglages.html'
    corps=('<p class="note17">Mise en paiement avant le 30/09/2028 (neuf mois après la clôture).</p>'
      +champ('Montant total des dividendes (€)','10 000,00',ident='mt')
      +champ('Date de mise en paiement','03/12/2027','Au plus tard neuf mois après la clôture ; au-delà, une décision de justice jointe.',ident='dm')
      +champ('J. Masson · 100 % · proposé 10 000,00 €','10 000,00','Changer le montant demande un motif.',ident='am')
      +champ('Motif d’un montant changé (facultatif)','','Obligatoire si un montant diffère du prorata.',ident='mo')
      +'<div class="co warn"><b>Pour J. Masson</b><p>Pour J. Masson, travailleur indépendant, la part des dividendes au-delà de 10 % du capital, des primes d’émission et de ses comptes courants d’associé est soumise aux cotisations sociales.</p></div>')
    fen=fen_form('Noter une distribution','Troc Multimédia · décision du 03/12/2027',corps,'Annuler','Noter la distribution',style='width:min(680px,100%)')
    l=L('Une distribution se note avec la décision')
    s=nouvelle(DEP,'Noter une distribution · expert-comptable déclaré'); s=empile(s,fen)
    s=fin(s,[nouveau('Noter une distribution','la fenêtre qui s’ouvre depuis « Noter une distribution » de « Associés et dividendes », vue par Jean P., expert-comptable déclaré, sous le partage « juridique » : montant, date de mise en paiement et part de chaque associé (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · le montant de chaque associé est proposé au prorata de ses titres ; le changer demande un motif (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · « Mise en paiement avant le 30/09/2028 (neuf mois après la clôture). » : une date au-delà se refuse sans décision de justice jointe (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · l’avertissement du travailleur indépendant, pour J. Masson (%s l. %d).'%(MD,L('Pour un dirigeant travailleur indépendant'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Noter la distribution','18:N18.6-expert-comptable-distribution-et-2777'))
    return NOM

# ---------------- E319 décision signée (EC déclaré) + après
def e319():
    NOM='N18.6-fenetre-deposer-decision-signee-vue-expert-compt'
    DEP='images-module-1d/images-module-18-N18.6-expert-comptable-associes-et-reglages.html'
    f=fenetre_de(lire('images-module-18/N18.3-societe-deposer-une-decision.html'))
    a='<p class="muted small">PILIQI propose l’écriture d’affectation et de distribution, la décision pour pièce ; elle ne s’enregistre jamais seule.</p><div class="acts"><button class="b q s" type="button">Saisir l’écriture</button></div>'
    f=une(f,a,'')
    l=L('la décision signée (procès-verbal')
    s=nouvelle(DEP,'Déposer une décision signée · expert-comptable déclaré'); s=empile(s,f)
    s=fin(s,[nouveau('Déposer une décision signée','la fenêtre qui s’ouvre depuis « Déposer une décision signée » de « Associés et dividendes », vue par Jean P., expert-comptable déclaré : mêmes champs que pour le propriétaire (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · exercice, nature, date, forme (assemblée, consultation écrite ou acte signé seulement si prévu par les statuts, associé unique, dépôt des comptes valant approbation), PDF signé, affectation et montant de chaque associé proposé au prorata de ses titres : la décision signée se dépose en PDF par l’expert-comptable déclaré sous le partage « juridique » (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · « Mise en paiement avant le 30/09/2028 (neuf mois après la clôture). » et l’avertissement du travailleur indépendant pour J. Masson (%s l. %d ; %s l. %d).'%(MD,L('Dividendes (décision'),MD,L('Pour un dirigeant travailleur indépendant'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Déposer la décision','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Décision signée déposée · expert-comptable déclaré')
    old='</tr></tbody></table></div><p class="muted small">Les formalités se font sur le guichet unique, hors de PILIQI.</p>'
    new='</tr><tr><td data-l="Décision">Autre : acompte sur dividende · 10 000,00 € à J. Masson</td><td data-l="Date">03/12/2027</td><td data-l="Déposée">le 03/12/2027 par Jean P., expert-comptable déclaré</td></tr></tbody></table></div><p class="muted small">Les formalités se font sur le guichet unique, hors de PILIQI.</p>'
    s=une(s,old,new)
    s=add_flash(s,flash('Décision déposée','Acompte sur dividende · décision du 03/12/2027 déposée par Jean P., expert-comptable déclaré.'))
    s=fin(s,[nouveau('Décision signée déposée','« Décisions des associés » après « Déposer la décision » : la décision du 03/12/2027 s’ajoute avec sa date et son dépositaire, « Jean P., expert-comptable déclaré » (%s l. %d).'%(MD,l))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM

# ---------------- E320 paiement et 2777 (EC déclaré)
def e320():
    NOM='N18.6-fenetre-noter-paiement-2777-vue-expert-comptable'
    DEP='images-module-1d/images-module-18-N18.6-expert-comptable-distribution-et-2777.html'
    f=fenetre_de(lire('images-module-18/N18.3-societe-noter-le-paiement-et-la-2777.html'))
    f=une(f,'value="Payé le 15/12/2027 · 10 000,00 €"','value="Payé le 03/12/2027 · 10 000,00 €"')
    def val(f,libelle,v):
        k=f.find('<span>'+libelle+'</span>'); assert k>0,libelle
        j=f.find('value=""',k); assert j>0 and j-k<400,libelle
        return f[:j]+'value="%s"'%v+f[j+len('value=""'):]
    f=val(f,'2777 déposée le','03/12/2027'); f=val(f,'Base','10 000,00'); f=val(f,'Prélèvement','1 280,00'); f=val(f,'Prélèvements sociaux','1 860,00'); f=val(f,'Pièce (PDF)','2777-2027-12-J-Masson.pdf')
    l=L('PILIQI ne calcule ni le prélèvement ni les prélèvements sociaux')
    s=nouvelle(DEP,'Noter le paiement et la 2777 · expert-comptable déclaré'); s=empile(s,f)
    s=fin(s,[nouveau('Noter le paiement et la 2777','la fenêtre qui s’ouvre depuis « Noter la 2777 » de « Associés et dividendes », vue par Jean P., expert-comptable déclaré : le paiement à l’associé, la dispense de prélèvement, la date de la 2777 déposée et ses montants (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · « PILIQI ne calcule ni ce prélèvement ni les prélèvements sociaux : la société les déclare sur la 2777 et les paie au plus tard le 15 du mois qui suit le paiement. » : PILIQI note la base, le prélèvement, les prélèvements sociaux et la pièce de la 2777 déposée (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · la dispense de prélèvement d’un associé se note avec la date de sa demande (%s l. %d).'%(MD,L('la dispense de prélèvement d\'un associé')),
      '<b>Ajout</b> · rappel de l’IFU de l’année, au plus tard le 15/02/2028 (%s l. %d).'%(MD,L('puis, en janvier, l\'IFU'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Noter','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Paiement et 2777 notés · expert-comptable déclaré')
    old='</tbody></table></div><div class="co warn"><b>Pour J. Masson</b>'
    new='</tbody></table></div><p class="muted small">2777 déposée le 03/12/2027 : base 10 000,00 €, prélèvement 1 280,00 €, prélèvements sociaux 1 860,00 €, pièce jointe.</p><div class="co warn"><b>Pour J. Masson</b>'
    s=une(s,old,new)
    s=add_flash(s,flash('Paiement et 2777 notés','Distribution du 03/12/2027 · J. Masson, payé le 03/12/2027, 2777 déposée le 03/12/2027.'))
    s=fin(s,[nouveau('Paiement et 2777 notés','« Distribution » après « Noter » : le paiement et la 2777 déposée de J. Masson, avec la base, le prélèvement et les prélèvements sociaux notés (%s l. %d).'%(MD,l))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM

# ---------------- E317 / E318 variables (EC déclaré)
def e317():
    NOM='N18.4-fenetre-demander-variables-decembre-vue-expert-c'
    DEP='images-module-1d/images-module-18-N18.4-expert-comptable-variables-du-mois.html'
    corps=(champ('Date limite de réponse','20/12/2027','Le propriétaire répond avant cette date ; une relance se propose après.',ident='dl')
      +champ('Message','Bonjour, voici la demande des variables de décembre 2027. Merci de me répondre avant le 20/12.',ident='mm')
      +'<p class="note17">N’indiquez jamais le motif médical d’une absence ni ne joignez de certificat.</p>'
      +'<p class="note17">Cet échange porte la marque « Paie » : il ne se lit que par les comptes de la société qui lisent la paie.</p>')
    fen=fen_form('Demander les variables de décembre','Troc Multimédia · échange « Paie »',corps,'Annuler','Envoyer la demande',style='width:min(680px,100%)')
    l=L('Les variables du mois se demandent')
    s=nouvelle(DEP,'Demander les variables de décembre · expert-comptable déclaré'); s=empile(s,fen)
    s=fin(s,[nouveau('Demander les variables de décembre','la fenêtre qui s’ouvre depuis « Demander les variables à J. Masson » de l’échange « Paie », vue par Jean P., expert-comptable déclaré : date limite et message (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · « N’indiquez jamais le motif médical d’une absence ni ne joignez de certificat. » (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · l’échange porte la marque « Paie » : il ne se lit que par le propriétaire et les comptes de la société qui ont l’autorisation « Paie » (%s l. %d).'%('comptes-et-equipe.md',lg('comptes-et-equipe.md','Paie : côté société, elle se lit'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Envoyer la demande','18:'+NOM+'-apres'))
    s=nouvelle(DEP,'Demande de variables envoyée · expert-comptable déclaré')
    old='</li></ul><div class="acts"><button class="b p s" type="button">Demander les variables à J. Masson</button>'
    new='</li><li><span><b>Jean P. · expert-comptable déclaré · 03/12/2027</b><small>Demande des variables de décembre 2027, à envoyer avant le 20/12/2027.</small></span></li></ul><div class="acts"><button class="b p s" type="button">Demander les variables à J. Masson</button>'
    s=une(s,old,new)
    s=add_flash(s,flash('Demande envoyée','J. Masson est prévenu par la cloche et par un e-mail sans texte ni pièce.'))
    s=fin(s,[nouveau('Demande de variables envoyée','l’échange « Paie » après « Envoyer la demande » : la demande du 03/12/2027 s’ajoute au fil ; le propriétaire est prévenu par la cloche et par un e-mail sans texte ni pièce (%s l. %d).'%(CE,lg(CE,'Chaque nouvel échange du comptable prévient')))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM
def e318():
    NOM='N18.4-relance-demande-variables-envoyee-echange-paie'
    DEP='images-module-1d/images-module-18-N18.4-expert-comptable-variables-du-mois.html'
    l=lg(CE,'Chaque nouvel échange du comptable prévient')
    s=nouvelle(DEP,'Relance envoyée · échange Paie')
    old='</ul><div class="acts"><button class="b p s" type="button">Demander les variables à J. Masson</button>'
    new='</ul><p class="muted small">Relancé le 03/12/2027 : une relance par jour au plus et par échange.</p><div class="acts"><button class="b p s" type="button">Demander les variables à J. Masson</button>'
    s=une(s,old,new)
    s=add_flash(s,flash('Relance envoyée','J. Masson reçoit le même avis que pour la demande : cloche et e-mail sans texte ni pièce.'))
    s=fin(s,[nouveau('Relance envoyée','l’échange « Paie » après « Relancer » : la relance se fait à la main, une fois par jour et par échange au plus, et renvoie le même avis ; aucune relance ne part d’elle-même (%s l. %d).'%(CE,l))])
    ecrire(DOS,NOM,s)
    return NOM

# ---------------- E314 écriture proposée (société)
def e314():
    NOM='N18.3-ecriture-affectation-distribution-proposee-vue-s'
    DEP='images-module-1d/images-module-18-N18.3-societe-deposer-une-decision.html'
    tab=('<div class="tw"><table class="t"><thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Débit</th><th class="num">Crédit</th></tr></thead><tbody>'
      '<tr><td data-l="Compte">120</td><td data-l="Intitulé">Résultat de l’exercice - bénéfice</td><td class="num" data-l="Débit">10 000,00</td><td class="num" data-l="Crédit">–</td></tr>'
      '<tr><td data-l="Compte">457</td><td data-l="Intitulé">Associés - Dividendes à payer · J. Masson</td><td class="num" data-l="Débit">–</td><td class="num" data-l="Crédit">10 000,00</td></tr>'
      '<tr><td colspan="2"><b>Total</b></td><td class="num" data-l="Débit"><b>10 000,00</b></td><td class="num" data-l="Crédit"><b>10 000,00</b></td></tr></tbody></table></div>')
    corps=('<label class="fl"><span>Pièce</span><input value="Décision de l’associé unique du 03/12/2027"></label>'
      '<label class="fl"><span>Date de l’écriture</span><input value="03/12/2027 · journal OD"></label>'+tab+
      '<p class="muted small">PILIQI propose l’écriture d’affectation et de distribution, la décision pour pièce ; elle ne s’enregistre jamais seule.</p><p class="muted small">Saisie, elle naît au brouillard ; elle se valide comme toute écriture.</p>')
    fen=('<section class="fenetre fenetre--large" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'+fen_tete(ICO_DOC,'Écriture d’affectation et de distribution','Troc Multimédia · acompte sur dividende du 03/12/2027')+
      '<div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+svg(ICO_OK,18)+'Saisir au brouillard</a></div></section>')
    s=lire(DEP); s=re.sub(r'<title>.*?</title>','<title>Écriture d’affectation et de distribution · PILIQI</title>',s,count=1,flags=re.S)
    s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Écriture d’affectation et de distribution">',s,count=1)
    i=s.find('<section class="fenetre'); j=s.find('</section>',i)+10
    s=s[:i]+fen+s[j:]
    l=L('L\'écriture d\'affectation et de distribution se saisit')
    s=fin(s,[nouveau('Écriture d’affectation et de distribution proposée','la fenêtre qui s’ouvre depuis « Saisir l’écriture » de « Déposer une décision signée », vue par J. Masson, propriétaire : l’écriture que PILIQI propose, la décision pour pièce (%s l. %d).'%(MD,l)),
      '<b>Ajout</b> · l’écriture d’affectation et de distribution se saisit dans la comptabilité, la décision pour pièce ; PILIQI la propose, jamais seule : elle naît au brouillard et se valide comme toute écriture (%s l. %d ; comptabilite.md l. %d).'%(MD,l,lg('comptabilite.md','naît au brouillard')),
      '<b>Ajout</b> · le résultat sort de 120 ; le dividende de l’associé est au crédit de 457 « Associés - Dividendes à payer », au journal OD de la société (comptabilite-cloture-banque-et-tresorerie.md l. %d ; %s l. %d).'%(lg('comptabilite-cloture-banque-et-tresorerie.md','Clôture et à-nouveaux'),MD,L('Dividendes (décision'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Saisir au brouillard','18:'+NOM+'-apres'))
    # après : la fenêtre de dépôt reprend, l'écriture est saisie
    s=lire(DEP); s=re.sub(r'<title>.*?</title>','<title>Écriture saisie au brouillard · PILIQI</title>',s,count=1,flags=re.S)
    s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Écriture saisie au brouillard">',s,count=1)
    s=une(s,'<div class="acts"><button class="b q s" type="button">Saisir l’écriture</button></div>','<div class="co ok"><b>Écriture saisie au brouillard</b><p>Journal OD · 03/12/2027 · à valider dans « Écritures » comme toute écriture.</p></div>')
    s=fin(s,[nouveau('Écriture saisie au brouillard','la fenêtre « Déposer une décision signée » après « Saisir au brouillard » : le bouton « Saisir l’écriture » laisse place à la confirmation de l’écriture saisie au brouillard (%s l. %d).'%(MD,l))])
    ecrire(DOS,NOM+'-apres',s)
    return NOM

# ---------------- E323 DSN télétransmise (option a de Q18.2)
def e323():
    NOM='N18.2-dsn-teletransmise-piliqi-option-question-q18-2'
    DEP='images-module-18/Q18.2-dsn-qui-depose-option-a.html'
    s=nouvelle(DEP,'DSN télétransmise · option a de la question Q18.2')
    i=s.find('Question ouverte : ne s’applique pas'); a=s.rfind('<div class="bandeau',0,i); e=s.find('</p></div></div>',s.find('Aucune autre page de la partie 18 ne la montre'))+len('</p></div></div>')
    assert a>0 and e>a
    s=s[:a]+s[e:]
    s=une(s,'<a class="bouton bouton--principal" href="#">'+re.search(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)Télétransmettre la DSN</a>',s,re.S).group(1)+'Télétransmettre la DSN</a>','')
    s=add_flash(s,flash('DSN de novembre télétransmise','Télétransmise le 13/12/2027 par le partenaire DSN de PILIQI ; l’accusé de réception est reçu.'))
    l=lg('equipe-du-cabinet.md','Chaque télétransmission d\'une CA3 et chaque note d\'une DSN')
    s=fin(s,[nouveau('DSN télétransmise par PILIQI','la page du dossier 0655 après « Télétransmettre la DSN », option a de la question Q18.2 : l’état « Télétransmise le 13/12/2027 », le mandat du signataire et l’accusé de réception, sans le bouton qui vient de servir (equipe-du-cabinet.md l. %d).'%l),
      '<b>Question ouverte</b> · Q18.2 : option a de l’étude, recommandée et non appliquée ; la décision de l’éditeur du 07/12/2026 s’applique en attendant : le canal par lequel une DSN partirait de PILIQI n’est pas choisi, aucune DSN n’en part, et celle qui est déposée hors de PILIQI se note (%s l. %d).'%(MD,L('Le canal par lequel une DSN partirait')),
      '<b>Question ouverte</b> · si l’éditeur dit non, cette page se retire : les écrans « DSN à déposer » et « Noter le dépôt de la DSN » valent pour toute option.'])
    ecrire(DOS,NOM,s)
    return NOM
if __name__=='__main__':
    for f in (e143,e208,e210,e319,e320,e317,e318,e314,e323):
        try: print(f())
        except Exception as ex:
            import traceback; traceback.print_exc(); print('ECHEC',f.__name__)
