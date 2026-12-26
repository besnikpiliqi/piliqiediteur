import re,sys
sys.path.insert(0,'.')
from lib import *

# ---- helpers communs
def _svg_alerte(fichier,cls):
    s=lire(fichier)
    m=re.search(r'<div class="alerte %s"[^>]*>(<svg.*?</svg>)'%cls,s,re.S)
    return m.group(1)
SV_ATT=_svg_alerte('images-module-1/N1-retirer-compte-societe-confirmation.html','alerte--attention')
SV_INFO=_svg_alerte('images-module-1/N1-retirer-compte-societe-confirmation.html','alerte--info')
def al(cls,texte):
    return '<div class="alerte alerte--%s" role="%s">%s<div class="alerte__texte"><p>%s</p></div></div>'%(cls,'alert' if cls=='attention' else 'status',SV_ATT if cls=='attention' else SV_INFO,texte)

def creer2(dep,nom,titre_,lis,main=None,voile=None,menu=None):
    s=lire(dep)
    s=titre(s,titre_)
    s=sans_inert(s)
    if voile is None: s=sans_fenetre(s)
    if main is not None: s=main_inner(s,main)
    if menu: s=menu_on(s,menu)
    if voile: s=avec_fenetre(s,voile)
    s=nettoyer_marques(s); s=css_marque(s); s=bande(s,lis)
    ecrire(D13,nom,s)
    return s
D13='images-module-13'
def nom_de(i): return BYID[i]['page_nouvelle']
def dep_de(i): return BYID[i]['depart']['chemin']
def cpt(i): return BYID[i]['depart']['compte']

# ---- cabinet déclaré (page E13.2-ajouter-une-personne, compte J. Masson)
DEP_AP='images-module-1d/images-module-13-E13.2-ajouter-une-personne.html'
MAIN_AP=get_main(lire(DEP_AP))
MAIL={'Hélène M.':'h.mercier@cabinet-voisin.example','Jean P.':'j.petit@cabinet-voisin.example','Camille T.':'c.thomas@cabinet-voisin.example','Yann G.':'y.garcia@cabinet-voisin.example','Sophie L.':'s.laurent@cabinet-voisin.example'}
def btns(*l): return ''.join('<button class="cab13-btn" type="button">%s</button>'%x for x in l)
def maj_personne(m,nom,etat_cls,etat_txt,boutons,mail=None):
    pat=r'(<li><span class="av13"[^>]*>[^<]*</span><div><b>%s</b><small>)([^<]*)(</small></div>)<span class="cab13-etat[^"]*">[^<]*</span></li>(<li style="padding-top:0;background:none"><div style="grid-column:1"></div><span style="display:flex;flex-wrap:wrap;gap:6px">).*?(</span></li>)'%re.escape(nom)
    def f(mm):
        petit=mm.group(2)
        if mail: petit=petit.replace(MAIL[nom],mail)
        return mm.group(1)+petit+mm.group(3)+'<span class="cab13-etat%s">%s</span></li>'%(etat_cls,etat_txt)+mm.group(4)+boutons+mm.group(5)
    return sub_re(m,pat,f)
def avec_bandeau(m,texte):
    return sub_re(m,r'(</header>)(<div class="fi-stack">)',lambda mm:mm.group(1)+alerte_ok(texte)+mm.group(2))
LIEN7='Lien envoyé le 03/12/2027, expire le 10/12/2027'
C_GESTES=R('cabinets.md','Tant que la déclaration attend son cabinet, le propriétaire seul suspend')
C_SESS=R('comptes-et-equipe.md','Suspension et retrait : la suspension ou le retrait d\'un compte ferme')
C_RETIRE=R('comptes-et-equipe.md','Un compte retiré garde son rôle et son établissement')
C_LIEN7=R('cabinets.md','PILIQI envoie à cette adresse un lien valable 7 jours')
C_DERN=R('cabinets.md','La déclaration naît avec sa première personne')
C_2FA=R('connexion-et-securite.md','Confirmation par code')if False else None

def code(aide): return champ_code('',aide)
def ligne_ident(nom): return '<p class="fi-desc"><b>%s</b> · %s</p>'%(nom,MAIL[nom])
SOUS='Cabinet Voisin · expert-comptable déclaré'

def groupe(i,nom,verbe_titre,icone,tonalite,danger,corps,bouton,bouton_ico,etat,boutons_apres,titre_win,titre_ap,bandeau,regles,texte_fen,texte_ap,mail=None,sous_titre=SOUS,extra_ajout_fen=None,extra_ajout_ap=None):
    page=nom_de(i)
    voile=fenetre(verbe_titre,sous_titre,icone,corps,bouton,bouton_ico,tonalite=tonalite,danger=danger,role='alertdialog' if danger else 'dialog')
    lis=[nouveau(titre_win,texte_fen,regles),
         ajout('le code de double authentification du propriétaire : « Chaque geste ci-dessus demande votre code de double authentification »',R('cabinets.md','Tant que la déclaration attend son cabinet, le propriétaire seul suspend'))]+(extra_ajout_fen or [])
    creer2(dep_de(i),page,titre_win,lis,voile=voile)
    lz(i,D13,page,titre_win,cpt(i),'fenêtre',texte_fen,regles)
    lien(page,'Fermer','depart'); lien(page,'Annuler','depart'); lien(page,bouton,'13:'+page+'-apres')
    # après
    m=maj_personne(MAIN_AP,nom,etat[0],etat[1],boutons_apres,mail=mail)
    m=avec_bandeau(m,bandeau)
    lis2=[nouveau(titre_ap,texte_ap,regles),
          ajout('le bandeau de réussite : « %s »'%bandeau,regles)]+(extra_ajout_ap or [])
    creer2(dep_de(i),page+'-apres',titre_ap,lis2,main=m)
    lz(i,D13,page+'-apres',titre_ap,cpt(i),'après',texte_ap,regles)

def personnes():
    # E050 : retrait de Jean P.
    groupe('E050','Jean P.','Retirer Jean P.','corbeille','danger',True,
      ligne_ident('Jean P.')+al('attention','Toutes ses sessions se ferment aussitôt. Elles ne reviennent pas à sa réintégration : la personne se reconnecte.')+al('info','Son compte garde son rôle et son établissement. Retiré par vous, il ne se réintègre que par vous.')+code('Confirmez le retrait avec le code à 6 chiffres.'),
      'Retirer Jean P.','corbeille',('','Retiré'),btns('Réintégrer'),
      'Retrait d’une personne de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après le retrait',
      'Le compte de Jean P. est retiré : toutes ses sessions sont fermées.',
      C_GESTES+' ; '+C_SESS+' ; '+C_RETIRE,
      'la confirmation du retrait d’une personne de l’expert-comptable déclaré : elle ne se connecte plus, ses sessions se ferment, le propriétaire seul peut la réintégrer',
      'la liste des personnes après le retrait de Jean P. : son état devient « Retiré », avec le seul bouton « Réintégrer »',
      extra_ajout_ap=[ajout('la déclaration reste, puisqu’elle ne prend fin qu’au retrait de sa dernière personne non retirée',C_DERN)])
    # E165 : suspension de Jean P.
    groupe('E165','Jean P.','Suspendre Jean P.','pause','',False,
      ligne_ident('Jean P.')+'<p class="fi-desc">Jean P. ne se connecte plus à votre espace tant que vous ne l’avez pas réactivé. Toutes ses sessions se ferment aussitôt.</p>'+al('info','Suspendu par vous, son compte ne se réactive que par vous.')+code('Confirmez la suspension avec le code à 6 chiffres.'),
      'Suspendre Jean P.','pause',(' cab13-etat--att','Suspendu'),btns('Réactiver','Retirer'),
      'Suspension d’une personne de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après la suspension',
      'Le compte de Jean P. est suspendu : toutes ses sessions sont fermées.',
      C_GESTES+' ; '+C_SESS,
      'la confirmation de la suspension d’une personne de l’expert-comptable déclaré, avec le code du propriétaire',
      'la liste des personnes après la suspension de Jean P. : son état devient « Suspendu », avec « Réactiver » et « Retirer »')
    # E166 : réactivation de Camille T.
    groupe('E166','Camille T.','Réactiver Camille T.','lecture','ok',False,
      ligne_ident('Camille T.')+'<p class="fi-desc">Camille T. pourra de nouveau se connecter. Ses sessions d’avant ne reviennent pas : la personne se reconnecte.</p>'+al('info','Suspendu par vous, son compte ne se réactive que par vous.')+code('Confirmez la réactivation avec le code à 6 chiffres.'),
      'Réactiver Camille T.','lecture',(' cab13-etat--ok','Actif'),btns('Suspendre','Retirer'),
      'Réactivation d’une personne de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après la réactivation',
      'Le compte de Camille T. est réactivé : la personne se reconnecte.',
      C_GESTES+' ; '+C_SESS,
      'la confirmation de la réactivation d’une personne de l’expert-comptable déclaré, avec le code du propriétaire',
      'la liste des personnes après la réactivation de Camille T. : son état redevient « Actif », avec « Suspendre » et « Retirer »')
    # E167 : réintégration de Yann G.
    groupe('E167','Yann G.','Réintégrer Yann G.','retour','ok',False,
      ligne_ident('Yann G.')+'<p class="fi-desc">PILIQI envoie à cette adresse un lien valable 7 jours, où la personne choisit son mot de passe. Ses sessions d’avant ne reviennent pas.</p>'+al('info','Son compte garde son rôle et son établissement. Retiré par vous, il ne se réintègre que par vous.')+code('Confirmez la réintégration avec le code à 6 chiffres.'),
      'Réintégrer Yann G.','retour',(' cab13-etat--att',LIEN7),btns('Envoyer un nouveau lien','Corriger l’adresse','Retirer'),
      'Réintégration d’une personne retirée de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après la réintégration',
      'Le compte de Yann G. est réintégré : un lien valable 7 jours lui est envoyé.',
      C_GESTES+' ; '+C_RETIRE+' ; '+C_LIEN7,
      'la confirmation de la réintégration d’une personne retirée de l’expert-comptable déclaré, avec le code du propriétaire',
      'la liste des personnes après la réintégration de Yann G. : un nouveau lien de 7 jours est envoyé, comme à la création d’un compte')
    # E098 : nouveau lien pour Sophie L.
    groupe('E098','Sophie L.','Envoyer un nouveau lien','avion','',False,
      ligne_ident('Sophie L.')+'<p class="fi-desc">PILIQI envoie à cette adresse un nouveau lien, valable 7 jours, où la personne choisit son mot de passe.</p>'+code('Confirmez l’envoi avec le code à 6 chiffres.'),
      'Envoyer le lien','avion',(' cab13-etat--att',LIEN7),btns('Envoyer un nouveau lien','Corriger l’adresse','Retirer'),
      'Nouveau lien envoyé à une personne de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après le nouveau lien',
      'Un nouveau lien, valable 7 jours, est envoyé à Sophie L.',
      C_GESTES+' ; '+C_LIEN7,
      'la confirmation de l’envoi d’un nouveau lien de 7 jours à une personne dont le lien a expiré, avec le code du propriétaire',
      'la liste des personnes après l’envoi du nouveau lien à Sophie L. : « Lien envoyé le 03/12/2027, expire le 10/12/2027 »')
    # E164 : correction de l'adresse d'Hélène M.
    NM='helene.mercier@cabinet-voisin.example'
    corps=('<p class="fi-desc"><b>Hélène M.</b> n’a pas encore choisi son mot de passe.</p>'
      '<div class="fi-fld full"><label class="lb" for="ca-mail">Adresse e-mail</label><input id="ca-mail" class="fi-in" type="text" value="%s"></div>'
      '<p class="fi-desc">PILIQI envoie à cette adresse un lien valable 7 jours, où la personne choisit son mot de passe.</p>'%NM)+code('Confirmez la correction avec le code à 6 chiffres.')
    groupe('E164','Hélène M.','Corriger l’adresse','crayon','',False,corps,'Corriger et envoyer le lien','avion',
      (' cab13-etat--att',LIEN7),btns('Envoyer un nouveau lien','Corriger l’adresse','Retirer'),
      'Correction de l’adresse d’une personne de l’expert-comptable déclaré','Personnes de l’expert-comptable déclaré · après la correction',
      'L’adresse d’Hélène M. est corrigée : un lien valable 7 jours lui est envoyé.',
      C_GESTES+' ; '+C_LIEN7,
      'la correction de l’adresse e-mail d’une personne qui n’a pas encore choisi son mot de passe, avec le code du propriétaire',
      'la liste des personnes après la correction : la nouvelle adresse d’Hélène M. et un lien de 7 jours envoyé',mail=NM)

if __name__=='__main__':
    personnes()
    print('ok')
