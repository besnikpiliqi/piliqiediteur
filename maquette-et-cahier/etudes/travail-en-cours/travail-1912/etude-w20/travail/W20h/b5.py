import sys,json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20h')
from lib import *
DOS='images-module-18'
MD='missions-du-cabinet.md'; CE='comptes-et-equipe.md'
ICO_EYE='<svg aria-hidden="true" class="i" height="14" viewbox="0 0 24 24" width="14"><rect height="12.5" rx="2" width="17" x="3.5" y="7"></rect><path d="M9 7V5h6v2M3.5 12.5h17"></path></svg>'
ICO_JUR='<svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="m14 5 5 5M11.5 7.5l5 5M12.5 6.5l-6 6 5 5 6-6"></path><path d="M8.5 15.5 3 21"></path></svg>'
def L(motif,n=0,f=MD): return lg(f,motif,n)
def OUV(): return '<button class="b q s" type="button">Ouvrir</button>'
LECTURE='<div class="co info"><b>Lecture seule</b><p>Seul le propriétaire écrit au cabinet. Vous lisez cette page comme le propriétaire la voit.</p></div>'

# ------------------------------------------------------------------ juridique
def main_jur(cab,soc,owner):
    kv=''.join('<li><span>%s</span><span>%s</span></li>'%x for x in soc['kv'])
    rows=''.join('<tr><td data-l="Étape"><b>%s</b></td><td data-l="Date">%s</td><td data-l="">%s</td></tr>'%x for x in soc['etapes'])
    docs=''.join('<li>%s<span><b>%s</b><small>%s</small></span>%s</li>'%(ICO_JUR,a,b,OUV()) for a,b in soc['docs'])
    fr=''.join('<tr><td data-l="Formalité">%s</td><td data-l="Date">%s</td><td data-l="Récépissé">%s</td></tr>'%(a,b,OUV() if c else '') for a,b,c in soc['formalites'])
    dec=soc['decision']
    h=('<main class="main" id="main"><div class="eyebrow">'+ICO_EYE+' Mon cabinet · '+cab+'</div><header class="ph"><div class="pht"><h1>Juridique</h1><p class="sub">La vie de votre société : approbation des comptes, décisions des associés, formalités.</p></div></header>'
     '<div class="grid g2"><section class="card"><div class="ch"><h3>Votre société</h3></div><ul class="kv">'+kv+'</ul></section>'
     '<section class="card"><div class="ch"><h3>Approbation des comptes</h3></div><div class="tw"><table class="t"><thead><tr><th>Étape</th><th>Date</th><th></th></tr></thead><tbody>'+rows+'</tbody></table></div>'
     '<div class="clair"><span class="clair-k">En clair</span><span>'+soc['clair']+' Le cabinet prépare les projets de décision ; la décision signée de vos associés se dépose en PDF sur la page « Associés et dividendes ». Les formalités se font sur le guichet unique, hors de PILIQI.</span></div>'
     '<div><h4>Décision déposée</h4><p class="muted small">'+dec['txt']+'</p><ul class="kv"><li><span>Forme</span><b>'+dec['forme']+'</b></li><li><span>Date de la décision</span><b>'+dec['date']+'</b></li><li><span>Affectation du résultat</span><b>'+dec['aff']+'</b></li></ul>'
     '<p class="muted small">PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal : la décision signée se dépose en PDF.</p><div class="acts"><button class="b q s" type="button">Ouvrir la décision</button></div></div></section></div>'
     '<section class="card"><div class="ch"><h3>Documents juridiques</h3></div><ul class="docl">'+docs+'</ul></section>'
     '<section class="card"><div class="ch"><h3>Formalités</h3></div><p class="muted small">Les formalités se font sur le guichet unique, hors de PILIQI.</p><div class="tw"><table class="t"><thead><tr><th>Formalité</th><th>Date</th><th>Récépissé</th></tr></thead><tbody>'+fr+'</tbody></table></div>'
     +('<div class="acts"><button class="b p s" type="button">Noter une formalité</button></div>' if owner else LECTURE)+'</section></main>')
    return h
MORAL={'kv':[('Forme','SAS au capital de 20 000 €'),('Dirigeant','J. Morel, président'),('Associés','J. Morel (85 %) et A. Morel (15 %)'),('SIREN','001 122 332'),('Siège','ZA des Grands Champs, lot 12')],
 'etapes':[('Comptes 2026 approuvés','24/06/2027','<span class="chip ok s">Fait</span>'),('Affectation du résultat 2026','Bénéfice 2026 de 58 640 € affecté en autres réserves',''),('Dépôt au greffe','15/07/2027','<span class="chip ok s">Fait</span>'),('Approbation des comptes 2027','Avant le 30/06/2028','<span class="chip s">À programmer par le cabinet</span>')],
 'clair':'',
 'decision':{'txt':'Procès-verbal des décisions des associés du 24/06/2027, déposé en PDF par Marc L., juriste du cabinet, le 25/06/2027.','forme':'Procès-verbal d’assemblée','date':'24/06/2027','aff':'Bénéfice 2026 de 58 640 € affecté en autres réserves'},
 'docs':[('Comptes annuels 2026 · récépissé de dépôt au greffe (compte de résultat confidentiel)','15/07/2027'),('Procès-verbal des décisions des associés du 24/06/2027','24/06/2027')],
 'formalites':[('Dépôt des comptes 2026 au greffe','15/07/2027',True),('Bénéficiaires effectifs','à noter avec son récépissé',False)]}
TROC={'kv':[('Forme','SARL au capital de 8 000 €'),('Dirigeant','J. Masson, gérant'),('Associés','J. Masson (100 %)'),('SIREN','006 679 310')],
 'etapes':[('Comptes 2026 approuvés','28/06/2027','<span class="chip ok s">Fait</span>'),('Affectation du résultat 2026','Bénéfice 2026 de 22 900 € affecté en réserves',''),('Dépôt au greffe','26/07/2027','<span class="chip ok s">Fait</span>'),('Approbation des comptes 2027','Avant le 30/06/2028','<span class="chip s">À programmer par le cabinet</span>')],
 'clair':'Dépôt des comptes signés avant le 30/06/2028 : il vaut approbation. J. Masson est l’associé unique et le seul gérant.',
 'decision':{'txt':'Décision de l’associé unique du 28/06/2027, déposée en PDF par Claire D., signataire du cabinet, le 29/06/2027.','forme':'Décision de l’associé unique','date':'28/06/2027','aff':'Bénéfice 2026 de 22 900 € affecté en réserves'},
 'docs':[('Comptes annuels 2026 · récépissé de dépôt au greffe','26/07/2027'),('Décision de l’associé unique du 28/06/2027','28/06/2027')],
 'formalites':[('Dépôt des comptes 2026 au greffe','26/07/2027',True),('Bénéficiaires effectifs','à noter avec son récépissé',False)]}
TILL={'kv':[('Forme','SARL au capital de 50 000 €'),('Dirigeant','S. Renaud, gérant majoritaire'),('Associés','S. Renaud (60 %) et M. Renaud (40 %)'),('SIREN','002 233 443')],
 'etapes':[('Comptes 2026 approuvés','28/06/2027','<span class="chip ok s">Fait</span>'),('Affectation du résultat 2026','Bénéfice 2026 de 64 300 € : 44 300 € en réserves, 20 000 € de dividendes',''),('Approbation des comptes 2027','Avant le 30/06/2028','<span class="chip s">À programmer par le cabinet</span>')],
 'clair':'',
 'decision':{'txt':'Procès-verbal des décisions des associés du 28/06/2027, déposé en PDF par Claire D., signataire du cabinet, le 28/06/2027.','forme':'Procès-verbal d’assemblée','date':'28/06/2027','aff':'Bénéfice 2026 de 64 300 € : 44 300 € en réserves, 20 000 € de dividendes'},
 'docs':[('Procès-verbal des décisions des associés du 28/06/2027','28/06/2027')],
 'formalites':[('Bénéficiaires effectifs','à noter avec son récépissé',False)]}

def bande_jur(compte,soc_nom,owner,note=''):
    ES='equipe-du-cabinet.md'
    l1=L('Sur la société se tiennent ses associés'); l2=L('Le délai passé sans décision'); l3=L('Les formalités (dépôt des comptes')
    b=[nouveau('« Juridique » de l’espace de %s'%compte,'l’entrée « Juridique » de « Mon cabinet » ouverte par %s : la vie sociale de %s, lue dans la société (%s l. %d ; comptes-et-equipe.md l. %d).'%(compte,soc_nom,MD,l1,L('Dans « Mon cabinet », l\'administrateur de tous',0,CE))),
       '<b>Ajout</b> · « Décision déposée » : la décision signée en PDF avec sa date, sa forme et l’affectation du résultat ; PILIQI ne tient aucun registre légal et ne fait signer aucun procès-verbal (%s l. %d).'%(MD,L('PILIQI ne tient pas les registres légaux')),
       '<b>Ajout</b> · « Les formalités se font sur le guichet unique, hors de PILIQI. » : chaque formalité se note avec son récépissé (%s l. %d).'%(MD,l3)]
    if owner: b.append('<b>Ajout</b> · « Noter une formalité » : le propriétaire de la société note les formalités (%s l. %d).'%(MD,l1))
    else: b.append('<b>Ajout</b> · aucun bouton d’écriture : l’administrateur de tous les établissements lit « Mon cabinet » comme le propriétaire, sans rien changer (%s l. %d).'%(CE,L('Dans « Mon cabinet », l\'administrateur de tous',0,CE)))
    if note: b.append(note)
    return b
def build_jur(NOM,DEP,titre,compte,soc_nom,cab,soc,owner,note=''):
    s=nouvelle(DEP,titre); s=menu_on(s,'Juridique'); s=remplace_main(s,main_jur(cab,soc,owner))
    s=fin(s,bande_jur(compte,soc_nom,owner,note)); ecrire(DOS,NOM,s)
    L1=[('Ouvrir la décision','18:N18.3-apercu-document-juridique-depose-recepisse-depot'),('Ouvrir','18:N18.3-apercu-document-juridique-depose-recepisse-depot')]
    if owner: L1.append(('Noter une formalité','18:N18.2-fenetre-noter-formalite-cote-societe'))
    liens(NOM,*L1)

# ------------------------------------------------------------------ paie
def main_paie(cab,d,owner):
    vars_='<p class="muted small">'+d['vars']+'</p>'+('<div class="acts"><a class="bouton bouton--secondaire" href="#">Ouvrir l’échange « Paie »</a></div>' if d.get('echange') else '')
    docs=''.join('<li><span><b>%s</b><small>%s</small></span>%s</li>'%(a,b,OUV()) for a,b in d['pieces'])
    rows=''.join('<tr><td><b>%s</b><small class="blk muted">%s</small></td><td class="num">%s €</td><td class="num">%s €</td><td class="num">%s €</td><td class="num"><b>%s €</b></td></tr>'%x for x in d['lignes'])
    t=d['tot']
    h=('<main class="main" id="main"><div class="eyebrow">'+ICO_EYE+' Mon cabinet · '+cab+'</div><header class="ph"><div class="pht"><h1>Paie</h1><p class="sub">%s</p></div></header>'%d['sub']+
     '<div class="grid g2"><section class="card"><div class="ch"><h3>Décembre 2027 : vos variables</h3></div>'+vars_+'</section>'
     '<section class="card"><div class="ch"><h3>Novembre 2027</h3></div><ul class="kv"><li><span>Pièces de paie</span><span>Déposées le 26/11 par Sarah V.</span></li><li><span>Net versé le 29/11</span><b>%s €</b></li><li><span>DSN de novembre</span><span class="chip warn s">À déposer avant le 15/12</span></li><li class="tot"><span>Total que les organismes prélèvent le 15/12, d’après la DSN</span><b>%s €</b></li></ul>'%(t[3],d['orga'])+
     '<div class="clair"><span class="clair-k">En clair</span><span>Le 15 décembre, l’Urssaf, la caisse de retraite et la DGFiP (prélèvement à la source) prélèvent, d’après la DSN de novembre, les montants qu’elle déclare. PILIQI ne paie rien et ne déplace aucun fonds.</span></div></section></div>'
     '<section class="card"><div class="ch"><h3>Pièces de paie de novembre</h3></div><p class="muted small">Déposées le 26/11/2027 par Sarah V., gestionnaire de paie du cabinet. PILIQI ne calcule aucun bulletin : le journal de paie se fait dans le logiciel du cabinet, et la remise des bulletins aux salariés reste à l’employeur.</p><ul class="docl">'+docs+'</ul>'
     +('<div class="acts"><button class="b p s" type="button">Déposer les pièces de paie</button></div>' if owner else '')+'</section>'
     '<section class="card"><div class="ch"><h3>DSN de novembre</h3></div><p><span class="chip warn s">À déposer avant le 15/12/2027</span></p><p class="muted small">Les organismes prélèvent les cotisations et le prélèvement à la source sur le compte de la société, d’après la DSN : PILIQI ne paie rien et ne déplace aucun fonds.</p><p class="muted small">La DSN se dépose hors de PILIQI et se note avec sa date et son compte rendu.</p>'
     +('<div class="acts"><button class="b p s" type="button">Noter le dépôt de la DSN</button></div>' if owner else '')+'</section>'
     '<section class="card"><div class="ch"><h3>Montants de novembre 2027 · repris du journal de paie déposé le 26/11</h3></div><div class="tw"><table class="t"><thead><tr><th>Salarié</th><th class="num">Brut</th><th class="num">Cotisations salariales</th><th class="num">Prélèvement à la source</th><th class="num">Net versé</th></tr></thead><tbody>'+rows+'</tbody><tfoot><tr><td>Total</td><td class="num">%s €</td><td class="num">%s €</td><td class="num">%s €</td><td class="num">%s €</td></tr></tfoot></table></div>'%t
     +('' if owner else LECTURE.replace('Vous lisez cette page comme le propriétaire la voit.','Vous lisez la paie parce que vous avez l’autorisation « Paie ».'))+'</section></main>')
    return h
PAIE_TROC={'sub':'2 salariés · pièces de paie et DSN tenues par Sarah V., du cabinet',
 'vars':'Variables de décembre 2027 envoyées le 02/12/2027 par J. Masson, par l’échange « Paie » : une prime, une absence en congés payés, une entrée le 03/01/2028 et une sortie le 31/12/2027.',
 'echange':True,
 'pieces':[('2 bulletins de paie · PDF','remis aux salariés par l’employeur, hors de PILIQI'),('Journal de paie de novembre 2027 · PDF','d’où sont repris les montants de chaque salarié'),('Fichier de la DSN de novembre','et son compte rendu')],
 'lignes':[('Hugo B.','Vendeur · CDI','2 300,00','506,00','0,00','1 794,00'),('Lucie D.','Vendeuse · CDI','2 000,00','440,00','73,00','1 487,00')],
 'tot':('4 300,00','946,00','73,00','3 281,00'),'orga':'1 836,00'}
PAIE_MOREL={'sub':'7 salariés · pièces de paie et DSN tenues par Sarah V., du cabinet',
 'vars':'Variables de décembre 2027 : à envoyer par le propriétaire avant le 20/12, par l’échange « Paie ».',
 'pieces':[('7 bulletins de paie · PDF','remis aux salariés par l’employeur, hors de PILIQI'),('Journal de paie de novembre 2027 · PDF','d’où sont repris les montants de chaque salarié'),('Fichier de la DSN de novembre','et son compte rendu')],
 'lignes':[('J. Morel','Président (assimilé salarié)','6 000,00','1 290,00','478,33','4 231,67'),('L. Garnier','Chef d’atelier · CDI','3 650,00','803,00','150,50','2 696,50'),('T. Bernard','Menuisier · CDI','2 900,00','638,00','56,27','2 205,73'),('K. Diallo','Menuisier · CDI','2 430,00','534,60','0,00','1 895,40'),('M. Petit','Menuisière poseuse · CDI','2 900,00','638,00','75,03','2 186,97'),('N. Faure','Poseur · CDI','2 750,00','605,00','42,24','2 102,76'),('C. Roux','Assistante · CDI 80 %','2 340,00','514,80','0,00','1 825,20')],
 'tot':('22 970,00','5 023,40','802,37','17 144,23'),'orga':'13 462,77'}
def build_paie(NOM,DEP,titre,compte,soc_nom,cab,d,owner):
    s=nouvelle(DEP,titre); s=menu_on(s,'Paie'); s=remplace_main(s,main_paie(cab,d,owner))
    l=L('Pour chaque mois et chaque établissement employeur')
    b=[nouveau('« Paie » de l’espace de %s'%compte,'l’entrée « Paie » de « Mon cabinet » ouverte par %s : les pièces de paie, la DSN du mois et les montants de chaque salarié de %s, lus dans la société (%s l. %d ; %s l. %d).'%(compte,soc_nom,MD,l,CE,L('Paie : côté société, elle se lit',0,CE))),
       '<b>Ajout</b> · les montants de chaque salarié (nom, poste, brut, cotisations salariales, prélèvement à la source, net) et les totaux du dépôt sont repris du journal de paie, gardés avec lui et jamais recalculés ; PILIQI ne calcule aucun bulletin (%s l. %d).'%(MD,l),
       '<b>Ajout</b> · la DSN du mois « à déposer » avant le 15/12/2027 et la phrase « les organismes prélèvent … : PILIQI ne paie rien et ne déplace aucun fonds » (%s l. %d).'%(MD,L('Les organismes prélèvent les cotisations'))]
    if owner: b.append('<b>Ajout</b> · « Déposer les pièces de paie » et « Noter le dépôt de la DSN » : le propriétaire de la société les dépose et les note (%s l. %d).'%(MD,L('Déposent : le propriétaire')))
    else: b.append('<b>Ajout</b> · aucun bouton d’écriture : un compte qui a l’autorisation « Paie » lit la paie des établissements employeurs de sa portée et seul le propriétaire écrit au cabinet (%s l. %d).'%(CE,L('Chaque compte qui a l\'autorisation « Paie » ne lit',0,CE)))
    s=fin(s,b); ecrire(DOS,NOM,s)
    Ls=[('Ouvrir','18:N18.1-apercu-piece-paie-deposee-bulletins-journal-paie')]
    if d.get('echange'): Ls.append(('Ouvrir l’échange « Paie »','18:'+('N18.4-societe-variables-du-mois' if owner else 'N18.4-societe-compte-paie-en-lecture-seule')))
    if owner: Ls+= [('Déposer les pièces de paie','18:N18.1-societe-deposer-les-pieces-de-paie'),('Noter le dépôt de la DSN','18:N18.2-societe-noter-le-depot-de-la-dsn')]
    liens(NOM,*Ls)

# ------------------------------------------------------------------ associés et dividendes (administrateur)
def build_assoc(NOM,DEP,titre,compte):
    m=main_de(lire('images-module-1d/images-module-18-E18.4-associes-et-dividendes-reglages-et-decisions.html'))
    m=retire_bouton(m,'Modifier les réglages'); m=retire_bouton(m,'Déposer une décision signée'); m=vide_acts(m)
    m=une(m,'</main>',LECTURE.replace('Vous lisez cette page comme le propriétaire la voit.','Vous lisez cette page parce que vous êtes administrateur de tous les établissements.')+'</main>')
    s=nouvelle(DEP,titre); s=menu_on(s,'Associés et dividendes'); s=remplace_main(s,m)
    l=L('Lecture d\'« Associés et dividendes »')
    s=fin(s,[nouveau('« Associés et dividendes » de l’espace de %s'%compte,'l’entrée « Associés et dividendes » de « Finances » ouverte par %s : les associés, les réglages juridiques, les décisions déposées et les dividendes de SAS Atelier Morel, en lecture (%s l. %d).'%(compte,MD,l)),
      '<b>Ajout</b> · la page se lit aussi par l’administrateur de tous les établissements, qui voit les finances, sans aucun geste : ni « Modifier les réglages », ni « Déposer une décision signée » (%s l. %d).'%(MD,l),
      '<b>Ajout</b> · « Seuls le propriétaire et, sous le partage « juridique », le cabinet écrivent ces réglages. » (%s l. %d).'%(MD,L('Sur la société se tiennent ses associés'))])
    ecrire(DOS,NOM,s)
    # aucun bouton ajouté : pas de lien à déclarer
    return NOM

if __name__=='__main__':
    DJ='images-module-1d/images-module-18-'
    # juridique
    build_jur('N18.3-juridique-espace-jm-j-masson-proprietaire-sarl-t',DJ+'E18.3-remunerations-pieces-et-dsn.html','Juridique de Mon cabinet · J. Masson','J. Masson, propriétaire','SARL Troc Multimédia','Cabinet Exemple',TROC,True)
    build_jur('N18.4-juridique-espace-sr-s-renaud-proprietaire-sarl-h',DJ+'E18.4-associes-et-dividendes-distribution-et-2777.html','Juridique de Mon cabinet · S. Renaud','S. Renaud, propriétaire','SARL Hôtel des Tilleuls','Cabinet Exemple',TILL,True)
    build_jur('N18.3-juridique-espace-nb-n-bernard-administrateur-sas',DJ+'E18.3-remunerations-correction-acces.html','Juridique de Mon cabinet · N. Bernard','N. Bernard, administrateur','SAS Atelier Morel','Cabinet Exemple',MORAL,False)
    build_jur('N18.9-juridique-espace-rl-r-lambert-administrateur-tou',DJ+'F18.9-F17.22-F15.7-098-administrateur.html','Juridique de Mon cabinet · R. Lambert','R. Lambert, administrateur de tous les établissements','SAS Atelier Morel','Cabinet Exemple',MORAL,False)
    build_jur('N18.4-juridique-espace-cp-c-perrin-administrateur-sarl',"images-module-18/N18.4-societe-compte-paie-en-lecture-seule.html",'Juridique de Mon cabinet · C. Perrin','C. Perrin, administrateur','SARL Troc Multimédia','Cabinet Exemple',TROC,False)
    # paie
    build_paie('N18.4-paie-espace-jm-j-masson-proprietaire-sarl-troc-m','images-module-18/N18.4-societe-variables-du-mois.html','Paie de Mon cabinet · J. Masson','J. Masson, propriétaire','SARL Troc Multimédia','Cabinet Exemple',PAIE_TROC,True)
    build_paie('N18.4-paie-espace-cp-c-perrin-administrateur-sarl-troc','images-module-18/N18.4-societe-compte-paie-en-lecture-seule.html','Paie de Mon cabinet · C. Perrin','C. Perrin, administrateur','SARL Troc Multimédia','Cabinet Exemple',PAIE_TROC,False)
    build_paie('N18.9-paie-espace-rl-r-lambert-administrateur-tous-eta',DJ+'F18.9-F17.22-F15.7-098-administrateur.html','Paie de Mon cabinet · R. Lambert','R. Lambert, administrateur de tous les établissements','SAS Atelier Morel','Cabinet Exemple',PAIE_MOREL,False)
    # associés
    build_assoc('N18.3-associes-dividendes-espace-nb-n-bernard-administ',DJ+'E18.3-remunerations-correction-acces.html','Associés et dividendes · N. Bernard','N. Bernard, administrateur')
    build_assoc('N18.9-associes-dividendes-espace-rl-r-lambert-administ',DJ+'F18.9-F17.22-F15.7-098-administrateur.html','Associés et dividendes · R. Lambert','R. Lambert, administrateur de tous les établissements')
