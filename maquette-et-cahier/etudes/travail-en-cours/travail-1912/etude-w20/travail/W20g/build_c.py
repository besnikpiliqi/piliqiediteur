import re,sys
sys.path.insert(0,'.')
from lib import *
from build_b import creer2,al,champ_code,D13,nom_de,dep_de,cpt,alerte_ok

C_TEN=R('cabinets.md','Le propriétaire du client coche et décoche à son gré')
C_BANQ=R('cabinets.md','Le partage « banque en lecture seule » ne s\'offre qu\'avec')
C_DESIGNE=R('cabinets.md','Le propriétaire d\'une société inscrite, dans la Complète et non résiliée, peut aussi désigner')
C_UN=R('cabinets.md','Un client est une société PILIQI de type « Entreprise »')
C_VOIT=R('equipe-du-cabinet.md','Un membre du cabinet ne voit que les dossiers où il a un rôle','Chaque membre voit, sur chacun de ses dossiers, son rôle')
C_FIN=R('equipe-du-cabinet.md','la fin de la relation est la date que le propriétaire ou le signataire note')
C_PROP=R('cabinets.md','Du côté du cabinet, seul son propriétaire voit les invitations')
C_RETIRE=R('cabinets.md','Une invitation ou une demande sans réponse expire 7 × 24 heures')
C_REFUS=R('cabinets.md','(a) Entreprise pas encore inscrite : PILIQI contrôle')
C_ETAT=R('equipe-du-cabinet.md','Un dossier est non lié, en invitation, lié ou au lien terminé')
C_PROPO=R('production-comptable-du-cabinet.md','une proposition d\'écriture bâtie depuis le document lui-même')
C_RAPP=R('comptabilite-cloture-banque-et-tresorerie.md','l\'état de rapprochement de chaque compte bancaire')
C_REDONNE=R('equipe-du-cabinet.md','le membre choisit toujours son mot de passe en sa présence')
C_PRES=R('connexion-et-securite.md','La personne présente tape elle-même son nouveau mot de passe')
C_SESS=R('connexion-et-securite.md','Chaque renouvellement ferme toutes les sessions du compte')
C_ACCEPT=R('cabinets.md','Un lien est actif de sa naissance (acceptation d\'une invitation ou d\'une demande')
C_DELAI=R('cabinets.md','Au plus 50 invitations et demandes de lien par cabinet')

def ap(page): return page+'-apres'

# ---------- E099 : Liaison et partage vue par N. Lebrun
def e099():
    i='E099'
    m=get_main(lire('images-module-1d/images-module-13-E13.1-liaison-et-partage-cabinet-lie.html'))
    m=sub1(m,'Espace relié au Cabinet Exemple depuis le 11/01/2027','Espace relié au Cabinet Exemple depuis le 10/01/2027')
    m=sub1(m,'Dossier n° 0427 ·','Dossier n° 0633 ·')
    m=sub1(m,'<input checked="" data-c="shtog" data-k="banque" type="checkbox"/>','<input data-c="shtog" data-k="banque" type="checkbox"/>')
    m=sub1(m,'Aucun paiement possible.</p></div><span class="chip ok s">Partagé</span>','Aucun paiement possible.</p></div><span class="chip s">Non partagé</span>')
    m=sub1(m,'Espace relié le 11/01/2027. Aucun changement depuis.','Espace relié le 10/01/2027. Aucun changement depuis.')
    m=net_str(m)
    lis=[nouveau('Liaison et partage · cabinet lié','la page « Liaison et partage » de N. Lebrun (SAS Lebrun Mobile), lié au Cabinet Exemple depuis le 10/01/2027 : ce que le cabinet voit et ce qu’il ne peut pas faire',C_TEN),
         ajout('le partage « Compte bancaire, en lecture seule » est décoché : c’est ce qui manque à la tenue de la comptabilité, comme le dit la page « Cabinet comptable »',C_BANQ),
         ajout('chaque changement d’un partage demande le code de double authentification du propriétaire',C_TEN)]
    creer2(dep_de(i),nom_de(i),'Liaison et partage · cabinet lié',lis,main=m,menu='Liaison et partage')
    lz(i,D13,nom_de(i),'Liaison et partage · cabinet lié',cpt(i),'menu','La page « Liaison et partage » de la société de N. Lebrun : cinq partages, la banque non partagée, ce que le cabinet peut et ne peut pas faire.',C_TEN+' ; '+C_BANQ)

# ---------- E130 : Cabinet comptable vue par J. Morel
def e130():
    i='E130'
    m=get_main(lire('images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html'))
    m=sub_re(m,r'<div class="ajout" data-etiquette="Ajout"><p class="cab13-sous" style="margin-top:0">Ce que demande la tenue.*?<p class="cab13-note">Il manque.*?</p></div>','')
    m=sub1(m,'<p>Lié depuis le 10/01/2027.</p>','<p>Lié depuis le 11/01/2027.</p>')
    m=net_str(m)
    lis=[nouveau('Cabinet comptable · cabinet lié','la page « Cabinet comptable » de J. Morel (SAS Atelier Morel), lié au Cabinet Exemple depuis le 11/01/2027 : le cabinet, sa vérification, les établissements et les autorisations qu’il voit',C_UN),
         ajout('pas de bloc « Ce que demande la tenue de votre comptabilité » : la banque est partagée, rien ne manque',C_BANQ),
         ajout('les gestes sont ceux du propriétaire : enregistrer les autorisations, mettre fin au lien, déclarer ou désigner un autre cabinet',C_DESIGNE)]
    creer2(dep_de(i),nom_de(i),'Cabinet comptable · cabinet lié',lis,main=m,menu='Cabinet comptable')
    lz(i,D13,nom_de(i),'Cabinet comptable · cabinet lié',cpt(i),'menu','La page « Cabinet comptable » de la société de J. Morel : le Cabinet Exemple lié depuis le 11/01/2027, ses autorisations, sans rien qui manque.',C_UN+' ; '+C_DESIGNE)

# ---------- E083 : banque du dossier après validation
def e083():
    i='E083'
    m=get_main(lire(dep_de(i)))
    m=sub1(m,'À traiter<span class="filtre__nombre">16</span>','À traiter<span class="filtre__nombre">5</span>')
    m=sub1(m,'Rapprochées<span class="filtre__nombre">23</span>','Rapprochées<span class="filtre__nombre">34</span>')
    m=sub_re(m,r'<a class="bouton bouton--principal" href="#">(?:<svg(?:(?!</svg>).)*</svg>)?Valider les 11 propositions prêtes</a>','')
    ul=re.search(r'<ul class="liste13">.*?</ul>',m,re.S)
    lis_=re.findall(r'<li>.*?</li>',ul.group(0),re.S)
    gardes=[l for l in lis_ if any(k in l for k in ('REMISE CB 29-30/11','VIR PLACE DE MARCHE','CB EMBALLAGES EXPRESS'))]
    assert len(gardes)==3
    m=m.replace(ul.group(0),'<ul class="liste13">'+''.join(gardes)+'</ul>',1)
    m=sub1(m,'Afficher 8 de plus','Afficher 2 de plus')
    m=sub1(m,'Opérations du relevé pas encore comptabilisées (13)','Opérations du relevé pas encore comptabilisées (2)')
    m=sub1(m,'<dd>−22 218,19 €</dd>','<dd>−1 678,32 €</dd>')
    m=sub1(m,'<dd>27 666,99 €</dd>','<dd>48 206,86 €</dd>')
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('11 propositions validées : leurs écritures sont comptabilisées et les opérations sont rapprochées.'),)
    m=net_str(m)
    reg=C_PROPO+' ; '+C_RAPP
    lis=[nouveau('Banque du dossier · après la validation','la banque du dossier 0633 après « Valider les 11 propositions prêtes » : les opérations validées quittent « À traiter » et passent dans « Rapprochées »',reg),
         ajout('« À traiter » passe de 16 à 5, « Rapprochées » de 23 à 34, « Toutes » reste à 39 ; le bouton « Valider les 11 propositions prêtes » disparaît',C_PROPO),
         ajout('l’état de rapprochement se recalcule : 2 opérations restent à comptabiliser (−1 678,32 €) et le solde du compte 512000 « Banque » passe à 48 206,86 €',C_RAPP)]
    creer2(dep_de(i),nom_de(i),'Banque du dossier · après la validation',lis,main=m)
    lz(i,D13,nom_de(i),'Banque du dossier · après la validation',cpt(i),'après','La banque du dossier 0633 après la validation des 11 propositions : 5 opérations restent à traiter, 34 sont rapprochées, l’état de rapprochement est recalculé.',reg)
    liens_main(nom_de(i),m,source=('13','N13.4-comptabilite-tenue-par-le-cabinet-banque'),tolere=True)

# ---------- E131 : invitation refusée (page publique)
def e131():
    i='E131'
    s=lire(dep_de(i))
    s=titre(s,'Invitation du cabinet · refusée')
    svg='<svg class="i" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9.75 9.75 4.5 4.5m0-4.5-4.5 4.5M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/></svg>'
    main=('<main class="pub-centre" id="main"><section class="pub-carte"><header class="pub-entete pub-entete--centre"><span class="pub-pastille">%s</span>'
          '<h1 class="pub-titre">Invitation refusée</h1><p class="pub-sous-titre">Invitation refusée : rien n’a été créé.</p></header>'
          '<p class="pub-note">Cabinet Exemple pourra vous envoyer une nouvelle invitation.</p></section></main>')%svg
    s=sub_re(s,r'<main class="pub-centre[^"]*" id="main">.*?</main>',lambda mm:main)
    s=sans_inert(s)
    s=nettoyer_marques(s); s=css_marque(s)
    lis=[nouveau('Invitation du cabinet · refusée','la page que voit la personne invitée après « Refuser l’invitation » : « Invitation refusée : rien n’a été créé. »',C_REFUS),
         ajout('aucun compte ni aucune société n’est créé : la page ne demande ni mot de passe ni code, et ne propose aucun geste',C_REFUS),
         ajout('le cabinet peut renvoyer une invitation, mais pas avant 7 × 24 heures',C_DELAI)]
    s=bande(s,lis)
    ecrire(D13,nom_de(i),s)
    lz(i,D13,nom_de(i),'Invitation du cabinet · refusée',cpt(i),'après','La page publique après le refus de l’invitation : « Invitation refusée : rien n’a été créé. », sans compte ni formulaire.',C_REFUS+' ; '+C_DELAI)

# ---------- E161 / E162 : dossier du Dr A. K. après la réponse
def e161():
    i='E161'
    m=get_main(lire('images-module-13/R13.3-dossier-equipe-proposee.html'))
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('Demande de lien acceptée : le dossier 0388 du Dr A. K. est lié depuis le 03/12/2027.'))
    m=net_str(m)
    lis=[nouveau('Dossier 0388 · après l’acceptation','le dossier du Dr A. K. juste après « Accepter » : il est lié, sans équipe, et PILIQI propose l’équipe',C_ACCEPT),
         ajout('l’acceptation crée le lien et relie le dossier sans équipe : le propriétaire la compose, « aucun rôle ne se donne d’office »',C_ETAT)]
    creer2(dep_de(i),nom_de(i),'Dossier du Dr A. K. · après l’acceptation',lis,main=m,menu='Dossiers')
    lz(i,D13,nom_de(i),'Dossier du Dr A. K. · après l’acceptation',cpt(i),'après','Le dossier 0388 après l’acceptation de la demande de lien : lié, sans équipe, avec l’équipe proposée à valider.',C_ACCEPT+' ; '+C_ETAT)
    liens_main(nom_de(i),m,source=('13','R13.3-dossier-equipe-proposee'),tolere=True)

def e162():
    i='E162'
    m=get_main(lire('images-module-16/N16.1-demande-lien-dr-k-refusee.html'))
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('Demande de lien refusée : le Dr A. K. pourra en faire une nouvelle à partir du 10/12/2027.'))
    m=net_str(m)
    lis=[nouveau('Dossier 0388 · après le refus','le dossier du Dr A. K. juste après « Refuser » : non lié, « Demande refusée », avec la date de la nouvelle demande possible',C_DELAI),
         ajout('le dossier reste ouvert et non lié : la comptabilité est celle du dossier du cabinet, rien ne se supprime',C_ETAT)]
    creer2(dep_de(i),nom_de(i),'Dossier du Dr A. K. · après le refus',lis,main=m,menu='Dossiers')
    lz(i,D13,nom_de(i),'Dossier du Dr A. K. · après le refus',cpt(i),'après','Le dossier 0388 après le refus de la demande de lien : « Demande refusée », nouvelle demande possible à partir du 10/12/2027.',C_DELAI+' ; '+C_ETAT)
    liens_main(nom_de(i),m,source=('16','N16.1-demande-lien-dr-k-refusee'),tolere=True)

# ---------- E163 : retrait d'une invitation envoyée
def e163():
    i='E163'; page=nom_de(i)
    s24=lire('images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html')
    voile=re.search(r'<div class="voile voile--centre">.*?</section></div>',s24,re.S).group(0)
    voile=net_str(voile)
    lis=[nouveau('Dossiers · retirer l’invitation','la confirmation du retrait de l’invitation envoyée à SARL Boulangerie des Quais, depuis « Invitations envoyées »',C_RETIRE),
         ajout('« Retirée, l’invitation prend fin : l’entreprise ne peut plus l’accepter, et aucun lien n’en naît »',C_RETIRE),
         ajout('le retrait est réservé au propriétaire du cabinet',C_PROP)]
    creer2(dep_de(i),page,'Dossiers · retirer l’invitation',lis,voile=voile)
    lz(i,D13,page,'Dossiers · retirer l’invitation',cpt(i),'fenêtre','La confirmation du retrait d’une invitation envoyée par le cabinet, avec l’entreprise invitée, les dates d’envoi et d’expiration.',C_RETIRE+' ; '+C_PROP)
    lien(page,'Fermer','depart'); lien(page,'Annuler','depart'); lien(page,'Retirer l’invitation','13:'+ap(page))
    m=get_main(lire(dep_de(i)))
    m=sub1(m,'Non liés<span class="filtre__nombre">1</span>','Non liés<span class="filtre__nombre">2</span>')
    m=sub1(m,'Invitations envoyées<span class="filtre__nombre">1</span>','Invitations envoyées<span class="filtre__nombre">0</span>')
    m=sub1(m,'<br>Invitation envoyée le 28/11/2027 · expire le 05/12/2027</small>','<br>Invitation retirée le 03/12/2027</small>')
    m=sub1(m,'<span class="pastille pastille--info"><span class="pastille__point"></span>Invitation envoyée</span>','<span class="pastille pastille--neutre"><span class="pastille__point"></span>Non lié</span>')
    m=sub_re(m,r'<li><span class="liste13__icone liste13__icone--attention">(?:<svg(?:(?!</svg>).)*</svg>)?</span><span class="liste13__texte"><span><b>SARL Boulangerie des Quais</b> · jusqu’au 05/12/2027</span>(?:(?!</li>).)*?</li>','')
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('Invitation retirée : l’entreprise ne peut plus l’accepter, et aucun lien n’en naît.'))
    m=net_str(m)
    lis2=[nouveau('Dossiers · après le retrait de l’invitation','la liste des dossiers après le retrait de l’invitation à SARL Boulangerie des Quais : le dossier 0719 reste, non lié',C_ETAT),
          ajout('« Non liés » passe de 1 à 2, « Invitations envoyées » de 1 à 0 ; l’invitation quitte la liste « Invitations envoyées »',C_ETAT),
          ajout('le dossier ne se supprime pas : il redevient non lié, avec les travaux du cabinet',C_ETAT)]
    creer2(dep_de(i),ap(page),'Dossiers · après le retrait de l’invitation',lis2,main=m)
    lz(i,D13,ap(page),'Dossiers · après le retrait de l’invitation',cpt(i),'après','La liste des dossiers après le retrait : le dossier 0719 est « Non lié », l’invitation n’est plus dans « Invitations envoyées ».',C_ETAT+' ; '+C_RETIRE)

# ---------- E117 : redonner l'accès à un membre
def e117():
    i='E117'; page=nom_de(i)
    corps=('<div style="display:grid;gap:14px"><p class="petit13">Sarah V. est là : elle tape elle-même son nouveau mot de passe, ici, sur votre écran. Un membre du cabinet ne se connecte jamais avec son identifiant.</p>'
      '<div class="champ"><label class="champ__libelle" for="champ-nouveau">Nouveau mot de passe, tapé par Sarah V.</label><input class="champ__saisie" id="champ-nouveau" type="password" value="Terreaux-Velo-42" autocomplete="new-password"><p class="champ__aide">Au moins 8 caractères, dont trois des quatre sortes (majuscules, minuscules, chiffres, caractères spéciaux), ou au moins 15 caractères ; jamais l’identifiant, ni un seul caractère répété, ni une suite de chiffres.</p></div>'
      +al('attention','Toutes les sessions de Sarah V. se ferment aussitôt ; elle se reconnecte avec son nouveau mot de passe.')+
      '<div class="champ"><label class="champ__libelle" for="q-code">Votre code de double authentification (propriétaire)</label><input class="champ__saisie champ__saisie--code" id="q-code" type="text" inputmode="numeric" value="" placeholder="6 chiffres" autocomplete="off"><p class="champ__aide">Double authentification : le code change toutes les 30 secondes.</p></div></div>')
    voile=fenetre('Redonner l’accès','Sarah V. · membre du cabinet · 25849031','cle',corps,'Redonner l’accès','cle')
    reg=C_REDONNE+' ; '+C_PRES+' ; '+C_SESS
    lis=[nouveau('Membres · redonner l’accès','la fenêtre « Redonner l’accès » à Sarah V., en sa présence : elle tape elle-même son nouveau mot de passe, le propriétaire confirme avec son code',reg),
         ajout('pas de choix « n’est pas là » : un membre du cabinet doit être présent, son identifiant ne devient jamais son mot de passe',C_PRES)]
    creer2(dep_de(i),page,'Membres · redonner l’accès',lis,voile=voile)
    lz(i,D13,page,'Membres · redonner l’accès',cpt(i),'fenêtre','La fenêtre « Redonner l’accès » à un membre du cabinet, en sa présence : nouveau mot de passe tapé par le membre, code du propriétaire.',reg)
    lien(page,'Fermer','depart'); lien(page,'Annuler','depart'); lien(page,'Redonner l’accès','13:'+ap(page))
    m=get_main(lire(dep_de(i)))
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('L’accès de Sarah V. est redonné avec le mot de passe choisi devant vous ; toutes ses sessions sont fermées.'))
    m=net_str(m)
    lis2=[nouveau('Membres · après le nouvel accès','la fiche de Sarah V. après « Redonner l’accès » : son accès est redonné, ses sessions sont fermées',reg),
          ajout('le bandeau de réussite : « L’accès de Sarah V. est redonné avec le mot de passe choisi devant vous ; toutes ses sessions sont fermées. »',C_SESS)]
    creer2(dep_de(i),ap(page),'Membres · après le nouvel accès',lis2,main=m)
    lz(i,D13,ap(page),'Membres · après le nouvel accès',cpt(i),'après','La fiche de Sarah V. après le nouvel accès : bandeau de réussite, sessions fermées.',reg)

# ---------- E195 : noter la date de fin de la relation
def e195():
    i='E195'; page=nom_de(i)
    corps=('<div style="display:grid;gap:14px"><p class="petit13">Le lien avec SARL Café Rivoli (dossier 0731) a pris fin le 30/11/2027 à l’initiative du client. Le dossier reste dans vos dossiers, en lecture.</p>'
      '<div class="champ"><label class="champ__libelle" for="date-fin">Date de fin de la relation</label><input class="champ__saisie" id="date-fin" type="text" value="30/11/2027" inputmode="numeric" placeholder="JJ/MM/AAAA"><p class="champ__aide">La vigilance anti-blanchiment du dossier se garde cinq ans après cette date, puis s’efface.</p></div></div>')
    voile=fenetre('Noter la date de fin de la relation','SARL Café Rivoli · dossier 0731','calendrier',corps,'Noter la date','calendrier')
    lis=[nouveau('Accueil · noter la date de fin de la relation','la fenêtre « Noter la date » du propriétaire pour SARL Café Rivoli, dont le lien est terminé : la date de fin de la relation et ce qu’elle décide',C_FIN),
         ajout('« La vigilance anti-blanchiment du dossier se garde cinq ans après cette date, puis s’efface »',C_FIN)]
    creer2(dep_de(i),page,'Accueil · noter la date de fin de la relation',lis,voile=voile)
    lz(i,D13,page,'Accueil · noter la date de fin de la relation',cpt(i),'fenêtre','La fenêtre qui note la date de fin de la relation avec un client dont le lien est terminé.',C_FIN)
    lien(page,'Fermer','depart'); lien(page,'Annuler','depart'); lien(page,'Noter la date','13:'+ap(page))
    m=get_main(lire(dep_de(i)))
    m=sub1(m,'<span class="chiffre__valeur">44</span>','<span class="chiffre__valeur">43</span>')
    m=sub1(m,'<span class="verif-compte">44</span>','<span class="verif-compte">43</span>')
    m=sub1(m,'Tout<span class="filtre__nombre">44</span>','Tout<span class="filtre__nombre">43</span>')
    m=sub1(m,'Pour information<span class="filtre__nombre">14</span>','Pour information<span class="filtre__nombre">13</span>')
    m=sub1(m,'<span class="on">Tous les dossiers<small>44</small></span>','<span class="on">Tous les dossiers<small>43</small></span>')
    m=sub1(m,'<span>Café Rivoli<small>1</small></span>','')
    m=sub_re(m,r'<li>(?:(?!</li>).)*?Le lien avec <b>Café Rivoli</b>(?:(?!</li>).)*?Noter la date</a></span></li>','')
    m=sub1(m,'<div class="page-m1">','<div class="page-m1">'+alerte_ok('Date de fin de la relation notée pour SARL Café Rivoli : 30/11/2027. La vigilance du dossier se garde jusqu’au 30/11/2032.'))
    m=net_str(m)
    lis2=[nouveau('Accueil · après la date de fin de la relation','l’accueil du propriétaire après « Noter la date » : l’entrée de Café Rivoli quitte l’« À faire »',C_FIN),
          ajout('« À faire » passe de 44 à 43 et « Pour information » de 14 à 13 ; la puce « Café Rivoli » disparaît',C_FIN),
          ajout('la vigilance se garde jusqu’au 30/11/2032, cinq ans après la date notée',C_FIN)]
    creer2(dep_de(i),ap(page),'Accueil · après la date de fin de la relation',lis2,main=m)
    lz(i,D13,ap(page),'Accueil · après la date de fin de la relation',cpt(i),'après','L’accueil après la date notée : l’entrée de SARL Café Rivoli a quitté l’« À faire », qui passe à 43.',C_FIN)

# ---------- E282 : désignation d'un autre cabinet
def e282():
    i='E282'
    m=get_main(lire(dep_de(i)))
    bloc=('<p class="cab13-sous" style="margin-top:0">Demande envoyée</p><ul class="cab13-liste" style="margin-top:0"><li><div><b>Cabinet Voisin</b><small>SIREN 007 479 900 · demande envoyée le 03/12/2027</small></div>'
          '<span class="cab13-etat cab13-etat--att">Attend l’acceptation, jusqu’au 10/12/2027</span></li></ul>'
          '<p class="cab13-note">Le lien naît quand le propriétaire du cabinet accepte, dans les 7 jours. Jusque-là, Cabinet Exemple reste votre cabinet lié.</p>')
    m=sub1(m,'<div class="sb"><span class="fi-in pg-recherche">','<div class="sb">'+bloc+'<span class="fi-in pg-recherche">')
    m=sub1(m,'</header><div class="fi-stack">','</header>'+alerte_ok('Demande envoyée à Cabinet Voisin : le lien naît quand son propriétaire l’accepte, dans les 7 jours.')+'<div class="fi-stack">')
    m=net_str(m)
    reg=C_DESIGNE+' ; '+C_UN
    lis=[nouveau('Cabinet comptable · après la désignation','la page « Cabinet comptable » après « Désigner ce cabinet » : la demande envoyée à Cabinet Voisin attend son acceptation',reg),
         ajout('le lien avec Cabinet Voisin ne naît qu’à l’acceptation du propriétaire de ce cabinet, dans les 7 × 24 heures : jusque-là, Cabinet Exemple reste lié (la fenêtre d’avant disait qu’il perdait « tout accès aussitôt »)',C_DESIGNE)]
    creer2(dep_de(i),nom_de(i),'Cabinet comptable · après la désignation',lis,main=m)
    lz(i,D13,nom_de(i),'Cabinet comptable · après la désignation',cpt(i),'après','La page « Cabinet comptable » après la désignation de Cabinet Voisin : demande envoyée le 03/12/2027, expire le 10/12/2027, Cabinet Exemple toujours lié.',reg)

if __name__=='__main__':
    e099(); e130(); e083(); e131(); e161(); e162(); e163(); e117(); e195(); e282()
    print('ok')
