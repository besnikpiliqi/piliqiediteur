import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
s=base('images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html','Panneau d’un établissement du cabinet')
s=retire_pop(s)
s=une(s,'title="S. Haddad · Propriétaire · SAS Mobile Express">SH</span><span class="who-t"><b>S. Haddad</b><small>Propriétaire · SAS Mobile Express</small>','title="Claire D. · Propriétaire du cabinet">CD</span><span class="who-t"><b>Claire D.</b><small>Propriétaire du cabinet</small>')
fi=re.search(r'<button class="fi-ten".*?</button>',s,flags=re.S).group(0)
fi2=fi.replace('<span class="tav">MT</span>','<span class="tav">CE</span>').replace('Montreuil · Croix-de-Chavaux','Cabinet Exemple · Lyon 2e').replace('MOBILE EXPRESS · MTR','CABINET EXEMPLE · LY2')
s=s.replace(fi,fi2,1)
s=s.replace('"g":"MTR"','"g":"LY2"')
s=nav_retire(s,['Fournisseurs','Avoirs fournisseur','Inventaire d’ouverture','Prix de vente','Livre de police'],['Occasions'])
s=menu_on(s,'Tableau de bord') if 'ni on' not in re.search(r'<nav.*?</nav>',s,flags=re.S).group(0) else s
m=main_de(s)
n=m
n=une(n,'title="S. Haddad · Propriétaire · SAS Mobile Express">SH</span>','title="Claire D. · Propriétaire du cabinet">CD</span>')
n=une(n,'Bonjour S. Haddad','Bonjour Claire D.')
n=une(n,'Propriétaire de MOBILE EXPRESS · Montreuil · Croix-de-Chavaux','Propriétaire du cabinet · Cabinet Exemple · Lyon 2e')
# pas de facture d'achat au raccourci : établissement sans « Revente d'articles »
a=n.index('<button class="fi-btn gray" data-a="go" data-r=\'{"v":"m","g":"LY2","t":"achats"'); b=n.index('</button>',a)+9
n=n[:a]+n[b:]
n=unx(n,'<span class="v">59,70 € <small>TTC</small></span><span class="s">49,75 € HT · 2 tickets, 0 facture</span>','<span class="v">0,00 € <small>TTC</small></span><span class="s">0,00 € HT · 0 ticket, 0 facture</span>')
n=unx(n,'<span class="v">59,70 €</span><span class="s">Carte bancaire 59,70 €</span>','<span class="v">0,00 €</span><span class="s">Aucun encaissement</span>')
n=unx(n,'<span class="v">29,85 €</span><span class="s">TTC, sur 2 ventes</span>','<span class="v">—</span><span class="s">Aucune vente aujourd’hui</span>')
n=une(n,'<span class="v">2 caisses ouvertes</span><span class="s">H. Perrin, R. Diallo · fermée d’elle-même à la clôture de la journée</span>','<span class="v">Aucune caisse ouverte</span><span class="s">Aucun compte n’a encaissé aujourd’hui</span>')
n=unx(n,'7 585,03 € HT','2 400,00 € HT'); n=unx(n,'9 102,05 € TTC · 70 factures','2 880,00 € TTC · 4 factures')
n=unx(n,'4 746,10 € HT','6 200,00 € HT'); n=unx(n,'5 695,33 € TTC · 45 factures','7 440,00 € TTC · 6 factures')
n=unx(n,'431 372,84 € HT','58 400,00 € HT'); n=unx(n,'517 651,03 € TTC · 4233 factures, 3 avoirs','70 080,00 € TTC · 71 factures, 1 avoir')
n=unx(n,'<b>-12 %</b> <span class="sr">(en baisse de 12 %)</span>','<b>-5 %</b> <span class="sr">(en baisse de 5 %)</span>')
n=unx(n,'<b>-10 %</b> <span class="sr">(en baisse de 10 %)</span>','<b>-3 %</b> <span class="sr">(en baisse de 3 %)</span>')
# À faire : une carte, trois lignes ; ni stock, ni dernières ventes, ni graphique
c0=n.index('<div class="db-cols">')
af=n.index('<section aria-labelledby="db-afaire-t"',c0); af2=n.index('</section>',af)+10
carte=n[af:af2]
u0=carte.index('<ul class="db-todo">')
def li(cl,badge,txt_b,gr,ph,f):
    return ('<li class="%s"><span aria-hidden="true" class="u"></span><div class="t"><div class="hd"><span class="fi-badge %s">%s</span><span class="gr">%s</span></div><p class="ph">%s</p></div>'
      '<button class="fi-btn gray sm" data-a="go" data-r=\'{"v":"m","g":"LY2","t":"factures","f":"%s"}\' type="button">Voir</button></li>')%(cl,badge,txt_b,gr,ph,f)
ul='<ul class="db-todo">'+li('rouge','danger','Urgent','Factures','1 facture d’honoraires en retard de paiement','retard')+li('orange','warning','En attente','Factures','1 brouillon de facture à émettre ou à supprimer','brouillon')+li('gris','gray','Pour information','Avoirs','1 avoir non utilisé','')+'</ul>'
carte=carte[:u0]+ul+'</section>'
carte=re.sub(r'(class="db-pill on"[^>]*>Tout<span class="n">)\d+','\\g<1>3',carte)
carte=re.sub(r'(class="db-pill rouge"[^>]*>Urgent<span class="n">)\d+','\\g<1>1',carte)
carte=re.sub(r'(class="db-pill orange"[^>]*>En attente<span class="n">)\d+','\\g<1>1',carte)
carte=re.sub(r'(class="db-pill gris"[^>]*>Pour information<span class="n">)\d+','\\g<1>1',carte)
n=n[:c0]+'<div class="db-cols"><div class="db-col">'+carte+'</div></div></div></div></main>'
s=remplace_main(s,n)
s=fixc(s)
s=bande(s,[nouveau('Panneau de Cabinet Exemple · Lyon 2e','le tableau de bord de l’établissement où le cabinet facture ses honoraires, ouvert par Claire D., propriétaire du cabinet, depuis « Mes établissements » : le même écran que le panneau d’un établissement de société','cabinets.md l. 39 ; ecrans.md l. 101'),
 ajout('l’établissement n’a pas coché « Revente d’articles » : ni « Fournisseurs », ni « Avoirs fournisseur », ni « Inventaire d’ouverture », ni « Prix de vente » au menu, et pas de bouton de facture d’achat (ecrans.md l. 101).'),
 ajout('le menu du compte n’y propose ni « Administration de la société » ni « Changer d’établissement » ; le nom de l’établissement mène à son tableau de bord (ecrans.md l. 73).'),
 ajout('les chiffres montrés sont des exemples : factures d’honoraires du cabinet, aucune vente de comptoir aujourd’hui (ecrans.md l. 101).')])
ecrire('images-module-26','N26.1-panneau-etablissement-cabinet-ou-il-facture-ses',s)
liens('N26.1-panneau-etablissement-cabinet-ou-il-facture-ses',('Nouveau devis','26:E26.5-liste-devis-telephone'),('Les caisses','26:E26.5-liste-releves-telephone'),('Voir','26:E26.5-liste-factures-telephone'))
print('ok')
