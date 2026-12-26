import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
DEP='images-module-1d/images-module-10-E10.3-tva-lignes-de-la-ca3.html'
NOM='N10.3-fenetre-modifier-credit-tva-depart'
mois=['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre']
opts=''.join('<option%s>%s 2027</option>'%(' selected=""' if m=='Septembre' else '',m) for m in mois)
s=lire(DEP)
s=titre(s,'Modifier le crédit de TVA de départ · PILIQI'); s=strip_marques(s); s=marque_css(s)
corps=('<p class="fi-desc">Indiquez le crédit de TVA de l’une de vos déclarations déposées, depuis le mois d’arrivée (janvier 2027), une fois ce mois terminé.</p>'
 '<div class="fi-form"><label class="fi-fld full"><span class="lb">Déclaration</span><span class="fi-in"><select name="declaration">'+opts+'</select></span></label>'
 '<label class="fi-fld full"><span class="lb">Solde de la déclaration (€)</span><span class="fi-in"><input inputmode="decimal" name="solde" type="text" value="-250,00"/></span>'
 '<span class="hp">Négatif pour un crédit, 0,00 sans crédit. Un montant positif est refusé.</span></label>'
 '<div class="alerte alerte--info" role="status">'+ICO_INFO.replace('height="22"','height="20"').replace('width="22"','width="20"')+'<div class="alerte__texte"><p>Si vous changez ce montant, votre comptable devra le vérifier de nouveau.</p></div></div></div>')
pied='<button class="fi-btn" type="button">Enregistrer</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
a=s
a=poser_voile(a,fenetre('Modifier le crédit de TVA de départ',corps,pied,'w2'))
a=bande(a,[nouveau('TVA · crédit de départ','fenêtre « Modifier le crédit de TVA de départ » : la déclaration de départ et son solde, négatif pour un crédit','charges-et-tva.md l. 106–107'),
 ajout('solde négatif pour un crédit, 0 € sans crédit ; un solde positif est refusé (charges-et-tva.md l. 106–107).'),
 ajout('saisi par le propriétaire, le crédit repasse « à vérifier par votre comptable » quand il le change (charges-et-tva.md l. 114).')])
ecrire('images-module-10',NOM,a)
lien(NOM,'Enregistrer','10:'+NOM+'-apres'); lien(NOM,'Annuler','depart'); lien(NOM,'Déclaration','affichage')
# après
b=s
b=titre(b,'Crédit de TVA de départ modifié · PILIQI'); b=strip_marques(b); b=marque_css(b)
b=rempl(b,'Aucun crédit (0,00 €)','Crédit de 250,00 € (−250,00 €)')
b=rempl(b,'<span class="fi-badge success">Vérifié par le comptable</span>','<span class="fi-badge warning">À vérifier par votre comptable</span>')
b=rempl(b,'<span>Saisi par Paul R. le 21/10/2027.</span><span>Vérifié par Paul R. le 21/10/2027.</span>','<span>Saisi par S. Haddad le 03/12/2027.</span>')
b=flash_dans_main(b,flash('Crédit de TVA de départ enregistré','Votre comptable le vérifiera : jusque-là, il est « à vérifier ».'))
b=bande(b,[nouveau('TVA · crédit de départ modifié','la ligne du crédit de départ après l’enregistrement : nouveau solde, état « à vérifier par votre comptable »','charges-et-tva.md l. 114'),
 ajout('le propriétaire qui change le crédit le remet « à vérifier par votre comptable » (charges-et-tva.md l. 114).')])
ecrire('images-module-10',NOM+'-apres',b)
sauver_liens(); print('ok')
