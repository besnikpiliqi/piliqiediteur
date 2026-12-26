import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
CPT='CM C. Martin Expert-comptable déclaré · SAS Mobile Express'
depart='images-module-11/C11.1-fec-de-l-expert-comptable-declare.html'
ref=main_de(nettoyer(lire('images-module-11/N11.15-a-faire-passage-au-reel-formule.html')))
# en-tête « À faire » de la page de R. Lemoine (icône comprise)
i=ref.index('<section class="fi-sec pg-sec-ic">'); j=ref.index('<div class="liste-cartes">',i)
ENTETE_FAIRE=ref[i:j]
def carte(pastille,texte,label):
    return ('<section class="carte-afaire" aria-label="%s"><span class="carte-afaire__icone carte-afaire__icone--info">%s</span><div class="carte-afaire__corps"><div class="carte-afaire__tete"><span class="pastille pastille--info"><span class="pastille__point"></span>%s</span></div><p class="carte-afaire__texte">%s</p></div></section>'
            %(label,ICO_FEN,pastille,texte))
faire=ENTETE_FAIRE+'<div class="liste-cartes">'+''.join([
 carte('Pièces','<b>4 pièces</b> à traiter en novembre 2027.','Pièces à traiter'),
 carte('Réponse','<b>1 réponse reçue</b> du client à une question.','Réponse reçue'),
 carte('Charges','<b>3 charges</b> attendent votre validation.','Charges à valider'),
 carte('TVA','<b>Crédit de TVA de départ</b> à vérifier.','Crédit de TVA de départ'),
])+'</div></section>'
def lig(e,n,rd,ret):
    return '<tr><td data-l="Établissement">%s</td><td class="r" data-l="Factures à encaisser">%s</td><td class="r" data-l="Restant dû">%s €</td><td class="r" data-l="En retard">%s</td></tr>'%(e,n,rd,ret)
enc=('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Factures à encaisser</h3></div></div><div class="sb"><div class="pg-tw"><table class="pg-t"><thead><tr><th>Établissement</th><th class="r">Factures à encaisser</th><th class="r">Restant dû</th><th class="r">En retard</th></tr></thead><tbody>'
 +lig('Paris 11e · Oberkampf','10','1\u202f343,62','165,32 € · 3 factures')
 +lig('Montreuil · Croix-de-Chavaux','10','611,15','185,45 € · 1 facture')
 +lig('Vincennes · Château','6','3\u202f955,51','126,49 € · 1 facture')
 +'</tbody></table></div><p class="pg-gris pg-mt">Seulement le nombre, le restant dû et le retard : ni nom de client, ni numéro de document.</p></div></section>')
part=('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Part des pièces traitées</h3></div></div><div class="sb"><p>Pièces traitées en novembre : <b>8 sur 12</b></p><span class="jauge" role="img" aria-label="8 pièces traitées sur 12"><span class="jauge__barre" style="width:67%"></span></span></div></section>')
bienv=('<section class="fi-sec nohd"><div class="sb"><div class="pg-bienvenue"><span class="av av-soc" title="C. Martin · Expert-comptable déclaré · SAS Mobile Express">CM</span><div class="t"><h2>Bonjour C. Martin</h2><p>Expert-comptable déclaré de MOBILE EXPRESS</p></div></div></div></section>')
M='<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>MOBILE EXPRESS</h1></div></header><div class="fi-stack">'+bienv+faire+enc+part+'</div></main>'
P='N11.1-accueil-societe-vu-expert-comptable-declare-c-ma'
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Bonjour · expert-comptable déclaré')
a=nav_on(a,'Bonjour')
a=remplacer_main(a,M)
a=bande(a,[
 li_nouveau('Bonjour · expert-comptable déclaré','la page « Bonjour » de C. Martin dans l’espace de la société : son « À faire », les factures à encaisser de chaque établissement sans nom de client, la part des pièces traitées du mois','cabinets.md l. 80'),
 li_ajout('« À faire » : pièces à traiter du mois, réponse reçue du client, charges à valider, crédit de TVA de départ à vérifier (ce dernier parce qu’il voit la TVA de la société) (cabinets.md l. 80).'),
 li_ajout('factures à encaisser des trois établissements de la déclaration : le nombre, le restant dû et le retard, jamais un nom de client ni un numéro de document ; ni chiffre clé ni graphique (cabinets.md l. 80 ; cabinets.md l. 79).'),
 li_ajout('les nombres de pièces (4 à traiter, 8 sur 12 traitées), de charges (3) et de réponses (1) sont des exemples inventés pour cette page.'),
])
ecrire(DOS,P,a)
enreg('E155',DOS,P,'Bonjour · expert-comptable déclaré',CPT,'menu','La page « Bonjour » de C. Martin : « À faire », factures à encaisser par établissement sans nom de client, part des pièces traitées.','cabinets.md l. 79 ; cabinets.md l. 80')
enregistrer_liens(); enregistrer_crees()
