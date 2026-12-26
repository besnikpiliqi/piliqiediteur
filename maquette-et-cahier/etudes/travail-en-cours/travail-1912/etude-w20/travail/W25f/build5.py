import re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25f')
from lib import *
DEP='images-module-26/N26.21-menu-compte-ouvert-vu-operateur-editeur.html'
dep=rd(DEP); mod=rd('images-module-2b/P15-profil-appareils-connexions.html')
def svgs(h):
    return re.findall(r'<svg.*?</svg>',h,flags=re.S)
# icônes du modèle P15 par titre de carte
def ico_carte(t):
    m=re.search(r'<h2 class="carte__titre">(<svg(?:(?!</svg>).)*</svg>)'+re.escape(t),mod,flags=re.S)
    return m.group(1) if m else ''
def lab_ico(t):
    return ico_carte(t)
# icônes de boutons du modèle
def btn_ico(txt):
    m=re.search(r'<a class="bouton [^"]*" href="#">(<svg(?:(?!</svg>).)*</svg>)'+re.escape(txt),mod,flags=re.S)
    return m.group(1) if m else ''
IC_NOM=re.search(r'<label class="champ__libelle" for="nom">(<svg(?:(?!</svg>).)*</svg>)',mod,flags=re.S).group(1)
IC_MAIL=re.search(r'<label class="champ__libelle" for="email">(<svg(?:(?!</svg>).)*</svg>)',mod,flags=re.S).group(1)
poste_ico=re.search(r'<span class="poste__icone">(<svg.*?</svg>)</span>',mod,flags=re.S).group(1)
etat_ico=re.search(r'<span class="etat-securite__icone">(<svg.*?</svg>)</span>',mod,flags=re.S).group(1)
alerte_ico=re.search(r'<div class="alerte alerte--info" role="alert">(<svg.*?</svg>)',mod,flags=re.S).group(1)
ic_enreg=btn_ico('Enregistrer') or btn_ico('Changer le mot de passe')
ic_mdp=btn_ico('Changer le mot de passe'); ic_app=btn_ico('Changer d’application'); ic_dec=btn_ico('Déconnecter')
ic_dec_tous=btn_ico('Déconnecter tous les autres appareils')
def titre(t): return '<h2 class="carte__titre">%s%s</h2>'%(ico_carte(t),t)
def ligne(quand,det,pill,cls='ok'):
    return '<li class="connexion"><span class="connexion__quand">%s</span><span class="connexion__detail">%s</span><span class="pastille pastille--%s pastille--petite"><span class="pastille__point"></span>%s</span></li>'%(quand,det,cls,pill)
SUB='font:700 12px/16px var(--f-b);letter-spacing:.06em;text-transform:uppercase;color:var(--tx2)'
main=('<main class="main" id="main"><div class="nouveau-ecran"><p class="p25-mob"><b>Opérateur A</b> · Administrateur de l’éditeur · Session jusqu’à 17:42 · <a href="#">Déconnexion</a></p>'
 '<div class="page-m1"><header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">Votre profil</h1></div><p class="entete-page__sous-titre">Administrateur de l’éditeur · Espace de l’éditeur</p></div></header>'
 '<div class="cartes-deux"><div style="display:grid;gap:20px">'
 # compte
 '<section class="carte"><div class="carte__tete">'+titre('Votre compte')+'</div><div class="identite-profil"><span class="avatar avatar--grand avatar--administrateur">OA</span><div class="identite-profil__textes"><p class="identite-profil__nom">Opérateur A</p><div><span class="etiquette-role etiquette-role--administrateur">Administrateur de l’éditeur</span></div></div></div>'
 '<ul class="liste-donnees" style="margin-top:16px"><li><span>Votre identifiant de connexion</span><b class="nombre-fixe">58 204 virgule</b></li><li><span>Connexion précédente</span><b>03/12/2027 à 09:19</b></li></ul></section>'
 # nom
 '<section class="carte"><div class="carte__tete">'+titre('Votre nom')+'</div><div class="champ champ--large"><label class="champ__libelle" for="nom">'+IC_NOM+'Nom</label><input class="champ__saisie" id="nom" name="nom" type="text" value="Opérateur A" aria-describedby="nom-aide"><p class="champ__aide" id="nom-aide">Il s’affiche dans votre espace. Un changement de nom ne réécrit aucune ligne déjà inscrite au journal de l’éditeur.</p></div><div class="carte__pied"><a class="bouton bouton--principal" href="#">'+ic_enreg+'Enregistrer</a></div></section>'
 # adresse
 '<section class="carte"><div class="carte__tete">'+titre('Adresse e-mail de connexion').replace('Adresse e-mail de connexion','Adresse e-mail')+'</div><div class="champ champ--large"><label class="champ__libelle" for="email">'+IC_MAIL+'Adresse e-mail</label><input class="champ__saisie" id="email" name="email" type="email" value="operateur.a@exemple.fr" aria-describedby="email-aide"><p class="champ__aide" id="email-aide">Elle reçoit les alertes de sécurité de votre compte. Elle ne sert pas à vous connecter : vous vous connectez avec votre identifiant, votre mot de passe et le code de l’application.</p></div><div class="carte__pied"><a class="bouton bouton--principal" href="#">'+ic_enreg+'Enregistrer</a></div></section>'
 '</div><div style="display:grid;gap:20px">'
 # mot de passe
 '<section class="carte"><div class="carte__tete">'+titre('Mot de passe')+'</div><div class="ligne-reglage"><div class="ligne-reglage__textes"><span class="ligne-reglage__nom">Votre mot de passe</span><span class="ligne-reglage__detail">Modifié le 08/03/2027, à changer chaque année et à tout soupçon. Au moins 8 caractères, dont trois sortes, ou 15 caractères sans autre règle ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres, ni un mot de passe courant.</span></div><a class="bouton bouton--secondaire" href="#">'+ic_mdp+'Changer le mot de passe</a></div></section>'
 # double authentification
 '<section class="carte"><div class="carte__tete">'+titre('Double authentification')+'</div><div class="etat-securite etat-securite--ok"><span class="etat-securite__icone">'+etat_ico+'</span><div class="etat-securite__textes"><span class="etat-securite__nom">Double authentification : en service</span><span class="etat-securite__detail">Application d’authentification réglée le 08/03/2027. Aucun code de secours : si vous perdez votre application, une nouvelle invitation remplace votre compte.</span></div><span class="pastille pastille--ok"><span class="pastille__point"></span>En service</span></div>'
 '<p class="pub-note" style="margin:0">Exigée dans l’espace de l’éditeur : elle ne se désactive pas. Le code se redemande pour chaque geste grave et chaque approbation.</p><div class="carte__pied"><a class="bouton bouton--secondaire" href="#">'+ic_app+'Changer d’application</a></div></section>'
 # appareils et connexions
 '<section class="carte"><div class="carte__tete">'+titre('Vos appareils et connexions')+'</div><div style="display:grid;gap:14px"><h3 class="carte__sous-titre" style="margin:0;'+SUB+'">Connectés maintenant</h3><ul class="liste-postes">'
 '<li class="poste"><span class="poste__icone">'+poste_ico+'</span><span class="poste__textes"><span class="poste__nom">Ordinateur · Firefox · Windows<span class="pastille pastille--accent pastille--petite"><span class="pastille__point"></span>Cet appareil</span></span><span class="poste__detail">Active maintenant</span></span></li>'
 '<li class="poste"><span class="poste__icone">'+poste_ico+'</span><span class="poste__textes"><span class="poste__nom">Ordinateur · Chrome · macOS</span><span class="poste__detail">Dernière activité il y a 4 minutes</span></span><a class="bouton bouton--discret bouton--petit" href="#">'+ic_dec+'Déconnecter</a></li></ul>'
 '<div class="carte__pied" style="border:0;padding:0;margin-top:0"><a class="bouton bouton--secondaire" href="#">'+ic_dec_tous+'Déconnecter tous les autres appareils</a></div>'
 '<h3 class="carte__sous-titre" style="margin:8px 0 0;'+SUB+'">Vos 20 dernières connexions</h3><ul class="liste-connexions">'
 +ligne('03/12/2027 à 09:42','Ordinateur · Firefox · Windows','Réussie')
 +ligne('03/12/2027 à 09:19','Ordinateur · Chrome · macOS','Réussie')
 +ligne('02/12/2027 à 16:48','Ordinateur · Firefox · Windows','Réussie')
 +ligne('02/12/2027 à 08:52','Ordinateur · Firefox · Windows','Code refusé','danger')
 +ligne('02/12/2027 à 08:51','Ordinateur · Firefox · Windows','Réussie')
 +'</ul><div class="alerte alerte--info" role="alert">'+alerte_ico+'<div class="alerte__texte"><p>Une connexion que vous ne reconnaissez pas ? Changez votre mot de passe, puis déconnectez les autres appareils.</p></div></div></div></section>'
 '</div></div></div></div></main>')
main=main.replace('58 204 virgule','58 204 713')
s=dep
s=s.replace('class="ni on"','class="ni"')
i,j=main_of(s)
s=s[:i]+main+s[j:]
# menu du compte fermé : on retire la fenêtre du menu
k=s.index('<div class="pop wide" id="pop"'); e=s.index('</div></div></div></body>')  # fin de pop
pop_end=s.index('</div></div>',s.index('Déconnexion</button>',k))+12
s=s[:k]+s[pop_end:]
s=set_title(s,'Votre profil · PILIQI')
s=set_aside(s,[
 '<li><b class="marque marque--nouveau">Nouvel écran</b> · Votre profil · Opérateur A : le profil du compte d’un administrateur de l’éditeur, sous l’en-tête et le menu de l’espace de l’éditeur, ouvert par « Votre profil » du menu du compte (ecrans.md l. 75 ; connexion-et-securite.md l. 53).</li>',
 '<li><b>Ajout</b> · nom, identifiant de connexion (8 chiffres, qui se lit et ne se modifie pas), connexion précédente, adresse e-mail et mot de passe, que le compte change lui-même (connexion-et-securite.md l. 19, l. 53 et l. 62 ; administration-de-l-editeur.md l. 27 pour le mot de passe changé chaque année ; le mot de passe actuel se donne dans la fenêtre du geste).</li>',
 '<li><b>Ajout</b> · double authentification en service, exigée dans l’espace de l’éditeur donc sans désactivation ; sans « Générer de nouveaux codes » : un opérateur n’a aucun code de secours, une nouvelle invitation remplace son compte ; « Changer d’application » demande le mot de passe actuel et un code (administration-de-l-editeur.md l. 24, l. 26 et l. 28 ; connexion-et-securite.md l. 33 et l. 36).</li>',
 '<li><b>Ajout</b> · « Vos appareils et connexions » : appareils connectés avec « Déconnecter », « Déconnecter tous les autres appareils » et les dernières connexions, réussies ou non ; sans appareil de confiance, ni poste reconnu, ni « Rester connecté », que le compte d’un opérateur n’a pas (administration-de-l-editeur.md l. 24 ; connexion-et-securite.md l. 58).</li>'])
css=css_manquant(dep,mod,main)
s=add_css(s,css)
wr('images-module-26/N26.21-profil-operateur-editeur.html',s)
print(len(s),'css+',len(css))
