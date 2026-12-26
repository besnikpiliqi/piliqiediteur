import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
e=ecran('E055'); d=e['depart']; nomp=e['page_nouvelle']
BASE='images-module-26b/N26.22-administration-societe-cabinet-page-comptes.html'
hap=lire(ecran('E089')['depart']['chemin'])  # modèle S. Haddad : cartes de la page d'accueil de la société
hm=main_de(hap)
avatar_svg=re.search(r'<h3><svg(?:(?!<h3>).)*?</svg> À faire</h3>',hm,re.S).group(0)
vsvg=re.search(r'<h3>(<svg(?:(?!<h3>).)*?</svg>) Vérification de la société</h3>',hm,re.S).group(1)
esvg=re.search(r'<h3>(<svg(?:(?!<h3>).)*?</svg>) Vos établissements</h3>',hm,re.S).group(1)
p=Page(BASE)
p.titre('Administration de la société du cabinet · Claire D.')
p.retirer_pop().nettoyer().css_marque()
p.css_manquant(ecran('E089')['depart']['chemin'],'w20b-css-soc')
R1='tableau-de-bord.md l. 62'; R2='tableau-de-bord.md l. 90'
interne=('<header class="fi-hd"><div class="tt"><h1>Cabinet Exemple</h1></div></header><div class="fi-stack">'
 '<section class="fi-sec nohd"><div class="sb"><div class="pg-bienvenue"><span class="av av-soc" title="Claire D. · Propriétaire · Cabinet Exemple">CD</span><div class="t"><h2>Bonjour Claire D.</h2><p>Propriétaire de Cabinet Exemple</p></div><button class="fi-btn gray" data-a="umout" type="button">'+re.search(r'<button class="fi-btn gray" data-a="umout" type="button">(<svg.*?</svg>)',hm,re.S).group(1)+'Déconnexion</button></div></div></section>'
 '<section class="fi-sec pg-sec-ic"><div class="sh2"><div class="tt">'+avatar_svg+'</div></div><div class="sb"><ul class="pg-afaire">'
 '<li data-a-faire="plateforme_agreee"><div class="t"><div class="hd"><span class="fi-badge danger">Urgent</span><span class="gr">Facture électronique</span></div><p class="ph">Votre société doit émettre ses factures par une plateforme agréée depuis le 01/09/2027 : connectez-la.</p></div><button class="fi-btn sm" data-a="afgo" type="button">Connecter</button></li>'
 '<li data-a-faire="mots_de_passe"><div class="t"><div class="hd"><span class="fi-badge gray">Pour information</span><span class="gr">Équipe</span></div><p class="ph">1 compte a encore son identifiant pour mot de passe : il n’ouvre son compte que depuis un poste reconnu de l’établissement.</p></div><button class="fi-btn gray sm" data-a="afgo" type="button">Voir</button></li>'
 '</ul></div></section>'
 '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>'+vsvg+' Vérification de la société</h3></div></div><div class="sb"><p>Votre société est validée.</p><p>SIREN : 009900119</p></div></section>'
 '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>'+esvg+' Vos établissements</h3></div></div><div class="sb"><div class="pg-tw"><table class="pg-t"><thead><tr><th>Établissement</th><th>SIRET</th><th>État</th></tr></thead><tbody>'
 '<tr><td><b>Cabinet Exemple · Lyon 2e</b></td><td>00990011900016 · établissement vérifié</td><td><span class="fi-badge info">Ouvert</span></td></tr>'
 '<tr><td><b>Cabinet Exemple · Lyon 7e</b></td><td>00990011900024 · établissement vérifié</td><td><span class="fi-badge info">Ouvert</span></td></tr>'
 '</tbody></table></div></div></section></div>')
p.main_remplacer(interne)
p.nav_on('Tableau de bord')
p.bande([
 li_nouveau('Administration de la société du cabinet, vue par Claire D., propriétaire','le tableau de bord de l’espace de la société de Cabinet Exemple, que « Ouvrir l’administration de la société » ouvre dans le même onglet',R2),
 li_ajout('« À faire » : les 2 entrées que le bloc « Votre société » compte, dont 1 urgente ; l’urgente dit que la société doit émettre ses factures par une plateforme agréée et la connecter',R2+' ; '+R1),
 li_ajout('le menu est celui de la société d’un cabinet : ni « Cabinet comptable » ni « Avec votre cabinet » ; le cabinet n’est le client de personne, et sa société ne lit que ses propres établissements','ecrans.md l. 103'),
])
p.ecrire(e['dossier'],nomp)
lien(nomp,'Connecter','23:N23.5-integrations-proprietaire')
lien(nomp,'Voir','2b:N13-aide-et-contact-recuperation') if False else lien(nomp,'Voir','26b:N26.22-administration-societe-cabinet-page-comptes')
lien(nomp,'Déconnexion','2:C1-connexion')
sauver_liens('e055')
print(nomp)
