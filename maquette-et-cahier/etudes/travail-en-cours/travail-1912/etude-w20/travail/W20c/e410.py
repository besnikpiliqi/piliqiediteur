import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
DEP='images-module-26/N26.2-maintenance-bandeau-etablissement-outre-mer.html'
NOM='N26.2-ecran-coordonnees-menu-pl-p-lucien-responsable-e'
def corps(tel,mail,alerte=''):
    s=lire(DEP)
    m=main_de(nettoie(s))
    bd=re.search(r'<div class="fi-banner.*?</div></div>',m,flags=re.S).group(0)
    return ('<main class="main" id="main">'+bd+'<header class="fi-hd"><div class="tt"><h1>Coordonnées</h1></div></header><div class="fi-stack">'+alerte+
     '<form class="fi-form pg-stack" novalidate=""><section class="fi-sec"><div class="sh2"><div class="tt"><h3>Établissement</h3><p>Nom, SIRET et adresse sont ceux du répertoire Sirene : ils se lisent ici sans se changer.</p></div></div><div class="sb"><dl class="fi-il" style="--cols:2">'
     '<div><dt>Nom</dt><dd>Fort-de-France · Martinique</dd></div><div><dt>SIRET</dt><dd>007 788 995 00073</dd></div>'
     '<div><dt>Adresse</dt><dd>12 rue Victor Schœlcher</dd></div><div><dt>Code postal et commune</dt><dd>97200 Fort-de-France</dd></div>'
     '<div><dt>Territoire</dt><dd>Martinique</dd></div></dl></div></section>'
     '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Contact imprimé sur les documents</h3><p>Ces coordonnées figurent en tête des factures, des devis et des avoirs de l’établissement.</p></div></div><div class="sb"><div class="fi-grid full" style="--cols:2">'
     '<label class="fi-fld"><span class="lb">Téléphone</span><span class="fi-in"><input autocomplete="off" inputmode="tel" maxlength="30" name="tel" type="text" value="%s"/></span></label>'
     '<label class="fi-fld"><span class="lb">Adresse e-mail</span><span class="fi-in"><input autocomplete="off" inputmode="email" maxlength="255" name="mail" type="text" value="%s"/></span></label></div>'
     '<div class="pg-btns" style="margin-top:16px"><button class="fi-btn" type="submit">Enregistrer</button></div></div></section></form></div></main>')%(tel,mail)
R='societe-et-etablissements.md l. 46 et l. 96 ; documents-de-vente.md l. 62'
def fait(nom,tel,mail,alerte,lis,titre_e):
    s=base(DEP,titre_e)
    s=remplace_main(s,corps(tel,mail,alerte)); s=menu_on(s,'Coordonnées')
    if alerte and '.alerte--ok{' not in s: s=css(s,CSS_OK)
    s=fixc(s); s=bande(s,lis); ecrire('images-module-26',nom,s)
fait(NOM,'05 96 70 12 34','fort-de-france@maisonferrand.example','',
 [nouveau('Coordonnées de l’établissement','l’écran « Coordonnées » du menu, vu par P. Lucien, responsable de Fort-de-France · Martinique : l’identité de l’établissement en lecture seule, puis le téléphone et l’adresse e-mail imprimés sur ses documents',R),
  ajout('nom, SIRET, adresse, commune et territoire sont ceux du répertoire Sirene, montrés en lecture seule (societe-et-etablissements.md l. 46).'),
  ajout('les coordonnées sont un réglage local de l’établissement, que son responsable change ; elles figurent en tête de ses documents (societe-et-etablissements.md l. 96 ; documents-de-vente.md l. 62 ; comptes-et-equipe.md l. 50).'),
  ajout('le bandeau de maintenance annoncée de la page de départ reste affiché (administration-de-l-editeur.md, maintenance).')],'Coordonnées · responsable de Fort-de-France')
fait(NOM+'-apres','05 96 70 12 34','fort-de-france@maisonferrand.example',ok_alerte('Coordonnées enregistrées.'),
 [nouveau('Coordonnées de l’établissement · enregistrées','l’écran « Coordonnées » après « Enregistrer » : un message bref dit que les coordonnées sont enregistrées',R),
  ajout('le téléphone et l’adresse e-mail enregistrés restent dans les champs (societe-et-etablissements.md l. 96).')],'Coordonnées enregistrées · responsable de Fort-de-France')
liens(NOM,('Enregistrer','26:'+NOM+'-apres'),('Téléphone','affichage'),('Adresse e-mail','affichage'))
print('ok')
